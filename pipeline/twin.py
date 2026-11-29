"""The model answers of a database's SQLite build, taken over by its server dialect builds.

BIRD ships Mini-Dev as one set of databases in three dialects with one documentation; the
meaning of a table, a column, a code or a concept is the same in all three. Built independently,
the dialects would still differ: each model step sees its dialect's DDL and type names, and the
model words its answers a little differently, which carries on into every later step (on
2026-11-20, card_games had seven concepts under SQLite and two under MySQL). A server build
therefore takes the answer the SQLite build of the same database got for the same request:

* a unit-level answer (Describe, JoinJudge, Concepts, Gaps, Formulas) only if the twin asked
  for the same items (tables, columns or candidates, compared without case);
* the per-column answers of Dictionaries and Measures one column at a time, so that a
  different cut of the columns into calls does not matter;
* a Critic verdict for a record whose dossier, apart from the declared schema of its table,
  is the same as the one the twin's Critic judged.

Table and column names in an answer are mapped to the server's spelling (PostgreSQL folds them
to lower case). Every check of the server build runs on the taken answer as on a model answer:
quotes against the passages, codes against the server's data, columns against its schema.
What fails goes to the model as a repair, and a request the twin has no answer for goes to
the model as usual. A SQLite build has no twin."""
from __future__ import annotations

import copy
import json
import re
from pathlib import Path
from typing import Any

from pipeline.config import WORK_DIR, sha256_text, stable_json

ITEM_STATES = ("Dictionaries", "Measures")   # answers are lists of per-column items
MEASURE_COLUMN_KEYS = ("over", "unit_column")
MEASURE_LIST_KEYS = ("per", "rank_within")


def states_dir(ctx: Any) -> Path | None:
    if not getattr(ctx.cfg, "twin_run", ""):
        return None
    directory = WORK_DIR / ctx.cfg.twin_run / ctx.db_name / "states"
    return directory if directory.is_dir() else None


def state_output(ctx: Any, state: str) -> dict[str, Any] | None:
    cache = ctx.twin_outputs
    if state not in cache:
        directory = states_dir(ctx)
        path = directory / f"{state}.json" if directory else None
        cache[state] = json.loads(path.read_text(encoding="utf-8"))["output"] if path and path.is_file() else None
    return cache[state]


def fingerprint(ctx: Any, state: str) -> str | None:
    """What a state of this build takes from the twin: part of the state's fingerprint, so a
    rebuilt twin invalidates the taken answers on resume."""
    out = state_output(ctx, state)
    if out is None:
        return None
    return sha256_text(stable_json({"answers": out.get("answers"), "asked": out.get("asked")}))


def norm(items: list[Any]) -> list[str]:
    return sorted(str(i).lower() for i in items)


class Names:
    """Table and column names of the server build, looked up without case."""

    def __init__(self, struct: dict[str, Any]):
        self.tables = {t["name"].lower(): t["name"] for t in struct["tables"]}
        self.columns = {t["name"].lower(): {c["name"].lower(): c["name"] for c in t["columns"]}
                        for t in struct["tables"]}
        # a bare column name (lower case) -> its spellings in any table
        self.bare: dict[str, set[str]] = {}
        for cols in self.columns.values():
            for low, name in cols.items():
                self.bare.setdefault(low, set()).add(name)

    def table(self, name: Any) -> Any:
        return self.tables.get(name.lower(), name) if isinstance(name, str) else name

    def column(self, table: Any, name: Any) -> Any:
        if not isinstance(table, str) or not isinstance(name, str):
            return name
        return self.columns.get(table.lower(), {}).get(name.lower(), name)

    def qualified(self, name: Any) -> Any:
        """`table.column` in the server's spelling; anything else unchanged."""
        if not isinstance(name, str) or "." not in name:
            return name
        table, column = name.split(".", 1)
        if table.lower() not in self.tables:
            return name
        return f"{self.table(table)}.{self.column(table, column)}"


def _measure_item(item: dict[str, Any], table: str, names: Names) -> dict[str, Any]:
    item = copy.deepcopy(item)
    item["column"] = names.column(table, item.get("column"))
    for key in MEASURE_COLUMN_KEYS:
        item[key] = names.column(table, item.get(key))
    for key in MEASURE_LIST_KEYS:
        if isinstance(item.get(key), list):
            item[key] = [names.column(table, c) for c in item[key]]
    if isinstance(item.get("ratio_of"), dict):
        item["ratio_of"] = {k: names.column(table, v) for k, v in item["ratio_of"].items()}
    return item


VERBATIM_KEYS = ("quote", "stored_value", "code", "value", "values")   # copied from sources or data
BACKTICKED = re.compile(r"`([^`\n]+)`")


def _prose_names(value: Any, names: Names, key: str = "") -> Any:
    """Free text with each name in backticks that names a table or a column (`postLinks`,
    `postLinks.LinkTypeId`, a bare `LinkTypeId` of a single table) in the server's spelling, so
    that a PostgreSQL bundle does not show an identifier that only works unquoted. Quotes,
    codes and stored values stay verbatim."""
    if isinstance(value, dict):
        return {k: _prose_names(v, names, k) for k, v in value.items()}
    if isinstance(value, list):
        return [_prose_names(v, names, key) for v in value]
    if not isinstance(value, str) or key in VERBATIM_KEYS or "`" not in value:
        return value
    def one(m: re.Match) -> str:
        text = m.group(1)
        if "." in text and names.qualified(text) != text:
            return f"`{names.qualified(text)}`"
        if text.lower() in names.tables:
            return f"`{names.table(text)}`"
        spelled = names.bare.get(text.lower(), set())
        return f"`{next(iter(spelled))}`" if len(spelled) == 1 else m.group(0)
    return BACKTICKED.sub(one, value)


def to_server_names(state: str, answer: dict[str, Any], names: Names) -> dict[str, Any]:
    """The answer with every table and column name in the server's spelling, also where free
    text names one in backticks. Values, codes, quotes and other text stay as the model wrote them."""
    a = _prose_names(copy.deepcopy(answer), names)
    if state == "Describe":
        table = a["table"] = names.table(a.get("table"))
        for c in a.get("columns") or []:
            if isinstance(c, dict):
                c["column"] = names.column(table, c.get("column"))
        for r in a.get("mentioned_references") or []:
            if isinstance(r, dict):
                r["column"] = names.column(table, r.get("column"))
                r["target_table"] = names.table(r.get("target_table"))
                r["target_column"] = names.column(r["target_table"], r.get("target_column"))
    elif state == "Concepts":
        for c in a.get("concepts") or []:
            for b in (c.get("columns") or []) if isinstance(c, dict) else []:
                if isinstance(b, dict):
                    b["column"] = names.qualified(b.get("column"))
        for item in a.get("not_shared") or []:          # the candidates the twin decided against
            if isinstance(item, dict) and isinstance(item.get("columns"), list):
                item["columns"] = [names.qualified(x) for x in item["columns"]]
    elif state == "ConceptualModel":
        for d in a.get("decisions") or []:
            if not isinstance(d, dict):
                continue
            if isinstance(d.get("candidate"), str) and ":" in d["candidate"]:
                kind, members = d["candidate"].split(":", 1)
                d["candidate"] = f"{kind}:" + ",".join(names.table(m) for m in members.split(","))
            for key in ("from_table", "to_table"):
                d[key] = names.table(d.get(key))
        for e in a.get("entities") or []:       # the entity concepts of tables without one
            if isinstance(e, dict):
                e["table"] = names.table(e.get("table"))
    elif state == "Gaps":
        for g in a.get("gaps") or []:
            if isinstance(g, dict) and isinstance(g.get("affected"), list):
                g["affected"] = [names.qualified(x) for x in g["affected"]]
    elif state == "Formulas":
        for r in a.get("rules") or []:
            if not isinstance(r, dict):
                continue
            for o in (r.get("operands") or []) + (r.get("conditions") or []):
                if isinstance(o, dict):
                    o["column"] = names.qualified(o.get("column"))
            if isinstance(r.get("group_by"), list):
                r["group_by"] = [names.qualified(x) for x in r["group_by"]]
    return a


def answer(ctx: Any, state: str, unit: str, asked: list[Any], table: str | None = None) -> dict[str, Any] | None:
    """The twin's answer to this request in the server's names, or None (then the model is
    asked). `asked` names the items of the request; `table` is the table of a per-column state."""
    out = state_output(ctx, state)
    if not out or not asked:
        return None
    names = Names(ctx.struct)
    if state in ITEM_STATES:
        items: dict[tuple[str, str], dict[str, Any]] = {}
        for u, a in (out.get("answers") or {}).items():
            if not isinstance(a, dict):
                continue
            t = a.get("table") if isinstance(a.get("table"), str) else u.split("#")[0]
            for item in a.get("columns") or []:
                if isinstance(item, dict) and isinstance(item.get("column"), str):
                    items.setdefault((t.lower(), item["column"].lower()), item)
        keys = [(str(table).lower(), str(c).lower()) for c in asked]
        if any(k not in items for k in keys):
            return None
        if state == "Measures":
            return _prose_names({"table": table, "columns": [_measure_item(items[k], table, names) for k in keys]}, names)
        return _prose_names({"table": table, "columns": [{**copy.deepcopy(items[k]), "column": names.column(table, items[k]["column"])}
                                                         for k in keys]}, names)
    asked_by_unit = {u.lower(): norm(v) for u, v in (out.get("asked") or {}).items()}
    answers = {u.lower(): a for u, a in (out.get("answers") or {}).items()}
    twin_asked, own = asked_by_unit.get(unit.lower()), norm(asked)
    if not isinstance(answers.get(unit.lower()), dict) or twin_asked is None:
        return None
    if twin_asked == own:
        return to_server_names(state, answers[unit.lower()], names)
    # Concepts and Gaps ask about tables. A server that lacks a table of the SQLite file (BIRD's
    # dumps leave out toxicology's empty `element`) takes the answer without what it says
    # about the missing tables.
    missing = set(twin_asked) - set(own)
    if state in ("Concepts", "Gaps") and set(own) < set(twin_asked) and not missing & set(names.tables) and \
            not any(a.startswith("limit:") for a in missing):
        return without_tables(state, to_server_names(state, answers[unit.lower()], names), missing)
    return None


def without_tables(state: str, answer: dict[str, Any], missing: set[str]) -> dict[str, Any]:
    """The answer without the columns of `missing` tables (lower-case names); a concept or a gap
    that only concerned them is left out."""
    def kept(column: Any) -> bool:
        return not (isinstance(column, str) and column.split(".", 1)[0].lower() in missing)
    if state == "Concepts":
        concepts = []
        for c in answer.get("concepts") or []:
            if not isinstance(c, dict):
                continue
            columns = [b for b in c.get("columns") or [] if not isinstance(b, dict) or kept(b.get("column"))]
            if columns:
                concepts.append({**c, "columns": columns})
        return {**answer, "concepts": concepts}
    gaps = []
    for g in answer.get("gaps") or []:
        if not isinstance(g, dict):
            continue
        affected = [a for a in g.get("affected") or [] if kept(a)]
        if affected or not g.get("affected"):
            gaps.append({**g, "affected": affected})
    return {**answer, "gaps": gaps}


def critic_key(dossier: dict[str, Any]) -> str:
    """A record as the Critic sees it, without its table's declared schema (type names differ
    between dialects), without the summary of its stored values (the same rows, but a date is
    text in SQLite and a date on a server) and without case (PostgreSQL folds names)."""
    content = {k: v for k, v in dossier.items() if k not in ("declaredSchema", "storedValues")}
    # lower-cased before the keys are sorted: `products.MSRP` and `products.msrp` sort alike
    lowered = json.loads(json.dumps(content, ensure_ascii=False, default=str).lower())
    return f"{dossier['id']}|{sha256_text(stable_json(lowered))}"


def critic_verdicts(ctx: Any, valid: Any) -> dict[str, dict[str, Any]]:
    """The twin Critic's first valid verdict per record key; `valid(verdict)` is the server's
    own validity check."""
    out = state_output(ctx, "Critic")
    if not out:
        return {}
    found: dict[str, dict[str, Any]] = {}
    for unit, keys in (out.get("asked") or {}).items():
        by_id = {k.split("|", 1)[0]: k for k in keys}
        a = (out.get("answers") or {}).get(unit)
        for v in (a.get("verdicts") or []) if isinstance(a, dict) else []:
            key = by_id.get(v.get("record_id")) if isinstance(v, dict) else None
            if key and key not in found and valid(v):
                found[key] = v
    return found
