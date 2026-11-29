#!/usr/bin/env bash
# Rebuilds every bundle from scratch with the current method, in this order:
#   1. BIRD train subset (the 9 development databases, one run)
#   2. freeze of that run                               -> freeze/bird-train-subset-<tag>.json
#   3. BIRD Mini-Dev, SQLite (11 databases)
#   4. BIRD dev (11 databases)
#   5. the BIRD train subset in MySQL and PostgreSQL (the same 9 databases, copied into the servers of
#      scripts/dialect_servers.sh), and BIRD Mini-Dev in MySQL and PostgreSQL (BIRD's dumps); the
#      SQLite train freeze pins their method too, since the dialect is data, not method
#   6. the tests
#   7. publish: switch bundles/ to the new set (all 7 splits)
#
#   scripts/rebuild_all.sh                       start now, tag = today's date
#   START_AT=01:05 scripts/rebuild_all.sh        wait until 01:05 local time, then start
#   TAG=2026-11-17 scripts/rebuild_all.sh        resume a run with the same tag
#   STAGES=publish TAG=2026-11-17 scripts/rebuild_all.sh   publish a finished staged set
#   LLM=replay TAG=<published tag> KORD_WORK_DIR=<empty dir with the unpacked model answers> \
#     scripts/rebuild_all.sh                     rebuild the published set from its recorded model
#                                                answers, without a model, and verify it byte for byte
#
# Every stage builds into work/rebuild-<tag>/staged/<split>/; bundles/ is not touched while
# building. A split counts as done only if its build call returned, wrote a report during this
# call and froze every database; its marker work/rebuild-<tag>/ok-<split> then records the
# split's file tree. Passed tests write work/rebuild-<tag>/tests.ok with the method fingerprint
# and the tree of the whole staged set. The publish stage (scripts/staged_proof.py publish)
# checks all of it against the current method and files before it moves anything, and undoes
# every move if one fails, so bundles/ holds one complete set of one method: the previous set
# moves to work/bundles-before-<tag>/, nothing is deleted. Links inside a staged bundle are
# computed for its place under bundles/.
#
# Every model answer is cached under work/<run-id>/llm-cache/v2/ and every finished state is
# checkpointed, so running the script again with the same TAG continues where it stopped. When
# the endpoint's daily quota or spend budget is used up, the build stops cleanly and this script
# exits with 3; start it again with the same TAG after the reset (00:00 UTC).
#
# Exit codes: 0 everything done (and published, if requested); 1 a stage or the tests failed;
# 2 usage error; 3 stopped for quota, spend or build budget.
# Set LLM=fake to test the flow without a model; it then publishes to work/rebuild-<tag>/published/.
# LLM=replay rebuilds the publication in bundles/ from its recorded model answers (no key, no
# model call): it takes the build time and the builder freeze from bundles/publication.json, and
# its last stage, verify, compares every rebuilt bundle with the published one (exit 0 only if
# all are identical). A request without a recorded answer stops the replay (exit 1).
set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

TAG="${TAG:-$(date +%Y-%m-%d)}"
LLM="${LLM:-live}"
TRAIN_DBS="${TRAIN_DBS:-cs_semester cookbook regional_sales superstore car_retails video_games food_inspection_2 university movielens}"
MINIDEV_DBS="${MINIDEV_DBS:-}"   # empty: all databases of the split
DEV_DBS="${DEV_DBS:-}"
BUILDS="train freeze mini-dev dev train-mysql train-postgresql mini-dev-mysql mini-dev-postgresql tests"
if [ "$LLM" = replay ]; then STAGES="${STAGES:-$BUILDS verify}"; else STAGES="${STAGES:-$BUILDS publish}"; fi
WORK="${KORD_WORK_DIR:-$ROOT/work}"
export KORD_WORK_DIR="$WORK"
FREEZE_NAME="bird-train-subset-${TAG}"
[ "$LLM" = live ] || FREEZE_NAME="${FREEZE_NAME}-${LLM}"
RUN_DIR="$WORK/rebuild-${TAG}"
STAGED="$RUN_DIR/staged"
if [ "$LLM" = live ]; then PUBLISH_TO="${PUBLISH_TO:-$ROOT/bundles}"; else PUBLISH_TO="${PUBLISH_TO:-$RUN_DIR/published}"; fi
LOG="$WORK/rebuild-${TAG}.log"
mkdir -p "$STAGED"
publication() { .venv/bin/python -c "import json,sys; print(json.load(open('bundles/publication.json')).get(sys.argv[1]) or '')" "$1"; }
if [ "$LLM" = replay ]; then
  # the published build: its tag, its builder freeze and its build time
  [ "$(publication tag)" = "$TAG" ] || { echo "replay: TAG must be the published tag $(publication tag)"; exit 2; }
  FREEZE_NAME="$(basename "$(publication builderFreeze)" .json)"
  SOURCE_DATE_EPOCH="$(publication sourceDateEpoch)"
  [ -n "$SOURCE_DATE_EPOCH" ] || { echo "replay: bundles/publication.json records no sourceDateEpoch"; exit 2; }
else
  # one build time for every bundle of this publication, kept when the same TAG resumes
  [ -f "$RUN_DIR/source-date-epoch" ] || date +%s > "$RUN_DIR/source-date-epoch"
  SOURCE_DATE_EPOCH="$(cat "$RUN_DIR/source-date-epoch")"
fi
export SOURCE_DATE_EPOCH
FAILED=0

log() { echo "$(date '+%Y-%m-%d %H:%M:%S') $*" | tee -a "$LOG"; }
mtime() { stat -f %m "$1" 2>/dev/null || stat -c %Y "$1"; }

if [ -n "${START_AT:-}" ]; then
  target=$(date -j -f "%H:%M" "$START_AT" +%s 2>/dev/null || date -d "$START_AT" +%s)
  now=$(date +%s)
  [ "$target" -le "$now" ] && target=$((target + 86400))
  log "waiting until $(date -r "$target" '+%Y-%m-%d %H:%M' 2>/dev/null || date -d "@$target" '+%Y-%m-%d %H:%M')"
  sleep $((target - now))
fi

# the report of a run: did every database freeze, and did the run stop for quota or budget?
report() {
  .venv/bin/python - "$1" <<'PY'
import json, sys
import os
r = json.load(open(os.path.join(os.environ["KORD_WORK_DIR"], sys.argv[1], "report.json")))
dbs = r.get("databases", [])
frozen = [d["database"] for d in dbs if d.get("status") == "frozen"]
other = [f"{d['database']}={d.get('status')}" for d in dbs if d.get("status") != "frozen"]
new = (r.get("llm") or {}).get("newCalls")
print(f"{len(frozen)} frozen, {len(other)} not: {' '.join(other) or '-'}; new model calls {new}")
sys.exit(3 if r.get("stopped") else (0 if dbs and not other else 1))
PY
}

build() {  # build <benchmark> <run-id> [extra args]; 0 only if every database froze in this call
  local benchmark=$1 run=$2; shift 2
  local started rc summary state
  rm -f "$RUN_DIR/ok-$benchmark"
  log "build $benchmark as $run"
  started=$(date +%s)
  ./build.sh --benchmark "$benchmark" --llm "$LLM" --run-id "$run" --publish-root "$STAGED" "$@" >> "$LOG" 2>&1
  rc=$?
  if [ ! -f "$WORK/$run/report.json" ] || [ "$(mtime "$WORK/$run/report.json")" -lt "$started" ]; then
    log "  $benchmark: build exited with $rc and wrote no report in this call"
    return 1
  fi
  summary=$(report "$run"); state=$?
  log "  $benchmark: $summary (build exit $rc)"
  if [ $state -eq 3 ] && [ "$LLM" = replay ]; then
    log "replay stopped: a request has no recorded answer (see $WORK/$run/report.json); the code, data or answers differ from the publication"
    exit 1
  fi
  if [ $state -eq 3 ]; then
    log "stopped: quota, spend or build budget exhausted, or the endpoint unreachable; run again with TAG=$TAG"
    exit 3
  fi
  if [ $state -eq 0 ] && [ $rc -eq 0 ]; then
    if ! .venv/bin/python scripts/staged_proof.py mark "$RUN_DIR" "$STAGED" "$benchmark" "$WORK/$run" >> "$LOG" 2>&1; then
      log "  $benchmark: the staged split is not exactly what this build froze (see above)"
      return 1
    fi
    return 0
  fi
  return 1
}

publish() {  # all preconditions first, then a switch that is undone completely if a move fails
  local message rc
  message=$(.venv/bin/python scripts/staged_proof.py publish "$RUN_DIR" "$STAGED" "$PUBLISH_TO" \
            "$WORK/bundles-before-${TAG}" "$LLM" "freeze/${FREEZE_NAME}.json" 2>&1); rc=$?
  log "$message"
  return $rc
}

log "rebuild $TAG (llm $LLM, stages: $STAGES)"
for stage in $STAGES; do
  case $stage in
    train)
      args=(); for db in $TRAIN_DBS; do args+=(--db "$db"); done
      build bird-train-subset "bird-train-subset-${TAG}" "${args[@]}" || { log "train did not freeze every database; no freeze, stopping"; exit 1; }
      ;;
    freeze)
      if [ "$LLM" = replay ]; then
        log "replay: the evaluation builds use the published builder freeze freeze/${FREEZE_NAME}.json"
      elif [ -f "freeze/${FREEZE_NAME}.json" ]; then
        log "freeze/${FREEZE_NAME}.json exists; kept (an evaluation build refuses it if the method changed)"
      else
        .venv/bin/python -m pipeline freeze --benchmark bird-train-subset --llm "$LLM" --run-id "bird-train-subset-${TAG}" \
          --name "$FREEZE_NAME" >> "$LOG" 2>&1 || { log "freeze failed; stopping"; exit 1; }
        log "wrote freeze/${FREEZE_NAME}.json"
      fi
      ;;
    mini-dev)
      args=(); for db in $MINIDEV_DBS; do args+=(--db "$db"); done
      build bird-mini-dev-sqlite "bird-mini-dev-${TAG}" --freeze-manifest "freeze/${FREEZE_NAME}.json" ${args[@]+"${args[@]}"} || FAILED=1
      ;;
    dev)
      args=(); for db in $DEV_DBS; do args+=(--db "$db"); done
      build bird-dev "bird-dev-${TAG}" --freeze-manifest "freeze/${FREEZE_NAME}.json" ${args[@]+"${args[@]}"} || FAILED=1
      ;;
    train-mysql|train-postgresql)
      args=(); for db in $TRAIN_DBS; do args+=(--db "$db"); done
      # the SQLite build of the same databases gives its model answers (pipeline/twin.py)
      build "bird-train-subset-${stage#train-}" "bird-train-subset-${stage#train-}-${TAG}" "${args[@]}" \
        --twin-run "bird-train-subset-${TAG}" || FAILED=1
      ;;
    mini-dev-mysql|mini-dev-postgresql)
      args=(); for db in $MINIDEV_DBS; do args+=(--db "$db"); done
      build "bird-$stage" "bird-$stage-${TAG}" --freeze-manifest "freeze/${FREEZE_NAME}.json" ${args[@]+"${args[@]}"} \
        --twin-run "bird-mini-dev-${TAG}" || FAILED=1
      ;;
    tests)
      # the certificate names the method and the staged set the tests passed for; publish
      # accepts nothing else, also when it runs in a later call (STAGES=publish)
      rm -f "$RUN_DIR/tests.ok"
      log "running the tests"
      if ! .venv/bin/python -m unittest discover -s . -p "test_*.py" >> "$LOG" 2>&1; then
        log "tests FAILED; no certificate"; FAILED=1
      elif ! reason=$(.venv/bin/python scripts/staged_proof.py certify "$RUN_DIR" "$STAGED" "$LLM" 2>&1); then
        log "tests passed, but $reason"; FAILED=1
      else
        log "tests passed; certificate written for this method and staged set"
      fi
      ;;
    verify)
      # a replay is reproduced only if every rebuilt bundle equals the published one
      if [ $FAILED -ne 0 ]; then
        log "not verified: an earlier stage failed"
      elif message=$(.venv/bin/python scripts/staged_proof.py verify "$STAGED" "$ROOT/bundles" 2>&1); then
        log "$message"
      else
        log "$message"; FAILED=1
      fi
      ;;
    publish)
      if [ "$LLM" = replay ]; then log "a replay is not published; use the verify stage"; exit 2; fi
      if [ $FAILED -ne 0 ]; then
        log "not published: an earlier stage failed; bundles/ is unchanged, the staged set is in $STAGED"
      else
        publish || FAILED=1
      fi
      ;;
    *) log "unknown stage $stage"; exit 2 ;;
  esac
done

if [ $FAILED -ne 0 ]; then
  log "done with failures (exit 1)"
  exit 1
fi
log "done"
