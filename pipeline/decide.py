"""Decide state: deterministic publication decision with separate check axes
(docs/METHOD.md §5)."""
from __future__ import annotations

import re
from typing import Any

from pipeline.engines import active
from pipeline.joins import unpublished_reason
from pipeline.sources import slug, unique_id

def _axes(record: dict[str, Any]) -> dict[str, Any]:
    method = record.get("extractionMethod", "model-proposal")
    quote = record.get("quoteIntegrity", "not-applicable")
    cross = record.get("dataCrossCheck", "not-possible")
    if method == "verbatim":
        return {"lifecycle": "accepted", "evidenceBasis": "documented", "supportState": "supported",
                "extractionMethod": method, "quoteIntegrity": "not-applicable"}
    if method == "model-extraction" and quote == "passed":
        return {"lifecycle": "accepted" if cross == "passed" else "candidate", "evidenceBasis": "documented",
                "supportState": "supported", "extractionMethod": method, "quoteIntegrity": quote,
                "dataCrossCheck": cross,
                "supportNote": "Model extraction with a verified quote; the interpretation was not checked independently."}
    return {"lifecycle": "candidate", "evidenceBasis": "hypothesized", "supportState": "unknown",
            "extractionMethod": "model-proposal", "quoteIntegrity": "not-applicable",
            "supportNote": "Model proposal without a source passage."}


# The notes that follow from a claim's check axes alone (extraction method, quote integrity, data
# check) and from the fixed review rules: a header leaves them out, since the axes state them;
# the body still prints them (docs/DECISIONS-2026-11-23.md §2)
GENERIC_SUPPORT_NOTES = frozenset({
    "Model extraction with a verified quote; the interpretation was not checked independently.",
    "Model proposal without a source passage.",
    "Model proposal without a source passage; not reviewed by the Critic.",
    "Model decision among the designs that the keys allow; not reviewed by the Critic.",
})


def decide(ctx: Any) -> dict[str, Any]:
    out: list[dict[str, Any]] = []
    used: set[str] = set()
    t_slug = ctx.table_slugs

    def c_slug(table: str, column: str) -> str:
        return ctx.column_slugs[table][column]

    # documented descriptions and aliases, taken over unchanged
    for key, src in ctx.sources["columns"].items():
        table, column = src["table"], src["column"]
        if src.get("passage") and src.get("description") and not src["trivial"]:
            rid = unique_id(f"tables/{t_slug[table]}#{c_slug(table, column)}-description", used)
            out.append({"id": rid, "kind": "column-claim", "table": table, "column": column, "field": "description",
                        "text": src["description"], "passage": src["passage"], **_axes({"extractionMethod": "verbatim"})})
        if src.get("alias"):
            out.append({"id": f"alias:{table}.{column}", "kind": "alias", "table": table, "column": column,
                        "text": src["alias"], "passage": src["passage"], **_axes({"extractionMethod": "verbatim"})})

    for r in ctx.outputs.get("Describe", {}).get("records", []):
        if r["kind"] == "table-claim":
            field = "row-meaning" if r["field"] == "row_meaning" else "table-description"
            rid = unique_id(f"tables/{t_slug[r['table']]}#{field}", used)
        else:
            rid = unique_id(f"tables/{t_slug[r['table']]}#{c_slug(r['table'], r['column'])}-description", used)
        record = {**r, "id": rid, **_axes(r)}
        if record["extractionMethod"] == "model-proposal":
            # a hypothesis from names and data: the Critic checks against sources, and there is none
            record["supportNote"] = "Model proposal without a source passage; not reviewed by the Critic."
        out.append(record)

    # the model's decisions on the structure of the conceptual model, one claim per table
    for r in ctx.outputs.get("ConceptualModel", {}).get("records", []):
        rid = unique_id(f"tables/{t_slug[r['table']]}#conceptual-role", used)
        out.append({**r, "id": rid, **_axes(r),
                    "supportNote": "Model decision among the designs that the keys allow; not reviewed by the Critic."})

    unpublished: list[dict[str, Any]] = []
    for r in ctx.outputs.get("Dictionaries", {}).get("records", []):
        if r.get("dataCrossCheck") == "failed":  # the data contradicts the extraction: not published
            unpublished.append({**r, "reason": "data cross-check failed"})
            continue
        if r["kind"] == "dictionary-entry":
            page = f"values/{t_slug[r['table']]}-{c_slug(r['table'], r['column'])}"
            rid = unique_id(f"{page}#code-{slug(r['code'])}", used)
            record = {**r, "id": rid, "page": page, **_axes(r)}
            if r.get("dataNote"):  # documented value not found among the stored values
                record["supportNote"] = " ".join(x for x in (record.get("supportNote"), r["dataNote"]) if x)
            out.append(record)
        else:
            rid = unique_id(f"tables/{t_slug[r['table']]}#{c_slug(r['table'], r['column'])}-{r['field']}", used)
            record = {**r, "id": rid, **_axes(r)}
            if r.get("dataNote"):  # e.g. a documented placeholder that the column does not contain
                record["supportNote"] = " ".join(x for x in (record.get("supportNote"), r["dataNote"]) if x)
            out.append(record)

    # How a measure aggregates. The model proposes; the data check measures one testable part.
    # Only a ratio recomputed from its two columns at one scale establishes the statement (a
    # quotient is not additive); a key, an order or a rank pattern only fits it, so the statement
    # stays a candidate and carries the measurement. A failed check removed the tested part in
    # Measures; the rest stays a candidate with that note.
    for r in ctx.outputs.get("Measures", {}).get("records", []):
        # an aggregation, or a unit the model read off the name and the values (llm_states.unit_hypothesis)
        rid = unique_id(f"tables/{t_slug[r['table']]}#{c_slug(r['table'], r['column'])}-{r['field']}", used)
        record = {**r, "id": rid, **_axes(r)}
        check = r.get("crossCheck") or {}
        if r.get("ratioOf") and r.get("ratioScale") and r.get("dataCrossCheck") == "passed":
            record.update({"lifecycle": "accepted", "evidenceBasis": "observed", "supportState": "supported",
                           "dataCrossCheck": "passed",
                           "supportNote": "The data establish the ratio in every tested row; a ratio is not additive."})
        elif r.get("dataCrossCheck") == "passed":
            record["supportNote"] = " ".join(x for x in (record.get("supportNote"),
                f"The data fit it ({check.get('description', '').rstrip('.')}), which supports but does not "
                f"establish how the value aggregates.") if x)
        if r.get("dataNote"):
            record["supportNote"] = " ".join(x for x in (record.get("supportNote"), r["dataNote"]) if x)
        out.append(record)

    judgements = {r["relationship"]: r for r in ctx.outputs.get("JoinJudge", {}).get("records", [])}
    for rel in ctx.outputs["JoinMeasure"]["relationships"]:
        reason = unpublished_reason(rel, judgements)
        if reason:
            if not rel.get("skip"):  # stays in the audit trail under work/
                unpublished.append({"id": rel["id"], "kind": "relationship", "reason": reason,
                                    "judgement": judgements.get(rel["id"])})
            continue
        record = {"id": rel["id"], "kind": "relationship", **rel}
        if rel["source"] == "declared":
            record.update({"lifecycle": "accepted", "evidenceBasis": "declared", "extractionMethod": "verbatim",
                           "supportState": "supported"})
        elif rel["source"] == "original-schema":
            record.update({"lifecycle": "accepted", "evidenceBasis": "documented", "extractionMethod": "verbatim",
                           "supportState": "supported"})
        elif rel["source"] == "source-proposal":
            record.update({"lifecycle": "candidate", "evidenceBasis": "documented",
                           "extractionMethod": "model-extraction", "quoteIntegrity": "passed",
                           "supportState": "supported"})
        else:
            record.update({"lifecycle": "candidate", "evidenceBasis": "observed", "extractionMethod": "model-proposal",
                           "supportState": "unknown"})
        if rel["id"] in judgements:
            record["judgement"] = judgements[rel["id"]]
        out.append(record)

    # the concepts across tables (Concepts), then the entity of every other class table (ConceptualModel)
    for r in [*ctx.outputs.get("Concepts", {}).get("records", []), *ctx.outputs.get("ConceptualModel", {}).get("concepts", [])]:
        rid = unique_id(f"concepts/{slug(r['label'])}", used)
        out.append({**r, "id": rid, **_axes(r)})

    for i, r in enumerate(ctx.outputs.get("Gaps", {}).get("records", []), start=1):
        table = r["affected"][0].split(".", 1)[0]
        rid = unique_id(f"tables/{t_slug[table]}#gap-{i}", used)
        out.append({**r, "id": rid, "table": table, "lifecycle": "candidate", "evidenceBasis": "hypothesized",
                    "extractionMethod": "model-proposal"})

    for r in ctx.outputs.get("FormulaCheck", {}).get("records", []):
        rid = unique_id(f"rules/{slug(r['label'])}", used)
        out.append({**r, "id": rid, **_axes(r)})

    return {"records": out, "unpublished": unpublished}


def apply_critic(decided: list[dict[str, Any]], findings: list[dict[str, Any]]) -> list[dict[str, Any]]:
    by_id = {r["id"]: r for r in decided}
    for f in findings:
        record = by_id.get(f["record"])
        if record is None:
            continue
        record.setdefault("criticNotes", []).append(f["issue"])
        # documented text copied verbatim stays what the documentation says; a finding about it
        # (contradicts-data) is published as a note beside it
        if (f["action"] == "downgrade" and record.get("lifecycle") == "accepted" and record.get("evidenceBasis") != "declared"
                and record.get("extractionMethod") != "verbatim"):
            record["lifecycle"] = "candidate"
    return decided


_NAME = re.compile(r"(name|title|label)s?$", re.I)
_FIRST, _LAST = re.compile(r"(^|_)(first|fore|f)_?name$|firstname$", re.I), re.compile(r"(^|_)(last|sur|l)_?name$|lastname$", re.I)


def naming_columns(ctx: Any, table: str, label: str) -> list[dict[str, Any]]:
    """The columns that name an instance of an entity, when the Concepts model named none: a text
    column that is no key, whose name ends in name, title or label and whose non-NULL values are
    at least half distinct. One whose name contains the entity's word wins (customerName for
    customers); otherwise a first- and last-name pair is taken together, else the most distinct
    one. The binding says that it is derived from the column name and the data."""
    t = next((x for x in ctx.struct["tables"] if x["name"] == table), None)
    if t is None:
        return []
    keys = set(t["primaryKey"]) | {c for fk in t["foreignKeys"] for c in fk["sourceColumns"]}
    for rel in ctx.outputs.get("JoinMeasure", {}).get("relationships", []):
        keys |= {a for a, _ in rel["pairs"]} if rel["sourceTable"] == table else set()
    prof = ctx.profiles.get(table, {}).get("columns", {})
    candidates = []
    for c in t["columns"]:
        info = prof.get(c["name"], {})
        filled = (info.get("populationSize") or 0) - (info.get("nullCount") or 0)
        if c["affinity"] != "TEXT" or c["name"] in keys or not _NAME.search(c["name"]) or not filled \
                or not names_instance(c["name"], table, label):
            continue
        ratio = (info.get("distinctCount") or 0) / filled
        if ratio >= 0.5:
            candidates.append((c["name"], ratio))
    if not candidates:
        return []
    stems = {w for w in re.split(r"[\s_]+", f"{label} {table}".lower()) if len(w) > 2}
    stems |= {w.rstrip("s") for w in stems}
    own = [n for n, _ in candidates if any(w in n.lower() for w in stems)]
    first = [n for n, _ in candidates if _FIRST.search(n)]
    last = [n for n, _ in candidates if _LAST.search(n)]
    chosen = ([max(own, key=lambda n: dict(candidates)[n])] if own else
              [first[0], last[0]] if first and last else [max(candidates, key=lambda x: x[1])[0]])
    return [{"column": f"{table}.{n}", "role": "label",
             "records": f"name of the {label}, derived from the column name and its distinct values, not stated by a "
                        f"document or the model"} for n in chosen]


_NAME_QUALIFIERS = {"first", "last", "middle", "full", "long", "short", "display", "given", "family", "sur", "fore",
                    "f", "l", "dba", "common", "official", "nick", "legal"}


def _norm(text: str) -> str:
    return re.sub(r"[^a-z0-9]", "", text.lower())


def names_instance(column: str, table: str, label: str) -> bool:
    """Whether a column of an entity's own table names an instance, judged by the column name
    alone: a column called after its concept holds the value a lookup table names
    (colour.colour, Sales Team.Sales Team), and a column whose name ends in name or title
    names an instance when nothing stands in front of that ending but name qualifiers
    (firstName, full_name, DisplayName, forename) and the word of its own table or concept or
    a part of it (customerName, team_long_name, power_name of superpower). The model's own description does not count: it calls a
    state column of a store "full state name of the store location". So OwnerDisplayName
    names the post's owner, not the post, and molecule.label, a class, names nothing."""
    def stems_of(text: str) -> set[str]:
        words = {_norm(w) for w in re.split(r"[\s_]+", text) if len(_norm(w)) > 2} | {_norm(text)}
        return words | {w[:-1] for w in words if w.endswith("s")}
    col = _norm(column)
    # equal to the concept word: a table can be named after a grouping (Regions holds states),
    # so Regions.Region is the region of a state, not its name
    if col in stems_of(label):
        return True
    stems = stems_of(label) | stems_of(table)
    m = re.fullmatch(r"(.*?)(name|title)s?", col)
    if not m:
        return False
    rest, parts = m.group(1), sorted(_NAME_QUALIFIERS | stems, key=len, reverse=True)
    while rest:
        if len(rest) >= 3 and any(rest in s for s in stems):   # power_name of superpower, criteria_name
            return True
        word = next((q for q in parts if q and rest.startswith(q)), None)
        if word is None:
            return False
        rest = rest[len(word):]
    return True


def drop_non_naming_labels(decided: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """An entity keeps, of its own table's columns, only those that name an instance. The
    Concepts role `label` also covers any text value, and the model gives an entity's location,
    biography or account id that role too; such a binding would publish the column as a name
    of the entity ("named by"). It leaves the concept the way the entity's other own columns
    do, since its table page covers it, and is kept beside the record (notNamingColumns) for
    the audit. A naming column the model gave stays; add_naming_columns runs afterwards for an
    entity left without one."""
    for r in decided:
        if r.get("kind") != "concept" or not r.get("table"):
            continue
        dropped = [b for b in r.get("bindings") or [] if b.get("role") == "label"
                   and b["column"].split(".", 1)[0] == r["table"]
                   and not names_instance(b["column"].split(".", 1)[1], r["table"], r["label"])]
        if not dropped:
            continue
        r["bindings"] = [b for b in r["bindings"] if b not in dropped]
        kept = {b["column"] for b in r["bindings"]}
        gone = {b["column"] for b in dropped} - kept
        r["columns"] = [c for c in r["columns"] if c not in gone]
        r["notNamingColumns"] = [{"column": b["column"], "records": b.get("records")} for b in dropped]
    return decided


def add_naming_columns(decided: list[dict[str, Any]], ctx: Any) -> list[dict[str, Any]]:
    """After the Critic: an entity concept whose naming columns the model did not give gets them
    from naming_columns. Derived from the schema and the profile, so there is nothing for the
    Critic to review, and its request stays as it was."""
    for r in decided:
        if r["kind"] == "concept" and r.get("table") and not any(
                b.get("role") == "label" and b["column"].split(".", 1)[0] == r["table"] for b in r.get("bindings") or []):
            names = naming_columns(ctx, r["table"], r["label"])
            if names:
                r["bindings"] = [*(r.get("bindings") or []), *names]
                r["columns"] = [*r["columns"], *(b["column"] for b in names)]
    return decided


def mark_unreviewed(decided: list[dict[str, Any]], missing: list[str]) -> list[dict[str, Any]]:
    """A record the Critic should have reviewed but has no verdict for (the call gave no usable
    answer) is published as a candidate with that note, instead of holding back the whole bundle."""
    missing_ids = set(missing)
    for record in decided:
        if record.get("id") in missing_ids:
            record.setdefault("criticNotes", []).append("no verdict; the review gave no usable answer for this statement.")
            if record.get("lifecycle") == "accepted" and record.get("evidenceBasis") != "declared":
                record["lifecycle"] = "candidate"
            record["criticReview"] = "missing"
    return decided


def _decimal(value: Any) -> Any:
    from decimal import Decimal, InvalidOperation
    try:
        return Decimal(str(value)).normalize()
    except InvalidOperation:
        return str(value)


def _home_table(record: dict[str, Any], names: Any) -> str | None:
    """The table of the column whose passage a rule was extracted from (its unit "table.column")."""
    unit = str(record.get("unit", ""))
    found = [t for t in names if unit.startswith(t + ".")]
    return max(found, key=len) if found else None


def bind_named_columns(decided: list[dict[str, Any]], tables: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """A documented-only rule has no operands; extraction binds it to the column whose passage
    states it. Its formula often names further columns of that table ("addressLine1 +
    addressLine2 = entire address"). Each column of the home table that the formula names as a
    whole word, ignoring case, is added to the rule's columns, after the documented column and
    in schema order. Names shorter than three characters are not matched, so that a word such
    as "id" or "a" in the text binds nothing. Only the formula text decides; no model is asked."""
    import re
    by_name = {t["name"]: t for t in tables}
    for r in decided:
        if r["kind"] != "rule" or r.get("operator") != "documented-only":
            continue
        table = _home_table(r, by_name)
        if table is None:
            continue
        named = [f"{table}.{c['name']}" for c in by_name[table]["columns"] if len(c["name"]) >= 3
                 and re.search(r"(?<![A-Za-z0-9_])" + re.escape(c["name"]) + r"(?![A-Za-z0-9_])", r["formula"], re.I)]
        r["columns"] = list(dict.fromkeys(r["columns"] + named))
    return decided


def merge_parallel_rules(decided: list[dict[str, Any]], tables: list[dict[str, Any]],
                         passages: dict[str, str]) -> list[dict[str, Any]]:
    """Publishes one rule where the documentation states the same rule for each of several
    tables with the same structure, such as the regional tables of a split fact table.

    Rules are merged only if all of this holds, so that nothing but wording is lost:
    - their home tables (the table of the documented column) have the same columns with the
      same types and the same primary key, and each table contributes one rule;
    - the passages they were extracted from have the same text;
    - their structure is the same once each column of the home table is read as "the column
      of that name in the table the rule is applied to": operator, operands with position and
      code conversion, grouping, bounds (exact decimal), conditions, unresolved conditions,
      unit, missing-value policy, used columns and every check axis.
    Label, formula wording, operand roles and bound labels are the model's restatement of the
    same text; the merged rule takes the wording most members share (on a tie the first table
    in schema order), whose quote occurs in every passage. Each member was extracted and
    criticised on its own; the merged rule is a candidate if any member is, keeps every critic
    note and cites every passage."""
    by_name = {t["name"]: t for t in tables}
    order = {t["name"]: i for i, t in enumerate(tables)}
    structure = {t["name"]: (tuple((c["name"], c.get("sqlType")) for c in t["columns"]), tuple(t["primaryKey"]))
                 for t in tables}
    parallel = {name for name, sig in structure.items() if sum(s == sig for s in structure.values()) > 1}
    norm_text = lambda text: " ".join(str(text).split())  # noqa: E731

    def home(r: dict[str, Any]) -> str | None:
        return _home_table(r, by_name)

    def shape(r: dict[str, Any], table: str) -> tuple[Any, ...]:
        col = lambda c: ("@", c.split(".", 1)[1]) if c.split(".", 1)[0] == table else tuple(c.split(".", 1))  # noqa: E731
        return (structure[table], norm_text(passages.get(r.get("passage"), "")), r["operator"],
                tuple((o["position"], col(o["column"]), bool(o.get("convertedByCodes"))) for o in r.get("operands", [])),
                tuple(col(g) for g in r.get("groupBy", [])),
                tuple((b["comparison"], _decimal(b["value"]), b.get("inclusive")) for b in r.get("bounds", [])),
                tuple((col(c["column"]), c["comparison"], c["value"]) for c in r.get("conditions", [])),
                tuple(r.get("unresolvedConditions", [])), r.get("unitText"), r.get("missingValues"),
                tuple(col(c) for c in r.get("columns", [])),
                tuple(r.get(k) for k in ("evidenceBasis", "extractionMethod", "quoteIntegrity", "dataCrossCheck",
                                         "supportState", "executionState", "executionLimit")))

    groups: dict[tuple[Any, ...], list[tuple[str, dict[str, Any]]]] = {}
    for r in decided:
        table = home(r) if r["kind"] == "rule" and r.get("passage") else None
        if table in parallel:
            groups.setdefault(shape(r, table), []).append((table, r))
    merged_into: dict[str, dict[str, Any]] = {}
    for members in groups.values():
        members.sort(key=lambda m: order[m[0]])
        homes = [t for t, _ in members]
        if len(members) < 2 or len(set(homes)) != len(homes):
            continue
        wording = lambda r: (r["label"], r["formula"], r["quote"],  # noqa: E731
                             tuple(o["role"] for o in r.get("operands", [])),
                             tuple(b.get("label") for b in r.get("bounds", [])))
        counts: dict[Any, int] = {}
        for _, r in members:
            counts[wording(r)] = counts.get(wording(r), 0) + 1
        rep = next(r for _, r in members if counts[wording(r)] == max(counts.values()))
        if not all(rep["quote"] in passages.get(r["passage"], "") for _, r in members):
            continue
        same_label = [r["id"] for _, r in members if r["label"] == rep["label"]]
        notes = [[n for n in r.get("criticNotes", [])] for _, r in members]
        if all(n == notes[0] for n in notes):
            critic_notes = notes[0]
        else:
            critic_notes = list(dict.fromkeys(f"{t}: {n}" for (t, _), ns in zip(members, notes) for n in ns))
        at = lambda r, pos: next(o["column"] for o in r["operands"] if o["position"] == pos)  # noqa: E731
        merged = {**rep, "id": min(same_label, key=lambda i: (len(i), i)),
                  "appliesToEachTable": homes,
                  "columns": list(dict.fromkeys(c for _, r in members for c in r["columns"])),
                  "operands": [{**o, "columns": [at(r, o["position"]) for _, r in members]} for o in rep.get("operands", [])],
                  "groupBy": list(dict.fromkeys(g for _, r in members for g in r.get("groupBy", []))),
                  "conditions": [{**c, "columns": [r["conditions"][i]["column"] for _, r in members]}
                                 for i, c in enumerate(rep.get("conditions", []))],
                  "passages": [r["passage"] for _, r in members],
                  "lifecycle": "candidate" if any(r["lifecycle"] == "candidate" for _, r in members) else rep["lifecycle"],
                  "mergedFrom": [r["id"] for _, r in members]}
        if critic_notes:
            merged["criticNotes"] = critic_notes
        else:
            merged.pop("criticNotes", None)
        for _, r in members:
            merged_into[r["id"]] = merged
    out, placed = [], set()
    for r in decided:
        target = merged_into.get(r.get("id"))
        if target is None:
            out.append(r)
        elif target["id"] not in placed:
            placed.add(target["id"])
            out.append(target)
    return out


def drop_code_conversions(decided: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """A code conversion (`lookup-scale`) maps a column's documented codes to their meanings. When
    that column has a published code list, the list states the same codes with quotes and data
    checks, so the rule would only repeat it (card_games `cards.isStarter`, cs_semester
    `registration.grade`; docs/DECISIONS-2026-11-23.md §7, fix 5). Without a code list the rule
    stays."""
    coded = {(r["table"], r["column"]) for r in decided if r["kind"] == "dictionary-entry"}
    return [r for r in decided if not (r["kind"] == "rule" and r.get("operator") == "lookup-scale"
                                       and len(r.get("operands") or []) == 1
                                       and tuple(r["operands"][0]["column"].split(".", 1)) in coded)]


def merge_duplicate_rules(decided: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """One rule where two passages document the same computation: executable rules over the same
    columns whose SQL is identical (european_football_2 states the speed classes under
    `buildUpPlaySpeed` and under `buildUpPlaySpeedClass`; docs/DECISIONS-2026-11-23.md §7, fix 5).
    The rule kept is the one whose quote states more of its numbers (bounds and constants), then
    the shorter id; the other passages and quotes are kept as further evidence, and so are the
    Critic notes of every member. The merged rule is a candidate if any member is."""
    def numbers(r: dict[str, Any]) -> int:
        values = {str(b.get("value")) for b in r.get("bounds") or []} | set(re.findall(r"\d+(?:\.\d+)?", r.get("formula", "")))
        quote = r.get("quote") or ""
        return sum(1 for v in values if v and re.search(rf"(?<![\d.]){re.escape(v)}(?![\d.])", quote))

    groups: dict[tuple[Any, ...], list[dict[str, Any]]] = {}
    for r in decided:
        if r["kind"] == "rule" and r.get("executionState") == "executable" and r.get("sqlExpression") \
                and r.get("passage") and not r.get("passages"):
            key = (tuple(sorted(r.get("columns") or [])), r["sqlExpression"], r.get("executionKind"))
            groups.setdefault(key, []).append(r)
    merged_into: dict[str, dict[str, Any]] = {}
    for members in groups.values():
        if len(members) < 2:
            continue
        rep = sorted(members, key=lambda r: (-numbers(r), len(r["id"]), r["id"]))[0]
        others = [r for r in members if r is not rep]
        merged = {**rep, "alsoDocumentedIn": [{"passage": r["passage"], "quote": r.get("quote")} for r in others],
                  "mergedFrom": [r["id"] for r in members],
                  "lifecycle": "candidate" if any(r["lifecycle"] == "candidate" for r in members) else rep["lifecycle"]}
        notes = list(dict.fromkeys(n for r in members for n in r.get("criticNotes", [])))
        if notes:
            merged["criticNotes"] = notes
        for r in members:
            merged_into[r["id"]] = merged
    out, placed = [], set()
    for r in decided:
        target = merged_into.get(r.get("id"))
        if target is None:
            out.append(r)
        elif target["id"] not in placed:
            placed.add(target["id"])
            out.append(target)
    return out


# --- consistency of rule records, after the Critic and the merge -------------------------
# Deterministic checks of what a rule record states against itself, its verified quote and
# the stored values. They never invent a correction: a structured statement that cannot hold
# is taken back or qualified, and the open question is published with the rule (openQuestions).

_LOWER, _UPPER = {"from", ">=", ">"}, {"to", "<=", "<"}


def _number(value: Any) -> Any:
    """The value as a finite Decimal, or None."""
    from decimal import Decimal, InvalidOperation
    if isinstance(value, bool) or value is None:
        return None
    try:
        d = Decimal(str(value).strip())
    except (InvalidOperation, ValueError):
        return None
    return d if d.is_finite() else None


def _closed(bound: dict[str, Any]) -> bool:
    """Whether a bound includes its own value; "from"/"to" without a stated inclusiveness
    counts as including it, as in the documented "34-66"."""
    if bound["comparison"] in (">", "<"):
        return False
    return bound.get("inclusive") is not False


def check_ranges(rule: dict[str, Any]) -> dict[str, Any]:
    """Per label, bounds that no value can meet are no range: a lower bound above the upper
    bound, or equal bounds of which at least one excludes its value (N > 8 and N < 8). Those
    bounds are taken back and the documented text stays as an open question; equal bounds that
    both include their value are a single value and stay. Ranges of different labels that
    share values are kept, with the shared values named as an open question."""
    bounds = rule.get("bounds") or []
    if not bounds or any(_number(b["value"]) is None for b in bounds):
        return rule
    groups: dict[Any, list[dict[str, Any]]] = {}
    for b in bounds:
        groups.setdefault(b.get("label"), []).append(b)
    dropped, notes, intervals = set(), [], []
    for label, members in groups.items():
        lows = [b for b in members if b["comparison"] in _LOWER]
        highs = [b for b in members if b["comparison"] in _UPPER]
        if len(lows) != 1 or len(highs) != 1:
            continue
        lo, hi = lows[0], highs[0]
        name = f"{label} " if label else ""
        low, high = _number(lo["value"]), _number(hi["value"])
        if low > high:
            dropped.update({id(lo), id(hi)})
            notes.append(f"the documented range {name}from {lo['value']} to {hi['value']} has its lower bound above "
                         f"its upper bound; the intended range is not established")
        elif low == high and not (_closed(lo) and _closed(hi)):
            dropped.update({id(lo), id(hi)})
            notes.append(f"the documented bounds {name}{lo['comparison']} {lo['value']} and {hi['comparison']} "
                         f"{hi['value']} leave no value between them, because at least one of them excludes "
                         f"{lo['value']}; the intended range is not established")
        elif label:
            intervals.append((label, lo, hi))
    intervals.sort(key=lambda x: (_number(x[1]["value"]), _number(x[2]["value"])))
    for (la, _, a_hi), (lb, b_lo, _) in zip(intervals, intervals[1:]):
        top, bottom = _number(a_hi["value"]), _number(b_lo["value"])
        if top > bottom:
            notes.append(f"the documented ranges {la} (to {a_hi['value']}) and {lb} (from {b_lo['value']}) overlap "
                         f"between {b_lo['value']} and {a_hi['value']}; which label those values belong to is not established")
        elif top == bottom and _closed(a_hi) and _closed(b_lo):
            notes.append(f"the documented ranges {la} (to {a_hi['value']}) and {lb} (from {b_lo['value']}) both include "
                         f"{b_lo['value']}; which label that value belongs to is not established")
    if not notes:
        return rule
    return {**rule, "bounds": [b for b in bounds if id(b) not in dropped],
            "openQuestions": list(rule.get("openQuestions") or []) + notes}


_ABSENCE = re.compile(
    r"\b(does not|doesn't|do not|did not)\s+(state|give|contain|mention|specify|define|provide|include)\s+"
    r"(a|an|any)\s+(normal\s+|reference\s+)?(range|threshold|bound|limit|cut-?off)\b"
    r"|\b(contains|has|gives|states|provides)\s+no\s+(normal\s+|reference\s+)?(range|threshold|bound|limit|cut-?off)\b",
    re.I)


# The words in front of a number that state each comparison; "from"/"to" are the two ends of
# a written range ("34-66", "from 34 to 66", "between 34 and 66").
_STATED_BY = {
    "<": r"(?<![<=])<|less than|lower than|below|under",
    "<=": r"<=|=<|≤|at most|not more than|up to",
    ">": r"(?<![>=])>|more than|greater than|higher than|above|over",
    ">=": r">=|=>|≥|at least|not less than",
    "=": r"(?<![<>=!])=|equals?|is",
    "from": r"from|between|>=|≥",
    "to": r"\d\s*(?:-|–|to|and)",
}
_RANGE_END = re.compile(r"\s*(?:-|–|to\b|and\b)\s*[+-]?\d")


def quote_states(quote: str, bound: dict[str, Any]) -> bool:
    """Whether the quote writes the bound's number with the bound's own comparison right in
    front of it (or, for the lower end of a range, the upper end right after it). A number
    that only occurs, with another comparison or none, does not state the bound."""
    target = _number(bound["value"])
    before = re.compile(rf"(?:{_STATED_BY[bound['comparison']]})\s*(?:N\s*)?[:(]?\s*$", re.I)
    for m in re.finditer(r"(?:(?<![\w.])[+-])?(?<![\d.])\d+(?:\.\d+)?(?![\d.])", quote):
        if _number(m.group()) != target:
            continue
        if before.search(quote[max(0, m.start() - 24):m.start()]):
            return True
        if bound["comparison"] == "from" and _RANGE_END.match(quote, m.end()):
            return True
    return False


_SUBJECT = re.compile(r"^\s*(?:(?:the|this)\s+)?(?:passage|quote|source|text|documentation|description|evidence|it)\s*$", re.I)


def _absence_claims(note: str, subjects: set[str]) -> list[bool]:
    """Per clause of the note: whether it claims that the passage states no range or threshold
    at all, with nothing before the absence phrase but the passage itself and nothing after it
    that narrows the claim ("for adults", "below 8"). Naming the rule's own column ("the
    passage for the column") narrows nothing."""
    own = "|".join(re.escape(x) for x in sorted(subjects, key=len, reverse=True) if x)
    about = re.compile(rf"\s+(?:for|of|on|about)\s+(?:the\s+)?(?:column\s+)?`?(?:{own})`?\s*$", re.I) if own else None
    out = []
    for clause in (c for c in re.split(r"[.;!?]+", note.strip()) if c.strip()):
        m = _ABSENCE.search(clause)
        if not m:
            out.append(False)
            continue
        before, after = clause[:m.start()], clause[m.end():].rstrip(" ,:")
        if about:
            before, after = about.sub("", before.rstrip()), about.sub("", after)
        out.append(bool(_SUBJECT.match(before)) and not after.strip())
    return out


def check_critic_absence(rule: dict[str, Any]) -> dict[str, Any]:
    """A Critic note is a model statement too, and is only taken back where code shows it is
    wrong: a note that is one clause, claiming without any qualification that the passage
    states no range or threshold, while the verified quote states every bound with its own
    comparison in front of its number. It is taken off the published record and kept beside it
    (criticNotesContradicted) for the audit. Any other note stays as written. Where such an
    unqualified claim is one part of a longer note, the checked wording of the quote is
    published beside it (criticChecks), without judging the rest of the note. A shared number
    alone proves nothing."""
    bounds = rule.get("bounds") or []
    notes = rule.get("criticNotes") or []
    quote = str(rule.get("quote") or "")
    if not bounds or not notes or rule.get("quoteIntegrity") != "passed" or not quote:
        return rule
    if any(_number(b["value"]) is None for b in bounds) or not all(quote_states(quote, b) for b in bounds):
        return rule
    subjects = {c.split(".", 1)[-1] for c in rule.get("columns") or []}
    claims = {n: _absence_claims(n, subjects) for n in notes}
    refuted = [n for n in notes if claims[n] == [True]]
    remarked = [n for n in notes if n not in refuted and any(claims[n])]
    if not refuted and not remarked:
        return rule
    stated = "; ".join(f"{b.get('label') or 'value'} {b['comparison']} {b['value']}" for b in bounds)
    out = {**rule, "criticNotes": [n for n in notes if n not in refuted]}
    if refuted:
        out["criticNotesContradicted"] = [{"note": n, "reason": f"the verified quote states every bound ({stated})"}
                                          for n in refuted]
    if remarked:
        out["criticChecks"] = [f"checked against the verified quote: it states {stated} in these words: “{quote}”"]
    if not out["criticNotes"]:
        out.pop("criticNotes")
    return out


_NUMBER_TEXT = re.compile(r"\s*[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?\s*")
_SQL_COMPARISON = {"<": "<", "<=": "<=", ">": ">", ">=": ">=", "=": "=", "from": ">=", "to": "<="}


def _is_number(value: Any) -> int:
    """A stored number, or a text that CAST(... AS REAL) reads in full as one number."""
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return 1 if value == value and value not in (float("inf"), float("-inf")) else 0
    return 1 if isinstance(value, str) and _NUMBER_TEXT.fullmatch(value) else 0


def _sql_number(value: Any) -> str:
    text = str(value).strip()
    return text if _NUMBER_TEXT.fullmatch(text) else str(_number(value))


def stored_numbers(conn: Any, table: str, column: str, seconds: float, examples: int = 50,
                   probes: tuple[tuple[str, str], ...] = ()) -> dict[str, Any] | None:
    """How many non-NULL values of a column are numbers, how many of those are stored as text,
    and the most frequent other values. Each probe (comparison, number) counts, among the numbers
    stored as text, the rows a direct comparison and a numeric cast comparison match, and gives one
    stored value on which they differ. A dialect that cannot compare text with a number at all
    (PostgreSQL) records the direct count as None. None if the measurement did not finish in time."""
    from pipeline.engines import SQLITE, Engine, QueryFailed, active
    from pipeline.inventory import QueryTimeout, TimedQuery, quote_ident
    d = active()
    if d is SQLITE:
        conn.create_function("ssq_is_number", 1, _is_number, deterministic=True)
    run, t, c = TimedQuery(conn, seconds), quote_ident(table), quote_ident(column)
    info = conn.column(table, column) if isinstance(conn, Engine) else None
    as_text = d.text_number(c, info)
    try:
        total, numeric, text = run(f"SELECT COUNT(*), {d.count_true(d.number_test(c))}, {d.count_true(as_text)} "
                                   f"FROM {t} WHERE {c} IS NOT NULL")[0]
        e = d.exact(c, info)
        others = run(f"SELECT {e}, COUNT(*) FROM {t} WHERE {c} IS NOT NULL AND NOT {d.number_test(c)} "
                     f"GROUP BY {e} ORDER BY COUNT(*) DESC, {e} LIMIT {int(examples)}")
        compared = []
        for comparison, value in probes if text else ():
            op, v = _SQL_COMPARISON[comparison], _sql_number(value)
            cast = d.cast_real(c)
            try:
                direct, casted = run(f"SELECT {d.count_true(f'{c} {op} {v}')}, {d.count_true(f'{cast} {op} {v}')} "
                                     f"FROM {t} WHERE {as_text}")[0]
                differs = run(f"SELECT {c} FROM {t} WHERE {as_text} AND {d.distinct_from(f'({c} {op} {v})', f'({cast} {op} {v})')} "
                              f"ORDER BY {c} LIMIT 1")
            except QueryFailed:  # the direct comparison is an error in this dialect
                direct, differs = None, []
                casted = run(f"SELECT {d.count_true(f'{cast} {op} {v}')} FROM {t} WHERE {as_text}")[0][0]
            compared.append({"comparison": op, "value": v, "direct": None if direct is None else int(direct),
                             "cast": int(casted), "differsOn": differs[0][0] if differs else None})
    except QueryTimeout:
        return None
    return {"nonNull": int(total), "numeric": int(numeric), "numericText": int(text),
            "others": [(v, int(n)) for v, n in others], "compared": compared}


def _tokens(text: str) -> set[str]:
    return {t for t in re.split(r"[\s,;]+", str(text)) if t}


def check_operand_values(rule: dict[str, Any], measure: Any) -> dict[str, Any]:
    """Numeric bounds need an operand that stores numbers. measure(table, column) gives the
    stored_numbers result. A column without any number cannot be what the bounds compare: its
    operand binding is taken back, the rule stays documented. A column with some other values
    keeps its binding, and those values are named as an open condition, as are stored values
    the verified quote names that the structured rule does not represent. Numbers stored as
    text are not compared by size in SQLite: the rule then states that its bounds compare the
    numeric value (requiredConversions), with the measured difference."""
    bounds = rule.get("bounds") or []
    if not bounds or any(_number(b["value"]) is None for b in bounds):
        return rule
    represented = {str(b.get("label")) for b in bounds if b.get("label")} | \
        {str(c["value"]) for c in rule.get("conditions") or []}
    operands, notes, conversions = list(rule.get("operands") or []), [], []
    probes = tuple(dict.fromkeys((b["comparison"], str(b["value"])) for b in bounds))
    for column in dict.fromkeys(o["column"] for o in operands if not o.get("convertedByCodes")):
        table, name = column.split(".", 1)
        found = measure(table, name, probes)
        if not found:
            continue
        if found.get("numericText"):
            conversions.append(numeric_text_conversion(column, found))
        if not found["others"]:
            continue
        shown = ", ".join(f"`{v}` ({n})" for v, n in found["others"][:5])
        if found["numeric"] == 0:
            labels = sorted(represented & {str(v) for v, _ in found["others"]})
            notes.append(f"the bounds are numbers, but `{column}` stores no number among its {found['nonNull']} "
                         f"non-NULL values ({shown})"
                         + (f"; its values include the labels {', '.join(labels)}, so it holds the class, not the "
                            f"number the bounds compare" if labels else "")
                         + "; the column the bounds apply to is not established")
            operands = [o for o in operands if o["column"] != column]
            continue
        other = found["nonNull"] - found["numeric"]
        notes.append(f"`{column}` also stores values that are not numbers ({shown}; {other} of {found['nonNull']} "
                     f"non-NULL values); the bounds do not say how to treat them, and {active().cast_rejects}")
        named = sorted({str(v) for v, _ in found["others"]} & _tokens(rule.get("quote", "")) - represented)
        if named:
            notes.append("the quoted source also names the stored values " + ", ".join(f"`{v}`" for v in named)
                         + ", which the structured rule does not represent")
    if not notes and not conversions:
        return rule
    out = {**rule, "operands": operands}
    if notes:
        out["openQuestions"] = list(rule.get("openQuestions") or []) + notes
    if conversions:
        out["requiredConversions"] = list(rule.get("requiredConversions") or []) + conversions
    return out


def numeric_text_conversion(column: str, found: dict[str, Any]) -> str:
    """The sentence that a column's numbers are stored as text and the bounds compare their value."""
    name = column.split(".", 1)[1]
    d = active()
    text = (f"`{column}` stores {found['numericText']} of its {found['nonNull']} non-NULL values as numbers written "
            f"as text, and {d.name} {d.text_comparison}")
    shown = [x for x in found.get("compared") or [] if x["direct"] != x["cast"] or x["differsOn"] is not None]
    if shown:
        text += " (" + "; ".join(
            (f"among them `{name} {x['comparison']} {x['value']}` holds for {x['direct']}, "
             if x["direct"] is not None else
             f"among them `{name} {x['comparison']} {x['value']}` cannot be evaluated, ")
            + f"`{d.cast_real(name)} {x['comparison']} {x['value']}` for {x['cast']}"
            + (f", the stored `{x['differsOn']}` being one that differs" if x["differsOn"] is not None else "")
            for x in shown) + ")"
    text += f"; the bounds compare the numeric value, {d.cast_real('`' + column + '`')}"
    if found["numeric"] == found["nonNull"]:
        text += ", which reads every stored value in full, since each is one complete number"
    else:
        text += ", which reads only the numeric values in full; the other values are named separately"
    return text


def check_rules(decided: list[dict[str, Any]], measure: Any) -> list[dict[str, Any]]:
    out = []
    for r in decided:
        if r.get("kind") == "rule":
            r = check_operand_values(check_critic_absence(check_ranges(r)), measure)
        out.append(r)
    return out


def drop_duplicate_relationships(decided: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """A foreign key declared twice gives two identical relationship records: one is kept.
    Two different records with one id are an error, not a duplicate."""
    import json
    seen: dict[str, str] = {}
    out = []
    for r in decided:
        if r.get("kind") == "relationship":
            text = json.dumps(r, sort_keys=True, default=str)
            if r["id"] in seen:
                if seen[r["id"]] != text:
                    raise ValueError(f"two different relationship records with the id {r['id']}")
                continue
            seen[r["id"]] = text
        out.append(r)
    return out
