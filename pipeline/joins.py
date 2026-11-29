"""JoinCandidates and JoinMeasure states (docs/METHOD.md §6). No model calls."""
from __future__ import annotations

from typing import Any

from pipeline import fk_discovery
from pipeline.config import Limits, LookupPolicy
from pipeline.engines import active
from pipeline.inventory import QueryTimeout, TimedQuery, column_uniqueness, proven_unique, quote_ident
from pipeline.sources import slug


def rel_id(source: str, columns: list[str], target: str) -> str:
    return f"mappings/{slug(source)}-{'-'.join(slug(c) for c in columns)}-to-{slug(target)}"


# --- declared relationships ------------------------------------------------------------

def _cardinality(source: dict[str, Any], target: dict[str, Any], source_columns: list[str],
                 target_columns: list[str]) -> dict[str, Any]:
    src_cols = {c["name"]: c for c in source["columns"]}
    not_null = all(src_cols[c]["provenNotNull"] for c in source_columns if c in src_cols)
    cardinality: dict[str, Any] = {"sourceToTargetMinimum": 1 if not_null else 0,
                                   "targetToSourceMinimum": 0, "targetToSourceMaximumState": "unbounded"}
    if proven_unique(target, target_columns):
        cardinality["sourceToTargetMaximum"] = 1
    else:
        cardinality["sourceToTargetMaximumState"] = "unbounded"
    return cardinality


def declared_relationships(struct: dict[str, Any]) -> list[dict[str, Any]]:
    tables = {t["name"]: t for t in struct["tables"]}
    out = []
    for t in struct["tables"]:
        for fk in t["foreignKeys"]:
            if not fk.get("targetResolved"):
                out.append({"id": rel_id(t["name"], fk["sourceColumns"], fk["targetTable"]), "skip":
                            f"target table {fk['targetTable']} does not exist", "source": "declared"})
                continue
            target = tables[fk["targetTable"]]
            out.append({"id": rel_id(t["name"], fk["sourceColumns"], target["name"]),
                        "source": "declared", "sourceTable": t["name"], "targetTable": target["name"],
                        "pairs": list(zip(fk["sourceColumns"], fk["targetColumns"])),
                        "cardinality": _cardinality(t, target, fk["sourceColumns"], fk["targetColumns"])})
    return out


def original_relationships(original: dict[str, Any] | None, struct: dict[str, Any],
                           declared: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Foreign keys of the database's original SQLite schema that the server's catalog does not
    declare (sources.original_schema). They are documented, not inferred: the original schema
    states them, and the measurement shows how the server's data keeps them."""
    if not original:
        return []
    tables = {t["name"]: t for t in struct["tables"]}
    known = {r["id"] for r in declared} | {(r["sourceTable"], r["targetTable"], frozenset(map(tuple, r["pairs"])))
                                           for r in declared if not r.get("skip")}
    out = []
    for fk in original["foreignKeys"]:
        rid = rel_id(fk["sourceTable"], fk["sourceColumns"], fk["targetTable"])
        pairs = list(zip(fk["sourceColumns"], fk["targetColumns"]))
        if rid in known or (fk["sourceTable"], fk["targetTable"], frozenset(pairs)) in known:
            continue
        known.add(rid)
        out.append({"id": rid, "source": "original-schema", "sourceTable": fk["sourceTable"],
                    "targetTable": fk["targetTable"], "pairs": pairs, "passage": fk["passage"],
                    "cardinality": _cardinality(tables[fk["sourceTable"]], tables[fk["targetTable"]],
                                                fk["sourceColumns"], fk["targetColumns"])})
    return out


# --- publication -----------------------------------------------------------------------

def unpublished_reason(rel: dict[str, Any], judgements: dict[str, dict[str, Any]]) -> str | None:
    """Why a measured relationship stays out of the bundle, or None if it is published.
    Declared foreign keys, and those of the original schema, are always published. A proposal that JoinJudge judged implausible
    is left out: a missing relationship is safer than a wrong one a solver may join on.
    A data proposal that no lookup policy accepts and no judge has seen is left out as well.
    Decide and Concepts use this one rule, so a concept never cites a dropped relationship."""
    if rel.get("skip"):
        return "not measured"
    if rel["source"] in ("declared", "original-schema"):
        return None
    judged = judgements.get(rel["id"])
    if judged and judged.get("judgement") == "implausible":
        return "judged implausible by JoinJudge"
    if rel["source"] != "source-proposal" and judged is None and \
            not any(a["checkResult"] == "compatible" for a in rel.get("assessments", [])):
        return "no lookup policy accepts it and it was not judged"
    return None


# --- measurement -----------------------------------------------------------------------

def measurement_sql(source: str, target: str, pairs: list[tuple[str, str]], source_sample: str = "") -> str:
    """Tuple-wise counts; composite keys are never concatenated into strings. `source_sample` is
    the dialect's sample of the source table as a subquery (Dialect.sample_source), or empty."""
    s, t = quote_ident(source), quote_ident(target)
    src = source_sample or s
    any_null = " OR ".join(f"s.{quote_ident(a)} IS NULL" for a, _ in pairs)
    all_set = " AND ".join(f"s.{quote_ident(a)} IS NOT NULL" for a, _ in pairs)
    match = " AND ".join(f"t.{quote_ident(b)} = s.{quote_ident(a)}" for a, b in pairs)
    src_cols = ", ".join(quote_ident(a) for a, _ in pairs)
    tgt_cols = ", ".join(quote_ident(b) for _, b in pairs)
    tgt_all_set = " AND ".join(f"{quote_ident(b)} IS NOT NULL" for _, b in pairs)
    tgt_any_null = " OR ".join(f"{quote_ident(b)} IS NULL" for _, b in pairs)
    # NOT EXISTS gets no automatic index in SQLite and scans the target once per source row;
    # orphans are therefore counted as complete keys minus matched rows
    exists = f"EXISTS (SELECT 1 FROM {t} t WHERE {match})"
    d = active().derived  # MySQL and PostgreSQL name every derived table; SQLite's text stays as it was
    return f"""SELECT
 (SELECT COUNT(*) FROM {src} s) AS sourceRowCount,
 (SELECT COUNT(*) FROM {src} s WHERE {any_null}) AS nullKeyRowCount,
 (SELECT COUNT(*) FROM {d(f"SELECT DISTINCT {src_cols} FROM {src} s WHERE {all_set}")}) AS sourceDistinctKeyCount,
 (SELECT COUNT(*) FROM {src} s WHERE {all_set} AND {exists}) AS matchedSourceRowCount,
 (SELECT COUNT(*) FROM {d(f"SELECT DISTINCT {src_cols} FROM {src} s WHERE {all_set} AND {exists}")}) AS matchedDistinctKeyCount,
 (SELECT COUNT(*) FROM {src} s WHERE {all_set}) - (SELECT COUNT(*) FROM {src} s WHERE {all_set} AND {exists})
   AS orphanRowCount,
 (SELECT COUNT(*) FROM {t}) AS targetRowCount,
 (SELECT COUNT(*) FROM {d(f"SELECT DISTINCT {tgt_cols} FROM {t} WHERE {tgt_all_set}")}) AS targetDistinctKeyCount,
 (SELECT COUNT(*) FROM {t} WHERE {tgt_any_null}) AS targetNullKeyRowCount"""


_TEMPLATE_NAMES = {"sourceTable": "\x01st", "sourceColumn": "\x01sc", "targetTable": "\x01tt", "targetColumn": "\x01tc"}


def measurement_template() -> str:
    """measurement_sql for one column pair on the full source table, with the identifier
    placeholders {sourceTable}, {sourceColumn}, {targetTable} and {targetColumn}. Published as
    the profile template kordp:join-coverage-<dialect>; names are quoted as identifiers when filled."""
    n = _TEMPLATE_NAMES
    sql = measurement_sql(n["sourceTable"], n["targetTable"], [(n["sourceColumn"], n["targetColumn"])])
    for placeholder, sentinel in n.items():
        sql = sql.replace(quote_ident(sentinel), "{" + placeholder + "}")
    return sql


def fill_measurement_template(template: str, source: str, target: str, source_column: str, target_column: str) -> str:
    values = {"sourceTable": source, "targetTable": target, "sourceColumn": source_column, "targetColumn": target_column}
    for placeholder, name in values.items():
        template = template.replace("{" + placeholder + "}", quote_ident(name))
    return template


def measure(conn: Any, rel: dict[str, Any], tables: dict[str, Any], limits: Limits,
            source_rows: int | None, uniqueness_cache: dict[tuple[str, str], dict[str, Any]] | None = None
            ) -> dict[str, Any]:
    run = TimedQuery(conn, limits.query_seconds)
    pairs = [tuple(p) for p in rel["pairs"]]
    source_table = tables[rel["sourceTable"]]
    sampled = (source_rows or 0) > limits.full_count_row_limit and not source_table["withoutRowid"]
    source_sample = ""
    result: dict[str, Any] = {"sampled": sampled}
    if sampled:
        k = max(limits.sample_every_k_min, (source_rows or 0) // limits.sample_target_rows)
        # the dialect's own sample: SQLite's rowid does not exist on a server
        source_sample, method = active().sample_source(quote_ident(rel["sourceTable"]), k, source_table)
        result["sampleMethod"] = f"{method} of the source; matched against the full target"
        result["sampleSize"] = (source_rows or 0) // k  # estimate; replaced by the measured count below
    sql = measurement_sql(rel["sourceTable"], rel["targetTable"], pairs, source_sample)
    result["sqlQuery"] = sql
    try:
        row = run(sql)[0]
    except QueryTimeout:
        result["inconclusive"] = True
        return result
    keys = ["sourceRowCount", "nullKeyRowCount", "sourceDistinctKeyCount", "matchedSourceRowCount",
            "matchedDistinctKeyCount", "orphanRowCount", "targetRowCount", "targetDistinctKeyCount",
            "targetNullKeyRowCount"]
    result.update(dict(zip(keys, row)))
    if sampled:
        result["sampleSize"] = result["sourceRowCount"]
    if result["orphanRowCount"]:
        a = [quote_ident(x) for x, _ in pairs]
        match = " AND ".join(f"t.{quote_ident(b)} = s.{quote_ident(x)}" for x, b in pairs)
        try:
            # LEFT JOIN gets an automatic index; a matched row has a non-NULL target key
            first = quote_ident(pairs[0][1])
            # the smallest unmatched key, by stored characters: the same example in every dialect
            # and every run (an unordered LIMIT 1 is whichever row a parallel plan finds first)
            columns = {c["name"]: c for c in (tables.get(rel["sourceTable"]) or {}).get("columns", [])}
            order = ", ".join(active().order_key("s." + quote_ident(x), columns.get(x)) for x, _ in pairs)
            example = run(f"SELECT {', '.join('s.' + c for c in a)} FROM {quote_ident(rel['sourceTable'])} s "
                          f"LEFT JOIN {quote_ident(rel['targetTable'])} t ON {match} "
                          f"WHERE {' AND '.join('s.' + c + ' IS NOT NULL' for c in a)} AND t.{first} IS NULL "
                          f"ORDER BY {order} LIMIT 1")
            if example:
                result["counterexample"] = {"kind": "orphan", "value": list(example[0])}
        except QueryTimeout:
            pass
    # target uniqueness for single-column targets: full count or declaration, never a sample
    if len(pairs) == 1:
        key = (rel["targetTable"], pairs[0][1])
        if uniqueness_cache is not None and key in uniqueness_cache:
            uniq = uniqueness_cache[key]
        else:
            uniq = column_uniqueness(conn, tables[rel["targetTable"]], pairs[0][1], limits)
            if uniqueness_cache is not None:
                uniqueness_cache[key] = uniq
        result["targetUnique"] = uniq.get("unique")
        result["targetUniqueBasis"] = uniq.get("basis")
        if "counterexample" in uniq:
            result["targetCounterexample"] = uniq["counterexample"]
    else:
        result["targetUnique"] = proven_unique(tables[rel["targetTable"]], [b for _, b in pairs]) or None
        result["targetUniqueBasis"] = "declared" if result["targetUnique"] else "not-measured-composite"
    return result


def assess(m: dict[str, Any], policy: LookupPolicy) -> dict[str, Any]:
    """Lookup-policy assessment (docs/METHOD.md §6), with sampling and counterexample rules."""
    if m.get("inconclusive"):
        return {"policy": policy.id, "checkResult": "insufficient-observations",
                "insufficientEvidence": ["measurement-timed-out"], "violations": [], "observations": []}
    n = m["sourceRowCount"] - m["nullKeyRowCount"]
    t = m["targetRowCount"] - m["targetNullKeyRowCount"]
    row_cov = m["matchedSourceRowCount"] / n if n else None
    key_cov = m["matchedDistinctKeyCount"] / m["sourceDistinctKeyCount"] if m["sourceDistinctKeyCount"] else None
    observations, violations, insufficient = [], [], []
    minimum = float(policy.minimumCoverage)
    if m["nullKeyRowCount"]:
        observations.append("source-null-keys")
        if not policy.allowSourceNulls:
            violations.append("required-source-key-is-null")
    if m["targetNullKeyRowCount"]:
        observations.append("target-null-keys")
        if policy.requireNonNullTarget:
            violations.append("required-target-key-is-null")
    if m.get("targetUnique") is False or m["targetDistinctKeyCount"] < t:
        violations.append("repeated-nonnull-target-values")
    elif m.get("targetUnique") is None:
        insufficient.append("target-uniqueness-not-established")
    if m["orphanRowCount"]:
        observations.append("unmatched-nonnull-source-keys")
    for name, value in (("row", row_cov), ("distinct-key", key_cov)):
        if value is not None and value < minimum:
            # an orphan found in a sample is real, but a coverage ratio from a sample is only an estimate
            if m.get("sampled") and not violations:
                insufficient.append(f"{name}-coverage-from-sample")
            else:
                violations.append(f"{name}-coverage-below-policy")
    if n < policy.minimumNonNullRows:
        insufficient.append("too-few-nonnull-source-rows")
    if m["sourceDistinctKeyCount"] < policy.minimumDistinctKeys:
        insufficient.append("too-few-distinct-source-keys")
    if m.get("sampled"):
        insufficient.append("source-measured-on-sample")
    result = "incompatible" if violations else "insufficient-observations" if insufficient else "compatible"
    out = {"policy": policy.id, "checkResult": result, "observations": observations,
           "violations": violations, "insufficientEvidence": insufficient}
    if row_cov is not None:
        out["rowCoverage"] = round(row_cov, 6)
    if key_cov is not None:
        out["distinctKeyCoverage"] = round(key_cov, 6)
    return out


# --- candidate generation --------------------------------------------------------------

def data_proposals(conn: Any, struct: dict[str, Any], declared: list[dict[str, Any]],
                   limits: Limits, spelling: dict[str, str] | None = None
                   ) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Foreign keys discovered from the data with SPIDER INDs and HoPF selection
    (pipeline.fk_discovery). Returns (candidates, audit)."""
    found = fk_discovery.discover(conn, struct, declared, limits, spelling)
    candidates = []
    for fk in found["foreignKeys"]:
        (st, sc), (tt, tc) = fk["dependent"], fk["referenced"]
        candidates.append({"id": rel_id(st, [sc], tt), "source": "data-proposal", "sourceTable": st,
                           "targetTable": tt, "pairs": [(sc, tc)],
                           "discovery": {"exactInclusion": fk["exact"], "missingDistinctShare": fk["missingShare"],
                                         "nameSimilarity": fk["nameSimilarity"], "distribution": fk["distribution"],
                                         "score": fk["score"]}})
    return candidates, found["audit"]


def source_proposals(references: dict[str, list[dict[str, Any]]], struct: dict[str, Any],
                     declared: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """References that a documented description names, verified by the Describe state.
    Input shape: {source table: [reference, ...]} as produced by llm_states.describe."""
    tables = {t["name"]: t for t in struct["tables"]}
    declared_ids = {r["id"] for r in declared}
    # column pairs of each declared foreign key; a documented reference that is part of one
    # (e.g. the customer ID of a composite key with the region) is that declared relationship,
    # and joining on the part alone can repeat target rows
    declared_pairs: dict[tuple[str, str], list[set[tuple[str, str]]]] = {}
    for r in declared:
        declared_pairs.setdefault((r["sourceTable"], r["targetTable"]), []).append({tuple(p) for p in r["pairs"]})
    out = []
    for table, refs in references.items():
        if table not in tables or not isinstance(refs, list):
            continue
        source_cols = {c["name"] for c in tables[table]["columns"]}
        for ref in refs:
            if not isinstance(ref, dict) or ref.get("column") not in source_cols:
                continue
            target = tables.get(ref.get("target_table"))
            if target is None or target["name"] == table:
                continue
            target_col = ref.get("target_column") or (target["primaryKey"][0] if len(target["primaryKey"]) == 1 else None)
            if target_col not in {c["name"] for c in target["columns"]}:
                continue
            rid = rel_id(table, [ref["column"]], target["name"])
            if rid in declared_ids or any((ref["column"], target_col) in pairs
                                          for pairs in declared_pairs.get((table, target["name"]), [])):
                continue
            out.append({"id": rid, "source": "source-proposal", "sourceTable": table, "targetTable": target["name"],
                        "pairs": [(ref["column"], target_col)], "passage": ref["passage_id"], "quote": ref["quote"]})
    return out
