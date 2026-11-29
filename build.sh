#!/usr/bin/env bash
# Builds KORD bundles (docs/METHOD.md).
#
#   ./build.sh --benchmark bird-train-subset --db california_schools --llm fake
#   ./build.sh --benchmark bird-train-subset --llm dry-run          # token estimate, no model call
#   ./build.sh --benchmark bird-train-subset --llm live
#
# Steps: init.sh (.env.local, data download, SQLite registration), .venv with the
# pinned requirements, then `python -m pipeline run` with all arguments passed on.
# BIRD dev and BIRD Mini-Dev are evaluation data and need --freeze-manifest.
#
#   SKIP_INIT=1 ./build.sh ...    no download: the data are already registered
#
# With SKIP_INIT=1 init.sh is not called; .env.local must exist and name the databases and the
# model endpoint.
# The default --llm mode is dry-run, so no model is called unless asked for.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT"

if [ "${SKIP_INIT:-0}" = "1" ]; then
  [ -f "$ROOT/.env.local" ] || { echo "build.sh: .env.local not found in $ROOT" >&2; exit 1; }
else
  "$ROOT/init.sh"
fi

PYTHON="${PYTHON:-python3}"
VENV="$ROOT/.venv"
if [ ! -x "$VENV/bin/python" ]; then
  echo "creating $VENV"
  "$PYTHON" -m venv "$VENV"
fi
if command -v sha256sum >/dev/null 2>&1; then
  REQ_HASH="$(sha256sum requirements.txt | cut -d' ' -f1)"
else
  REQ_HASH="$(shasum -a 256 requirements.txt | cut -d' ' -f1)"
fi
if [ "$(cat "$VENV/.requirements.sha256" 2>/dev/null || true)" != "$REQ_HASH" ]; then
  "$VENV/bin/python" -m pip install --quiet --upgrade pip
  "$VENV/bin/python" -m pip install --quiet -r requirements.txt
  echo "$REQ_HASH" > "$VENV/.requirements.sha256"
fi

exec "$VENV/bin/python" -m pipeline run "$@"
