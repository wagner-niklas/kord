"""Model states of docs/METHOD.md §2-§4. Each state builds the fields of its prompt file,
calls the model and checks every answer deterministically. Nothing here decides
publication; `decide.py` does that from the recorded checks.

Every state returns {"records": [...], "rejected": [...], "answers": {unit: answer}}.
A rejected item names its unit (the call it came from) so that Repair can retry
exactly that call with the validator feedback.
"""
from __future__ import annotations

import json
import numbers
import re
from typing import Any

from pipeline.engines import active
from pipeline.inventory import QueryTimeout, TimedQuery, date_like, quote_ident, xsd_datatype
from pipeline.joins import unpublished_reason
from pipeline import twin
from pipeline.llm import AnswerTruncated, ContextTooLarge, LLMConfigError, LLMError, fill, load_prompt

# Operators of documented rules, by kind of computation (prompts/formulas.md). None is
# executable yet; the kind decides which structure a rule must have.
OPERATORS = {
    "row arithmetic": ["row-sum", "row-difference", "row-product", "row-quotient"],
    "row expression": ["row-expression"],
    "aggregation": ["count", "count-distinct", "sum", "average", "weighted-average", "ratio-of-sums",
                    "minimum", "maximum"],
    "threshold": ["comparison", "range-classification"],
    "code conversion": ["lookup-scale"],
    "documented only": ["documented-only"],
}
OPERATOR_KIND = {op: kind for kind, ops in OPERATORS.items() for op in ops}
# Binding roles of the profile (vocab.md: identifier, label, measurement, reference; time).
CONCEPT_ROLES = {"identifier", "label", "measurement", "reference", "time"}
# Words that name a missing value rather than a stored code.
MISSING_WORDS = {"null", "empty", "null or empty", "none", "n/a", "na", "no data", "missing", "blank"}
CRITIC_PROBLEMS = {"contradicts-source", "contradicts-data", "unsupported-interpretation", "wrong-target",
                   "join-problem", "formula-mismatch", "inconsistent"}

# Data type names that BIRD's "data format" field holds; they are not stored formats.
TYPE_NAMES = {"integer", "int", "bigint", "smallint", "text", "string", "varchar", "char", "real", "float",
              "double", "numeric", "decimal", "boolean", "bool", "blob", "date", "datetime", "time", "timestamp"}


# Layout, not content: whitespace, list bullets and control characters
_LAYOUT = re.compile(r"[\s\u2022\u00b7\u25aa\u25cf\x00-\x1f\x7f-\x9f]+")


def _plain(text: Any) -> str:
    return re.sub(r"[^a-z0-9]+", "", str(text or "").lower())


def _quote_ok(quote: Any, text: str) -> bool:
    """A quote is verbatim if its words appear in the passage in the same order; line
    breaks, spaces, list bullets and control characters may differ."""
    if not isinstance(quote, str) or not quote.strip():
        return False
    return _LAYOUT.sub(" ", quote).strip() in _LAYOUT.sub(" ", text)


def listed_value(code: str, text: str) -> str | None:
    """The value as the passage lists it in quotation marks ("Artifact", 'gold'), or None."""
    found = re.search(r"[\"“'‘]" + re.escape(code.strip()) + r"[\"”'’]", text)
    return found.group(0) if found else None


def _short(value: Any, limit: int) -> Any:
    if isinstance(value, str) and len(value) > limit:
        return value[:limit] + " …[shortened]"
    return value


def _passages_by_id(ctx: Any) -> dict[str, dict[str, Any]]:
    return {p["id"]: p for p in ctx.passages}


def _columns_of(ctx: Any) -> set[str]:
    return {f"{t['name']}.{c['name']}" for t in ctx.struct["tables"] for c in t["columns"]}


def _items(value: Any, unit: str, field: str, out: dict[str, Any]) -> list[dict[str, Any]]:
    """Only JSON objects are processed; anything else is rejected instead of raising."""
    if value is None:
        return []
    if not isinstance(value, list):
        out["rejected"].append({"unit": unit, "issue": f"{field} must be a list of objects"})
        return []
    good = [v for v in value if isinstance(v, dict)]
    if len(good) != len(value):
        out["rejected"].append({"unit": unit, "issue": f"{field} contains entries that are not objects"})
    return good


def _str(value: Any) -> str:
    return value.strip() if isinstance(value, str) else ""


def _note_asked(out: dict[str, Any], unit: str, asked: list[Any]) -> None:
    """The items a unit asked for, so a server build can find this answer (pipeline/twin.py)."""
    out.setdefault("asked", {})[unit] = list(asked)


def _feedback(ctx: Any, state: str, unit: str) -> dict[str, Any] | None:
    return ctx.feedback.get(state, {}).get(unit)


def _ask(ctx: Any, state: str, prompt: str, unit: str, fields: dict[str, Any],
         fake: dict[str, Any], *, feedback: dict[str, Any] | None = None,
         attempt: int = 0, asked: list[Any] | None = None, table: str | None = None) -> dict[str, Any] | None:
    """One model call. Endpoint or context-size errors skip this unit and are reported;
    they are not retried as repairs because new feedback would not fix them.

    A server dialect build first takes the answer its SQLite twin got for the same items
    (`asked`; pipeline/twin.py); a repair, which carries feedback, always goes to the model."""
    if asked is not None and twin.states_dir(ctx) and not feedback and not _feedback(ctx, state, unit) and not attempt:
        taken = twin.answer(ctx, state, unit, asked, table)
        if taken is not None:
            ctx.twin_used[state] = ctx.twin_used.get(state, 0) + 1
            return taken
        ctx.twin_missed.setdefault(state, []).append(unit)
    try:
        return ctx.llm.ask(prompt, fields, feedback=feedback or _feedback(ctx, state, unit), fake_answer=fake,
                           attempt=attempt)
    except LLMConfigError:
        raise  # stops the run: no unit can succeed
    except LLMError as exc:
        ctx.llm_errors.append({"state": state, "unit": unit, "error": str(exc)[:300],
                               "tooLarge": isinstance(exc, ContextTooLarge),
                               "truncated": isinstance(exc, AnswerTruncated)})
        return None


# --- context size ------------------------------------------------------------------------

def _size(fields: dict[str, Any]) -> int:
    """Measured as llm.fill renders a field (indented JSON), not as compact JSON."""
    return len(json.dumps(fields, ensure_ascii=False, indent=1, default=str))


def _rendered_size(prompt: str, fields: dict[str, Any]) -> int:
    """Exact length of the user message the client would send, without repair feedback."""
    return len(fill(load_prompt(prompt)[0], fields))


def _room(ctx: Any) -> int:
    """Characters available for the fields; the rest is prompt template and system prompt."""
    return ctx.cfg.limits.chunk_chars - 8000


def _chunks(items: list[Any], size_of: Any, room: int) -> list[list[Any]]:
    """Deterministic greedy split in input order; an oversized single item stays alone."""
    groups: list[list[Any]] = [[]]
    used = 0
    for item in items:
        s = size_of(item)
        if groups[-1] and used + s > room:
            groups.append([])
            used = 0
        groups[-1].append(item)
        used += s
    return [g for g in groups if g]


# --- Describe ---------------------------------------------------------------------------

def informative_text(src: dict[str, Any]) -> str:
    """What a column's passage documents beyond its name when its description is empty or only
    repeats the name: an expanded name that adds a word, and the value description. A quote for a
    model-written description counts only if it lies in this text, not in the data format line."""
    return "\n".join(x for x in (src.get("alias") or "", src.get("valueDescription") or "") if x.strip())


def _describe_calls(ctx: Any, table: dict[str, Any]) -> list[dict[str, Any]]:
    """One call per table; if the context is too large, first drop frequent values and most
    sample rows, then split the columns into groups (only the first group writes the row
    meaning and table description)."""
    name = table["name"]
    lim = ctx.cfg.limits
    prof = ctx.profiles.get(name, {})
    passages = _passages_by_id(ctx)
    fk_out = {tuple(fk["sourceColumns"]): f"{fk['targetTable']}({', '.join(map(str, fk['targetColumns']))})"
              for fk in table["foreignKeys"]}
    columns, documented, to_describe = [], {}, []
    partial: dict[str, dict[str, Any]] = {}
    for c in table["columns"]:
        info = prof.get("columns", {}).get(c["name"], {})
        columns.append({
            "name": c["name"], "type": c["sqlType"],
            "key": ("primary key" if c["name"] in table["primaryKey"] else
                    "unique" if [c["name"]] in table["uniqueKeys"] else None),
            "references": fk_out.get((c["name"],)),
            "nullShare": (round(info["nullCount"] / info["populationSize"], 4) if info.get("populationSize") else None),
            "distinct": info.get("distinctCount"),
            "min": _short(info.get("minValue"), lim.value_chars), "max": _short(info.get("maxValue"), lim.value_chars),
            "frequent": [[_short(v, lim.value_chars), n] for v, n in info.get("frequentValues", [])[:5]],
            "format": date_like(info),
            "storedAs": info.get("storedAs"),
        })
        src = ctx.sources["columns"].get(f"{name}.{c['name']}")
        if src and src.get("passage") and not src["trivial"]:
            documented[c["name"]] = {"column": c["name"], "passage_id": src["passage"],
                                     "text": passages[src["passage"]]["text"]}
        else:
            to_describe.append(c["name"])
            # an empty or name-only description, but an expanded name that adds a word or a value
            # description: the model sees that passage and may quote it (docs/DECISIONS-2026-11-23.md, S1)
            if src and src.get("passage") and informative_text(src):
                partial[c["name"]] = {"column": c["name"], "passage_id": src["passage"],
                                      "passage_text": passages[src["passage"]]["text"]}

    def fields_for(cols: list[dict[str, Any]], rows: list[dict[str, Any]], first: bool) -> dict[str, Any]:
        names = [c["name"] for c in cols]
        docs = [documented[n] for n in names if n in documented]
        todo = [n for n in names if n in to_describe]
        shown = [partial.get(n, n) for n in todo]
        return {"database_name": ctx.db_name, "sql_dialect": active().name, "table_name": name,
                "table_ddl": table["ddl"] or "(no DDL stored)", "columns": cols,
                "sample_row_count": len(rows), "sample_rows": rows,
                "documented_descriptions": docs or "(none)", "columns_to_describe": shown or "(none)"}, todo, docs

    rows = prof.get("sampleRows", [])
    fields, todo, docs = fields_for(columns, rows, True)
    if _size(fields) <= _room(ctx):
        return [{"unit": name, "fields": fields, "todo": todo, "docs": docs, "first": True, "partial": partial}]
    slim = [{k: v for k, v in c.items() if k != "frequent"} for c in columns]
    fields, todo, docs = fields_for(slim, rows[:2], True)
    if _size(fields) <= _room(ctx):
        return [{"unit": name, "fields": fields, "todo": todo, "docs": docs, "first": True, "partial": partial}]
    base = _size(fields_for([], [], True)[0])
    groups = _chunks(slim, lambda c: _size(c) + _size(documented.get(c["name"], {})) + _size(partial.get(c["name"], {})) + 200,
                     _room(ctx) - base)
    calls = []
    for i, group in enumerate(groups):
        keep = {c["name"] for c in group}
        part_rows = [{k: v for k, v in r.items() if k in keep} for r in rows[:2]]
        fields, todo, docs = fields_for(group, part_rows, i == 0)
        calls.append({"unit": f"{name}#part{i + 1}", "fields": fields, "todo": todo, "docs": docs, "first": i == 0,
                      "partial": partial})
    return calls


NOT_A_DESCRIPTION = re.compile(
    r"\b(not (documented|stated|described|known|specified|explained|available)|no (documented )?(description|documentation)"
    r"|(meaning|purpose) (is|remains) (unclear|unknown|uncertain)|is unclear|unclear from|description is not useful)\b", re.I)


def describe(ctx: Any) -> dict[str, Any]:
    out: dict[str, Any] = {"records": [], "rejected": [], "answers": {}, "references": {}}
    for table in ctx.struct["tables"]:
        name = table["name"]
        refs: list[dict[str, Any]] = []
        for call in _describe_calls(ctx, table):
            unit, todo = call["unit"], call["todo"]
            fake = {"table": name, "row_meaning": f"One row of {name}.", "table_description": f"Table {name}.",
                    "columns": [{"column": c, "description": f"Column {c} of {name}."} for c in todo],
                    "mentioned_references": []}
            asked = [name, *todo]
            answer = _ask(ctx, "Describe", "describe", unit, call["fields"], fake, asked=asked)
            if answer is None:
                continue
            out["answers"][unit] = answer
            _note_asked(out, unit, asked)
            problems = []
            if answer.get("table") != name:
                problems.append(f"field table must be exactly {name!r}")
            if call["first"]:
                for key in ("row_meaning", "table_description"):
                    if isinstance(answer.get(key), str) and answer[key].strip():
                        out["records"].append({"kind": "table-claim", "table": name, "field": key,
                                               "text": answer[key].strip(), "extractionMethod": "model-proposal",
                                               "producer": "Describe", "unit": unit})
                    else:
                        problems.append(f"{key} is missing or empty")
            seen: set[str] = set()
            for item in _items(answer.get("columns"), unit, "columns", out):
                col = item.get("column")
                if col not in todo or col in seen:
                    problems.append(f"column {col!r} is not in the list of columns to describe or appears twice")
                    continue
                seen.add(col)
                if isinstance(item.get("description"), str) and NOT_A_DESCRIPTION.search(item["description"]):
                    # a remark that the meaning is not documented describes nothing; the column then
                    # has no description and is an open point (docs/DECISIONS-2026-11-23.md §7, fix 6)
                    problems.append(f"the description of {col!r} says what is not documented or unclear; state only "
                                    f"what the column holds, or give null if the evidence does not tell")
                    continue
                if isinstance(item.get("description"), str) and item["description"].strip():
                    record = {"kind": "column-claim", "table": name, "column": col,
                              "field": "description", "text": item["description"].strip(),
                              "extractionMethod": "model-proposal", "producer": "Describe", "unit": unit}
                    # a quote from the column's informative passage text makes the description a
                    # documented model extraction (a candidate: the data cannot check a meaning);
                    # without one, or with one that is not verbatim there, it stays a model proposal
                    doc, quote = call["partial"].get(col), item.get("quote")
                    src = ctx.sources["columns"].get(f"{name}.{col}") or {}
                    if doc and isinstance(quote, str) and quote.strip():
                        if _quote_ok(quote, informative_text(src)) and _quote_ok(quote, doc["passage_text"]):
                            record.update({"passage": doc["passage_id"], "quote": quote.strip(),
                                           "quoteIntegrity": "passed", "extractionMethod": "model-extraction"})
                        else:   # recorded, not repaired: the description itself is usable
                            out.setdefault("droppedQuotes", []).append(
                                {"unit": unit, "column": col, "quote": quote,
                                 "issue": "not verbatim in its expanded name or value description"})
                    out["records"].append(record)
            table_passages = {d["passage_id"]: d["text"] for d in call["docs"]}
            for ref in _items(answer.get("mentioned_references"), unit, "mentioned_references", out):
                pid, quote = ref.get("passage_id"), ref.get("quote")
                if ref.get("column") not in {c["name"] for c in table["columns"]}:
                    problems.append(f"reference column {ref.get('column')!r} does not exist in {name}")
                elif pid not in table_passages or not _quote_ok(quote, table_passages[pid]):
                    problems.append(f"quote for reference from {ref.get('column')!r} is not verbatim in passage {pid!r}")
                else:
                    refs.append(ref)
            for p in problems:
                out["rejected"].append({"unit": unit, "issue": p})
        out["references"][name] = refs
    return out


FORMAT_TOKENS = [("YYYY", r"\d{4}"), ("YY", r"\d{2}"), ("MM", r"\d{2}"), ("DD", r"\d{2}"),
                 ("HH", r"\d{2}"), ("SS", r"\d{2}")]


def format_check(run: Any, table: str, column: str, claimed: str) -> dict[str, Any]:
    """Tests the claimed pattern, e.g. MM/DD/YYYY, on every non-NULL value of the column with
    one SQL GLOB count. Returns the result with its population and counts. It checks the
    character pattern only, not calendar validity. Month and minute tokens both mean two
    digits, so case does not matter.
    passed: all values match; failed: at least one value does not match; not-possible: the
    claimed text is not a recognisable pattern, the column is empty, or the count timed out."""
    rest = claimed.strip().upper()
    if not any(tok in rest for tok in ("YYYY", "YY", "MM", "DD")):
        return {"result": "not-possible", "reason": "not a recognisable date or time pattern"}
    glob = ""
    while rest:
        for tok, _ in FORMAT_TOKENS:
            if rest.startswith(tok):
                glob += "[0-9]" * len(tok)
                rest = rest[len(tok):]
                break
        else:
            ch = rest[0]
            if ch.isalpha():
                return {"result": "not-possible", "reason": "pattern contains words this check does not understand"}
            glob += f"[{ch}]" if ch in "*?[]" else ch
            rest = rest[1:]
    c, t = quote_ident(column), quote_ident(table)
    sql = (f"SELECT COUNT({c}), COALESCE(SUM(CASE WHEN {active().glob(active().cast_text(c), glob)} "
           f"THEN 1 ELSE 0 END), 0) FROM {t}")
    try:
        total, matching = run(sql)[0]
    except QueryTimeout:
        return {"result": "not-possible", "reason": "the full count timed out", "sqlQuery": sql}
    if not total:
        return {"result": "not-possible", "reason": "the column has no non-NULL values", "sqlQuery": sql}
    return {"result": "passed" if matching == total else "failed", "populationSize": total,
            "validValueCount": matching, "invalidValueCount": total - matching, "sqlQuery": sql}


# --- Dictionaries -----------------------------------------------------------------------

def _number_text(value: str) -> bool:
    try:
        float(str(value).strip())
        return True
    except ValueError:
        return False


def _stored_elsewhere(ctx: Any, table: str, column: str, code: str) -> str:
    """Which other columns of the table store a documented value among their measured frequent
    values. BIRD documents toxicology's `+` and `-` under `molecule.molecule_id`; they are
    stored in `molecule.label`."""
    hits = []
    for other, info in (ctx.profiles.get(table, {}).get("columns") or {}).items():
        if other == column:
            continue
        n = next((cnt for v, cnt in info.get("frequentValues") or [] if str(v) == code), 0)
        if n:
            hits.append(f"`{table}.{other}` ({n} rows)")
    return f"It is stored in {', '.join(hits)}." if hits else ""


def dictionaries(ctx: Any) -> dict[str, Any]:
    out: dict[str, Any] = {"records": [], "rejected": [], "answers": {}}
    prepared: list[dict[str, Any]] = []
    lim = ctx.cfg.limits
    run = TimedQuery(ctx.conn, lim.query_seconds)
    passages = _passages_by_id(ctx)
    tables = {t["name"]: t for t in ctx.struct["tables"]}
    for key, src in ctx.sources["columns"].items():
        if not src.get("valueDescription") or not src.get("passage"):
            continue
        table, column = src["table"], src["column"]
        col = next(c for c in tables[table]["columns"] if c["name"] == column)
        info = ctx.profiles.get(table, {}).get("columns", {}).get(column, {})
        try:
            exact = active().exact(quote_ident(column), col)
            observed = run(f"SELECT {exact}, COUNT(*) AS n FROM {quote_ident(table)} "
                           f"WHERE {quote_ident(column)} IS NOT NULL GROUP BY 1 ORDER BY n DESC "
                           f"LIMIT {lim.dictionary_values}")
            complete = (not info.get("sampled")) and (info.get("distinctCount") or 0) <= lim.dictionary_values
        except QueryTimeout:
            observed, complete = [], False
        observed_values = {str(v) for v, _ in observed}

        # the column's own values are bound now: these checks run after the loop, per answer
        def stored_count(value: str, observed: list = observed, observed_values: set = observed_values,
                         complete: bool = complete, table: str = table, column: str = column) -> int | None:
            """Exact count over the whole column; the value excerpt above is limited."""
            if value in observed_values:
                return dict((str(v), n) for v, n in observed)[value]
            if complete:
                return 0
            try:
                return run(f"SELECT COUNT(*) FROM {quote_ident(table)} WHERE {active().cast_text(quote_ident(column))} = ?",
                           (value,))[0][0]
            except QueryTimeout:
                return None

        def padded_variant(value: str, observed: list = observed, complete: bool = complete,
                           table: str = table, column: str = column) -> str | None:
            """The one stored value that equals `value` apart from surrounding spaces, e.g.
            'Serious ' in a column padded to eight characters; None if there is none or several."""
            found = {str(v) for v, _ in observed if str(v).strip() == value.strip() and str(v) != value}
            if not complete:
                try:
                    found |= {str(v) for (v,) in run(
                        f"SELECT DISTINCT {active().cast_text(quote_ident(column))} FROM {quote_ident(table)} "
                        f"WHERE TRIM({active().cast_text(quote_ident(column))}) = ? LIMIT 3", (value.strip(),))
                        if str(v) != value}
                except QueryTimeout:
                    return None
            return found.pop() if len(found) == 1 else None
        def stored_like(value: str, table: str = table, column: str = column, col: dict = col
                        ) -> list[tuple[str, int]] | None:
            """The stored values that contain `value` regardless of case, with their row counts,
            most frequent first and then by value; None if not searched or if more than 2000
            values match. Python decides what matches and in which order, so that every dialect
            finds the same, whatever its collation and row order."""
            if not value.strip() or any(ch in value for ch in "%_\\"):
                return None
            try:
                found = [(str(v), n) for v, n in run(
                    f"SELECT {active().exact(quote_ident(column), col)}, COUNT(*) FROM {quote_ident(table)} "
                    f"WHERE LOWER({active().cast_text(quote_ident(column))}) LIKE ? GROUP BY 1 LIMIT 2001",
                    ("%" + value.strip().lower() + "%",))]
            except QueryTimeout:
                return None
            return None if len(found) > 2000 else sorted(found, key=lambda vn: (-vn[1], vn[0]))
        numeric = col["affinity"] in ("INTEGER", "REAL") and bool(observed) and all(
            isinstance(v, numbers.Number) and not isinstance(v, bool) for v, _ in observed)
        nulls = info.get("nullCount") or 0
        try:
            # a server column of a number or date type cannot hold an empty text
            empties = run(f"SELECT COUNT(*) FROM {quote_ident(table)} WHERE {quote_ident(column)} = ''")[0][0] \
                if col.get("nativeType", "text") == "text" else 0
        except QueryTimeout:
            empties = None
        passage = passages[src["passage"]]
        fields = {"column": column, "declared_type": col["sqlType"] or "(none)",
                  "passage_id": passage["id"], "passage_text": passage["text"],
                  "observed_values": [[_short(v, lim.value_chars), n] for v, n in observed],
                  "missing_counts": f"{nulls} SQL NULL, "
                                    f"{'unknown' if empties is None else empties} empty strings",
                  "format_check": date_like(info) or "no date or date-time format detected"}
        prepared.append({"key": key, "src": src, "table": table, "column": column, "passage": passage,
                         "fields": fields, "complete": complete, "nulls": nulls, "empties": empties,
                         "stored_count": stored_count, "padded_variant": padded_variant,
                         "stored_like": stored_like, "numeric": numeric})

    def column_records(c: dict[str, Any], answer: dict[str, Any], key: str) -> None:
        """The records of one column's answer, with the column's own data checks."""
        table, column, passage, src = c["table"], c["column"], c["passage"], c["src"]
        stored_count, padded_variant = c["stored_count"], c["padded_variant"]
        nulls, empties = c["nulls"], c["empties"]
        complete = c["complete"]
        plain = {_plain(src.get("description")), _plain(src.get("expandedName")), _plain(column)}
        for entry in _items(answer.get("entries"), key, "entries", out):
            code, quote = entry.get("stored_value", entry.get("code")), entry.get("quote")
            if code is None or not str(code).strip():
                out["rejected"].append({"unit": key, "issue": f"entry without stored value: {entry}"})
                continue
            code = str(code)
            count = stored_count(code)
            spacing = None
            if count == 0 and (variant := padded_variant(code)) is not None:
                # the query must use the stored form; trailing spaces are invisible on the page
                spacing = (f"Stored with surrounding spaces as {variant!r} ({len(variant)} characters); "
                           f"the documentation writes {code.strip()!r}.")
                code, count = variant, stored_count(variant)
            stored_as = None
            if count == 0 and spacing is None and (found := c["stored_like"](code)):
                # the documentation writes the value in another case (video_games `action` for
                # `Action`), or the column stores lists of codes (card_games frameEffects
                # `legendary,etched`)
                same = {v for v, _ in found if v.strip().lower() == code.strip().lower()}
                lists = [(v, n) for v, n in found if "," in v and code.strip() in [x.strip() for x in v.split(",")]]
                if len(same) == 1:
                    variant = same.pop()
                    stored_as = f"Stored as {variant!r}; the documentation writes {code!r}."
                    code, count = variant, stored_count(variant)
                elif lists:
                    count = sum(n for _, n in lists)
                    stored_as = (f"Stored only as an item of comma-separated lists, in {count} rows "
                                 f"(for example {lists[0][0]!r}), never as the whole value.")
            if count == 0 and c["numeric"] and not _number_text(code):
                # users.Age documents "teenager: 13-18": a class of values is a rule, not a code
                out["rejected"].append({"unit": key, "issue": f"{code!r} is not a value of the numeric column "
                                                              f"{column!r}; a class of values (a range or a "
                                                              f"threshold) belongs to a rule, not to the codes"})
                continue
            if code.strip().lower() in MISSING_WORDS and count == 0:
                out["rejected"].append({"unit": key, "issue": f"{code!r} names a missing value, not a stored "
                                                              f"code; it belongs under missing_values"})
                continue
            # the passage may write a stored value in another case ("consumer" for `Consumer`);
            # it must then appear as a whole word, so a code `A` does not match the a in "fair"
            in_quote = isinstance(quote, str) and (code in quote or re.search(
                r"(?<!\w)" + re.escape(code.strip()) + r"(?!\w)", quote, re.I) is not None)
            if not _quote_ok(quote, passage["text"]) or not in_quote:
                # a passage that lists the value in quotation marks documents it by itself: the
                # quote becomes that literal (a model that quotes the column's definition instead
                # of its value list would otherwise lose every listed value)
                listed = listed_value(code, passage["text"])
                if listed is None:
                    out["rejected"].append({"unit": key, "issue": f"quote for value {code!r} is not verbatim in the "
                                                                  f"passage or does not contain the value"})
                    continue
                quote = listed
                entry = {**entry, "meaning": None}   # the literal documents the value, not a meaning
            meaning = _str(entry.get("meaning"))
            # a "meaning" that only repeats the value or the column name explains nothing
            if _plain(meaning) in plain | {_plain(code)}:
                meaning = ""
            record = {"kind": "dictionary-entry", "table": table, "column": column, "code": code,
                      "meaning": meaning or None, "quote": quote, "passage": passage["id"],
                      "extractionMethod": "model-extraction", "quoteIntegrity": "passed",
                      "dataCrossCheck": "passed" if count else "not-possible",
                      "observedComplete": complete, "producer": "Dictionaries", "unit": key}
            if spacing or stored_as:
                record["dataNote"] = spacing or stored_as
            elif not count:
                record["dataNote"] = ("The documented value does not occur among the stored values." if count == 0
                                      else "Whether the documented value is stored could not be counted in time.")
                elsewhere = _stored_elsewhere(ctx, table, column, code) if count == 0 else ""
                if elsewhere:
                    record["dataNote"] += f" {elsewhere}"
            out["records"].append(record)
        missing = answer.get("missing_values")
        if isinstance(missing, dict) and not _str(missing.get("meaning")) and not _str(missing.get("quote")):
            missing = None  # an empty object means: the passage states no missing-value meaning
        if missing:
            quote = missing.get("quote") if isinstance(missing, dict) else None
            meaning = _str(missing.get("meaning")) if isinstance(missing, dict) else ""
            applies = _str(missing.get("applies_to")).lower() if isinstance(missing, dict) else ""
            placeholder = _str(missing.get("placeholder")) if isinstance(missing, dict) else ""
            if not meaning or not _quote_ok(quote, passage["text"]):
                out["rejected"].append({"unit": key, "issue": "missing_values needs a meaning and a verbatim quote"})
            elif "placeholder" in applies and (not placeholder or placeholder not in quote):
                out["rejected"].append({"unit": key, "issue": "a placeholder needs its text as written in the quote"})
            else:
                counts = f"{nulls} SQL NULL, {'unknown' if empties is None else empties} empty strings"
                matched = (("null" in applies and nulls > 0) or ("empty" in applies and (empties or 0) > 0))
                note = None
                if "placeholder" in applies:  # counted exactly; its meaning is never carried over to NULL
                    n = stored_count(placeholder)
                    counts += f", {'unknown' if n is None else n} rows '{placeholder}'"
                    matched = bool(n)
                    if n == 0:
                        note = f"The documented placeholder '{placeholder}' does not occur in the column."
                record = {
                    "kind": "column-claim", "table": table, "column": column, "field": "missing-values",
                    "text": f"Missing values ({applies or 'unclear'}"
                            f"{f' {placeholder!r}' if placeholder and 'placeholder' in applies else ''}): {meaning}.",
                    "measured": f"Stored: {counts}.",
                    "quote": quote, "passage": passage["id"], "extractionMethod": "model-extraction",
                    "quoteIntegrity": "passed", "dataCrossCheck": "passed" if matched else "not-possible",
                    "producer": "Dictionaries", "unit": key}
                if note:
                    record["dataNote"] = note
                out["records"].append(record)
        for field_name, value_key in (("unit", "unit"), ("format", "format"), ("scale", "direction")):
            item = answer.get(field_name)
            if not item:
                continue
            if not isinstance(item, dict):
                out["rejected"].append({"unit": key, "issue": f"{field_name} must be an object or null"})
                continue
            value, quote = _str(item.get(value_key)), item.get("quote")
            # the value must appear in the verbatim quote; line breaks and spaces may differ
            if not value or not _quote_ok(quote, passage["text"]) or " ".join(value.split()) not in " ".join(quote.split()):
                out["rejected"].append({"unit": key, "issue": f"{field_name} quote is not verbatim in the passage "
                                                              f"or does not contain the {field_name}"})
                continue
            if field_name == "format" and value.strip().lower() in TYPE_NAMES:
                out["rejected"].append({"unit": key, "issue": f"format {value!r} is a data type, not a stored pattern"})
                continue
            cross, check = "not-possible", None
            if field_name == "format":
                check = format_check(run, table, column, value)
                cross = check["result"]
            out["records"].append({"kind": "column-claim", "table": table, "column": column, "field": field_name,
                                   "text": f"{field_name.capitalize()}: {value}", "quote": quote,
                                   "passage": passage["id"], "extractionMethod": "model-extraction",
                                   "quoteIntegrity": "passed", "dataCrossCheck": cross, "crossCheck": check,
                                   "producer": "Dictionaries", "unit": key})

    # One request per table: the columns of a table share their context, and a request per column
    # would cost far more calls. Large tables are split by size and by
    # column count; a group whose answer is cut at the output limit is asked again in halves.
    by_table: dict[str, list[dict[str, Any]]] = {}
    for c in prepared:
        by_table.setdefault(c["table"], []).append(c)
    pending: list[tuple[str, list[dict[str, Any]]]] = []
    for table, cols in by_table.items():
        groups = []
        for g in _chunks(cols, lambda c: _size(c["fields"]), _room(ctx) // 2):
            groups += [g[i:i + lim.dictionary_columns_per_call] for i in range(0, len(g), lim.dictionary_columns_per_call)]
        pending += [(table if len(groups) == 1 else f"{table}#{i}", g) for i, g in enumerate(groups, start=1)]
    while pending:
        unit, group = pending.pop(0)
        table = group[0]["table"]
        fields = {"table_name": table, "value_limit": lim.dictionary_values, "columns": [c["fields"] for c in group]}
        fake = {"columns": [{"column": c["column"], "entries": [], "missing_values": None, "unit": None,
                             "format": None, "scale": None, "note": "fake model"} for c in group]}
        answer = _ask(ctx, "Dictionaries", "dictionaries", unit, fields, fake,
                      asked=[c["column"] for c in group], table=table)
        if answer is None:
            cut = any(e.get("truncated") for e in ctx.llm_errors if e["state"] == "Dictionaries" and e["unit"] == unit)
            if cut and len(group) > 1:
                half = len(group) // 2
                pending[0:0] = [(f"{unit}a", group[:half]), (f"{unit}b", group[half:])]
            continue
        out["answers"][unit] = answer
        _note_asked(out, unit, [c["column"] for c in group])
        names = {c["column"] for c in group}
        given: dict[str, dict[str, Any]] = {}
        for item in _items(answer.get("columns"), unit, "columns", out):
            name = item.get("column")
            if name not in names:
                out["rejected"].append({"unit": unit, "issue": f"answer for a column outside this request: {name!r}"})
            elif name not in given:
                given[name] = item
        for c in group:
            if c["column"] not in given:
                out["rejected"].append({"unit": unit, "issue": f"no object for column {c['column']!r}; give one object "
                                                               f"per column, with empty lists if its passage states nothing"})
                continue
            column_records(c, given[c["column"]], unit)
    return out


# --- JoinJudge --------------------------------------------------------------------------

def _description_with_status(ctx: Any, table: str, column: str) -> str:
    src = ctx.sources["columns"].get(f"{table}.{column}")
    if src and src.get("description") and not src["trivial"]:
        return f"{src['description']} (documented)"
    for r in ctx.outputs.get("Describe", {}).get("records", []):
        if r["kind"] == "column-claim" and r["table"] == table and r.get("column") == column:
            return f"{r['text']} (model proposal)"
    return "(no description)"


def _row_meaning(ctx: Any, table: str) -> str:
    for r in ctx.outputs.get("Describe", {}).get("records", []):
        if r["kind"] == "table-claim" and r["table"] == table and r["field"] == "row_meaning":
            return f"{r['text']} (model proposal)"
    return "(unknown)"


def join_judge(ctx: Any) -> dict[str, Any]:
    out: dict[str, Any] = {"records": [], "rejected": [], "answers": {}}
    lim = ctx.cfg.limits
    run = TimedQuery(ctx.conn, lim.query_seconds)
    passages = _passages_by_id(ctx)
    tables = {t["name"]: t for t in ctx.struct["tables"]}
    for cand in ctx.outputs["JoinMeasure"]["relationships"]:
        if cand["source"] in ("declared", "original-schema") or len(cand["pairs"]) != 1 or cand.get("skip"):
            continue
        compatible = any(a["checkResult"] == "compatible" for a in cand.get("assessments", []))
        if cand["source"] == "data-proposal" and not compatible:
            continue
        (sc, tc), = cand["pairs"]
        st, tt = cand["sourceTable"], cand["targetTable"]
        try:
            pairs = run(f"SELECT DISTINCT s.{quote_ident(sc)} FROM {quote_ident(st)} s JOIN {quote_ident(tt)} t "
                        f"ON t.{quote_ident(tc)} = s.{quote_ident(sc)} LIMIT 5")
            orphans = run(f"SELECT DISTINCT s.{quote_ident(sc)} FROM {quote_ident(st)} s WHERE s.{quote_ident(sc)} "
                          f"IS NOT NULL AND NOT EXISTS (SELECT 1 FROM {quote_ident(tt)} t WHERE "
                          f"t.{quote_ident(tc)} = s.{quote_ident(sc)}) LIMIT 5")
        except QueryTimeout:
            pairs, orphans = [], []
        profiles = {f"{st}.{sc}": ctx.profiles.get(st, {}).get("columns", {}).get(sc, {}),
                    f"{tt}.{tc}": ctx.profiles.get(tt, {}).get("columns", {}).get(tc, {})}
        passage = passages.get(cand.get("passage") or "")
        fields = {
            "candidate_id": cand["id"], "candidate_source": cand["source"],
            "source_table": st, "source_column": sc, "target_table": tt, "target_column": tc,
            "source_row_meaning": _row_meaning(ctx, st), "target_row_meaning": _row_meaning(ctx, tt),
            "source_column_description": _description_with_status(ctx, st, sc),
            "target_column_description": _description_with_status(ctx, tt, tc),
            "column_profiles": {k: {kk: v.get(kk) for kk in ("populationSize", "nullCount", "distinctCount",
                                                                "minValue", "maxValue", "sampled")}
                                for k, v in profiles.items()},
            "measurement": {k: v for k, v in cand["measurement"].items() if k != "sqlQuery"},
            "policy_results": cand.get("assessments", []),
            "value_examples": {"matching": [_short(r[0], lim.value_chars) for r in pairs],
                               "unmatched_source_values": [_short(r[0], lim.value_chars) for r in orphans]},
            "declared_foreign_keys": {t: tables[t]["foreignKeys"] for t in (st, tt)},
            "source_passage": ({"id": passage["id"], "text": passage["text"]} if passage else "(none)"),
        }
        answer = _ask(ctx, "JoinJudge", "join_judge", cand["id"], fields,
                      {"candidate_id": cand["id"], "judgement": "unsure", "rationale": "fake model",
                       "passage_id": None, "quote": None}, asked=[cand["id"]])
        if answer is None:
            continue
        out["answers"][cand["id"]] = answer
        _note_asked(out, cand["id"], [cand["id"]])
        if answer.get("candidate_id") != cand["id"] or answer.get("judgement") not in ("plausible", "implausible", "unsure"):
            out["rejected"].append({"unit": cand["id"], "issue": "candidate_id or judgement is invalid"})
            continue
        record = {"kind": "join-judgement", "relationship": cand["id"], "judgement": answer["judgement"],
                  "rationale": str(answer.get("rationale") or "").strip(), "extractionMethod": "model-proposal",
                  "producer": "JoinJudge", "unit": cand["id"]}
        if answer.get("quote"):
            if passage and answer.get("passage_id") == passage["id"] and _quote_ok(answer["quote"], passage["text"]):
                record.update({"quote": answer["quote"], "passage": passage["id"], "quoteIntegrity": "passed",
                               "extractionMethod": "model-extraction"})
            else:
                out["rejected"].append({"unit": cand["id"], "issue": "quote is not verbatim in the given passage"})
                continue
        out["records"].append(record)
    return out


# --- Concepts ---------------------------------------------------------------------------

def shared_property_candidates(struct: dict[str, Any], published: list[dict[str, Any]],
                               key_columns: set[str]) -> list[list[str]]:
    """Columns of the same name in two tables that a published relationship connects, apart from
    keys and join columns: card_games `cards.name` and `foreign_data.name`. Each is a candidate
    property concept that the Concepts step must decide, so that a property stored in related
    tables is not found in one build and missed in the next (docs/METHOD.md §3). The names are
    compared by their letters and digits, so PostgreSQL's folded names give the same pairs."""
    from pipeline.sources import letters
    columns = {t["name"]: [c["name"] for c in t["columns"]] for t in struct["tables"]}
    joined = {f"{r[side]}.{pair[i]}" for r in published for pair in r["pairs"]
              for side, i in (("sourceTable", 0), ("targetTable", 1))}
    out: set[tuple[str, str]] = set()
    for r in published:
        a, b = r["sourceTable"], r["targetTable"]
        if a == b or a not in columns or b not in columns:
            continue
        for x in columns[a]:
            for y in columns[b]:
                ca, cb = f"{a}.{x}", f"{b}.{y}"
                if letters(x) == letters(y) and not {ca, cb} & (key_columns | joined):
                    out.add(tuple(sorted((ca, cb), key=lambda c: (c.lower(), c))))
    return [list(pair) for pair in sorted(out, key=lambda pair: [c.lower() for c in pair])]


def concepts(ctx: Any) -> dict[str, Any]:
    out: dict[str, Any] = {"records": [], "rejected": [], "answers": {}, "coveredByTable": []}
    passages = _passages_by_id(ctx)
    known = _columns_of(ctx)
    # only relationships the bundle publishes (joins.unpublished_reason), so a concept never
    # cites one that Decide leaves out
    judgements = {r["relationship"]: r for r in ctx.outputs.get("JoinJudge", {}).get("records", [])}
    published = [r for r in ctx.outputs["JoinMeasure"]["relationships"] if unpublished_reason(r, judgements) is None]
    rels_all = [{"id": r["id"], "status": r["source"], "tables": {r["sourceTable"], r["targetTable"]},
                 "pairs": [f"{r['sourceTable']}.{a} -> {r['targetTable']}.{b}" for a, b in r["pairs"]]}
                for r in published]

    def table_block(t: dict[str, Any]) -> dict[str, Any]:
        return {"table": {"table": t["name"], "row": _row_meaning(ctx, t["name"])},
                "columns": [{"column": f"{t['name']}.{c['name']}",
                             "description": _short(_description_with_status(ctx, t["name"], c["name"]), 240),
                             "passage_id": (ctx.sources["columns"].get(f"{t['name']}.{c['name']}") or {}).get("passage")}
                            for c in t["columns"]]}

    # a reference must lead through a measured or declared relationship to an identifier of the concept
    refers_to: dict[str, set[str]] = {}
    for r in published:
        for a, b in r["pairs"]:
            refers_to.setdefault(f"{r['sourceTable']}.{a}", set()).add(f"{r['targetTable']}.{b}")
    key_columns = {f"{t['name']}.{c}" for t in ctx.struct["tables"]
                   for k in [t["primaryKey"], *t.get("uniqueKeys", [])] if len(k) == 1 for c in k}
    key_columns |= {target for targets in refers_to.values() for target in targets}

    candidates = shared_property_candidates(ctx.struct, published, key_columns)
    out["sharedPropertyCandidates"] = candidates

    blocks = [table_block(t) for t in ctx.struct["tables"]]
    groups = _chunks(blocks, _size, _room(ctx) - 2000)
    # A group whose answer was cut at the output limit is asked again as two halves, so that a
    # large database still gets concepts; a concept across the halves may then be missed.
    pending = [("database" if len(groups) == 1 else f"tables-{i + 1}", group) for i, group in enumerate(groups)]
    while pending:
        unit, group = pending.pop(0)
        names = {b["table"]["table"] for b in group}
        own_candidates = [pair for pair in candidates if {c.split(".", 1)[0] for c in pair} <= names]
        fields = {"database_name": ctx.db_name, "tables": [b["table"] for b in group],
                  "columns": [c for b in group for c in b["columns"]],
                  "relationships": [{k: v for k, v in r.items() if k != "tables"} for r in rels_all
                                    if r["tables"] & names],
                  "shared_property_candidates": [{"columns": pair} for pair in own_candidates] or "(none)"}
        fake = {"concepts": [], "not_shared": [{"columns": pair, "reason": "fake model"} for pair in own_candidates]}
        answer = _ask(ctx, "Concepts", "concepts", unit, fields, fake, asked=sorted(names))
        if answer is None:
            cut = any(e.get("truncated") for e in ctx.llm_errors if e["state"] == "Concepts" and e["unit"] == unit)
            if cut and len(group) > 1:
                half = len(group) // 2
                pending[0:0] = [(f"{unit}-1", group[:half]), (f"{unit}-2", group[half:])]
            continue
        out["answers"][unit] = answer
        _note_asked(out, unit, sorted(names))
        for c in _items(answer.get("concepts"), unit, "concepts", out):
            label = _str(c.get("label"))
            raw = [b for b in c.get("columns") or [] if isinstance(b, dict)]
            bad = [b.get("column") for b in raw if b.get("column") not in known]
            if bad or not raw or len(raw) != len(c.get("columns") or []) or not label or not _str(c.get("definition")):
                out["rejected"].append({"unit": unit, "issue": f"concept {label!r}: unknown columns {bad}, columns "
                                                             f"not given as objects, or missing label/definition"})
                continue
            bindings, seen = [], set()
            for b in raw:
                col, role, records = b["column"], _str(b.get("role")), _str(b.get("records"))
                if col in seen:
                    continue
                if role not in CONCEPT_ROLES or not records:
                    out["rejected"].append({"unit": unit, "issue": f"concept {label!r}: column {col} needs a role "
                                                                 f"from {sorted(CONCEPT_ROLES)} and what it records"})
                    continue
                seen.add(col)
                binding = {"column": col, "role": role, "records": records}
                if role == "reference":  # the relationship's name in both directions, if given
                    names = [_str(b.get("role_name")), _str(b.get("inverse_name"))]
                    if all(names) and all(len(n.split()) <= 6 for n in names):
                        binding.update({"roleName": names[0], "inverseName": names[1]})
                bindings.append(binding)
            identifiers = {b["column"] for b in bindings if b["role"] == "identifier"}
            for b in list(bindings):
                problem = None
                if b["role"] == "identifier" and b["column"] not in key_columns:
                    problem = "is not a key column"
                elif b["role"] == "reference" and not refers_to.get(b["column"], set()) & identifiers:
                    problem = "has no relationship to an identifier of this concept"
                if problem:
                    bindings.remove(b)
                    out["rejected"].append({"unit": unit, "issue": f"concept {label!r}: {b['role']} {b['column']} {problem}"})
            # An entity concept (it has an identifier) points to its table and lists only columns of
            # other tables; its own columns, the identifier included, are on the table page.
            # A property concept (no identifier) lists its columns in at least two tables.
            own = sorted({i.split(".", 1)[0] for i in identifiers})
            if len(own) > 1:
                out["rejected"].append({"unit": unit, "issue": f"concept {label!r}: identifiers in several tables {own}; "
                                                             f"an entity has one table"})
                continue
            table = own[0] if own else None
            if table:
                for b in list(bindings):
                    # the columns that name an instance stay: a question asks for an entity by its
                    # name, and the concept says which columns give it
                    if b["column"].split(".", 1)[0] == table and b["role"] != "label":
                        bindings.remove(b)
                        out["coveredByTable"].append({"concept": label, "column": b["column"], "role": b["role"]})
            elsewhere = [b for b in bindings if not table or b["column"].split(".", 1)[0] != table]
            tables_used = {b["column"].split(".", 1)[0] for b in elsewhere} | ({table} if table else set())
            if not elsewhere or len(tables_used) < 2 or (not table and len(elsewhere) < 2):
                out["rejected"].append({"unit": unit, "issue": f"concept {label!r} stays inside one table; "
                                                             f"its table page covers it"})
                continue
            # two references from one table to this concept must not share a name: drop both names,
            # the relationship is then named from its column, and ask for distinct names
            seen_names: dict[tuple[str, str], list[dict[str, Any]]] = {}
            for b in bindings:
                if b.get("roleName"):
                    seen_names.setdefault((b["column"].split(".", 1)[0], b["roleName"].lower()), []).append(b)
            for (source, rname), same in seen_names.items():
                if len(same) > 1:
                    for b in same:
                        b.pop("roleName", None), b.pop("inverseName", None)
                    out["rejected"].append({"unit": unit, "issue": f"concept {label!r}: references from {source} share "
                                                                 f"the role name {rname!r}; give each its own role_name"})
            record = {"kind": "concept", "label": label, "definition": _str(c["definition"]),
                      "columns": [b["column"] for b in bindings], "bindings": bindings, "table": table,
                      "extractionMethod": "model-proposal", "producer": "Concepts", "unit": unit}
            if issue := naming_issue(label, record["definition"]):
                out["rejected"].append({"unit": unit, "issue": f"concept {label!r}: {issue}"})
            # A quote is optional: one that is not verbatim in its passage is left out, and the
            # concept stays a model proposal. Rejecting the whole concept would lose the entity
            # its references point to; a terse key description ("CDSCode") offers nothing to
            # quote, and the model, asked again, invents the same sentence.
            pid, quote = c.get("passage_id"), c.get("quote")
            if pid in passages and _quote_ok(quote, passages[pid]["text"]):
                record.update({"passage": pid, "quote": quote, "quoteIntegrity": "passed",
                               "extractionMethod": "model-extraction"})
            _add_concept(out, record)
        # Every candidate shared property is decided: both columns in one concept of this answer,
        # or listed under not_shared with a reason (docs/METHOD.md §3)
        # (the columns as the answer gives them: an entity concept moves its own table's columns
        # to the table page, and a concept may have been merged into one of an earlier group)
        accepted = {_str(rec["label"]).lower() for rec in out["records"]}
        together = [{b.get("column") for b in c.get("columns") or [] if isinstance(b, dict)}
                    for c in (answer.get("concepts") or []) if isinstance(c, dict)
                    and _str(c.get("label")).lower() in accepted]
        declined = set()
        for item in _items(answer.get("not_shared"), unit, "not_shared", out):
            pair = item.get("columns")
            if isinstance(pair, list) and len(pair) == 2 and _str(item.get("reason")):
                declined.add(tuple(sorted(map(str, pair), key=lambda c: (c.lower(), c))))
        decisions = []
        for pair in own_candidates:
            key = tuple(pair)
            if key in declined:
                decisions.append({"columns": pair, "decision": "not shared"})
            elif any(set(pair) <= cols for cols in together):
                decisions.append({"columns": pair, "decision": "concept"})
            else:
                out["rejected"].append({"unit": unit, "issue": f"candidate shared property {pair[0]} / {pair[1]} is "
                                        f"not decided: give it as a property concept that names what both columns "
                                        f"record, or list it under not_shared with the reason"})
        out.setdefault("sharedPropertyDecisions", []).extend(decisions)
        # Every relationship between two tables of this group names an entity: the instance its
        # referring row points to (see the prompt). A relationship that no concept takes as a
        # reference gets no meaning and no names; the answer is asked again for it.
        referenced = {x["column"] for rec in out["records"] for x in rec["bindings"] if x["role"] == "reference"}
        for r in published:
            if len(r["pairs"]) != 1 or r["sourceTable"] == r["targetTable"] \
                    or not {r["sourceTable"], r["targetTable"]} <= {g["table"]["table"] for g in group}:
                continue
            (source_column, target_column), = r["pairs"]
            source, target = f"{r['sourceTable']}.{source_column}", f"{r['targetTable']}.{target_column}"
            if source not in referenced:
                out["rejected"].append({"unit": unit, "issue": f"relationship {source} -> {target} is the reference of "
                                        f"no concept: give the entity concept of what one row of {r['targetTable']} "
                                        f"represents, with {target} as identifier and {source} as a reference with its "
                                        f"role_name and inverse_name"})
    return out


def _add_concept(out: dict[str, Any], record: dict[str, Any]) -> None:
    """Adds a concept, or merges it into an earlier one with the same label and the same table.
    The groups of one database are a cut by size (and halves after a cut answer), not a semantic
    split: two groups that name the same entity of the same table describe one concept. Without the
    merge both would be published under one title. The first answer's definition and quote stay;
    columns of the later answer that the first one lacks are added."""
    for earlier in out["records"]:
        if earlier["label"].casefold() == record["label"].casefold() and earlier["table"] == record["table"]:
            have = {b["column"] for b in earlier["bindings"]}
            added = [b for b in record["bindings"] if b["column"] not in have]
            earlier["bindings"] += added
            earlier["columns"] += [b["column"] for b in added]
            earlier.setdefault("alsoProposedIn", []).append(record["unit"])
            return
    out["records"].append(record)


# --- Conceptual model ---------------------------------------------------------------------
# The structure of the conceptual model (pipeline/conceptual_model.py) is decided by the model,
# among the designs the keys and the data allow (docs/METHOD.md §8a): the code finds the
# candidates, the model decides and names them, the code checks every answer.

def conceptual_candidates(ctx: Any) -> list[dict[str, Any]]:
    """Structurally possible design decisions: a table whose primary key is made of references
    to two or more other tables (`link`), a table whose single-column primary key refers to
    another table's key (`one-to-one`: a subclass or a facet), and tables with the same columns
    (`parallel`). Sorted, so the same database gives the same request."""
    judgements = {r["relationship"]: r for r in ctx.outputs.get("JoinJudge", {}).get("records", [])}
    published = [r for r in ctx.outputs["JoinMeasure"]["relationships"] if unpublished_reason(r, judgements) is None]
    refs: dict[str, dict[str, tuple[str, str]]] = {}
    for r in published:
        for a, b in r["pairs"]:
            refs.setdefault(r["sourceTable"], {})[a] = (r["targetTable"], b)
    out = []
    for t in sorted(ctx.struct["tables"], key=lambda t: t["name"].lower()):
        pk, own = t["primaryKey"], refs.get(t["name"], {})
        targets = sorted({own[c][0] for c in pk if c in own})
        if len(pk) >= 2 and all(c in own for c in pk) and len(targets) >= 2:
            out.append({"kind": "link", "table": t["name"], "references": targets,
                        "other_columns": [c["name"] for c in t["columns"] if c["name"] not in pk]})
        elif len(pk) == 1 and pk[0] in own and own[pk[0]][0] != t["name"]:
            out.append({"kind": "one-to-one", "table": t["name"], "key_of": own[pk[0]][0]})
    groups: dict[tuple[str, ...], list[str]] = {}
    for t in ctx.struct["tables"]:
        groups.setdefault(tuple(sorted(c["name"].lower() for c in t["columns"])), []).append(t["name"])
    for names in sorted((sorted(n, key=str.lower) for n in groups.values() if len(n) > 1), key=lambda n: n[0].lower()):
        out.append({"kind": "parallel", "tables": names})
    return out


ROW_WORDING = re.compile(r"^\s*(a|an|each|one|every|this)\s+(single\s+)?(row|record of the table|table)\b", re.I)


def naming_issue(label: str, definition: str) -> str | None:
    """A concept's label is its skos:prefLabel and its definition its skos:definition: words for
    the thing, not a table name, and what the thing is, not what a table row records
    (docs/DECISIONS-2026-11-23.md §7, fixes 2 and 3). The concept is kept and the model is asked
    again with this issue, so that a weak name never costs the entity its references."""
    problems = []
    if "_" in label:
        problems.append(f"the label {label!r} is written as a table or column name; give a noun phrase in words")
    if ROW_WORDING.match(definition or ""):
        problems.append(f"the definition of {label!r} describes a table row; say what one {label} is "
                        f"(\"A {label} is ...\"), without listing the table's columns")
    return "; ".join(problems) or None


def _candidate_key(c: dict[str, Any]) -> str:
    return f"{c['kind']}:{c.get('table') or ','.join(c['tables'])}"


CONCEPTUAL_DECISIONS = {"link": ("relationship", "entity"), "one-to-one": ("subclass", "facet"),
                        "parallel": ("same-class", "different")}


def conceptual_model(ctx: Any) -> dict[str, Any]:
    out: dict[str, Any] = {"records": [], "rejected": [], "answers": {}, "candidates": [], "concepts": []}
    candidates = conceptual_candidates(ctx)
    out["candidates"] = candidates
    concept = {r["table"]: r["label"] for r in ctx.outputs.get("Concepts", {}).get("records", []) if r.get("table")}
    tables = {t["name"]: t for t in ctx.struct["tables"]}
    # every table is a class of the conceptual model; one that no entity concept names gets one
    # here, named after what one of its rows is (docs/DECISIONS-2026-11-23.md, S2). Parallel tables
    # are named as one class by their decision; a link table only if it is decided an entity.
    parallel = {t for c in candidates if c["kind"] == "parallel" for t in c["tables"]}
    links = {c["table"] for c in candidates if c["kind"] == "link"}
    unnamed = [{"table": n, "row": _row_meaning(ctx, n), "columns": [x["name"] for x in t["columns"]],
                "primary_key": t["primaryKey"], "link_candidate": n in links}
               for n, t in sorted(tables.items(), key=lambda kv: kv[0].lower()) if n not in concept and n not in parallel]
    if not candidates and not unnamed:
        return out
    shown = []
    for c in candidates:
        names = [c["table"]] if c.get("table") else c["tables"]
        names += c.get("references", []) + ([c["key_of"]] if c.get("key_of") else [])
        shown.append({**c, "id": _candidate_key(c), "context": [
            {"table": n, "row": _row_meaning(ctx, n), "entity": concept.get(n),
             "columns": [x["name"] for x in tables[n]["columns"]], "primary_key": tables[n]["primaryKey"]}
            for n in dict.fromkeys(names)]})
    fields = {"database_name": ctx.db_name, "candidates": shown or "(none)", "tables_without_entity": unnamed or "(none)"}
    keys = [c["id"] for c in shown] + [f"entity:{u['table']}" for u in unnamed]
    fake = {"decisions": [{"candidate": k, "decision": CONCEPTUAL_DECISIONS[k.split(":", 1)[0]][1],
                           "label": None, "inverse_label": None, "from_table": None, "to_table": None,
                           "definition": None, "reason": "fake model"} for k in keys if not k.startswith("entity:")],
            "entities": [{"table": u["table"], "label": u["table"], "definition": f"One row of {u['table']}."}
                         for u in unnamed]}
    answer = _ask(ctx, "ConceptualModel", "conceptual_model", "database", fields, fake, asked=keys)
    if answer is None:
        return out
    out["answers"]["database"] = answer
    _note_asked(out, "database", keys)
    by_key = {c["id"]: c for c in shown}
    decided: set[str] = set()
    group_concepts: list[dict[str, Any]] = []
    for d in _items(answer.get("decisions"), "database", "decisions", out):
        key, decision, reason = d.get("candidate"), _str(d.get("decision")), _str(d.get("reason"))
        c = by_key.get(key)
        if c is None or key in decided:
            out["rejected"].append({"unit": "database", "issue": f"decision for an unknown or repeated candidate {key!r}"})
            continue
        if decision not in CONCEPTUAL_DECISIONS[c["kind"]] or not reason:
            out["rejected"].append({"unit": "database", "issue": f"{key}: decision must be one of "
                                    f"{list(CONCEPTUAL_DECISIONS[c['kind']])}, with a reason"})
            continue
        label, inverse = _str(d.get("label")), _str(d.get("inverse_label"))
        record = {"kind": "table-claim", "field": "conceptual_role", "candidate": key, "decision": decision,
                  "reason": reason, "extractionMethod": "model-proposal", "producer": "ConceptualModel", "unit": "database"}
        if c["kind"] == "link" and decision == "relationship":
            source, target = _str(d.get("from_table")), _str(d.get("to_table"))
            if {source, target} != set(c["references"][:2]) or len(c["references"]) != 2 or not label or not inverse \
                    or len(label.split()) > 6 or len(inverse.split()) > 6:
                out["rejected"].append({"unit": "database", "issue": f"{key}: a link of two tables as a relationship "
                                        f"needs from_table and to_table (the two tables it references: "
                                        f"{c['references']}), a label and an inverse_label of at most six words"})
                continue
            extra = c["other_columns"]
            text = (f"Links `{source}` and `{target}`: a row states that one {concept.get(source) or source} "
                    f"*{label}* one {concept.get(target) or target} (inverse: *{inverse}*)"
                    + (f"; it also records {', '.join(f'`{x}`' for x in extra)}" if extra else "") + f". {reason}")
            record.update({"table": c["table"], "label": label, "inverseLabel": inverse,
                           "fromTable": source, "toTable": target})
            records = [record]
        elif c["kind"] == "link":
            text = (f"An entity in its own right that links {', '.join(f'`{x}`' for x in c['references'])}. {reason}")
            record["table"] = c["table"]
            records = [record]
        elif c["kind"] == "one-to-one":
            what = ("a subclass: each row is also one row of" if decision == "subclass"
                    else "a facet: each row describes one row of")
            text = f"Its key is a key of `{c['key_of']}`, so it is {what} `{c['key_of']}`. {reason}"
            record.update({"table": c["table"], "of": c["key_of"]})
            records = [record]
        else:
            if decision == "same-class" and (not label or len(label.split()) > 6):
                out["rejected"].append({"unit": "database", "issue": f"{key}: tables of one class need a label of the "
                                        f"class of at most six words"})
                continue
            members = ", ".join(f"`{x}`" for x in c["tables"])
            text = (f"One of the tables {members}, which have the same columns: "
                    + (f"their rows are of one class, *{label}*. {reason}" if decision == "same-class"
                       else f"their rows are of different classes. {reason}"))
            records = [{**record, "table": t, "members": c["tables"], "label": label or None} for t in c["tables"]]
            # the class of the parallel tables is a concept of its own, whose instances are the
            # rows of all of them (superstore: the orders of four regions are order lines)
            definition = _str(d.get("definition"))
            if decision == "same-class" and not any(t in concept for t in c["tables"]):
                if not definition:
                    out["rejected"].append({"unit": "database", "issue": f"{key}: tables of one class need a "
                                            f"definition: one sentence on what one {label} is"})
                else:
                    if issue := naming_issue(label, definition):
                        out["rejected"].append({"unit": "database", "issue": f"{key}: {issue}"})
                    group_concepts.append({"kind": "concept", "label": label, "definition": definition,
                                           "columns": [], "bindings": [], "table": None,
                                           "tables": list(c["tables"]), "extractionMethod": "model-proposal",
                                           "producer": "ConceptualModel", "unit": "database"})
        for r in records:
            out["records"].append({**r, "text": text})
        decided.add(key)
    for key in keys:
        if key not in decided and not key.startswith("entity:"):
            out["rejected"].append({"unit": "database", "issue": f"candidate {key} is not decided"})
    # the entity concept of every table without one; a link table read as a relationship needs none
    as_relationship = {r["table"] for r in out["records"] if r.get("decision") == "relationship"}
    given: dict[str, dict[str, Any]] = {}
    for e in _items(answer.get("entities"), "database", "entities", out):
        table, label, definition = e.get("table"), _str(e.get("label")), _str(e.get("definition"))
        if table not in {u["table"] for u in unnamed} or table in given:
            out["rejected"].append({"unit": "database", "issue": f"entity for an unlisted or repeated table {table!r}"})
        elif not label or len(label.split()) > 6 or not definition:
            out["rejected"].append({"unit": "database", "issue": f"entity of {table!r} needs a label of at most six "
                                                                 f"words and a one-sentence definition"})
        elif table not in as_relationship:
            if issue := naming_issue(label, definition):
                out["rejected"].append({"unit": "database", "issue": f"entity of {table!r}: {issue}"})
            given[table] = {"kind": "concept", "label": label, "definition": definition, "columns": [],
                            "bindings": [], "table": table, "extractionMethod": "model-proposal",
                            "producer": "ConceptualModel", "unit": "database"}
    for u in unnamed:
        if u["table"] not in given and u["table"] not in as_relationship:
            out["rejected"].append({"unit": "database", "issue": f"table {u['table']!r} has no entity: give the "
                                                                 f"label and definition of what one of its rows is"})
    out["concepts"] = [given[t] for t in sorted(given, key=str.lower)] + group_concepts
    return out


# --- Gaps -------------------------------------------------------------------------------

def _open_point_columns(ctx: Any, points: dict[str, list[Any]]) -> set[str]:
    """Every `table.column` an open point names, also the columns of a join and of a table
    with several dates."""
    columns: set[str] = set()
    joins = {r["id"]: r for r in ctx.outputs["JoinMeasure"]["relationships"]}
    for kind, items in points.items():
        for item in items:
            if isinstance(item, dict):
                columns |= {f"{item['table']}.{c}" for c in item.get("columns") or []}
            elif kind.startswith("joins") and item in joins:
                r = joins[item]
                columns |= {f"{t}.{c}" for pair in r["pairs"] for t, c in ((r["sourceTable"], pair[0]),
                                                                           (r["targetTable"], pair[1]))}
            else:
                columns.add(str(item))
    return columns


def open_points(ctx: Any) -> dict[str, list[Any]]:
    """Points where a wrong guess changes a query. Columns whose description is short but
    present (a name or an e-mail address) and key columns are not open points."""
    points: dict[str, list[Any]] = {"columns without any description": [],
                                    "coded or scaled values without documented meaning": [],
                                    "measurements without unit": [], "tables with several date columns": [],
                                    "joins with insufficient observations": []}
    join_columns = {(t, c) for r in ctx.outputs["JoinMeasure"]["relationships"] if not r.get("skip")
                    for pair in r["pairs"] for t, c in ((r["sourceTable"], pair[0]), (r["targetTable"], pair[1]))}
    dictionary_cols = {(r["table"], r["column"]) for r in ctx.outputs.get("Dictionaries", {}).get("records", [])
                       if r["kind"] == "dictionary-entry"}
    unit_cols = {(r["table"], r["column"]) for r in ctx.outputs.get("Dictionaries", {}).get("records", [])
                 if r["kind"] == "column-claim" and r["field"] == "unit"}
    scale_cols = {(r["table"], r["column"]) for r in ctx.outputs.get("Dictionaries", {}).get("records", [])
                  if r["kind"] == "column-claim" and r["field"] == "scale"}
    for t in ctx.struct["tables"]:
        dates = []
        for c in t["columns"]:
            key = f"{t['name']}.{c['name']}"
            src = ctx.sources["columns"].get(key)
            info = ctx.profiles.get(t["name"], {}).get("columns", {}).get(c["name"], {})
            is_key = c["name"] in t["primaryKey"] or (t["name"], c["name"]) in join_columns
            # a column documented by its value description or its codes (financial `trans.k_symbol`),
            # or a key or join column (`trans.account_id`), is not undescribed
            # an expanded name that adds a word documents the column too (financial `district.A4`,
            # "number of inhabitants")
            if (not src or not src.get("description")) and not is_key and not (src and src.get("valueDescription")) \
                    and not (src and src.get("alias")) and (t["name"], c["name"]) not in dictionary_cols:
                points["columns without any description"].append(key)
            distinct = info.get("distinctCount") or 0
            filled = (info.get("populationSize") or 0) - (info.get("nullCount") or 0)
            # a code repeats its values; all-distinct names or e-mails in a small table are not codes
            # decimals are measurements, and dates (student_club `expense.expense_date`, 17 days) are
            # dates, not codes
            low_card = (0 < distinct <= 20 and distinct < filled and not is_key and not date_like(info)
                        and c["affinity"] in ("INTEGER", "TEXT"))
            if low_card and c["affinity"] == "TEXT":  # words such as Female/Male need no code table
                values = [str(v) for v, _ in info.get("frequentValues") or []]
                low_card = any(len(v) <= 2 or not any(ch.islower() for ch in v) for v in values)
            # a column with a documented unit is a measurement with few values (financial
            # `loan.duration`, 12 to 60 months), not a code
            if low_card and (t["name"], c["name"]) not in dictionary_cols | scale_cols | unit_cols:
                points["coded or scaled values without documented meaning"].append(key)
            # a DATE column has NUMERIC affinity in SQLite; stored dates are not measurements
            if c["affinity"] in ("REAL", "NUMERIC") and (t["name"], c["name"]) not in unit_cols \
                    and not date_like(info):
                points["measurements without unit"].append(key)
            if date_like(info):
                dates.append(c["name"])
        if len(dates) > 1:
            points["tables with several date columns"].append({"table": t["name"], "columns": dates})
    for r in ctx.outputs["JoinMeasure"]["relationships"]:
        if any(a["checkResult"] == "insufficient-observations" for a in r.get("assessments", [])):
            points["joins with insufficient observations"].append(r["id"])
    return points


def gaps(ctx: Any) -> dict[str, Any]:
    out: dict[str, Any] = {"records": [], "rejected": [], "answers": {}}
    known = _columns_of(ctx)
    tables = [{"table": t["name"], "row": _row_meaning(ctx, t["name"])} for t in ctx.struct["tables"]]
    points = open_points(ctx)
    limit = 120
    passages = _passages_by_id(ctx)

    def documentation(shown: dict[str, list[Any]]) -> list[dict[str, str]] | str:
        """The documentation of every column an open point names, so that a question it already
        answers is not asked (video_games `num_sales`: "games sold = num_sales * 100000")."""
        cols = sorted(_open_point_columns(ctx, {k: [x for x in v if not str(x).startswith("... and ")]
                                                for k, v in shown.items()}), key=str.lower)
        docs = []
        for key in cols:
            table, column = key.split(".", 1)
            src = ctx.sources["columns"].get(key) or {}
            info = ctx.profiles.get(table, {}).get("columns", {}).get(column, {})
            entry: dict[str, Any] = {"column": key}
            if src.get("passage") in passages:
                entry["passage"] = _short(passages[src["passage"]]["text"], 600)
            frequent = [_short(v, 40) for v, _ in (info.get("frequentValues") or [])[:5]]
            if frequent:   # what is stored decides whether a question is needed at all
                entry["frequent_values"] = frequent
            if len(entry) > 1:
                docs.append(entry)
        return docs or "(none)"
    while True:
        shown = {k: (v[:limit] + [f"... and {len(v) - limit} more"] if len(v) > limit else v) for k, v in points.items()}
        fields = {"database_name": ctx.db_name, "open_points": shown, "tables": tables,
                  "column_documentation": documentation(shown)}
        if _size(fields) <= _room(ctx) or limit <= 10:
            break
        limit //= 2
    asked_gaps = [f"limit:{limit}", *sorted(t["table"] for t in tables)]
    answer = _ask(ctx, "Gaps", "gaps", "database", fields, {"gaps": []}, asked=asked_gaps)
    if answer is None:
        return out
    out["answers"]["database"] = answer
    _note_asked(out, "database", asked_gaps)
    open_columns = _open_point_columns(ctx, points)
    asked: set[str] = set()
    for g in _items(answer.get("gaps"), "database", "gaps", out):
        affected = [x for x in g.get("affected") or [] if x in known]
        if not affected or not g.get("question"):
            out["rejected"].append({"unit": "database", "issue": f"gap {g.get('label')!r} names no existing column "
                                                               f"or has no question"})
            continue
        # a question is about the open points only: financial's `trans.k_symbol` has documented
        # codes, so "what do its values represent?" is answered in the bundle
        if not set(affected) <= open_columns:
            out["rejected"].append({"unit": "database", "issue": f"gap {g.get('label')!r} names columns that are "
                                                               f"no open point: "
                                                               f"{', '.join(sorted(set(affected) - open_columns))}"})
            continue
        if asked & set(affected):  # one open question per column
            out["rejected"].append({"unit": "database", "issue": f"gap {g.get('label')!r} repeats a column "
                                                               f"that already has a question"})
            continue
        asked |= set(affected)
        out["records"].append({"kind": "gap", "label": str(g.get("label") or g["question"]).strip(),
                               "question": str(g["question"]).strip(), "affected": affected,
                               "why": str(g.get("why_it_matters") or "").strip(), "extractionMethod": "model-proposal",
                               "producer": "Gaps", "unit": "database"})
    return out


# --- Formulas ---------------------------------------------------------------------------

def formulas(ctx: Any) -> dict[str, Any]:
    out: dict[str, Any] = {"records": [], "rejected": [], "answers": {}}
    run = TimedQuery(ctx.conn, ctx.cfg.limits.query_seconds)
    passages = _passages_by_id(ctx)
    tables = {t["name"]: t for t in ctx.struct["tables"]}
    for key, src in ctx.sources["columns"].items():
        if not src.get("formulaHint") or not src.get("passage"):
            continue
        table = tables[src["table"]]
        linked = {table["name"]} | {fk["targetTable"] for fk in table["foreignKeys"]} | \
                 {t["name"] for t in ctx.struct["tables"] if any(fk["targetTable"] == table["name"] for fk in t["foreignKeys"])}
        allowed = {f"{tn}.{c['name']}" for tn in linked if tn in tables for c in tables[tn]["columns"]}
        def stored(col: str) -> str | None:
            info = ctx.profiles.get(col.split(".", 1)[0], {}).get("columns", {}).get(col.split(".", 1)[1], {})
            return info.get("storedAs") or (f"date text {info['format']}" if info.get("format") else info.get("temporalType"))

        columns = [{"column": col, "type": next(c["sqlType"] for c in tables[col.split(".", 1)[0]]["columns"]
                                                if c["name"] == col.split(".", 1)[1]),
                    "description": _description_with_status(ctx, *col.split(".", 1)),
                    "stored": stored(col)} for col in sorted(allowed)]
        passage = passages[src["passage"]]
        codes = {}
        for r in ctx.outputs.get("Dictionaries", {}).get("records", []):
            col = f"{r['table']}.{r['column']}"
            if r["kind"] == "dictionary-entry" and col in allowed:
                codes.setdefault(col, []).append([r["code"], r["meaning"]])
        fields = {"passage_id": passage["id"], "table_name": src["table"], "column_name": src["column"],
                  "passage_text": passage["text"], "columns": columns, "codes": codes, "operators": OPERATORS}
        def numeric_ok(column: str) -> bool:
            """Numeric affinity, or text measured as numbers (e.g. '1,234.50')."""
            t, c = column.split(".", 1)
            affinity = next(x["affinity"] for x in tables[t]["columns"] if x["name"] == c)
            stored = (ctx.profiles.get(t, {}).get("columns", {}).get(c, {}) or {}).get("storedAs") or ""
            return affinity in ("INTEGER", "REAL", "NUMERIC") or "number stored as text" in stored

        def value_ok(column: str, comparison: str, value: str) -> str | None:
            """A condition compares with a literal: a number for numeric columns, a stored value for equality."""
            t, c = column.split(".", 1)
            affinity = next(x["affinity"] for x in tables[t]["columns"] if x["name"] == c)
            if affinity in ("INTEGER", "REAL", "NUMERIC") and comparison not in ("from", "to"):
                try:
                    float(value)
                except ValueError:
                    return "not a number"
            if comparison in ("=", "!="):
                try:
                    found = run(f"SELECT 1 FROM {quote_ident(t)} WHERE {active().cast_text(quote_ident(c))} = ? LIMIT 1",
                                (value,))
                except QueryTimeout:
                    return None
                if not found:
                    return "not stored in the column"
            return None

        answer = _ask(ctx, "Formulas", "formulas", key, fields, {"rules": [], "note": "fake model"}, asked=[key])
        if answer is None:
            continue
        out["answers"][key] = answer
        _note_asked(out, key, [key])
        for rule in _items(answer.get("rules"), key, "rules", out):
            problem = _rule_problem(rule, allowed, passage["text"], set(codes), value_ok, numeric_ok,
                                    f"{src['table']}.{src['column']}", codes)
            if problem:
                out["rejected"].append({"unit": key, "issue": f"rule {rule.get('label')!r}: {problem}"})
                continue
            operands = [{"position": int(o["position"]), "role": _str(o["role"]), "column": o["column"],
                         "convertedByCodes": o.get("converted_by_codes") is True}
                        for o in sorted(rule.get("operands") or [], key=lambda o: int(o["position"]))]
            group_by = [g for g in rule.get("group_by") or [] if g in allowed]
            bounds = [{"label": _str(b.get("label")) or None, "comparison": b["comparison"],
                       "value": str(b["value"]).strip(), "inclusive": b.get("inclusive")}
                      for b in rule.get("bounds") or []]
            conditions = [{"column": c["column"], "comparison": c["comparison"], "value": str(c["value"]).strip()}
                          for c in rule.get("conditions") or []]
            unresolved = [_str(u) for u in rule.get("unresolved_conditions") or [] if _str(u)]
            # a documented-only rule binds no operands; it belongs to the column its passage documents
            # in an order that does not depend on case: PostgreSQL folds `MSRP` to `msrp`
            used = sorted({o["column"] for o in operands} | {c["column"] for c in conditions} | set(group_by),
                          key=lambda c: (c.lower(), c))
            out["records"].append({"kind": "rule", "label": _str(rule.get("label")) or _str(rule["formula"]),
                                   "operator": _str(rule["operator"]), "formula": _str(rule["formula"]),
                                   "columns": used or [f"{src['table']}.{src['column']}"],
                                   "operands": operands, "groupBy": group_by,
                                   "bounds": bounds, "conditions": conditions, "unresolvedConditions": unresolved,
                                   "unitText": _str(rule.get("unit")) or None,
                                   "missingValues": _str(rule.get("missing_values")) or None,
                                   "quote": rule["quote"], "passage": passage["id"],
                                   "passageColumn": f"{src['table']}.{src['column']}",
                                   "extractionMethod": "model-extraction", "quoteIntegrity": "passed",
                                   "producer": "Formulas", "unit": key})
    return out


def _row_formula_problem(formula: str, operands: list[dict[str, Any]]) -> str | None:
    """A row operator applies one operation to its columns as stored. Without the operand
    names, the right-hand side may hold only that one operation sign: a number such as the
    1 in "sales / (1 - discount)" or a second operation means the structure would compute
    something else."""
    rest = formula.rsplit("=", 1)[-1]
    names = sorted({n for o in operands if isinstance(o.get("column"), str)
                    for n in (o["column"], o["column"].split(".", 1)[-1])}, key=len, reverse=True)
    for name in names:
        rest = re.sub(re.escape(name), " ", rest, flags=re.I)
    signs = set(re.findall(r"[+*/×÷]|(?<![A-Za-z])-|-(?![A-Za-z])|\bx\b", rest))
    if re.search(r"\d", rest) or len(signs) > 1:
        return ("a row operator applies one operation to stored columns; this formula has constants or "
                "several operations, so use row-expression")
    return None


NUMERIC_OPERATORS = {"sum", "average", "weighted-average", "ratio-of-sums"}  # besides row arithmetic


def _defines(formula: str, column: str) -> bool:
    """The left-hand side of "x = ..." names `column`; spelling may differ in case, separators
    and a final letter ("pct_international_student = ..." for pct_international_students). A
    left-hand side that only contains the name defines something else: "total price = Amount x
    Price" defines the total price, with `Price` as an operand (debit_card_specializing)."""
    if "=" not in formula:
        return False
    norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())  # noqa: E731
    left, name = norm(formula.split("=", 1)[0]), norm(column.split(".", 1)[-1])
    return len(name) >= 4 and bool(left) and (left == name or left[:-1] == name or left == name[:-1])


def _rule_problem(rule: dict[str, Any], allowed: set[str], passage_text: str, coded: set[str],
                  value_ok: Any = lambda column, comparison, value: None,
                  numeric_ok: Any = lambda column: True, defined: str | None = None,
                  code_values: dict[str, list[Any]] | None = None) -> str | None:
    """Structure must match the kind of computation (prompts/formulas.md)."""
    from decimal import Decimal, InvalidOperation
    operator = _str(rule.get("operator"))
    if not operator or not _str(rule.get("formula")):
        return "operator or formula missing"
    kind = OPERATOR_KIND.get(operator)
    if kind is None:
        return f"operator {operator!r} is not in the operator list"
    if not _quote_ok(rule.get("quote"), passage_text):
        return "quote not verbatim in the passage"
    operands = rule.get("operands") or []
    group_by = rule.get("group_by") or []
    if not isinstance(operands, list) or not all(isinstance(o, dict) for o in operands) or \
            not isinstance(group_by, list):
        return "operands and group_by must be lists"
    if kind == "documented only":
        if operands or group_by or rule.get("bounds"):
            return "a documented-only rule has no operands, grouping or bounds"
        return _rule_tail_problem(rule, allowed, value_ok)
    if not operands:
        return "operands must be a non-empty list of objects"
    if kind == "row expression":
        # a documented formula with numbers or several operations over one row's columns; the
        # executor must read it as columns, numbers and signs (pipeline/execute.py)
        from pipeline.execute import NotExecutable, expression_tokens
        if group_by:
            return "a row-expression combines columns of one row and has no grouping"
        if not all(isinstance(o.get("column"), str) and o["column"] in allowed for o in operands):
            return "every operand of a row-expression must be a listed column"
        try:
            tokens = expression_tokens(rule["formula"], [{"column": o["column"]} for o in operands])
        except NotExecutable as exc:
            return (f"a row-expression must write its right-hand side with the operand columns' names, numbers "
                    f"and + - * / ( ) only: {exc}; otherwise use documented-only with no operands")
        numbers = [v for t, v in tokens if t == "number"]
        if any(n not in passage_text for n in numbers):
            return "a number of the row-expression does not occur in the passage"
    if kind == "row arithmetic" and (len(operands) < 2 or group_by):
        return "row arithmetic needs at least two operands of the same row and no grouping"
    if operator in ("row-difference", "row-quotient") and len(operands) != 2:
        return f"{operator} has exactly two operands; a longer formula is a row-expression"
    if kind == "row arithmetic" and (problem := _row_formula_problem(rule["formula"], operands)):
        return problem
    if kind == "threshold" and (len(operands) != 1 or not rule.get("bounds") or group_by):
        return ("a threshold compares one operand with bounds and has no grouping; if the passage gives no "
                "numeric bound, use documented-only with no operands")
    if kind == "code conversion" and (len(operands) != 1 or operands[0].get("column") not in coded):
        return "a code conversion reads one column that has documented codes"
    if operator == "weighted-average" and (len(operands) < 2 or not any("weight" in _str(o.get("role")).lower()
                                                                          for o in operands)):
        return "a weighted-average needs a value operand and an operand with the role 'weight'"
    if operator == "ratio-of-sums" and len(operands) < 2:
        return "a ratio-of-sums needs a numerator and a denominator operand"
    for g in group_by:
        if g not in allowed:
            return f"group_by column {g!r} is not one of the given columns"
    if kind == "threshold" and code_values and rule.get("bounds"):
        # bounds that are exactly the column's documented codes (an age band coded 1, 18, 25, ...)
        # repeat the code table; reading them as ranges of real values would be wrong
        stored = {str(c[0]).strip() for c in code_values.get(operands[0].get("column"), [])}
        bound_values = {str(b.get("value")).strip() for b in rule["bounds"] if isinstance(b, dict)}
        if stored and bound_values and bound_values <= stored:
            return ("every bound is a documented code of this column; the code entries already cover it, so "
                    "return no rule for a passage that only defines codes")
    if defined and _defines(rule["formula"], defined) and any(o.get("column") == defined for o in operands):
        return (f"the formula defines {defined}, so it is the result, not an operand; if the other inputs are "
                f"not stored columns, use documented-only with no operands")
    for o in operands:
        if o.get("converted_by_codes") is True and o.get("column") not in coded:
            return f"operand {o.get('column')!r} is converted by codes, but the column has no documented codes"
        # arithmetic on text gives wrong numbers in SQL (e.g. two address lines joined with +)
        if (kind in ("row arithmetic", "row expression") or operator in NUMERIC_OPERATORS) \
                and o.get("converted_by_codes") is not True \
                and o.get("column") in allowed and not numeric_ok(o["column"]):
            return (f"operand {o['column']!r} does not store numbers; {operator} computes with numbers, so a text "
                    f"combination such as joined address lines needs documented-only with no operands")
    positions = []
    for o in operands:
        if o.get("column") not in allowed:
            return f"operand column {o.get('column')!r} is not one of the given columns"
        if not _str(o.get("role")):
            return "an operand has no role"
        if _str(o.get("role")).lower().startswith("result"):
            return ("an operand has the role 'result': a computed quantity without its own column belongs "
                    "in the label, not bound to a column")
        try:
            positions.append(int(o.get("position")))
        except (TypeError, ValueError):
            return "an operand position is not an integer"
    if sorted(positions) != list(range(1, len(positions) + 1)):
        return "operand positions must be 1, 2, ... without gaps"
    bounds = rule.get("bounds") or []
    if not isinstance(bounds, list) or not all(isinstance(b, dict) for b in bounds):
        return "bounds must be a list of objects"
    for b in bounds:
        if b.get("comparison") not in ("<", "<=", ">", ">=", "=", "from", "to"):
            return f"bound comparison {b.get('comparison')!r} is not allowed"
        try:
            Decimal(str(b.get("value")).strip())
        except (InvalidOperation, ValueError):
            return f"bound value {b.get('value')!r} is not a number"
        if b.get("inclusive") not in (True, False, None):
            return "bound inclusive must be true, false or null"
    return _rule_tail_problem(rule, allowed, value_ok)


def _rule_tail_problem(rule: dict[str, Any], allowed: set[str], value_ok: Any) -> str | None:
    """Checks every rule kind shares: conditions, unresolved conditions, unit and missing values."""
    conditions = rule.get("conditions") or []
    if not isinstance(conditions, list) or not all(isinstance(c, dict) for c in conditions):
        return "conditions must be a list of objects"
    for c in conditions:
        if c.get("column") not in allowed:
            return f"condition column {c.get('column')!r} is not one of the given columns"
        if c.get("comparison") not in ("<", "<=", ">", ">=", "=", "!=", "from", "to"):
            return f"condition comparison {c.get('comparison')!r} is not allowed"
        if not str(c.get("value") if c.get("value") is not None else "").strip():
            return "a condition has no value"
        problem = value_ok(c["column"], c["comparison"], str(c["value"]).strip())
        if problem:
            return f"condition value {c['value']!r} for {c['column']}: {problem}; a symbolic value belongs under unresolved_conditions"
    unresolved = rule.get("unresolved_conditions") or []
    if not isinstance(unresolved, list) or not all(isinstance(u, str) for u in unresolved):
        return "unresolved_conditions must be a list of strings"
    for field in ("unit", "missing_values"):
        if rule.get(field) is not None and not isinstance(rule.get(field), str):
            return f"{field} must be text or null"
    return None


# --- Measures ---------------------------------------------------------------------------

AGGREGATIONS = {"additive", "semi-additive", "non-additive"}
# share of tested rows or pairs from which a data check counts as passed, and below which it
# counts as failed; in between it is reported with its share and stays a candidate
CHECK_PASS, CHECK_FAIL = 0.98, 0.5


def aggregation_check(run: Any, table: str, column: str, claim: dict[str, Any],
                      tie_break: list[str] | tuple[str, ...] = ()) -> dict[str, Any]:
    """Tests the testable part of an aggregation claim on the whole table with one SQL query:
    a ratio against its numerator and denominator, a rank for uniqueness within its group, a
    running total for not decreasing along its order, and a semi-additive state for one row per
    entity and point. An additive claim has no such test. Returns the result with population,
    holding and violating counts, the query and what it tests. `tie_break` (the table's primary
    key) orders the rows of one point of the running total, which the order column alone leaves
    open: without it, each engine pairs the transactions of one day differently."""
    q, t, x = quote_ident, quote_ident(table), quote_ident(column)
    ratio, rank = claim.get("ratioOf"), claim.get("rankWithin")
    over, per = claim.get("over"), claim.get("per") or []
    if ratio:
        n, d = q(ratio[0]), q(ratio[1])
        tol = f"0.001 * {active().greatest('1', f'ABS({x})')}"
        fits = lambda factor: f"ABS({x} - {factor} * {active().cast_real(n)} / {d}) <= {tol}"  # noqa: E731
        # each scale is counted on its own; rows with a zero numerator fit both and decide nothing
        sql = (f"SELECT COUNT(*), COALESCE(SUM(CASE WHEN {fits(1)} THEN 1 ELSE 0 END), 0), "
               f"COALESCE(SUM(CASE WHEN {fits(100)} THEN 1 ELSE 0 END), 0), "
               f"COALESCE(SUM(CASE WHEN {n} <> 0 THEN 1 ELSE 0 END), 0) FROM {t} "
               f"WHERE {x} IS NOT NULL AND {n} IS NOT NULL AND {d} IS NOT NULL AND {d} <> 0")
        try:
            total, one, hundred, deciding = run(sql)[0]
        except QueryTimeout:
            return {"result": "not-possible", "reason": "the check timed out", "sqlQuery": sql}
        if not total or not deciding:
            return {"result": "not-possible", "reason": "no row with a non-zero numerator to test", "sqlQuery": sql}
        # a scale is confirmed only if every tested row fits it: a single row stored as a
        # percentage among fractions makes one group formula wrong for that row
        uniform = [f for f, k in ((1, one), (100, hundred)) if k == total]
        scale, holding = (uniform[0], total) if len(uniform) == 1 else (None, max(one, hundred))
        share = holding / total
        result = "passed" if scale else "failed" if share < CHECK_FAIL else "not-possible"
        what = (f"Rows where `{column}` equals {'100 * ' if scale == 100 else ''}`{ratio[0]}` / `{ratio[1]}` within 0.1% "
                f"relative ({one} rows fit the plain quotient, {hundred} the quotient times 100); rows with a NULL or "
                f"zero denominator are not tested.")
        out = {"result": result, "populationSize": total, "validValueCount": holding,
               "invalidValueCount": total - holding, "sqlQuery": sql, "description": what}
        if scale:
            out["scale"] = scale
        return out
    elif rank:
        g = ", ".join(q(c) for c in rank)
        sql = (f"WITH r AS (SELECT {x} AS v, COUNT(*) OVER (PARTITION BY {g}, {x}) AS c FROM {t} WHERE {x} IS NOT NULL) "
               f"SELECT COUNT(*), COALESCE(SUM(CASE WHEN c = 1 AND v >= 1 AND v = {active().cast_integer('v')} THEN 1 ELSE 0 END), 0) FROM r")
        what = f"Rows whose `{column}` is a whole number from 1 that no other row of the same {', '.join(f'`{c}`' for c in rank)} holds."
    elif claim["aggregation"] == "semi-additive" and over and claim.get("cumulative"):
        part = f"PARTITION BY {', '.join(q(c) for c in per)} " if per else ""
        ties = [c for c in tie_break if c != over] or [column]
        order = ", ".join(q(c) for c in [over, *ties])
        sql = (f"WITH s AS (SELECT {x} AS v, LAG({x}) OVER ({part}ORDER BY {order}) AS prev FROM {t} "
               f"WHERE {x} IS NOT NULL AND {q(over)} IS NOT NULL) "
               f"SELECT COUNT(prev), COALESCE(SUM(CASE WHEN v >= prev THEN 1 ELSE 0 END), 0) FROM s")
        what = (f"Consecutive pairs along `{over}`" + (f" within each {', '.join(f'`{c}`' for c in per)}" if per else "")
                + f" (rows of one `{over}` in {', '.join(f'`{c}`' for c in ties)} order)"
                + f" in which `{column}` does not decrease.")
    elif claim["aggregation"] == "semi-additive" and over and per:
        keys = ", ".join(q(c) for c in [*per, over])
        sql = (f"WITH k AS (SELECT COUNT(*) OVER (PARTITION BY {keys}) AS c FROM {t} WHERE {x} IS NOT NULL) "
               f"SELECT COUNT(*), COALESCE(SUM(CASE WHEN c = 1 THEN 1 ELSE 0 END), 0) FROM k")
        what = f"Rows that are the only row for their {', '.join(f'`{c}`' for c in [*per, over])}: one state per entity and point."
    else:
        return {"result": "not-possible", "reason": "the claim has no part that a query on this table can test"}
    try:
        total, holding = run(sql)[0]
    except QueryTimeout:
        return {"result": "not-possible", "reason": "the check timed out", "sqlQuery": sql}
    if not total:
        return {"result": "not-possible", "reason": "no rows to test", "sqlQuery": sql}
    share = holding / total
    result = "passed" if share >= CHECK_PASS else "failed" if share < CHECK_FAIL else "not-possible"
    return {"result": result, "populationSize": total, "validValueCount": holding,
            "invalidValueCount": total - holding, "sqlQuery": sql, "description": what}


_TIME_NAME = re.compile(r"(?:^|_|(?<=[a-z]))(year|date|month|season|week|day|quarter|period|round)(?:$|_|s$)", re.I)


def _entity_time_key(ctx: Any, run: Any, t: dict[str, Any], keys: set[str]) -> str | None:
    """If the table holds one row per entity and point in time, e.g. one row per `university_id`
    and `year`, the measured statement for the model; its amounts may be states of the entity at
    that time. Entity: a key or reference column; time: a column with a date format, a time-like
    name or whole numbers between 1800 and 2200. Measured with one GROUP BY each."""
    prof = ctx.profiles.get(t["name"], {})
    rows = prof.get("rowCount") or 0
    times = []
    for c in t["columns"]:
        info = prof.get("columns", {}).get(c["name"], {})
        year_like = (c["affinity"] == "INTEGER" and isinstance(info.get("minValue"), (int, float))
                     and isinstance(info.get("maxValue"), (int, float)) and 1800 <= info["minValue"] <= info["maxValue"] <= 2200)
        if date_like(info) or _TIME_NAME.search(c["name"]) or year_like:
            times.append(c["name"])
    for entity in sorted(keys):
        for time in times:
            if time == entity or rows < 2:
                continue
            try:
                grouped = active().derived(f"SELECT 1 FROM {quote_ident(t['name'])} "
                                           f"GROUP BY {quote_ident(entity)}, {quote_ident(time)}")
                groups, entities = run(f"SELECT (SELECT COUNT(*) FROM {grouped}), "
                                       f"COUNT(DISTINCT {quote_ident(entity)}) FROM {quote_ident(t['name'])}")[0]
            except QueryTimeout:
                continue
            if groups == rows and entities < rows:
                return (f"measured: each of the {rows} rows is the only row for its `{entity}` and `{time}`, "
                        f"and {entities} `{entity}` values repeat over `{time}`")
    return None


_UNIT_NAME = re.compile(r"(^|[_\s])(unit|units|uom)$|[a-z](Unit|Units)$|^unit_of", re.I)


def unit_columns_of(ctx: Any, t: dict[str, Any], keys: set[str]) -> list[tuple[str, int]]:
    """Text columns that store a unit per row (`unit`, `yield_unit`, not `Unit Price`), with their
    number of distinct values; only those with more than one value."""
    prof = ctx.profiles.get(t["name"], {}).get("columns", {})
    return [(c["name"], prof.get(c["name"], {}).get("distinctCount") or 0) for c in t["columns"]
            if c["affinity"] == "TEXT" and c["name"] not in keys and _UNIT_NAME.search(c["name"])
            and (prof.get(c["name"], {}).get("distinctCount") or 0) > 1]


def aggregation_text(claim: dict[str, Any], reason: str) -> str:
    """The readable statement of an aggregation claim; Validate checks the structured fields
    against it, so both must be built from the same claim."""
    # It describes what a SUM would add up and leaves the choice to the question: it never picks a
    # point in time, a deduplication or a replacement operator.
    agg = claim["aggregation"]
    text = f"Aggregation: {agg}"
    if agg == "additive":
        text += "; a SUM adds up the same quantity across rows that measure the same thing in the same unit"
        if claim.get("unitSelector"):
            u = claim["unitSelector"]
            text += (f"; its unit is given per row in `{u}`, so numbers stored in different units are not summed "
                     f"as they are, but can be after a documented conversion to one unit")
        text += "."
    elif agg == "semi-additive":
        over, per = claim["over"], claim.get("per") or []
        entity = f" per {', '.join(f'`{c}`' for c in per)}" if per else ""
        text += (f" over `{over}`{entity}" + ("; a running total" if claim.get("cumulative") else "")
                 + f": each row holds the value at one `{over}`, so a SUM over several `{over}` values adds the "
                   f"same {'entity' if per else 'quantity'} more than once; which `{over}` a question means is "
                   f"not stated here.")
    else:
        text += "; a SUM over rows adds no meaningful quantity"
        if claim.get("rankWithin"):
            text += f"; a rank within {', '.join(f'`{c}`' for c in claim['rankWithin'])}"
        if claim.get("ratioOf"):
            num, den = claim["ratioOf"]
            scale = claim.get("ratioScale")
            text += f"; the ratio `{num}` / `{den}` of the same row"
            if scale:
                factor = "100 * " if scale == 100 else ""
                text += f"; the ratio of a group of rows is {factor}SUM(`{num}`) / SUM(`{den}`)"
            else:
                text += " (its scale is not confirmed by the data)"
        text += "."
    if reason:
        text += f" {reason.rstrip('.')}."
    return text


def measures(ctx: Any) -> dict[str, Any]:
    """How the numeric columns of each table aggregate. The model proposes; the testable part of
    each proposal is checked on the data (aggregation_check). One request per table."""
    out: dict[str, Any] = {"records": [], "rejected": [], "answers": {}}
    lim = ctx.cfg.limits
    run = TimedQuery(ctx.conn, lim.query_seconds)
    passages = _passages_by_id(ctx)
    keys: dict[str, set[str]] = {}
    for t in ctx.struct["tables"]:
        keys[t["name"]] = set(t["primaryKey"]) | {c for fk in t["foreignKeys"] for c in fk["sourceColumns"]}
    for r in ctx.outputs["JoinMeasure"]["relationships"]:
        if not r.get("skip"):
            keys.setdefault(r["sourceTable"], set()).update(a for a, _ in r["pairs"])
            keys.setdefault(r["targetTable"], set()).update(b for _, b in r["pairs"])
    documented: dict[tuple[str, str], list[str]] = {}
    for r in ctx.outputs.get("Dictionaries", {}).get("records", []):
        if r["kind"] == "column-claim" and r["field"] in ("unit", "scale"):
            documented.setdefault((r["table"], r["column"]), []).append(r["text"])
    unit_columns = {t["name"]: unit_columns_of(ctx, t, keys.get(t["name"], set())) for t in ctx.struct["tables"]}
    pending: list[tuple[str, dict[str, Any], list[dict[str, Any]]]] = []
    for t in ctx.struct["tables"]:
        name, prof = t["name"], ctx.profiles.get(t["name"], {})
        candidates = []
        for c in t["columns"]:
            info = prof.get("columns", {}).get(c["name"], {})
            if c["affinity"] not in ("INTEGER", "REAL", "NUMERIC") or c["name"] in keys.get(name, set()) \
                    or date_like(info) or not info or info.get("inconclusive"):
                continue
            candidates.append({"column": c["name"], "declared_type": c["sqlType"] or "(none)",
                               "description": _short(_description_with_status(ctx, name, c["name"]), 240),
                               "documented": documented.get((name, c["name"]), []),
                               "profile": {k: info.get(k) for k in ("populationSize", "nullCount", "distinctCount",
                                                                    "minValue", "maxValue")},
                               "frequent_values": [[_short(v, lim.value_chars), n]
                                                   for v, n in (info.get("frequentValues") or [])[:5]]})
        if not candidates:
            continue
        table = {"table": name, "row": _row_meaning(ctx, name), "primary_key": t["primaryKey"],
                 "one_row_per": _entity_time_key(ctx, run, t, keys.get(name, set())),
                 "unit_columns": [{"column": u, "distinct_values": n} for u, n in unit_columns.get(name, [])],
                 "references": sorted({f"{name}.{a} -> {r['targetTable']}" for r in ctx.outputs["JoinMeasure"]["relationships"]
                                       if not r.get("skip") and r["sourceTable"] == name for a, _ in r["pairs"]}),
                 "columns": [f"{c['name']} {c['sqlType'] or ''}".strip() for c in t["columns"]]}
        groups = []
        for g in _chunks(candidates, _size, _room(ctx) // 2):
            groups += [g[i:i + lim.measure_columns_per_call] for i in range(0, len(g), lim.measure_columns_per_call)]
        pending += [(name if len(groups) == 1 else f"{name}#{i}", table, g) for i, g in enumerate(groups, start=1)]
    while pending:
        unit, table, group = pending.pop(0)
        name = table["table"]
        columns = {c["name"] for t in ctx.struct["tables"] if t["name"] == name for c in t["columns"]}
        fields = {"database_name": ctx.db_name, "table_name": name, "table": table, "columns": group}
        fake = {"table": name, "columns": [{"column": c["column"], "kind": "other", "aggregation": None, "over": None,
                                            "per": [], "cumulative": None, "rank_within": [], "ratio_of": None,
                                            "reason": "fake model", "passage_id": None, "quote": None} for c in group]}
        answer = _ask(ctx, "Measures", "measures", unit, fields, fake, asked=[c["column"] for c in group], table=name)
        if answer is None:
            cut = any(e.get("truncated") for e in ctx.llm_errors if e["state"] == "Measures" and e["unit"] == unit)
            if cut and len(group) > 1:
                half = len(group) // 2
                pending[0:0] = [(f"{unit}a", table, group[:half]), (f"{unit}b", table, group[half:])]
            continue
        out["answers"][unit] = answer
        _note_asked(out, unit, [c["column"] for c in group])
        asked = {c["column"] for c in group}
        given: dict[str, dict[str, Any]] = {}
        for item in _items(answer.get("columns"), unit, "columns", out):
            if item.get("column") in asked and item["column"] not in given:
                given[item["column"]] = item
        for column in sorted(asked - given.keys()):
            out["rejected"].append({"unit": unit, "issue": f"no object for column {column!r}; give one per listed column"})
        for column, item in given.items():
            if item.get("kind") not in ("measure", "dimension", "other"):
                out["rejected"].append({"unit": unit, "issue": f"{column}: kind must be measure, dimension or other"})
                continue
            if item["kind"] != "measure":
                continue
            agg = item.get("aggregation")
            if agg not in AGGREGATIONS:
                out["rejected"].append({"unit": unit, "issue": f"{column}: a measure needs aggregation additive, "
                                                               f"semi-additive or non-additive"})
                continue
            per = [c for c in item.get("per") or [] if isinstance(c, str)]
            rank = [c for c in item.get("rank_within") or [] if isinstance(c, str)]
            over = item.get("over") if isinstance(item.get("over"), str) else None
            ratio = item.get("ratio_of") if isinstance(item.get("ratio_of"), dict) else None
            ratio_cols = [ratio.get("numerator"), ratio.get("denominator")] if ratio else []
            unknown = [c for c in [*per, *rank, *([over] if over else []), *ratio_cols] if c not in columns]
            if unknown or column in [*per, *rank, *ratio_cols]:
                out["rejected"].append({"unit": unit, "issue": f"{column}: over, per, rank_within and ratio_of must name "
                                                               f"other columns of {name}; not usable: {unknown or column}"})
                continue
            if agg == "semi-additive" and not over:
                out["rejected"].append({"unit": unit, "issue": f"{column}: a semi-additive measure needs `over`"})
                continue
            reason = _str(item.get("reason"))
            unit_column = item.get("unit_column") if isinstance(item.get("unit_column"), str) else None
            if unit_column and unit_column not in {u for u, _ in unit_columns.get(name, [])}:
                out["rejected"].append({"unit": unit, "issue": f"{column}: unit_column must be one of the listed "
                                                               f"unit_columns of {name}, not {unit_column!r}"})
                continue
            claim: dict[str, Any] = {"aggregation": agg, "over": over if agg == "semi-additive" else None,
                                     "per": per if agg == "semi-additive" else [],
                                     "cumulative": bool(item.get("cumulative")) if agg == "semi-additive" else None,
                                     "rankWithin": rank if agg == "non-additive" else [],
                                     "ratioOf": ratio_cols if agg == "non-additive" and len(ratio_cols) == 2 else None,
                                     "unitSelector": unit_column if agg == "additive" else None}
            check = aggregation_check(run, name, column, claim, table["primary_key"])
            refuted = None
            if check["result"] == "failed":
                # the data contradict the tested part, not the whole statement: that part is left out
                if claim["ratioOf"]:
                    refuted, claim["ratioOf"] = f"the ratio `{ratio_cols[0]}` / `{ratio_cols[1]}`", None
                elif claim["rankWithin"]:
                    refuted, claim["rankWithin"] = f"the rank within {', '.join(f'`{c}`' for c in rank)}", []
                elif claim.get("cumulative"):
                    refuted, claim["cumulative"] = "the running total", False
            if check.get("scale"):
                claim["ratioScale"] = check["scale"]
            record = {"kind": "column-claim", "table": name, "column": column, "field": "aggregation",
                      "text": aggregation_text(claim, reason),
                      **claim, "extractionMethod": "model-proposal", "dataCrossCheck": check["result"],
                      "crossCheck": check, "producer": "Measures", "unit": unit}
            others = [(u, n) for u, n in unit_columns.get(name, []) if u != column]
            if agg == "additive" and not claim.get("unitSelector") and others:
                # a unit stored per row may or may not belong to this column: the condition stays open
                record["dataNote"] = ("Not resolved: the table stores a unit per row in "
                                      + ", ".join(f"`{u}` ({n} distinct values)" for u, n in others)
                                      + f"; whether it applies to `{column}`, and so whether its rows share a unit, "
                                        f"is not stated.")
            if refuted:
                record["dataNote"] = (f"The data contradict {refuted} ({check['validValueCount']} of "
                                      f"{check['populationSize']} tested hold); it is left out.")
            elif check["result"] == "not-possible" and "populationSize" in check:
                record["dataNote"] = (f"The data check holds for {check['validValueCount']} of {check['populationSize']} "
                                      f"tested; too few to confirm, too many to reject.")
            pid, quote = item.get("passage_id"), item.get("quote")
            if pid or quote:
                if pid in passages and _quote_ok(quote, passages[pid]["text"]):
                    record.update({"passage": pid, "quote": quote, "quoteIntegrity": "passed",
                                   "extractionMethod": "model-extraction"})
                else:
                    out["rejected"].append({"unit": unit, "issue": f"{column}: quote not verbatim in {pid!r}"})
                    continue
            out["records"].append(record)
            hypothesis = unit_hypothesis(item, documented.get((name, column)), info_of(ctx, name, column), name, column, unit)
            if hypothesis:
                out["records"].append(hypothesis)
    return out


def info_of(ctx: Any, table: str, column: str) -> dict[str, Any]:
    return ctx.profiles.get(table, {}).get("columns", {}).get(column, {})


# words that name a kind of quantity, not a unit (a monetary amount without its currency)
GENERIC_UNITS = {"currency", "money", "monetary", "monetary units", "number", "count", "value", "amount",
                 "units", "unit", "points", "score", "quantity"}


def unit_hypothesis(item: dict[str, Any], documented: list[str] | None, info: dict[str, Any], table: str,
                    column: str, unit: str) -> dict[str, Any] | None:
    """A unit the model reads off the column name and the measured values of a measure whose
    documentation states none (european_football_2 `Player.height`, 157 to 208): published as a
    hypothesis with its measured range, never as documentation; the open question about the
    undocumented unit stays (docs/METHOD.md §3)."""
    proposal = item.get("unit")
    if documented or item.get("kind") != "measure" or not isinstance(proposal, dict):
        return None
    value, reason = _str(proposal.get("unit")), _str(proposal.get("reason"))
    if not value or not reason or len(value) > 40 or value.lower().strip(" .") in GENERIC_UNITS:
        return None
    low, high = info.get("minValue"), info.get("maxValue")
    measured = f"stored values from {low} to {high}" if low is not None and high is not None else "the stored values"
    return {"kind": "column-claim", "table": table, "column": column, "field": "unit", "text": f"Unit: {value}",
            "extractionMethod": "model-proposal", "producer": "Measures", "unit": unit,
            "dataNote": (f"Not documented: proposed from the column name and the {measured} ({reason.rstrip('.')})."
                         )}


def formula_check(ctx: Any) -> dict[str, Any]:
    """Deterministic. The documented rules as Formulas checked them, not yet executed: a rule is
    executed in Decide (pipeline/execute.py), after the consistency checks have taken back the
    bindings that cannot hold, so that only the final structure is run."""
    rules = []
    for r in ctx.outputs.get("Formulas", {}).get("records", []):
        state = dict(r)
        state["executionState"] = "not-supported"
        state["executionLimit"] = "Not executed before the consistency checks"
        rules.append(state)
    return {"records": rules, "rejected": []}


# --- Critic -----------------------------------------------------------------------------

def critic(ctx: Any, decided: list[dict[str, Any]]) -> dict[str, Any]:
    """Each record goes out with the evidence its check needs: cited passage text, the exact
    target, codes, measurements and policy results, formula operands and bounds."""
    out: dict[str, Any] = {"records": [], "rejected": [], "answers": {}}
    passages = _passages_by_id(ctx)
    tables = {t["name"]: t for t in ctx.struct["tables"]}

    def schema_of(t: dict[str, Any]) -> dict[str, Any]:
        return {"columns": [f"{c['name']} {c['sqlType']}".strip() for c in t["columns"]],
                "primaryKey": t["primaryKey"], "uniqueKeys": t.get("uniqueKeys", []),
                "foreignKeys": [f"{', '.join(fk['sourceColumns'])} -> {fk['targetTable']}"
                                f"({', '.join(c for c in (fk['targetColumns'] or []) if c)})"
                                for fk in t["foreignKeys"]]}

    def dossier(r: dict[str, Any]) -> dict[str, Any]:
        d: dict[str, Any] = {"id": r["id"], "kind": r["kind"], "lifecycle": r["lifecycle"],
                             "evidenceBasis": r["evidenceBasis"], "extractionMethod": r.get("extractionMethod"),
                             "dataCrossCheck": r.get("dataCrossCheck")}
        if r.get("table") and r.get("column"):
            d["target"] = f"{r['table']}.{r['column']}"
        elif r.get("table"):
            d["target"] = r["table"]
        if r.get("table") in tables:
            d["declaredSchema"] = schema_of(tables[r["table"]])
        if r["kind"] == "relationship":
            m = r.get("measurement", {})
            d["join"] = [f"{r['sourceTable']}.{a} = {r['targetTable']}.{b}" for a, b in r["pairs"]]
            d["measurement"] = {k: m.get(k) for k in ("sourceRowCount", "nullKeyRowCount", "matchedSourceRowCount",
                                                      "orphanRowCount", "sourceDistinctKeyCount",
                                                      "matchedDistinctKeyCount", "targetRowCount",
                                                      "targetDistinctKeyCount", "targetUnique", "sampled")}
            d["policyResults"] = [{k: a.get(k) for k in ("policy", "checkResult", "rowCoverage",
                                                         "distinctKeyCoverage", "violations")}
                                  for a in r.get("assessments", [])]
            if r.get("judgement"):
                d["modelJudgement"] = {k: r["judgement"].get(k) for k in ("judgement", "rationale")}
        elif r["kind"] == "dictionary-entry":
            d.update({"storedValue": r["code"], "meaning": r["meaning"]})
        elif r["kind"] == "rule":
            d.update({"formula": r["formula"], "operator": r["operator"],
                      "operatorKind": OPERATOR_KIND.get(r["operator"]), "operands": r.get("operands"),
                      "groupBy": r.get("groupBy"), "bounds": r.get("bounds"), "conditions": r.get("conditions"),
                      "unresolvedConditions": r.get("unresolvedConditions"), "unit": r.get("unitText"),
                      "missingValues": r.get("missingValues")})
            facts = {}
            for col in r.get("columns", []):
                t, c = col.split(".", 1)
                info = ctx.profiles.get(t, {}).get("columns", {}).get(c, {})
                fact = {"storedPattern": info.get("storedAs") or info.get("format"),
                        "codes": [[e["code"], e.get("meaning")] for e in decided
                                  if e["kind"] == "dictionary-entry" and e["table"] == t and e["column"] == c]}
                facts[col] = {k: v for k, v in fact.items() if v}
            d["columnFacts"] = facts
            d["declaredSchema"] = {t: schema_of(tables[t]) for t in sorted({c.split(".", 1)[0] for c in r["columns"]})
                                   if t in tables}
        elif r["kind"] == "concept":
            # the tables whose rows are its instances: its table, or the parallel tables of one class
            own = set(r.get("tables") or ([r["table"]] if r.get("table") else []))
            if own:
                first = sorted(own)[0]
                d["rowMeaning"] = {"table": first, "row": _row_meaning(ctx, first)}
            d.update({"label": r["label"], "definition": r["definition"], "columns": r.get("bindings") or r["columns"],
                      "declaredSchema": {t: schema_of(tables[t])
                                         for t in sorted(own | {c.split(".", 1)[0] for c in r["columns"]})
                                         if t in tables}})
        else:
            d["text"] = r.get("text") or r.get("question")
        if r["kind"] == "column-claim" and r.get("extractionMethod") == "verbatim" and r.get("table") in tables:
            # a documented description is checked against what the column stores: BIRD describes
            # formula_1's races.date, a column of calendar dates, as "duration time"
            col = next((c for c in tables[r["table"]]["columns"] if c["name"] == r.get("column")), None)
            info = ctx.profiles.get(r["table"], {}).get("columns", {}).get(r.get("column"), {})
            if col is not None:
                d["storedValues"] = {"datatype": xsd_datatype(col), "nullCount": info.get("nullCount"),
                                     "distinctCount": info.get("distinctCount"),
                                     "minValue": _short(info.get("minValue"), 60),
                                     "maxValue": _short(info.get("maxValue"), 60),
                                     "frequentValues": [[_short(v, 60), n] for v, n in (info.get("frequentValues") or [])[:5]],
                                     "dateFormat": date_like(info) or None}
        if r.get("measured"):
            d["measuredInDatabase"] = r["measured"]
        if r.get("quote"):
            d["quote"] = r["quote"]
        if r.get("passage") and r["passage"] in passages:
            # the whole passage: a cut passage loses the end of a long code list, and the Critic
            # would call the documented codes there unsupported
            d["passage"] = {"id": r["passage"], "text": _short(passages[r["passage"]]["text"], 8000)}
        return d

    def needs_review(r: dict[str, Any]) -> bool:
        """Records a content check can change. Declared facts, verbatim copies, codes found
        in the data and open questions have nothing a reviewer could correct."""
        if r.get("evidenceBasis") == "declared" or r["kind"] in ("alias", "gap"):
            return False
        # a documented column description is checked against the stored values (contradicts-data)
        if r["kind"] == "column-claim" and r.get("extractionMethod") == "verbatim" and r.get("field") == "description":
            return True
        # A table or column description the model proposed from names and data has no source to
        # be checked against; it is a candidate hypothesis already.
        if r["kind"] in ("table-claim", "column-claim") and r.get("extractionMethod") == "model-proposal":
            return False
        # a code found in the data still needs its meaning checked
        return r.get("extractionMethod") != "verbatim"

    dossiers = [dossier(r) for r in decided if needs_review(r)]
    ids = {d["id"] for d in dossiers}
    coverage = {"attempted": len(dossiers), "completed": 0, "notReviewed": 0}
    # Chunks are cut by the exact length of the filled prompt, at three quarters of the chunk
    # size (45,000 characters); repair feedback fits under max_context_chars. A chunk the client
    # still rejects as too large, or whose answer is cut at the output limit, is halved.
    limit = ctx.cfg.limits.chunk_chars * 3 // 4

    def fields(chunk: list[dict[str, Any]]) -> dict[str, Any]:
        return {"database_name": ctx.db_name, "records": chunk}

    def cut(items: list[dict[str, Any]], prefix: str) -> list[tuple[str, list[dict[str, Any]]]]:
        groups: list[list[dict[str, Any]]] = []
        for d in items:
            if groups and _rendered_size("critic", fields(groups[-1] + [d])) <= limit:
                groups[-1].append(d)
            else:
                groups.append([d])
        return [(f"{prefix}-{i}", g) for i, g in enumerate(groups, start=1)]

    # why a record has no valid verdict yet: the call failed, the model omitted it, or its
    # verdict was malformed (with the verdict as given)
    why: dict[str, str] = {}
    given: dict[str, dict[str, Any]] = {}

    def review(unit: str, chunk: list[dict[str, Any]], feedback: dict[str, Any] | None = None,
               attempt: int = 0, done: frozenset[str] = frozenset()) -> set[str]:
        """One call; returns the IDs of this chunk with a fully valid verdict. Only those count
        as reviewed; a malformed verdict leaves its record missing."""
        in_chunk = {d["id"] for d in chunk}
        answer = _ask(ctx, "Critic", "critic", unit, fields(chunk),
                      {"verdicts": [{"record_id": d["id"], "verdict": "ok"} for d in chunk]},
                      feedback=feedback, attempt=attempt)
        if answer is None or not isinstance(answer.get("verdicts"), list):
            for rid in in_chunk:
                why[rid] = "the call failed" if answer is None else "the answer had no list of verdicts"
            if answer is not None:
                out["rejected"].append({"unit": unit, "issue": "verdicts must be a list"})
            return set()
        out["answers"][unit] = answer
        _note_asked(out, unit, [twin.critic_key(d) for d in chunk])
        judged: set[str] = set()
        for v in _items(answer.get("verdicts"), unit, "verdicts", out):
            rid = v.get("record_id")
            if rid not in in_chunk or v.get("verdict") not in ("ok", "problem"):
                out["rejected"].append({"unit": unit, "issue": f"verdict for a record outside this request or "
                                                             f"invalid verdict: {v}"})
                if rid in in_chunk:
                    why[rid], given[rid] = "the verdict must be ok or problem", v
                continue
            if v["verdict"] == "problem" and (v.get("problem") not in CRITIC_PROBLEMS
                                              or v.get("action") not in ("downgrade", "flag")
                                              or not _str(v.get("issue"))):
                out["rejected"].append({"unit": unit, "issue": f"problem verdict needs a listed problem, an issue "
                                                             f"and an action: {v}"})
                why[rid], given[rid] = "a problem verdict needs a listed problem, an issue and an action", v
                continue
            if rid in judged or rid in done:
                continue  # the first valid verdict counts
            judged.add(rid)
            why.pop(rid, None)
            if v["verdict"] == "problem":
                out["records"].append({"kind": "critic-finding", "record": rid, "action": v["action"],
                                       "problem": v["problem"], "issue": _str(v["issue"]), "producer": "Critic",
                                       "unit": unit})
        for rid in in_chunk - judged:
            why.setdefault(rid, "no verdict was given")
        return judged

    def too_large(unit: str) -> bool:
        return any(e.get("tooLarge") for e in ctx.llm_errors if e["state"] == "Critic" and e["unit"] == unit)

    def cut_off(unit: str) -> bool:
        return any(e.get("truncated") for e in ctx.llm_errors if e["state"] == "Critic" and e["unit"] == unit)

    judged_all: set[str] = set()
    # A server build takes the verdict its SQLite twin's Critic gave the same record
    # (pipeline/twin.py); the model reviews the rest.
    if twin.states_dir(ctx):
        def valid(v: dict[str, Any]) -> bool:
            return v.get("verdict") == "ok" or (v.get("verdict") == "problem" and v.get("problem") in CRITIC_PROBLEMS
                                                and v.get("action") in ("downgrade", "flag") and bool(_str(v.get("issue"))))
        taken = twin.critic_verdicts(ctx, valid)
        reused = []
        for d in dossiers:
            v = taken.get(twin.critic_key(d))
            if v is None:
                continue
            reused.append({**v, "record_id": d["id"]})
            judged_all.add(d["id"])
            if v["verdict"] == "problem":
                out["records"].append({"kind": "critic-finding", "record": d["id"], "action": v["action"],
                                       "problem": v["problem"], "issue": _str(v["issue"]), "producer": "Critic",
                                       "unit": "twin"})
        if reused:
            out["answers"]["twin"] = {"verdicts": reused}
            ctx.twin_used["Critic"] = ctx.twin_used.get("Critic", 0) + len(reused)
        missed = len(dossiers) - len(reused)
        if missed:
            ctx.twin_missed.setdefault("Critic", []).append(f"{missed} records")
    # Second pass for records without a valid verdict; its feedback names each problem. If the
    # retry answer is incomplete too, a separately cached second attempt is used. Both
    # answers survive, so their valid verdicts can be reconstructed without new calls.
    for prefix in ("chunk", "retry"):
        queue = cut([d for d in dossiers if d["id"] not in judged_all], prefix)
        while queue:
            unit, chunk = queue.pop(0)
            feedback = None
            if prefix == "retry":
                feedback = {"previous_answer": {"verdicts": [given[d["id"]] for d in chunk if d["id"] in given]},
                            "findings": [f"{d['id']}: {why.get(d['id'], 'no verdict was given')}; give exactly one "
                                         f"valid verdict for it" for d in chunk]}
            got = review(unit, chunk, feedback)
            if prefix == "retry" and {d["id"] for d in chunk} - got and not too_large(unit):
                got |= review(unit, chunk, feedback, attempt=1, done=frozenset(got))
            # a chunk the client rejected as too large, or whose answer came back cut or empty at
            # the output limit (the model can spend the whole allowance on reasoning), is halved
            if not got and len(chunk) > 1 and (too_large(unit) or cut_off(unit)):
                half = len(chunk) // 2
                queue[:0] = [(f"{unit}a", chunk[:half]), (f"{unit}b", chunk[half:])]
                continue
            judged_all |= got
    # Only records with a verdict count as reviewed; "ok" means no listed problem was found.
    coverage["completed"] = len(judged_all)
    coverage["notReviewed"] = len(ids - judged_all)
    coverage["missing"] = sorted(ids - judged_all)
    coverage["missingReasons"] = {rid: why.get(rid, "no verdict was given") for rid in sorted(ids - judged_all)}
    out["coverage"] = coverage
    return out
