"""Foreign key discovery from data with the published standard procedure
(docs/METHOD.md §6). No model calls.

1. Unary inclusion dependencies (INDs) with SPIDER semantics (Bauckmann, Leser, Naumann
   2007): each column's distinct non-NULL values are read once and A ⊆ B is tested as
   set containment. Partial INDs as in SPIDER §6: at most a share of A's distinct values
   (5 % in the paper's experiment) may be missing from B.
2. Primary and foreign key selection with HoPF (Jiang, Naumann 2020):
   FK prefiltering (§5.1), PK scores and cliff pruning (§4.1, §5.3), FK scores from name
   similarity and data distribution (§4.2), PK ⊆ PK filtering (§5.2), uniqueness of
   foreign keys, non-cyclic references and schema connectivity (§5.4), greedy selection
   (Algorithm 3) inside the enumeration of PK combinations (Algorithm 1) and PK
   reduction (Algorithm 4).

Adaptations (docs/METHOD.md §6): keys known from the schema (declared PK, declared
UNIQUE, target of a declared FK) are referenceable keys and their tables get no PK
prediction; declared FK edges seed the schema graph; unary keys only; non-numeric
histograms use rank buckets; HoPF's minimum-count check (Algorithm 1, line 5) is not
applied, so selection stops when the schema is connected or no candidate remains (§3.2).
Beyond HoPF (named_references): an IND into a chosen key is selected when the dependent
column's name names the referenced table, also once the schema is connected, where HoPF's
spanning selection would drop parallel references such as Match.home_player_1..11 -> Player.
HoPF's own choices are kept.
"""
from __future__ import annotations

import itertools
import math
import re
import time
from bisect import bisect_left
from collections import Counter
from typing import Any

from pipeline.engines import active
from pipeline.config import Limits
from pipeline.inventory import QueryTimeout, TimedQuery, quote_ident

Column = tuple[str, str]  # (table, column)
BUDGET_EXHAUSTED = "discovery time budget exhausted"
PK_NAME_SUFFIXES = ("id", "key", "nr", "no")


def _label(col: Column) -> str:
    return f"{col[0]}.{col[1]}"


def _order(value: Any) -> tuple[int, Any]:
    """SQLite sort order of storage classes: numbers < text < blob."""
    if isinstance(value, (int, float)):
        return (0, value)
    if isinstance(value, str):
        return (1, value)
    return (2, bytes(value))


# --- inclusion dependencies (SPIDER) ---------------------------------------------------

def read_value_sets(conn, struct: dict[str, Any], limits: Limits, deadline: float
                    ) -> tuple[dict[Column, set], dict[Column, dict[str, Any]], list[dict[str, str]]]:
    """Distinct non-NULL values of every non-BLOB column, each column read once.
    Returns (values, stats, untested columns with reason)."""
    values: dict[Column, set] = {}
    stats: dict[Column, dict[str, Any]] = {}
    untested: list[dict[str, str]] = []

    def run(sql: str) -> list[tuple] | str:
        """Rows, or the reason why the query did not finish. Each query is limited to
        the per-query limit and to the time left in the discovery budget."""
        left = deadline - time.monotonic()
        if left <= 0:
            return BUDGET_EXHAUSTED
        try:
            return TimedQuery(conn, min(limits.query_seconds, left))(sql)
        except QueryTimeout:
            return BUDGET_EXHAUSTED if time.monotonic() >= deadline else "query timed out"

    for t in struct["tables"]:
        cols = [c for c in t["columns"] if c["affinity"] != "BLOB"]
        if not cols:
            continue
        table = quote_ident(t["name"])
        count_list = ", ".join("COUNT(" + quote_ident(c["name"]) + ")" for c in cols)
        counted = run(f"SELECT COUNT(*), {count_list} FROM {table}")
        if isinstance(counted, str):
            untested += [{"column": _label((t["name"], c["name"])), "reason": f"row count: {counted}"} for c in cols]
            continue
        rows, *non_null = counted[0]
        for c, filled in zip(cols, non_null):
            key = (t["name"], c["name"])
            reason = "only NULL values" if filled == 0 else None
            if reason is None:
                column = quote_ident(c["name"])
                got = run(f"SELECT DISTINCT {active().exact(column, c)} FROM {table} WHERE {column} IS NOT NULL "
                          f"LIMIT {limits.ind_max_distinct + 1}")
                if isinstance(got, str):
                    reason = f"distinct values: {got}"
                elif len(got) > limits.ind_max_distinct:
                    reason = f"more than {limits.ind_max_distinct} distinct values"
            if reason:
                untested.append({"column": _label(key), "reason": reason})
                continue
            vals = {v for (v,) in got}
            values[key] = vals
            stats[key] = {"rows": rows, "nonNull": filled, "distinct": len(vals), "affinity": c["affinity"],
                          "position": c["position"], "maxLength": max(len(str(v)) for v in vals)}
    return values, stats, untested


def unary_inds(values: dict[Column, set], stats: dict[Column, dict[str, Any]], limits: Limits, deadline: float
               ) -> tuple[list[dict[str, Any]], set[Column], bool]:
    """Unary (partial) INDs A ⊆ B between different tables with the same SQLite affinity,
    B a unique NULL-free column (HoPF §5.1). Returns (INDs, unary UCCs, complete)."""
    uccs = {k for k, s in stats.items() if s["nonNull"] == s["rows"] == s["distinct"]}
    share = limits.ind_max_violation_share
    inds = []
    for b in sorted(uccs):
        for a in sorted(values):
            if a[0] == b[0] or stats[a]["affinity"] != stats[b]["affinity"]:
                continue
            if time.monotonic() > deadline:
                return inds, uccs, False
            sa, sb = values[a], values[b]
            if len(sb) < (1 - share) * len(sa):  # cardinality pretest
                continue
            missing = len(sa - sb)
            if missing <= share * len(sa):
                inds.append({"dependent": a, "referenced": b, "missingDistinct": missing,
                             "missingShare": round(missing / len(sa), 6), "exact": missing == 0})
    return inds, uccs, True


# --- HoPF features ---------------------------------------------------------------------

def tokens(name: str) -> list[str]:
    """Lower-case tokens split at non-alphanumerics and camel-case boundaries."""
    return [t.lower() for part in re.split(r"[^A-Za-z0-9]+", name)
            for t in re.findall(r"[A-Z]+(?![a-z])|[A-Z]?[a-z]+|\d+", part)]


def _token_similarity(a: str, b: str) -> float:
    """1 - Levenshtein distance / length of the longer token."""
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return 1 - prev[-1] / max(len(a), len(b), 1)


def name_similarity(lhs: Column, rhs: Column, frequency: dict[str, float]) -> float:
    """Fuzzy similarity of Chaudhuri et al. (2003), as in HoPF §4.2: each token of the
    referenced table and column maps to the most similar unmapped token of the dependent
    side; tokens are weighted by ln(1/f), f the token's frequency in the schema."""
    free = tokens(lhs[0]) + tokens(lhs[1])
    num = den = 0.0
    for tok in tokens(rhs[0]) + tokens(rhs[1]):
        weight = math.log(1 / frequency[tok]) if frequency.get(tok) else 0.0
        sim = 0.0
        if free:
            best = max(free, key=lambda x: _token_similarity(tok, x))
            sim = _token_similarity(tok, best)
            free.remove(best)
        num += sim * weight
        den += weight
    return num / den if den else 0.0


def distribution_score(sa: set, sb: set, buckets: int) -> float:
    """Bhattacharyya coefficient of 20-bucket histograms over B's value range (HoPF §4.2),
    counting A's values that occur in B. Non-numeric B: buckets by rank in B's order."""
    inside = sa & sb
    if not inside:
        return 0.0
    if all(isinstance(v, (int, float)) for v in sb):
        lo, width = min(sb), (max(sb) - min(sb)) or 1

        def bucket(v: Any) -> int:
            return min(buckets - 1, int((v - lo) / width * buckets))
    else:
        keys = sorted(_order(v) for v in sb)

        def bucket(v: Any) -> int:
            return min(buckets - 1, bisect_left(keys, _order(v)) * buckets // len(keys))
    hb, ha = Counter(map(bucket, sb)), Counter(map(bucket, inside))
    return sum(math.sqrt(hb[i] / len(sb) * ha[i] / len(inside)) for i in range(buckets))


def pk_score(stats: dict[str, Any], column: str, n: int) -> float:
    """HoPF §4.1 for a unary UCC: mean of cardinality (1), value length 1/max(1, L - n),
    position ½(1/(left + 1) + 1) and name suffix."""
    value_length = 1 / max(1, stats["maxLength"] - n)
    position = 0.5 * (1 / stats["position"] + 1)
    suffix = 1.0 if column.lower().endswith(PK_NAME_SUFFIXES) else 0.0
    return (1.0 + value_length + position + suffix) / 4


def cliff_upper(scored: list[tuple[float, Column]]) -> list[tuple[float, Column]]:
    """HoPF §5.3: the candidates before the largest score drop."""
    ranked = sorted(scored, key=lambda x: (-x[0], x[1]))
    if len(ranked) < 2:
        return ranked
    drops = [ranked[i][0] - ranked[i + 1][0] for i in range(len(ranked) - 1)]
    return ranked[:drops.index(max(drops)) + 1]


def consecutive_subsequence(sa: set, sb: set) -> bool:
    """HoPF §5.2: the ordered values of A are a consecutive run of the ordered values of B."""
    ordered_b, ordered_a = sorted(sb, key=_order), sorted(sa, key=_order)
    i = bisect_left([_order(v) for v in ordered_b], _order(ordered_a[0]))
    return ordered_b[i:i + len(ordered_a)] == ordered_a


# --- HoPF selection --------------------------------------------------------------------

def _connected(tables: list[str], edges: set[tuple[str, str]]) -> bool:
    adjacent: dict[str, set[str]] = {t: set() for t in tables}
    for a, b in edges:
        adjacent[a].add(b)
        adjacent[b].add(a)
    seen, todo = set(), [tables[0]]
    while todo:
        t = todo.pop()
        if t not in seen:
            seen.add(t)
            todo += adjacent[t] - seen
    return len(seen) == len(tables)


def _reaches(edges: set[tuple[str, str]], start: str, goal: str) -> bool:
    seen, todo = set(), [start]
    while todo:
        t = todo.pop()
        if t == goal:
            return True
        if t not in seen:
            seen.add(t)
            todo += [b for a, b in edges if a == t and b not in seen]
    return False


def greedy_fks(cands: list[dict[str, Any]], pks: set[Column], tables: list[str], seed_edges: set[tuple[str, str]],
               values: dict[Column, set]) -> tuple[list[dict[str, Any]], dict[str, str]]:
    """HoPF Algorithm 3, starting from the declared FK edges. Returns (chosen FKs, reason
    per IND that was not chosen)."""
    directed = {(a, b) for a, b in seed_edges if a != b}
    chosen, reasons = [], {}
    queue = sorted(cands, key=lambda c: (-c["score"], c["key"]))
    if _connected(tables, directed):
        return chosen, {c["key"]: "schema already connected by declared foreign keys" for c in queue}
    while queue:
        cand = queue.pop(0)
        a_table, b_table = cand["dependent"][0], cand["referenced"][0]
        if _reaches(directed, b_table, a_table):
            reasons[cand["key"]] = "would create a cyclic reference"
        elif cand["dependent"] in pks and consecutive_subsequence(values[cand["dependent"]], values[cand["referenced"]]):
            reasons[cand["key"]] = "PK ⊆ PK: the key's values are a consecutive run of the referenced key"
        else:
            chosen.append(cand)
            directed.add((a_table, b_table))
            for other in [c for c in queue if c["dependent"] == cand["dependent"]]:
                reasons[other["key"]] = "dependent column already references another key"
                queue.remove(other)
            if _connected(tables, directed):
                reasons.update({c["key"]: "schema connected" for c in queue})
                break
    return chosen, reasons


def names_table(column: str, table: str, referenced: str) -> bool:
    """Whether a column's name refers to a table: it ends with the table's name (singular or
    plural) and at most a key word and a number (league_id, raceid, ExcerptPostId,
    home_player_1), or it ends with the referenced column's name when that names the table
    (player_fifa_api_id). Other words after the table's name name something else
    (PostHistoryTypeId is a post history type, home_player_X1 a pitch coordinate)."""
    col, ref = (re.sub(r"[^a-z0-9]", "", x.lower()) for x in (column, referenced))
    plural = re.sub(r"[^a-z0-9]", "", table.lower())
    names = {plural, re.sub(r"ies$", "y", plural), re.sub(r"(s|x|z|ch|sh)es$", r"\1", plural), re.sub(r"s$", "", plural)}
    for name in (n for n in names if len(n) >= 3):
        if re.fullmatch(rf".*{name}(id|key|no|nr|code|ref)?\d*", col):
            return True
        if name in ref and col.endswith(ref):
            return True
    return False


def named_references(cands: list[dict[str, Any]], chosen: list[dict[str, Any]], pks: set[Column],
                     taken: set[Column]) -> tuple[list[dict[str, Any]], dict[str, str]]:
    """Foreign keys by name, beyond HoPF. HoPF selects edges until the schema graph is
    connected; a real schema also has parallel references (a match's home and away players, a
    tag's excerpt and wiki post) and references whose tables are already joined another way
    (results to races besides results to drivers). An IND into a chosen key is such a reference
    when the dependent column's name names the referenced table (names_table), the column is not
    a key of its own table and references no other key yet. HoPF's own choices stay: replacing
    them by the table a name names picks the root of a type hierarchy over the subtype the
    schema references (works_cycles: businessentityid -> person, not businessentity). The
    strongest of a column's named INDs is taken. Returns (all FKs, reason per added FK)."""
    taken = set(taken) | {c["dependent"] for c in chosen}
    added, reasons = [], {}
    for cand in sorted(cands, key=lambda c: (-c["score"], c["key"])):
        if cand["dependent"] in taken or cand["referenced"] not in pks or cand["dependent"] in pks:
            continue
        if not names_table(cand["dependent"][1], cand["referenced"][0], cand["referenced"][1]):
            continue
        added.append(cand)
        taken.add(cand["dependent"])
        reasons[cand["key"]] = "selected beyond connectivity: the column name names the referenced table"
    return chosen + added, reasons


def _known_keys(struct: dict[str, Any], declared: list[dict[str, Any]]) -> tuple[set[Column], set[str]]:
    """Unary keys known from the schema and the tables that have any known key. SQL lets a
    foreign key reference any key, and BIRD declares such references
    (set_translations.setCode -> sets.code)."""
    keys, keyed = set(), set()
    for t in struct["tables"]:
        for key in [t["primaryKey"]] + [list(u) for u in t.get("uniqueKeys", [])]:
            if key:
                keyed.add(t["name"])
                if len(key) == 1:
                    keys.add((t["name"], key[0]))
    for r in declared:
        if len(r["pairs"]) == 1 and r["pairs"][0][1]:
            keys.add((r["targetTable"], r["pairs"][0][1]))
            keyed.add(r["targetTable"])
    return keys, keyed


def discover(conn, struct: dict[str, Any], declared: list[dict[str, Any]], limits: Limits,
             spelling: dict[str, str] | None = None) -> dict[str, Any]:
    """Predicted foreign keys (dicts with dependent/referenced columns and scores) plus an
    audit of every IND, the chosen PKs and untested columns. `spelling` gives the original
    spelling of table (`table`) and column (`table.column`) names, keys in lower case: name
    tokens split at case boundaries, and a server that folds names (PostgreSQL: `transactionid`)
    would otherwise score names differently from the SQLite file (`TransactionID`)."""
    spelling = spelling or {}

    def spelled(col: Column) -> Column:
        return (spelling.get(col[0].lower(), col[0]), spelling.get(f"{col[0]}.{col[1]}".lower(), col[1]))
    started = time.monotonic()
    deadline = started + limits.ind_seconds
    tables = [t["name"] for t in struct["tables"]]
    values, stats, untested = read_value_sets(conn, struct, limits, deadline)
    inds, uccs, inds_complete = unary_inds(values, stats, limits, deadline)

    live = [r for r in declared if not r.get("skip")]
    seed_edges = {(r["sourceTable"], r["targetTable"]) for r in live}
    declared_lhs = {(r["sourceTable"], r["pairs"][0][0]) for r in live if len(r["pairs"]) == 1}
    known, keyed_tables = _known_keys(struct, live)
    fixed = known & uccs  # a key must also be unique and NULL-free in the data (HoPF §5.1)

    # PK candidates for tables without a known key: unary UCCs, scored, cliff-pruned
    upper = {t: cliff_upper([(pk_score(stats[k], k[1], limits.hopf_value_length_n), k) for k in uccs if k[0] == t])
             for t in tables if t not in keyed_tables and any(k[0] == t for k in uccs)}

    counts = Counter(tok for t in struct["tables"]
                     for name in [spelled((t["name"], ""))[0], *(spelled((t["name"], c["name"]))[1] for c in t["columns"])]
                     for tok in tokens(name))
    frequency = {tok: n / sum(counts.values()) for tok, n in counts.items()}
    scored, cands, unscored = [], [], 0
    for ind in inds:
        if time.monotonic() > deadline:
            unscored += 1
            continue
        sim = name_similarity(spelled(ind["dependent"]), spelled(ind["referenced"]), frequency)
        dist = distribution_score(values[ind["dependent"]], values[ind["referenced"]], limits.hopf_buckets)
        entry = {**ind, "key": f"{_label(ind['dependent'])} ⊆ {_label(ind['referenced'])}",
                 "nameSimilarity": round(sim, 4), "distribution": round(dist, 4), "score": round((sim + dist) / 2, 4)}
        scored.append(entry)
        if ind["dependent"] not in declared_lhs:
            cands.append(entry)

    def evaluate(pk_choice: tuple) -> tuple[float, list[dict[str, Any]], dict[str, str], set[Column]]:
        pks = fixed | {k for _, k in pk_choice}
        fks, reasons = greedy_fks([c for c in cands if c["referenced"] in pks], pks, tables, seed_edges, values)
        score = sum(s for s, _ in pk_choice) + sum(c["score"] for c in fks)
        return score, fks, reasons, pks

    def reduce(pk_choice: tuple) -> tuple[float, list[dict[str, Any]], dict[str, str], set[Column]]:
        """Algorithm 4: drop each predicted PK in turn if that raises the overall score."""
        current, best = list(pk_choice), evaluate(pk_choice)
        for item in list(current):
            trial = [x for x in current if x != item]
            result = evaluate(tuple(trial))
            if result[0] > best[0]:
                current, best = trial, result
        return best

    # Algorithm 1: every PK combination is scored after its own reduction. The widest
    # candidate lists are cut to their top candidate while the combinations exceed the
    # cap; the enumeration stops at the time budget once one combination is scored.
    options = [upper[t] for t in sorted(upper)]
    while math.prod(len(o) for o in options) > limits.hopf_max_pk_combinations:
        widest = max(range(len(options)), key=lambda i: len(options[i]))
        options[widest] = options[widest][:1]
    best, evaluated = None, 0
    for combo in itertools.product(*options):
        if best is not None and time.monotonic() > deadline:
            break
        result = reduce(combo)
        evaluated += 1
        if best is None or result[0] > best[0]:
            best = result
    score, fks, reasons, pks = best
    fks, named_reasons = named_references([c for c in cands if c["referenced"] in pks], fks, pks, declared_lhs)
    reasons = {**reasons, **named_reasons}

    chosen = {fk["key"] for fk in fks}
    audit = []
    for entry in scored:
        reason = ("selected" if entry["key"] in chosen
                  else "dependent column is already a declared foreign key" if entry["dependent"] in declared_lhs
                  else "referenced column is not a chosen primary key" if entry["referenced"] not in pks
                  else reasons.get(entry["key"], "not selected"))
        if entry["key"] in named_reasons:
            reason = named_reasons[entry["key"]]
        audit.append({**entry, "dependent": _label(entry["dependent"]), "referenced": _label(entry["referenced"]),
                      "reason": reason})
    return {
        "foreignKeys": fks,
        "audit": {
            "method": "SPIDER unary partial INDs + HoPF primary/foreign key selection",
            "primaryKeys": sorted(_label(k) for k in pks),
            "inclusionDependencies": audit,
            "untestedColumns": untested,
            "pkCombinations": math.prod(len(o) for o in options),
            "pkCombinationsEvaluated": evaluated,
            "indTestsComplete": inds_complete,
            "indsNotScored": unscored,
            "seconds": round(time.monotonic() - started, 1),
            "timeBudgetExhausted": time.monotonic() > deadline,
        },
    }
