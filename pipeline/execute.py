"""The rule executor of the FormulaCheck state (docs/METHOD.md §3, §7). Deterministic: it turns
the checked structure of a documented rule (operator, operands with roles and positions, bounds,
conditions, grouping) into one SQL expression in the dialect of the build, runs it on the
database, and publishes the rule as `executable` only if it ran. Everything else stays
documented, with the reason it is not executable.

What a rule becomes:

- row arithmetic (`row-sum`, `row-difference`, `row-product`, `row-quotient`) and a
  `row-expression` (a documented formula with numbers, `num_sales * 100000`): a value per row;
- `comparison` and `range-classification`: a condition per row, or with labelled classes the
  class of the row (`CASE WHEN ... THEN 'label' ... END`);
- aggregations (`count`, `count-distinct`, `sum`, `average`, `minimum`, `maximum`,
  `ratio-of-sums`, `weighted-average`): one value per group of its `group_by` columns.

Numbers stored as text are read with the dialect's numeric cast, and a thousands separator
that the profile shows (`1,963.10`) is removed first; a division always divides real numbers,
because SQLite and PostgreSQL divide integers to an integer. A rule whose operands lie in several
tables, whose codes must first be converted, or that has a condition without a column is not
executed: the join, the code table or the condition is not part of the structure."""
from __future__ import annotations

import re
from decimal import Decimal, InvalidOperation
from typing import Any

from pipeline.engines import active
from pipeline.inventory import QueryTimeout, TimedQuery, quote_ident

ROW_OPERATORS = {"row-sum": " + ", "row-difference": " - ", "row-product": " * ", "row-quotient": " / "}
AGGREGATES = {"count": "COUNT", "count-distinct": "COUNT", "sum": "SUM", "average": "AVG",
              "minimum": "MIN", "maximum": "MAX"}
EXECUTABLE = set(ROW_OPERATORS) | set(AGGREGATES) | {"row-expression", "comparison", "range-classification",
                                                     "ratio-of-sums", "weighted-average"}
_SQL_COMPARISON = {"<": "<", "<=": "<=", ">": ">", ">=": ">=", "=": "=", "!=": "<>"}
_THOUSANDS = re.compile(r"\d,\d{3}(?!\d)")


class NotExecutable(Exception):
    """Why a rule is not executed; published as its execution limit."""


def _number(value: Any) -> Decimal | None:
    try:
        d = Decimal(str(value).strip())
    except (InvalidOperation, ValueError):
        return None
    return d if d.is_finite() else None


def numeric(column: str, info: dict[str, Any], affinity: str, real: bool = False) -> str:
    """The column as a number: stored numbers as they are (cast to real for a division), numbers
    stored as text through the numeric cast, without a thousands separator the profile shows, and
    a text that does not read as a number as NULL."""
    c = quote_ident(column)
    text = affinity == "TEXT" or info.get("storedAs") or info.get("nativeType") == "text"
    if not text:
        return active().cast_real(c) if real else c
    samples = [str(v) for v, _ in info.get("frequentValues") or []] + \
        [str(info.get(k)) for k in ("minValue", "maxValue") if info.get(k) is not None]
    if any(_THOUSANDS.search(s) for s in samples):
        c = f"REPLACE({c}, ',', '')"
    # only a value that reads as a number is converted; any other (thrombosis `<20.5`, `-`) is
    # NULL. SQLite and MySQL would read it as 0 and PostgreSQL refuse it, so a rule would count
    # wrongly in two dialects and fail in the third.
    return f"CASE WHEN {active().numeric_text(c)} THEN {active().cast_real(c)} END"


def expression_tokens(formula: str, operands: list[dict[str, Any]]) -> list[tuple[str, str]]:
    """The right-hand side of a documented formula as tokens: ("column", table.column) for an
    operand's column name, ("number", text), ("op", sign) and parentheses. NotExecutable if
    anything else is left, an operand does not occur, or a number is malformed."""
    rest = formula.rsplit("=", 1)[-1]
    names = sorted({(o["column"].split(".", 1)[1], o["column"]) for o in operands}, key=lambda n: -len(n[0]))
    tokens: list[tuple[str, str]] = []
    i, used = 0, set()
    while i < len(rest):
        ch = rest[i]
        if ch.isspace():
            i += 1
            continue
        match = next(((n, full) for n, full in names if rest[i:i + len(n)].lower() == n.lower()
                      and not (i + len(n) < len(rest) and (rest[i + len(n)].isalnum() or rest[i + len(n)] == "_"))
                      and not (i > 0 and (rest[i - 1].isalnum() or rest[i - 1] == "_"))), None)
        if match:
            tokens.append(("column", match[1]))
            used.add(match[1])
            i += len(match[0])
            continue
        number = re.match(r"\d+(?:\.\d+)?", rest[i:])
        if number:
            tokens.append(("number", number.group()))
            i += len(number.group())
            continue
        if ch in "+-*/()×÷" or (ch in "xX" and (i + 1 == len(rest) or not rest[i + 1].isalnum())
                                and (i == 0 or not rest[i - 1].isalnum())):
            tokens.append(("op", {"×": "*", "x": "*", "X": "*", "÷": "/"}.get(ch, ch)))
            i += 1
            continue
        raise NotExecutable(f"the formula contains {rest[i:i + 20].strip()!r}, which is neither an operand's "
                            f"column nor a number or arithmetic sign")
    missing = {o["column"] for o in operands} - used
    if missing:
        raise NotExecutable(f"the formula does not name the operand column(s) {', '.join(sorted(missing))}")
    if not any(t == "column" for t, _ in tokens):
        raise NotExecutable("the formula names no column")
    return tokens


def rule_sql(rule: dict[str, Any], tables: dict[str, dict[str, Any]],
             profiles: dict[str, Any]) -> tuple[str, str, str, str]:
    """(kind, table, SQL expression, condition) of a rule: kind is `value`, `condition`, `class`
    or `aggregate`; the condition restricts the rows the rule applies to ("" for all).
    NotExecutable with the reason otherwise."""
    operator = rule["operator"]
    if operator not in EXECUTABLE:
        raise NotExecutable("documented text only; no structured computation" if operator == "documented-only"
                            else "a code conversion: its codes and their meanings are on the column's code list, "
                                 "where a query looks them up" if operator == "lookup-scale"
                            else f"the operator {operator} has no SQL form in this executor")
    if rule.get("unresolvedConditions"):
        raise NotExecutable("an applicability condition names no column: " + "; ".join(rule["unresolvedConditions"]))
    operands = sorted(rule.get("operands") or [], key=lambda o: o["position"])
    used = [o["column"] for o in operands] + list(rule.get("groupBy") or []) + \
        [c["column"] for c in rule.get("conditions") or []]
    homes = {c.split(".", 1)[0] for c in used}
    if any(c.split(".", 1)[0] not in tables for c in used):
        raise NotExecutable("an operand names a table the database does not have")
    if not operands or len(homes) != 1:
        raise NotExecutable("its operands lie in several tables, so it needs a join that the rule does not state"
                            if len(homes) > 1 else "it binds no operand column")
    table = homes.pop()
    if any(o.get("convertedByCodes") for o in operands):
        raise NotExecutable("an operand's codes must first be converted to numbers, which the rule does not state")
    cols = {c["name"]: c for c in tables[table]["columns"]}
    info = profiles.get(table, {}).get("columns", {})

    def num(column: str, real: bool = False) -> str:
        name = column.split(".", 1)[1]
        return numeric(name, info.get(name, {}), cols[name]["affinity"], real)

    divides = operator in ("row-quotient", "ratio-of-sums", "weighted-average") or \
        (operator == "row-expression" and "/" in rule["formula"].rsplit("=", 1)[-1])
    if operator in ROW_OPERATORS:
        if operator == "row-quotient":
            role = {o.get("role"): o["column"] for o in operands}
            top, bottom = role.get("numerator", operands[0]["column"]), role.get("denominator", operands[1]["column"])
            sql = f"{num(top, True)} / NULLIF({num(bottom, True)}, 0)"
        else:
            sql = ROW_OPERATORS[operator].join(num(o["column"]) for o in operands)
        kind = "value"
    elif operator == "row-expression":
        parts = []
        for t, v in expression_tokens(rule["formula"], operands):
            parts.append(num(v, divides) if t == "column" else v)
        sql = " ".join(parts).replace("( ", "(").replace(" )", ")")
        kind = "value"
    elif operator in ("comparison", "range-classification"):
        if len(operands) != 1:
            raise NotExecutable("a threshold compares one column")
        value = num(operands[0]["column"])
        bounds = rule.get("bounds") or []
        if not bounds or any(_number(b["value"]) is None for b in bounds):
            raise NotExecutable("its bounds are not all numbers")
        by_label: dict[Any, list[dict[str, Any]]] = {}
        for b in bounds:
            by_label.setdefault(b.get("label"), []).append(b)

        def condition(members: list[dict[str, Any]]) -> str:
            parts = []
            for b in members:
                op = b["comparison"]
                if op in ("from", "to"):
                    op = (">=" if op == "from" else "<=") if b.get("inclusive") is not False else (">" if op == "from" else "<")
                if op not in _SQL_COMPARISON:
                    raise NotExecutable(f"the comparison {b['comparison']} has no SQL form")
                parts.append(f"{value} {_SQL_COMPARISON[op]} {_number(b['value'])}")
            return " AND ".join(parts)
        if None in by_label and len(by_label) == 1:
            sql, kind = condition(by_label[None]), "condition"
        elif None not in by_label:
            whens = " ".join(f"WHEN {condition(m)} THEN {active().literal(str(label))}" for label, m in by_label.items())
            sql, kind = f"CASE {whens} END", "class"
        else:
            raise NotExecutable("some bounds have a class label and some do not")
    else:
        group = [quote_ident(g.split(".", 1)[1]) for g in rule.get("groupBy") or []]
        if operator == "ratio-of-sums":
            role = {o.get("role"): o["column"] for o in operands}
            if len(operands) != 2:
                raise NotExecutable("a ratio of sums has a numerator and a denominator")
            top, bottom = role.get("numerator", operands[0]["column"]), role.get("denominator", operands[1]["column"])
            agg = f"SUM({num(top, True)}) / NULLIF(SUM({num(bottom, True)}), 0)"
        elif operator == "weighted-average":
            role = {o.get("role"): o["column"] for o in operands}
            if len(operands) != 2 or "weight" not in role:
                raise NotExecutable("a weighted average has a value and a weight")
            v = role.get("value") or next(c for r, c in role.items() if r != "weight")
            agg = f"SUM({num(v, True)} * {num(role['weight'], True)}) / NULLIF(SUM({num(role['weight'], True)}), 0)"
        else:
            if len(operands) != 1:
                raise NotExecutable(f"{operator} reads one column")
            column = operands[0]["column"]
            if operator == "count-distinct":
                agg = f"COUNT(DISTINCT {active().exact(quote_ident(column.split('.', 1)[1]), cols[column.split('.', 1)[1]])})"
            elif operator == "count":
                agg = f"COUNT({quote_ident(column.split('.', 1)[1])})"
            else:
                agg = f"{AGGREGATES[operator]}({num(column, operator == 'average')})"
        sql, kind = agg, "aggregate"
    return kind, table, sql, _conditions(rule, cols)


def _operand_value(rule: dict[str, Any], tables: dict[str, dict[str, Any]], profiles: dict[str, Any]) -> str:
    """The single operand of a threshold as the number the rule compares."""
    column = sorted(rule["operands"], key=lambda o: o["position"])[0]["column"]
    table, name = column.split(".", 1)
    col = next(c for c in tables[table]["columns"] if c["name"] == name)
    return numeric(name, (profiles.get(table, {}).get("columns", {})).get(name, {}), col["affinity"])


def _conditions(rule: dict[str, Any], cols: dict[str, Any]) -> str:
    parts = []
    for c in rule.get("conditions") or []:
        name = c["column"].split(".", 1)[1]
        op = _SQL_COMPARISON.get(c["comparison"])
        if op is None:
            raise NotExecutable(f"the condition comparison {c['comparison']} has no SQL form")
        value = str(c["value"]).strip()
        if _number(value) is not None and cols[name]["affinity"] in ("INTEGER", "REAL", "NUMERIC"):
            parts.append(f"{quote_ident(name)} {op} {_number(value)}")
        else:
            parts.append(f"{quote_ident(name)} {op} {active().literal(value)}")
    return " AND ".join(parts)


def _fmt(value: Any) -> str:
    if isinstance(value, float):
        return f"{value:.6g}"
    return str(value)


def on_table(rule: dict[str, Any], table: str) -> dict[str, Any]:
    """A rule that applies to each of several tables (appliesToEachTable), with every operand,
    grouping and condition column taken from `table`."""
    def pick(item: dict[str, Any]) -> dict[str, Any]:
        cols = item.get("columns") or [item["column"]]
        return {**item, "column": next((c for c in cols if c.split(".", 1)[0] == table), item["column"])}
    group = [g for g in rule.get("groupBy") or [] if g.split(".", 1)[0] == table]   # merged: every table's
    return {**rule, "appliesToEachTable": None, "operands": [pick(o) for o in rule.get("operands") or []],
            "conditions": [pick(c) for c in rule.get("conditions") or []], "groupBy": group}


def execute(rule: dict[str, Any], conn: Any, tables: dict[str, dict[str, Any]], profiles: dict[str, Any],
            seconds: float) -> dict[str, Any]:
    """The rule's execution fields: `executionState` executable with `sqlExpression` and
    `executionCheck` (what running it on the snapshot returned), or not-supported with
    `executionLimit`. A rule that applies to each of several tables is run on each; it is
    executable if its SQL reads the same and runs on every one of them."""
    each = rule.get("appliesToEachTable")
    if each:
        results = [execute_one(on_table(rule, t), conn, tables, profiles, seconds) for t in each]
        failed = next((r for r in results if r["executionState"] != "executable"), None)
        if failed:
            return failed
        if len({r["sqlExpression"] for r in results}) > 1:
            return {"executionState": "not-supported",
                    "executionLimit": "Its SQL differs between the tables it applies to (their columns store the values differently)"}
        return {**results[0], "executionCheck": "; ".join(r["executionCheck"] for r in results)}
    return execute_one(rule, conn, tables, profiles, seconds)


def execute_one(rule: dict[str, Any], conn: Any, tables: dict[str, dict[str, Any]], profiles: dict[str, Any],
                seconds: float) -> dict[str, Any]:
    """execute() for a rule on one table."""
    try:
        kind, table, sql, where = rule_sql(rule, tables, profiles)
    except NotExecutable as exc:
        return {"executionState": "not-supported", "executionLimit": _cap(str(exc))}
    run = TimedQuery(conn, seconds)
    t = quote_ident(table)
    clause = f" WHERE {where}" if where else ""
    group = [quote_ident(g.split(".", 1)[1]) for g in rule.get("groupBy") or []]
    try:
        if kind == "value":
            total, computed, low, high = run(f"SELECT COUNT(*), COUNT({sql}), MIN({sql}), MAX({sql}) FROM {t}{clause}")[0]
            check = (f"computed for {computed} of {total} rows of `{table}`"
                     + (f", from {_fmt(low)} to {_fmt(high)}" if computed else ""))
        elif kind == "condition":
            col = quote_ident(sorted(rule.get("operands"), key=lambda o: o["position"])[0]["column"].split(".", 1)[1])
            where_col = f"{col} IS NOT NULL" + (f" AND {where}" if where else "")
            value = _operand_value(rule, tables, profiles)
            total, numbers, holds = run(f"SELECT COUNT(*), COUNT({value}), {active().count_true(sql)} "
                                        f"FROM {t} WHERE {where_col}")[0]
            check = (f"holds for {int(holds)} of {total} non-NULL rows of `{table}`"
                     + (f" ({numbers} of them read as numbers)" if numbers != total else ""))
        elif kind == "class":
            rows = run(f"SELECT {sql} AS kord_class, COUNT(*) FROM {t}{clause} GROUP BY 1 ORDER BY 2 DESC")
            check = f"classes over the rows of `{table}`: " + ", ".join(
                f"{'no class' if v is None else v} {n}" for v, n in rows)
            check += _class_agreement(rule, table, sql, clause, run)
        else:
            if group:
                groups = run(f"SELECT COUNT(*) FROM (SELECT {', '.join(group)} FROM {t}{clause} GROUP BY "
                             f"{', '.join(group)}) kord_groups")[0][0]
                check = f"one value per group of {', '.join(f'`{g.split(chr(46), 1)[1]}`' for g in rule['groupBy'])}: {groups} groups in `{table}`"
            else:
                value = run(f"SELECT {sql} FROM {t}{clause}")[0][0]
                check = f"over all rows of `{table}`: {_fmt(value)}"
    except QueryTimeout as exc:   # QueryFailed is a QueryTimeout too
        reason = "the expression did not finish in time" if type(exc) is QueryTimeout else \
            f"the expression fails on this database ({str(exc)[:120]})"
        return {"executionState": "not-supported", "executionLimit": _cap(reason)}
    if kind == "aggregate":     # a complete query: the value per group
        select = ", ".join([*group, sql])
        published = f"SELECT {select} FROM {t}{clause}" + (f" GROUP BY {', '.join(group)}" if group else "")
    else:                       # an expression for one row, to use in a query on the table
        published = sql
        if where:
            check += f" (rows where {where})"
    return {"executionState": "executable", "sqlExpression": published, "executionCheck": _cap(check),
            "executionKind": kind}


def _class_agreement(rule: dict[str, Any], table: str, sql: str, clause: str, run: Any) -> str:
    """The documentation gives the classes of a column that stores them by name (european_football's
    `buildUpPlayDribblingClass`: Little, Normal, Lots) as ranges of the numeric column they are
    computed from. The class the rule computes is then compared with the stored class in every row
    where both exist (docs/DECISIONS-2026-11-23.md, S5): agreement in every row supports the binding,
    and a disagreement shows where documentation and data differ."""
    stored = rule.get("passageColumn")
    operands = {o["column"] for o in rule.get("operands") or []}
    if not stored or stored in operands or stored.split(".", 1)[0] != table:
        return ""
    labels = {str(b["label"]) for b in rule.get("bounds") or [] if b.get("label")}
    col = quote_ident(stored.split(".", 1)[1])
    values = {str(v) for (v,) in run(f"SELECT DISTINCT {active().cast_text(col)} FROM {quote_ident(table)} "
                                     f"WHERE {col} IS NOT NULL LIMIT 50")}
    if not values or not values <= labels:
        return ""
    both = f"({sql}) IS NOT NULL AND {col} IS NOT NULL" + (f" AND {clause[len(' WHERE '):]}" if clause else "")
    total, equal = run(f"SELECT COUNT(*), {active().count_true(f'({sql}) = {active().cast_text(col)}')} "
                       f"FROM {quote_ident(table)} WHERE {both}")[0]
    return (f"; the computed class equals the stored `{stored}` in {int(equal or 0)} of {total} rows "
            f"that have both")


def _cap(text: str) -> str:
    text = text.strip().rstrip(".")
    return text[:1].upper() + text[1:]
