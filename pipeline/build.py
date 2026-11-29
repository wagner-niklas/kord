"""State machine runner for one build run (docs/METHOD.md §2).

Each state of diagram 2 stores its output under work/<run>/<db>/states/<State>.json
together with a fingerprint of its inputs. A restart reuses a stored state only if
its fingerprint is unchanged; every later state is chained to it and reruns too.
Repair adds validator feedback to the producing LLM state, which changes that state's
fingerprint and its request key. An identical saved repair response can be replayed.
"""
from __future__ import annotations

import datetime as _dt
import json
import os
import shutil
import time
import traceback
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable

from pipeline import decide as decide_mod
from pipeline import engines, inventory, joins, llm_states, sources, twin
from pipeline.execute import execute as execute_rule
from pipeline.access import AccessDenied, AccessGuard
from pipeline.config import (PROFILE_DIR, WORK_DIR, RunConfig, code_hash, is_os_metadata, method_fingerprint, model_request_identity, prompt_hashes, sha256_file,
                             sha256_text, stable_json)
from pipeline.llm import BudgetExceeded, LLMClient, LLMConfigError, LLMError, ReplayMissing
from pipeline.render import Renderer
from pipeline.validate import validate

# (state, kind, prompt) in the order of diagram 2. kind: code | llm
STATES: list[tuple[str, str, str | None]] = [
    ("Snapshot", "code", None), ("Structure", "code", None), ("Profile", "code", None),
    ("Sources", "code", None), ("Describe", "llm", "describe"), ("Dictionaries", "llm", "dictionaries"),
    ("JoinCandidates", "code", None), ("JoinMeasure", "code", None), ("JoinJudge", "llm", "join_judge"),
    ("Concepts", "llm", "concepts"), ("ConceptualModel", "llm", "conceptual_model"), ("Gaps", "llm", "gaps"), ("Formulas", "llm", "formulas"),
    ("FormulaCheck", "code", None), ("Measures", "llm", "measures"), ("Critic", "llm", "critic"), ("Decide", "code", None),
    ("Render", "code", None), ("Validate", "code", None),
]
LLM_STATES = [s for s, kind, _ in STATES if kind == "llm"]
INDEX = {s: i for i, (s, _, _) in enumerate(STATES)}


class DbFailed(Exception):
    pass


@dataclass
class BuildContext:
    cfg: RunConfig
    db_name: str
    db_path: Path
    work: Path
    llm: LLMClient
    guard: AccessGuard
    conn: Any = None
    snapshot: dict[str, Any] = field(default_factory=dict)
    struct: dict[str, Any] = field(default_factory=dict)
    column_slugs: dict[str, dict[str, str]] = field(default_factory=dict)
    profiles: dict[str, Any] = field(default_factory=dict)
    sources: dict[str, Any] = field(default_factory=dict)
    ddl_passages: list[dict[str, Any]] = field(default_factory=list)
    passages: list[dict[str, Any]] = field(default_factory=list)
    outputs: dict[str, Any] = field(default_factory=dict)
    feedback: dict[str, dict[str, Any]] = field(default_factory=dict)
    llm_errors: list[dict[str, Any]] = field(default_factory=list)
    prompt_hashes: dict[str, str] = field(default_factory=dict)
    code_hash: str = ""
    db_sha256: str = ""
    table_slugs: dict[str, str] = field(default_factory=dict)
    reused_states: dict[str, int] = field(default_factory=dict)
    # server dialects: the SQLite twin's state outputs, and how many units took its answer
    twin_outputs: dict[str, Any] = field(default_factory=dict)
    twin_used: dict[str, int] = field(default_factory=dict)
    twin_missed: dict[str, list[str]] = field(default_factory=dict)


# --- state functions ----------------------------------------------------------------------

def open_engine(ctx: BuildContext) -> engines.Engine:
    """The database of this build, opened read-only once: the SQLite file, or for a server
    dialect the namespace that holds it (Mini-Dev: one shared namespace, restricted to the
    tables that have a description file of this database)."""
    if ctx.conn is not None:
        return ctx.conn
    cfg = ctx.cfg
    if cfg.dialect == "sqlite":
        ctx.guard.check(ctx.db_path)
        ctx.conn = engines.SQLiteEngine(ctx.db_path)
        return ctx.conn
    if not cfg.server_url:
        raise DbFailed(f"{cfg.benchmark} needs SSQ_{cfg.dialect.upper()}_URL in .env.local; run scripts/dialect_servers.sh")
    tables = None
    if cfg.namespace:  # a namespace shared by several databases
        described = ctx.db_path.parent / "database_description"
        tables = sorted(p.stem for p in described.glob("*.csv")) if described.is_dir() else []
        if not tables:
            raise DbFailed(f"no description files in {described}: the tables of {ctx.db_name} are unknown")
    try:
        ctx.conn = engines.ServerEngine(cfg.server_url, cfg.namespace or ctx.db_name, tables, label=ctx.db_name,
                                        user=engines.reader(ctx.db_name), deterministic=True)
    except Exception as exc:  # unreachable server, missing namespace or no read permission
        raise DbFailed(f"cannot open {ctx.db_name} on the {cfg.dialect} server: {type(exc).__name__}: "
                       f"{str(exc).splitlines()[0][:200]}") from None
    if not ctx.conn.structure()["tables"]:
        raise DbFailed(f"the {cfg.dialect} server has no table of {ctx.db_name} in {cfg.namespace or ctx.db_name}")
    return ctx.conn


def s_snapshot(ctx: BuildContext) -> dict[str, Any]:
    return open_engine(ctx).snapshot()


def s_structure(ctx: BuildContext) -> dict[str, Any]:
    struct = inventory.structure(ctx.conn)
    if ctx.cfg.dialect != "sqlite":
        # keys the server's dump leaves out but the original SQLite file declares, where the
        # server's data hold them (docs/METHOD.md §10)
        q = inventory.quote_ident

        def holds(table: str, columns: list[str], primary: bool) -> bool:
            cols = ", ".join(q(c) for c in columns)
            filled = " AND ".join(f"{q(c)} IS NOT NULL" for c in columns)
            dup = (f"SELECT COUNT(*) FROM {engines.active().derived(f'SELECT {cols} FROM {q(table)} WHERE {filled} '
                                                                     f'GROUP BY {cols} HAVING COUNT(*) > 1')}")
            try:
                if ctx.conn.timed(dup, (), 600)[0][0]:
                    return False
                if primary:
                    empty = " OR ".join(f"{q(c)} IS NULL" for c in columns)
                    return not ctx.conn.timed(f"SELECT COUNT(*) FROM {q(table)} WHERE {empty}", (), 600)[0][0]
            except inventory.QueryTimeout:
                return False    # not checked in time: the key is not taken over
            return True
        struct["originalKeys"] = sources.original_keys(ctx.guard.check(ctx.db_path), struct, holds)
    return struct


def s_profile(ctx: BuildContext) -> dict[str, Any]:
    return {t["name"]: inventory.profile_table(ctx.conn, t, ctx.cfg.limits) for t in ctx.struct["tables"]}


def s_sources(ctx: BuildContext) -> dict[str, Any]:
    # description files assigned to a snapshot name that snapshot. A server database of the same
    # benchmark (BIRD's MySQL and PostgreSQL dumps of Mini-Dev) shares the description files of its
    # SQLite twin next to them, so for a server the twin is the snapshot they must name.
    target = ctx.snapshot["sha256"] if ctx.cfg.dialect == "sqlite" else sha256_file(ctx.guard.check(ctx.db_path))
    original = None
    if ctx.cfg.dialect != "sqlite":  # the server's dump may leave out foreign keys of the original
        original = sources.original_schema(ctx.guard.check(ctx.db_path), target, ctx.struct, ctx.table_slugs)
    out = sources.bird_sources(ctx.guard, ctx.db_path.parent, ctx.struct, (original or {}).get("spelling"))
    problems = sources.provenance_problems(out, target)
    if problems:
        raise DbFailed(f"description provenance: {'; '.join(problems)}")
    out["ddl"] = sources.ddl_passages(ctx.struct, ctx.snapshot["sha256"], ctx.table_slugs)
    if original is not None:
        out["original"] = original
    return out


def _llm_state(fn: Callable[[BuildContext], dict[str, Any]]) -> Callable[[BuildContext], dict[str, Any]]:
    def run(ctx: BuildContext) -> dict[str, Any]:
        if ctx.cfg.deterministic_only:
            return {"records": [], "rejected": [], "answers": {}, "references": {}, "skipped": "deterministic-only"}
        return fn(ctx)
    return run


def s_join_candidates(ctx: BuildContext) -> dict[str, Any]:
    declared = joins.declared_relationships(ctx.struct)
    original = joins.original_relationships(ctx.sources.get("original"), ctx.struct, declared)
    # discovery and the descriptions start from every stated foreign key, declared or original
    stated = declared + original
    data, discovery = joins.data_proposals(ctx.conn, ctx.struct, stated, ctx.cfg.limits,
                                           (ctx.sources.get("original") or {}).get("spelling"))
    source = joins.source_proposals(ctx.outputs.get("Describe", {}).get("references", {}), ctx.struct, stated)
    taken = {r["id"] for r in original}
    source = [s for s in source if s["id"] not in taken]
    taken |= {s["id"] for s in source}
    data = [d for d in data if d["id"] not in taken]
    return {"declared": declared, "original": original, "source": source, "data": data, "discovery": discovery}


def s_join_measure(ctx: BuildContext) -> dict[str, Any]:
    tables = {t["name"]: t for t in ctx.struct["tables"]}
    cand = ctx.outputs["JoinCandidates"]
    rels, measured, skipped = [], 0, []
    uniqueness_cache: dict[tuple[str, str], dict[str, Any]] = {}
    deadline = time.monotonic() + ctx.cfg.limits.join_measure_seconds
    for rel in cand["declared"] + cand.get("original", []) + cand["source"] + cand["data"]:
        if rel.get("skip"):
            rels.append(rel)
            continue
        if measured >= ctx.cfg.limits.max_join_measurements or time.monotonic() > deadline:
            # budget exhausted: a declared FK stays without measurement; a proposal is dropped
            skipped.append(rel["id"])
            if rel["source"] in ("declared", "original-schema"):
                rels.append(rel)
            continue
        measured += 1
        rows = ctx.profiles.get(rel["sourceTable"], {}).get("rowCount")
        m = joins.measure(ctx.conn, rel, tables, ctx.cfg.limits, rows, uniqueness_cache)
        rel = {**rel, "measurement": m, "assessments": [joins.assess(m, p) for p in ctx.cfg.policies]}
        rels.append(rel)
    return {"relationships": rels, "measurementBudgetSkipped": skipped}


def s_critic(ctx: BuildContext) -> dict[str, Any]:
    if ctx.cfg.deterministic_only:
        return {"records": [], "rejected": [], "answers": {}, "skipped": "deterministic-only"}
    preliminary = decide_mod.decide(ctx)["records"]
    return llm_states.critic(ctx, preliminary)


def s_decide(ctx: BuildContext) -> dict[str, Any]:
    result = decide_mod.decide(ctx)
    decided = decide_mod.apply_critic(result["records"], ctx.outputs.get("Critic", {}).get("records", []))
    decided = decide_mod.mark_unreviewed(decided, (ctx.outputs.get("Critic", {}).get("coverage") or {}).get("missing", []))
    decided = decide_mod.drop_non_naming_labels(decided)
    decided = decide_mod.add_naming_columns(decided, ctx)
    # after the critic: each rule was checked on its own passage before identical ones are joined
    passages = {k: v["text"] for k, v in llm_states._passages_by_id(ctx).items()}
    decided = decide_mod.bind_named_columns(decided, ctx.struct["tables"])
    decided = decide_mod.merge_parallel_rules(decided, ctx.struct["tables"], passages)
    decided = decide_mod.drop_code_conversions(decided)
    decided = decide_mod.drop_duplicate_relationships(decided)
    measured: dict[tuple[Any, ...], Any] = {}

    def measure(table: str, column: str, probes: tuple[tuple[str, str], ...] = ()) -> Any:
        if (table, column, probes) not in measured:
            measured[(table, column, probes)] = decide_mod.stored_numbers(
                ctx.conn, table, column, ctx.cfg.limits.query_seconds, probes=probes)
        return measured[(table, column, probes)]
    decided = decide_mod.check_rules(decided, measure)
    # the documented rules with their final bindings, run on the database (docs/METHOD.md §3)
    tables = {t["name"]: t for t in ctx.struct["tables"]}
    for r in decided:
        if r.get("kind") == "rule":
            for key in ("executionState", "executionLimit", "sqlExpression", "executionCheck", "executionKind"):
                r.pop(key, None)
            r.update(execute_rule(r, ctx.conn, tables, ctx.profiles, ctx.cfg.limits.query_seconds))
    # two passages that document the same computation give one rule (identical SQL, same columns)
    decided = decide_mod.merge_duplicate_rules(decided)
    return {"records": decided, "unpublished": result["unpublished"]}


def s_render(ctx: BuildContext) -> dict[str, Any]:
    return Renderer(ctx, ctx.outputs["Decide"]["records"]).render()


def s_validate(ctx: BuildContext) -> dict[str, Any]:
    renderer = Renderer(ctx, [])
    return validate(Path(ctx.outputs["Render"]["bundle"]), ctx.outputs["Decide"]["records"], renderer.base)


FUNCTIONS: dict[str, Callable[[BuildContext], dict[str, Any]]] = {
    "Snapshot": s_snapshot, "Structure": s_structure, "Profile": s_profile, "Sources": s_sources,
    "Describe": _llm_state(llm_states.describe), "Dictionaries": _llm_state(llm_states.dictionaries),
    "JoinCandidates": s_join_candidates, "JoinMeasure": s_join_measure,
    "JoinJudge": _llm_state(llm_states.join_judge), "Concepts": _llm_state(llm_states.concepts),
    "ConceptualModel": _llm_state(llm_states.conceptual_model),
    "Gaps": _llm_state(llm_states.gaps), "Formulas": _llm_state(llm_states.formulas),
    "FormulaCheck": llm_states.formula_check, "Measures": _llm_state(llm_states.measures), "Critic": s_critic, "Decide": s_decide,
    "Render": s_render, "Validate": s_validate,
}


def _load(ctx: BuildContext, state: str, output: dict[str, Any]) -> None:
    """Makes a state's output available to later states."""
    if state == "Snapshot":
        ctx.snapshot = output
        open_engine(ctx)
    elif state == "Structure":
        ctx.struct = output
        ctx.column_slugs = {}
        table_used: set[str] = set()
        ctx.table_slugs = {t["name"]: sources.unique_id(sources.slug(t["name"]), table_used)
                           for t in output["tables"]}
        for t in output["tables"]:
            used: set[str] = set()
            # "col-" keeps column fragments apart from claim, key and gap fragments of the table page
            ctx.column_slugs[t["name"]] = {c["name"]: sources.unique_id("col-" + sources.slug(c["name"]), used)
                                           for c in t["columns"]}
    elif state == "Profile":
        ctx.profiles = output
    elif state == "Sources":
        ctx.sources = output
        ctx.ddl_passages = output["ddl"]
        ctx.passages = output["passages"] + output["ddl"] + (output.get("original") or {}).get("passages", [])
    ctx.outputs[state] = output


def _fingerprint(ctx: BuildContext, state: str, previous: str) -> str:
    kind, prompt = STATES[INDEX[state]][1], STATES[INDEX[state]][2]
    parts = {"state": state, "previous": previous, "code": ctx.code_hash,
             "limits": ctx.cfg.limits.__dict__, "policies": [p.__dict__ for p in ctx.cfg.policies],
             "deterministicOnly": ctx.cfg.deterministic_only}
    if state == "Snapshot":
        if not ctx.db_sha256:
            ctx.db_sha256 = open_engine(ctx).identity()
        parts["db"] = ctx.db_sha256
    if state == "Sources":
        parts["sourceFiles"] = _source_inventory(ctx)
    if state in ("Render", "Validate"):
        parts["profile"] = {p.name: sha256_file(p) for p in sorted(PROFILE_DIR.glob("*")) if p.is_file()}
    if kind == "llm" or state == "Critic":
        parts.update({"modelRequest": model_request_identity(ctx.cfg),
                      "prompt": ctx.prompt_hashes.get(f"{prompt}.md"),
                      "system": ctx.prompt_hashes.get("system.md"),
                      "repair": ctx.prompt_hashes.get("repair_feedback.md"),
                      "feedback": ctx.feedback.get(state)})
        if ctx.cfg.twin_run:
            parts["twin"] = twin.fingerprint(ctx, state)
    return sha256_text(stable_json(parts))


def _source_inventory(ctx: BuildContext) -> dict[str, str]:
    """Names and contents of every allowed description file, so an edited, added or
    removed file invalidates Sources and everything after it on resume."""
    directory = ctx.db_path.parent / "database_description"
    if not directory.is_dir():
        return {}
    return {p.name: sha256_file(ctx.guard.check(p)) for p in ctx.guard.listdir(directory) if p.is_file()}


def _run_states(ctx: BuildContext) -> None:
    states_dir = ctx.work / "states"
    states_dir.mkdir(parents=True, exist_ok=True)
    previous = ""
    for state, _kind, _prompt in STATES:
        fp = _fingerprint(ctx, state, previous)
        path = states_dir / f"{state}.json"
        # Render and Validate always run: they are cheap and check the files on disk.
        if path.exists() and state not in ("Render", "Validate"):
            stored = json.loads(path.read_text(encoding="utf-8"))
            # an incomplete Critic review is redone: cached verdicts come back, missing ones are re-asked
            incomplete = state == "Critic" and (stored.get("output", {}).get("coverage") or {}).get("notReviewed")
            if stored.get("fingerprint") == fp and not incomplete:
                ctx.reused_states[state] = ctx.reused_states.get(state, 0) + 1
                _load(ctx, state, stored["output"])
                previous = sha256_text(fp + stable_json(stored["output"]))
                continue
        ctx.twin_used.pop(state, None)
        ctx.twin_missed.pop(state, None)
        output = json.loads(json.dumps(FUNCTIONS[state](ctx), default=str))
        if ctx.cfg.twin_run and (_kind == "llm" or state == "Critic"):
            # how many units took the SQLite twin's answer and which went to the model
            output["twin"] = {"run": ctx.cfg.twin_run, "taken": ctx.twin_used.get(state, 0),
                              "asked": ctx.twin_missed.get(state, [])}
        path.write_text(json.dumps({"fingerprint": fp, "output": output}, ensure_ascii=False, indent=1),
                        encoding="utf-8")
        _load(ctx, state, output)
        # the next state depends on this output, not only on how it was produced, so a state
        # rerun with a different result invalidates everything after it
        previous = sha256_text(fp + stable_json(output))


def build_database(ctx: BuildContext) -> dict[str, Any]:
    """Diagram 2 for one database. Returns its report entry."""
    if ctx.cfg.twin_run and not (WORK_DIR / ctx.cfg.twin_run / ctx.db_name / "freeze.json").is_file():
        # without its twin a server build would ask the model and drift from the SQLite bundle
        raise DbFailed(f"the SQLite twin {ctx.cfg.twin_run}/{ctx.db_name} is not frozen; build it first")
    ctx.llm.start_database(ctx.work / "llm")
    attempts = 0
    repairs: list[dict[str, Any]] = []
    while True:
        _run_states(ctx)
        result = ctx.outputs["Validate"]
        blocking = [f for f in result["findings"] if f["blocking"]]
        retry: dict[str, dict[str, list[str]]] = {}
        for f in blocking:
            if f.get("producer"):
                retry.setdefault(f["producer"], {}).setdefault(f.get("unit") or "", []).append(f["detail"])
        rejected_total = 0
        for state in LLM_STATES:
            # a finding the SQLite twin's answer already had there is inherited with the answer:
            # a repair would only make the dialects differ (pipeline/twin.py)
            inherited = {(r["unit"].lower(), r["issue"].lower())
                         for r in (twin.state_output(ctx, state) or {}).get("rejected", [])} if ctx.cfg.twin_run else set()
            for rej in ctx.outputs.get(state, {}).get("rejected", []):
                rejected_total += 1
                if (rej["unit"].lower(), rej["issue"].lower()) in inherited:
                    continue
                retry.setdefault(state, {}).setdefault(rej["unit"], []).append(rej["issue"])
        deterministic = [f for f in blocking if not f.get("producer")]
        if deterministic:
            raise DbFailed(f"deterministic validation errors: {deterministic[:5]}")
        if not retry or (attempts >= ctx.cfg.limits.max_repair_attempts and not blocking):
            break
        if attempts >= ctx.cfg.limits.max_repair_attempts:
            raise DbFailed(f"LLM records still fail validation after {attempts} repair attempts: {blocking[:5]}")
        # Repair: feedback becomes part of the producing state's input; Invalidate: rerun from there
        attempts += 1
        for state, units in retry.items():
            answers = ctx.outputs.get(state, {}).get("answers", {})
            for unit, issues in units.items():
                if unit in answers:
                    ctx.feedback.setdefault(state, {})[unit] = {"previous_answer": answers[unit],
                                                                "findings": issues}
        repairs.append({"attempt": attempts, "states": {s: sorted(u) for s, u in retry.items()}})
    # A record without a Critic verdict is published as a candidate with that note (Decide); a
    # rerun with the same run-id reuses the cached answers and asks only for the missing verdicts.
    freeze = _freeze(ctx)
    published = _publish(ctx)
    decided = ctx.outputs["Decide"]["records"]
    counts: dict[str, int] = {}
    for r in decided:
        key = f"{r['kind']}:{r.get('lifecycle')}"
        counts[key] = counts.get(key, 0) + 1
    return {"database": ctx.db_name, "status": "frozen", "bundle": str(published),
            "bundleSha256": freeze["bundleSha256"], "triples": result["triples"], "records": counts,
            "nonBlockingFindings": [f for f in result["findings"] if not f["blocking"]],
            "unpublishedRejections": {s: ctx.outputs.get(s, {}).get("rejected", []) for s in LLM_STATES
                                      if ctx.outputs.get(s, {}).get("rejected")},
            "unpublished": ctx.outputs["Decide"].get("unpublished", []),
            "criticCoverage": ctx.outputs.get("Critic", {}).get("coverage"),
            "repairs": repairs, "llmErrors": ctx.llm_errors, "llmCalls": ctx.llm.db_usage.calls, "llmTokens": ctx.llm.db_usage.tokens,
            "llmCacheHits": ctx.llm.db_usage.cache_hits}


def _freeze(ctx: BuildContext) -> dict[str, Any]:
    bundle = Path(ctx.outputs["Render"]["bundle"])
    files = {str(p.relative_to(bundle)): sha256_file(p) for p in sorted(bundle.rglob("*"))
             if p.is_file() and p.name != "log.md" and not is_os_metadata(p)}
    digest = sha256_text(stable_json(files))
    with (bundle / "log.md").open("a", encoding="utf-8") as log:
        log.write(f"- Frozen: bundle SHA-256 `{digest}` over {len(files)} files (excluding this log).\n")
    payload = {"bundleSha256": digest, "files": files, "frozenAt": _dt.datetime.now(_dt.timezone.utc).isoformat(),
               "access": ctx.guard.manifest()}
    (ctx.work / "freeze.json").write_text(json.dumps(payload, indent=1), encoding="utf-8")
    return payload


def _publish(ctx: BuildContext) -> Path:
    """Replaces the published bundle only after validation and freeze succeeded. A failed,
    repaired-to-death or budget-stopped run never touches the previous bundle."""
    staging = Path(ctx.outputs["Render"]["bundle"])
    final = ctx.cfg.publish_dir / Renderer(ctx, []).final_dir.name
    return swap_in(staging, final, ctx.cfg.run_id)


def swap_in(staging: Path, final: Path, run_id: str, rename: Callable[[Path, Path], None] = os.rename) -> Path:
    """Moves the new bundle to the published path. The old one is set aside first and comes back
    if the new one cannot be moved in, so the path never stays empty; it is deleted only after
    the new one is in place."""
    final.parent.mkdir(parents=True, exist_ok=True)
    previous = final.with_name(f"{final.name}.previous-{run_id}")
    if final.exists():
        rename(final, previous)
    try:
        rename(staging, final)
    except OSError:
        if previous.exists() and not final.exists():
            rename(previous, final)
        raise
    if previous.exists():
        shutil.rmtree(previous)
    return final


# --- diagram 1 ----------------------------------------------------------------------------

def discover_databases(cfg: RunConfig) -> list[tuple[str, Path]]:
    root = Path(cfg.db_dir)
    found: list[tuple[str, Path]] = []
    for sub in sorted(p for p in root.iterdir() if p.is_dir()):
        db = sub / f"{sub.name}.sqlite"
        if db.is_file():
            found.append((sub.name, db))
    if cfg.databases:
        wanted = set(cfg.databases)
        found = [f for f in found if f[0] in wanted]
        missing = wanted - {f[0] for f in found}
        if missing:
            raise SystemExit(f"databases not found in {root}: {sorted(missing)}")
    if cfg.limit:
        found = found[:cfg.limit]
    return found


def run(cfg: RunConfig) -> dict[str, Any]:
    cfg.work_dir.mkdir(parents=True, exist_ok=True)
    manifest = cfg.manifest()
    manifest["methodFingerprint"] = method_fingerprint(cfg)
    (cfg.work_dir / "manifest.json").write_text(json.dumps(manifest, indent=1, default=str), encoding="utf-8")
    llm = LLMClient(cfg)
    hashes, chash = prompt_hashes(), code_hash()
    # the method of this call: a staged rebuild binds every published bundle to it
    report: dict[str, Any] = {"run": cfg.run_id, "benchmark": cfg.benchmark, "llmMode": cfg.llm_mode,
                              "methodFingerprint": manifest["methodFingerprint"],
                              "started": _dt.datetime.now(_dt.timezone.utc).isoformat(), "databases": []}
    for name, db_path in discover_databases(cfg):
        guard = AccessGuard()
        guard.allow(db_path.parent)
        ctx = BuildContext(cfg=cfg, db_name=name, db_path=db_path, work=cfg.work_dir / name,
                           llm=llm, guard=guard, prompt_hashes=hashes, code_hash=chash)
        ctx.work.mkdir(parents=True, exist_ok=True)
        try:
            with engines.activate(engines.DIALECTS[cfg.dialect]):
                entry = build_database(ctx)
        except BudgetExceeded as exc:
            entry = {"database": name, "status": "budget-stop", "detail": str(exc)}
            report["stopped"] = "budget exhausted"
        except LLMConfigError as exc:  # nothing published; every later database would fail the same way
            # (a rejected configuration, an exhausted quota or an endpoint that stays unreachable)
            entry = {"database": name, "status": "failed", "detail": str(exc)}
            report["stopped"] = str(exc) if isinstance(exc, ReplayMissing) else f"model endpoint: {exc}"
        except (DbFailed, AccessDenied, LLMError) as exc:
            entry = {"database": name, "status": "failed", "detail": str(exc)}
        except Exception as exc:  # a bug: record it and continue with the next database
            entry = {"database": name, "status": "failed", "detail": f"{type(exc).__name__}: {exc}",
                     "traceback": traceback.format_exc()}
        finally:
            llm.save_usage()
            if ctx.conn is not None:
                ctx.conn.close()
        delta = llm.db_usage.delta(llm.db_start_usage)
        entry.update({"llmCalls": llm.db_usage.calls, "llmTokens": llm.db_usage.tokens,
                      "llmCacheHits": llm.db_usage.cache_hits, "llmNewCalls": delta["calls"],
                      "llmNewTokens": delta["tokens"], "llmNewCacheHits": delta["cacheHits"],
                      "reusedStates": ctx.reused_states})
        report["databases"].append(entry)
        (cfg.work_dir / "report.json").write_text(json.dumps(report, indent=1, default=str), encoding="utf-8")
        if report.get("stopped"):
            break
    report["finished"] = _dt.datetime.now(_dt.timezone.utc).isoformat()
    report["llm"] = {"calls": llm.run_usage.calls, "tokens": llm.run_usage.tokens,
                     "cacheHits": llm.run_usage.cache_hits,
                     "newCalls": llm.run_usage.delta(llm.run_start_usage)["calls"],
                     "newTokens": llm.run_usage.delta(llm.run_start_usage)["tokens"],
                     "newCacheHits": llm.run_usage.delta(llm.run_start_usage)["cacheHits"],
                     "temperature": "0 when supported; effectiveGeneration is recorded per response"}
    (cfg.work_dir / "report.json").write_text(json.dumps(report, indent=1, default=str), encoding="utf-8")
    (cfg.work_dir / "report.md").write_text(report_markdown(report), encoding="utf-8")
    return report


def report_markdown(report: dict[str, Any]) -> str:
    lines = [f"# Run {report['run']}\n", f"Benchmark: {report['benchmark']}. LLM mode: {report['llmMode']}.",
             f"New model calls: {report.get('llm', {}).get('newCalls')}, tokens: {report.get('llm', {}).get('newTokens')}, "
             f"cache hits: {report.get('llm', {}).get('newCacheHits')}. "
             f"Cumulative model calls: {report.get('llm', {}).get('calls')}, tokens: {report.get('llm', {}).get('tokens')}, "
             f"cache hits: {report.get('llm', {}).get('cacheHits')}. "
             f"Temperature: {report.get('llm', {}).get('temperature')}.\n", "| Database | Status | Detail |", "|---|---|---|"]
    for d in report["databases"]:
        detail = d.get("detail") or f"{d.get('triples')} triples; bundle `{str(d.get('bundleSha256'))[:12]}`"
        lines.append(f"| {d['database']} | {d['status']} | {str(detail)[:200]} |")
    if report.get("stopped"):
        lines.append(f"\nRun stopped: {report['stopped']}.")
    return "\n".join(lines) + "\n"


# --- diagram generation ---------------------------------------------------------------------

def mermaid() -> str:
    """Diagram 2 generated from the state table, so code and documentation cannot drift."""
    labels = {"Snapshot": "Snapshot: hash, read-only connection", "Structure": "Structure: tables, types, PK, FK, unique",
              "Profile": "Profile: counts, NULLs, distincts, formats, samples",
              "Sources": "Sources: description files as passages",
              "Describe": "LLM · Describe: fill missing descriptions",
              "Dictionaries": "LLM · Dictionaries: codes, units, formats",
              "JoinCandidates": "Join candidates: data and source proposals",
              "JoinMeasure": "Join measurement and lookup policies", "JoinJudge": "LLM · Join judgement",
              "Concepts": "LLM · Concepts", "ConceptualModel": "LLM · Conceptual model: structure decisions", "Gaps": "LLM · Gaps: open premises",
              "Formulas": "LLM · Documented formulas and thresholds",
              "FormulaCheck": "Formula check: reusable executor", "Measures": "LLM · Measures: aggregation, checked on data",
              "Critic": "LLM · Critic",
              "Decide": "Decide: acceptance policy", "Render": "Render pages", "Validate": "Project and validate"}
    out = ["stateDiagram-v2", "    direction TB",
           "    classDef code fill:#eef2f7,stroke:#64748b,color:#1e293b",
           "    classDef llm fill:#7c3aed,stroke:#4c1d95,stroke-width:2px,color:#ffffff",
           "    classDef stop fill:#fecaca,stroke:#b91c1c,color:#450a0a", ""]
    for s, _, _ in STATES:
        out.append(f'    state "{labels[s]}" as {s}')
    out += ['    state "Freeze bundle" as Freeze', '    state "DB failed" as DbFailed',
            '    state "Repair: add validator feedback" as Repair', '    state "Invalidate later records" as Invalidate',
            "    state Valid <<choice>>", "    state RerunFrom <<choice>>", "", "    [*] --> Snapshot",
            "    Snapshot --> DbFailed: DB not readable"]
    for (a, _, _), (b, _, _) in zip(STATES, STATES[1:]):
        out.append(f"    {a} --> {b}")
    out += ["    Validate --> Valid", "    Valid --> Freeze: conforms",
            "    Valid --> Repair: error in an LLM record, attempts left",
            "    Valid --> DbFailed: deterministic error, or attempts used up",
            "    Repair --> Invalidate", "    Invalidate --> RerunFrom"]
    first = True
    for s in LLM_STATES:
        if s == "Critic":
            continue
        out.append(f"    RerunFrom --> {s}" + (": retry producing state with feedback" if first else ""))
        first = False
    out += ["    Freeze --> [*]", "    DbFailed --> [*]", ""]
    code = [s for s, kind, _ in STATES if kind == "code"] + ["Freeze", "Repair", "Invalidate"]
    out.append(f"    class {', '.join(code)} code")
    out.append(f"    class {', '.join(LLM_STATES)} llm")
    out.append("    class DbFailed stop")
    return "\n".join(out) + "\n"
