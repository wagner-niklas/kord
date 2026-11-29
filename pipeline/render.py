"""Render state: frontmatter and body from the same decided records (templates only)."""
from __future__ import annotations

import datetime as _dt
import json
import math
import os
import re
import shutil
from pathlib import Path
from typing import Any

import yaml

from pipeline import twin
from pipeline.decide import GENERIC_SUPPORT_NOTES
from pipeline.config import BASE_IRI, BUNDLE_DIR, PROFILE_DIR, answer_mode, sha256_file
from pipeline.engines import DIALECTS, POSTGRESQL, SQLITE, activate, active
from pipeline.inventory import column_profile_template, date_like, xsd_datatype
from pipeline.joins import fill_measurement_template, measurement_template
from pipeline.sources import slug


def _decimal_text(value: Any) -> str:
    """Canonical lexical form of an xsd:decimal: plain digits, a decimal point, no superfluous
    zeros ("140.0", "0.95"). Turtle writes a decimal in exactly this form, so the graph that
    is written to disk and read again is the same graph, term by term. A value that is not
    a decimal number is returned unchanged and left to the shapes."""
    from decimal import Decimal, InvalidOperation
    try:
        text = format(Decimal(str(value).strip()), "f")
    except InvalidOperation:
        return str(value)
    if "." not in text:
        return text + ".0"
    text = text.rstrip("0")
    return text + "0" if text.endswith(".") else text


def _num(value: Any) -> Any:
    """A REAL value becomes an xsd:decimal with its exact shortest decimal text ("120166.58").
    An xsd:double would not survive: the Turtle writer keeps seven significant digits of a
    double, and the two JSON-LD processors disagree on its last digit. A decimal is carried as
    text by every processor and written unchanged. Non-finite values cannot be decimals and
    become plain text (docs/METHOD.md §7)."""
    if isinstance(value, float):
        return _OneLine({"@value": _decimal_text(repr(value)), "@type": "xsd:decimal"}) if math.isfinite(value) else str(value)
    return value


def column_template() -> str:
    """The profile template of the column measurements in the active dialect."""
    return f"kordp:column-profile-{active().template_suffix}"


def join_template() -> str:
    return f"kordp:join-coverage-{active().template_suffix}"


def check_templates(top_values: int) -> None:
    """The profile vocabulary publishes the measurement queries of every dialect as templates;
    they must be the queries the pipeline runs. A drift stops the build instead of publishing a
    wrong method."""
    graph = json.loads((PROFILE_DIR / "vocab.jsonld").read_text(encoding="utf-8"))["@graph"]
    published = {e["@id"].rsplit("#", 1)[-1]: e.get("sqlQuery") for e in graph if e.get("@type") == "kord:ProfileTemplate"}
    expected = {}
    for dialect in DIALECTS.values():
        with activate(dialect):
            expected[f"column-profile-{dialect.key}"] = column_profile_template(top_values)
            expected[f"join-coverage-{dialect.key}"] = measurement_template()
    for name, sql in expected.items():
        if published.get(name) != sql:
            raise ValueError(f"profile template {name} in vocab.jsonld differs from the pipeline's measurement queries")


POLICY_INTRO = ("A lookup policy is a measurable test of whether a column pair works as a lookup: each referring "
                "row finds exactly one row of the referenced table. A relationship page states for each policy "
                "whether its measured counts pass it. Passing means the counts fit; it does not show that the "
                "relationship is meant.")


def policy_meaning(policy: Any) -> str:
    """What passing the policy means for a join, in one sentence, from its thresholds."""
    nulls = ("a referring row may have no key (NULL)" if policy.allowSourceNulls
             else "every referring row has a key")
    share = 1 - float(policy.minimumCoverage)
    matches = ("and every key finds exactly one referenced row, so an inner join keeps every row" if share == 0 and not policy.allowSourceNulls
               else "and every key finds exactly one referenced row" if share == 0
               else f"and at least {float(policy.minimumCoverage):.0%} of the keys find exactly one referenced row; "
                    "the others match nothing")
    return f"{nulls}, {matches}."


POLICY_FINDINGS = {   # the codes of joins.assess_policy, in words
    "required-source-key-is-null": "some referring rows have no key (NULL)",
    "required-target-key-is-null": "some referenced rows have no key (NULL)",
    "repeated-nonnull-target-values": "the key is not unique in the referenced table, so a row can match several rows",
    "target-uniqueness-not-established": "whether the key is unique in the referenced table was not measured",
    "row-coverage-below-policy": "too few referring rows find a match",
    "distinct-key-coverage-below-policy": "too few distinct keys find a match",
    "row-coverage-from-sample": "the share of matching rows comes from a sample",
    "distinct-key-coverage-from-sample": "the share of matching keys comes from a sample",
    "too-few-nonnull-source-rows": "too few referring rows have a key",
    "too-few-distinct-source-keys": "too few distinct keys to judge",
    "source-measured-on-sample": "the referring table was measured on a sample",
}


def policy_findings(codes: list[str]) -> str:
    return "; ".join(f"{POLICY_FINDINGS.get(c, c)} (`{c}`)" for c in codes)



METHOD_NOTES = {"model-extraction": "Model extraction with a verified quote; the interpretation was not checked independently.",
                "model-proposal": "Model proposal without a source passage."}


def _own_note(note: str) -> str:
    """A support note without the generic text of its extraction method (GENERIC_SUPPORT_NOTES):
    what remains is a note of this statement, such as a data note."""
    for generic in sorted(GENERIC_SUPPORT_NOTES, key=len, reverse=True):
        if note == generic:
            return ""
        if note.startswith(generic + " "):
            return note[len(generic) + 1:]
    return note

def concept_tables(r: dict[str, Any]) -> list[str]:
    """The tables whose rows are a concept's instances: its table, or the parallel tables of one
    class (superstore's regional order tables), or none for a property concept."""
    return list(r.get("tables") or ([r["table"]] if r.get("table") else []))

class _OneLine(dict):
    """A small header node written as one YAML flow mapping, `{'@id': ..., storedValue: ...}`.
    The data and the resulting graph are the same as in block style; only the header is shorter."""


class _HeaderDumper(yaml.SafeDumper):
    pass


# Plain scalars that the YAML 1.2 core schema resolves to null, a boolean, an integer or a float.
# YAML-LD and OKF read a header as YAML 1.2; PyYAML implements YAML 1.1 and leaves some such
# strings unquoted (the SOC code `08`, which YAML 1.1 cannot read as an octal number, becomes the
# integer 8 in YAML 1.2). Every string of this form is therefore quoted (docs/METHOD.md §0).
YAML12_NON_STRING = re.compile(
    r"~|null|Null|NULL|true|True|TRUE|false|False|FALSE|[-+]?[0-9]+|0o[0-7]+|0x[0-9a-fA-F]+"
    r"|[-+]?(\.[0-9]+|[0-9]+(\.[0-9]*)?)([eE][-+]?[0-9]+)?|[-+]?\.(inf|Inf|INF)|\.nan|\.NaN|\.NAN")


def _represent_str(dumper: yaml.SafeDumper, data: str) -> yaml.ScalarNode:
    if YAML12_NON_STRING.fullmatch(data):
        return dumper.represent_scalar("tag:yaml.org,2002:str", data, style="'")
    return dumper.represent_str(data)


_HeaderDumper.add_representer(str, _represent_str)
_HeaderDumper.add_representer(
    _OneLine, lambda dumper, data: dumper.represent_mapping("tag:yaml.org,2002:map", data, flow_style=True))
_HeaderDumper.add_representer(
    list, lambda dumper, data: dumper.represent_sequence(
        "tag:yaml.org,2002:seq", data,
        flow_style=True if all(isinstance(x, (str, int, float)) for x in data) else None))


def build_time() -> str:
    """The time of the build activity: SOURCE_DATE_EPOCH if set (reproducible-builds.org; a
    rebuild sets it once for every bundle of a publication, and a replay sets the published
    value, so that its bundles are byte-identical), the current time otherwise."""
    epoch = os.environ.get("SOURCE_DATE_EPOCH", "").strip()
    moment = (_dt.datetime.fromtimestamp(int(epoch), _dt.timezone.utc) if epoch
              else _dt.datetime.now(_dt.timezone.utc))
    return moment.strftime("%Y-%m-%dT%H:%M:%SZ")


def _sentence(text: str) -> str:
    """A note as a sentence: capital first letter, one closing full stop."""
    text = str(text).strip().rstrip(".")
    return (text[:1].upper() + text[1:] + ".") if text else text


def _md_escape(text: Any) -> str:
    return str(text).replace("|", "\\|").replace("\r\n", " ").replace("\r", " ").replace("\n", " ")


def _short(value: Any, limit: int = 40) -> str:
    """A minimum or maximum as shown in the Columns table: long free text is cut, the header keeps it whole."""
    if value is None:
        return ""
    text = " ".join(str(value).split()) if isinstance(value, str) and not str(value).isprintable() else str(value)
    return text if len(text) <= limit else text[:limit].rstrip() + "…"


class Renderer:
    def __init__(self, ctx: Any, decided: list[dict[str, Any]]):
        self.ctx = ctx
        # relationships in the order of their IDs, wherever they come from (declared, original
        # schema, proposals): the pages of one database read the same in every dialect
        slots = [i for i, r in enumerate(decided) if r["kind"] == "relationship"]
        for i, r in zip(slots, sorted((decided[i] for i in slots), key=lambda r: r["id"])):
            decided[i] = r
        self.decided = decided
        self.db_slug = slug(ctx.db_name)
        self.base = f"{BASE_IRI}{ctx.cfg.benchmark}/{self.db_slug}/"
        # where the bundle will live, for its relative links: under bundles/ for a staged build
        # (--publish-root), which moves there unchanged, else where this build writes it
        self.final_dir: Path = ((BUNDLE_DIR / ctx.cfg.benchmark) if ctx.cfg.publish_root else ctx.cfg.output_dir) / self.db_slug
        self.out_dir: Path = ctx.work / "staging" / self.db_slug  # published only after validation
        self.scope = "scopes/snapshot-v1"
        self.activity = f"activities/build-{ctx.cfg.run_id}"
        self.pages: list[str] = []
        self.page_meta: dict[str, tuple[str, str]] = {}
        self.t_slug = ctx.table_slugs
        # names as the SQLite twin spells them: PostgreSQL folds `reportsTo` to `reportsto`, and
        # a predicate named from the column would lose its word boundaries (pipeline/twin.py)
        self.original_spelling: dict[str, str] = {}
        twin_structure = twin.state_output(ctx, "Structure") if getattr(ctx.cfg, "twin_run", "") else None
        for t in (twin_structure or {}).get("tables", []):
            self.original_spelling[t["name"].lower()] = t["name"]
            for c in t["columns"]:
                self.original_spelling.setdefault(c["name"].lower(), c["name"])

    # -- helpers -------------------------------------------------------------------------
    def value_page(self, table: str, column: str) -> str:
        return f"values/{self.t_slug[table]}-{self.ctx.column_slugs[table][column]}"

    def col_id(self, table: str, column: str) -> str:
        return f"tables/{self.t_slug[table]}#{self.ctx.column_slugs[table][column]}"

    def col_link(self, qualified: str) -> str:
        """`table.column` as a link to its table page (pages sit one folder deep); the column
        fragment stays in the graph IDs only, so the Markdown tables carry no HTML."""
        table = qualified.split(".", 1)[0]
        return f"[`{qualified}`](../tables/{self.t_slug[table]}.md)"

    @staticmethod
    def passage_link(passage: str) -> str:
        page, _, anchor = passage.partition("#")
        return f"[`{passage}`](../{page}.md{'#' + anchor if anchor else ''})"

    def documented_in(self, record: dict[str, Any]) -> str:
        if record.get("passages"):   # a rule documented in the same words for several tables
            return (f"Documented in the same words in {', '.join(self.passage_link(p) for p in record['passages'])}: "
                    f"“{record['quote']}”\n")
        also = "".join(f"Also documented in {self.passage_link(x['passage'])}" + (f": “{x['quote']}”" if x.get("quote") else "")
                       + "\n" for x in record.get("alsoDocumentedIn") or [])
        return f"Documented in {self.passage_link(record['passage'])}: “{record['quote']}”\n" + (f"\n{also}" if also else "")

    def header(self, page_type: str, rid: str, rdf_type: Any, title: str, description: str) -> dict[str, Any]:
        self.pages.append(rid)
        self.page_meta[rid] = (title, description)
        # `generated` as OKF v0.3 defines it (§5.2): the actor `by` and the time `at`; its `@id` is the
        # build activity that dataset.jsonld describes (docs/DECISIONS-2026-11-23.md, O2)
        return {"type": page_type, "title": title, "description": description,
                "@context": ["../context.jsonld", {"@base": self.base}],
                "@id": rid, "@type": rdf_type, "isPartOf": "./", "page": f"{rid}.md",
                "generated": _OneLine({"@id": self.activity, "by": f"kord-builder/{self.ctx.code_hash[:12]}",
                                       "at": build_time()})}

    def write(self, rid: str, frontmatter: dict[str, Any], body: str) -> None:
        path = self.out_dir / f"{rid}.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        # no line wrapping: a statement or a stored value stays on one line, so a text search
        # finds it whole and no value is split across two header lines
        head = yaml.dump(frontmatter, Dumper=_HeaderDumper, sort_keys=False, allow_unicode=True, width=1 << 20)
        path.write_text(f"---\n{head}---\n\n{body.rstrip()}\n", encoding="utf-8")

    def evidence_for(self, record: dict[str, Any], table: str | None) -> list[str]:
        if record.get("passages"):
            return list(record["passages"])
        if record.get("passage"):   # with the passages of a rule documented twice (merge_duplicate_rules)
            return [record["passage"]] + [x["passage"] for x in record.get("alsoDocumentedIn") or []]
        refs = ["references/database-snapshot"]
        if table:
            refs.insert(0, f"references/database-schema#{self.t_slug[table]}")
        return refs

    def claim(self, record: dict[str, Any], statement: str, about: str | list[str], table: str | None) -> dict[str, Any]:
        c: dict[str, Any] = {"@id": record["id"], "@type": "Claim", "statement": statement, "about": about,
                             "scope": self.scope, "evidenceBasis": record["evidenceBasis"],
                             "evidence": self.evidence_for(record, table), "lifecycle": record["lifecycle"],
                             "extractionMethod": record.get("extractionMethod", "model-proposal")}
        for key in ("quoteIntegrity", "dataCrossCheck", "quote"):
            if record.get(key):
                c[key] = record[key]
        check = record.get("crossCheck")
        if check and "populationSize" in check:  # the data check with its population and counts
            c["profile"] = {"@type": "Profile", "snapshot": "references/database-snapshot",
                            "sampled": False, "populationSize": check["populationSize"],
                            "validValueCount": check["validValueCount"], "invalidValueCount": check["invalidValueCount"],
                            "sqlQuery": check["sqlQuery"],
                            "description": check.get("description") or
                            "Character-pattern check on every non-NULL value; not a calendar validity check."}
        if record.get("field") == "aggregation":  # the structured form of the statement
            t = record["table"]
            c["aggregation"] = record["aggregation"]
            if record.get("over"):
                c["aggregatedOver"] = self.col_id(t, record["over"])
            if record.get("per"):
                c["aggregatedPer"] = [self.col_id(t, x) for x in record["per"]]
            if record.get("cumulative") is not None:
                c["cumulative"] = record["cumulative"]
            if record.get("rankWithin"):
                c["rankWithin"] = [self.col_id(t, x) for x in record["rankWithin"]]
            if record.get("ratioOf"):
                c["ratioNumerator"], c["ratioDenominator"] = (self.col_id(t, x) for x in record["ratioOf"])
                if record.get("ratioScale"):
                    c["ratioScale"] = record["ratioScale"]
            if record.get("unitSelector"):
                c["unitSelector"] = self.col_id(t, record["unitSelector"])
        assessment: dict[str, Any] = {"@type": "Assessment",
                                      "supportState": record.get("supportState", "unknown")}
        rationale = self.rationale(record)
        if rationale:
            assessment["rationale"] = rationale
        c["assessment"] = _OneLine(assessment)
        return c

    @staticmethod
    def rationale(record: dict[str, Any]) -> str:
        """Every qualification of a claim, identical in the header and the body. The generic note of
        an extraction method follows from the claim's axes and is not repeated per statement
        (docs/DECISIONS-2026-11-23.md §2 and §7, fix 7); a data or Critic note stays."""
        own = _own_note(record.get("supportNote") or "")
        notes = ([own] if own else []) + \
            [f"Critic: {n}" for n in record.get("criticNotes", [])] + \
            [f"Code check: {_sentence(n)}" for n in record.get("criticChecks", [])]
        return " ".join(notes)

    def note(self, record: dict[str, Any]) -> str:
        """Inline note for list items."""
        text = self.rationale(record)
        return f" Note: {text}" if text else ""

    @staticmethod
    def shared_notes(records: list[dict[str, Any]]) -> dict[str, str]:
        """Extraction method -> what it means, for the methods of this page's statements: the
        legend under the table says it once instead of a note at every statement."""
        methods = {r.get("extractionMethod", "model-proposal") for r in records}
        return {m: METHOD_NOTES[m] for m in sorted(methods) if m in METHOD_NOTES}

    def cell_note(self, record: dict[str, Any], shared: dict[str, str], used: set[str]) -> str:
        """Note inside a table cell: the statement's own data or Critic note; what its extraction
        method means is in the legend under the table."""
        method = record.get("extractionMethod", "model-proposal")
        if method in shared:
            used.add(method)
        return self.note(record)

    @staticmethod
    def legend_text(shared: dict[str, str], used: set[str]) -> str:
        return " ".join(f"Statements marked `{method}`: {shared[method]}" for method in sorted(used))

    def note_paragraph(self, record: dict[str, Any]) -> list[str]:
        text = self.rationale(record)
        return [f"Note: {text}\n"] if text else []

    @staticmethod
    def status(record: dict[str, Any]) -> str:
        bits = [record["lifecycle"], record["evidenceBasis"], record.get("extractionMethod", "")]
        if record.get("dataCrossCheck"):
            check = record.get("crossCheck") or {}
            if "populationSize" in check and record.get("field") == "aggregation":
                counts = (f": {check['validValueCount']} of {check['populationSize']} hold "
                          f"({check['description'].rstrip('.')})")
                if record["lifecycle"] != "accepted":   # the data fit the structure; that proves no aggregation
                    bits.append(f"data fit{counts}; a fit, not a proof of how it aggregates"
                                if record["dataCrossCheck"] == "passed" else f"data check {record['dataCrossCheck']}{counts}")
                    return ", ".join(b for b in bits if b)
            else:
                counts = (f" on all {check['populationSize']} non-NULL values, {check['invalidValueCount']} not matching"
                          if "populationSize" in check else "")
            bits.append(f"data check {record['dataCrossCheck']}{counts}")
        return ", ".join(b for b in bits if b)

    # -- pages ---------------------------------------------------------------------------
    def render(self) -> dict[str, Any]:
        check_templates(self.ctx.cfg.limits.top_values)
        if self.out_dir.exists():
            shutil.rmtree(self.out_dir)
        self.out_dir.mkdir(parents=True)
        shutil.copyfile(PROFILE_DIR / "context.jsonld", self.out_dir / "context.jsonld")
        graph_dir = self.out_dir / "graph"
        graph_dir.mkdir()
        shutil.copyfile(PROFILE_DIR / "shapes.ttl", graph_dir / "shapes.ttl")
        shutil.copyfile(PROFILE_DIR / "execution.shapes.ttl", graph_dir / "profile.shapes.ttl")
        self.references()
        for table in self.ctx.struct["tables"]:
            self.table_page(table)
        for r in self.decided:
            if r["kind"] == "relationship":
                self.relationship_page(r)
            elif r["kind"] == "concept":
                self.concept_page(r)
            elif r["kind"] == "rule":
                self.rule_page(r)
        self.dictionary_pages()
        self.policy_pages()
        self.conceptual_model()
        self.dataset()
        self.index()
        self.log()
        return {"bundle": str(self.out_dir), "pages": sorted(self.pages)}

    def conceptual_model(self) -> None:
        """graph/conceptual-model.ttl: entities, relationships and attributes in RDF/OWL terms
        (pipeline/conceptual_model.py), with canonical blank node labels like the other graph files."""
        from pipeline import conceptual_model
        from pipeline.validate import canonical_graph
        canonical_graph(conceptual_model.build(self)).serialize(self.out_dir / conceptual_model.FILE, format="turtle")

    def references(self) -> None:
        snap = self.ctx.snapshot
        rid = "references/database-snapshot"
        d = active()
        server = d is not SQLITE
        fm = self.header("reference", rid, "Reference", "Database snapshot",
                         f"Read-only {d.name} database {snap['namespace']} as inspected by this build." if server else
                         f"Read-only SQLite file {snap['file']} as inspected by this build.")
        fm.update({"sourceKind": "database-snapshot", "resource": f"{d.key}://{self.db_slug}",
                   "sourceFileSha256": snap["sha256"], "lifecycle": "accepted"})
        rows = "\n".join(f"| `{t['name']}` | {self.ctx.profiles.get(t['name'], {}).get('rowCount')} |"
                         for t in self.ctx.struct["tables"])
        if server:
            missing = snap.get("missingTables") or []
            intro = (f"{d.name} {snap['engineVersion']}, namespace `{snap['namespace']}`"
                     + (f", the tables of `{self.ctx.db_name}` (those with a description file)" if missing is not None
                        and snap['namespace'] != self.ctx.db_name else "")
                     + f"; content SHA-256 `{snap['sha256']}` over the row count and a checksum of every table. "
                     f"Inspected by a user that may only read."
                     + (f" The description files also describe {', '.join(f'`{m}`' for m in missing)}, which this "
                        f"database does not contain." if missing else ""))
        else:
            intro = (f"File `{snap['file']}`, SHA-256 `{snap['sha256']}`, "
                     f"{snap['bytes']} bytes. Inspected with SQLite {snap['sqliteVersion']} in read-only mode.")
        self.write(rid, fm, f"# Database snapshot\n\n{intro}\n\n"
                            f"| Table | Rows |\n|---|---|\n{rows}\n")
        for rid, title, passages, kind, about in (
                ("references/database-schema", f"Declared {d.name} schema", self.ctx.ddl_passages, "declared-schema",
                 f"The CREATE TABLE statements of the database, read from its {d.name} catalog, one passage per table."
                 if server else
                 "The CREATE statements of the database as stored in its SQLite catalog, one passage per table."),
                ("references/original-schema", "Original SQLite schema",
                 (self.ctx.sources.get("original") or {}).get("passages", []), "original-schema",
                 f"The CREATE TABLE statements of the database's original SQLite file "
                 f"{(self.ctx.sources.get('original') or {}).get('file')}, from which the {d.name} database was "
                 f"made, one passage per table; it declares foreign keys that the {d.name} catalog leaves out."),
                ("references/database-description", "Database description files", self.ctx.sources["passages"],
                 "benchmark-database-description",
                 "The description files that come with the database, one passage per documented column; "
                 "statements of this bundle quote them as evidence.")):
            if not passages:
                continue
            fm = self.header("reference", rid, "Reference", title, about)
            fm.update({"sourceKind": kind, "lifecycle": "accepted", "passage": [
                {"@id": p["id"], "@type": "Passage", "locator": p["locator"], "text": p["text"],
                 "textKind": p["textKind"], "sourceVersion": p["sourceVersion"],
                 "passageSha256": p["passageSha256"], "label": f"{title}: {p['id'].split('#', 1)[1]}"}
                for p in passages]})
            body = [f"# {title}\n"]
            provenance = self.ctx.sources.get("provenance") if rid == "references/database-description" else None
            if provenance:
                fm.update(self.provenance_header(provenance))
                body.append(self.provenance_body(provenance))
            for p in passages:
                body.append(f"## {p['id'].split('#', 1)[1]}\n\nLocator: `{p['locator']}`\n\n```text\n{p['text']}\n```\n")
            self.write(rid, fm, "\n".join(body))

    def provenance_header(self, prov: dict[str, Any]) -> dict[str, Any]:
        """Where descriptions taken from another release come from, recorded once."""
        origin = prov["origin"]
        return {
            "prov:wasDerivedFrom": {"@id": origin["url"], "label": origin["label"],
                                    "sourceFileSha256": origin["archiveSha256"], "resource": origin["path"]},
            "snapshot": "references/database-snapshot",
            "scopeNote": self.provenance_note(prov),
        }

    @staticmethod
    def provenance_note(prov: dict[str, Any]) -> str:
        origin = prov["origin"]
        return (f"Description files taken unchanged from {origin['label']} ({origin['path']}, archive SHA-256 "
                f"{origin['archiveSha256']}) and used with {prov['target']['label']} "
                f"(snapshot SHA-256 {prov['target']['snapshotSha256']}).")

    def provenance_body(self, prov: dict[str, Any]) -> str:
        files = "\n".join(f"| `{name}` | `{sha}` |" for name, sha in sorted(prov["files"].items()))
        return (f"## Provenance\n\n{self.provenance_note(prov)} Source: <{prov['origin']['url']}>.\n\n"
                f"| File | SHA-256 |\n|---|---|\n{files}\n")

    @staticmethod
    def stored_note(info: dict[str, Any]) -> str | None:
        """Measured storage pattern of a text column: a date format or numbers kept as text."""
        if info.get("format"):
            return f"Stored as text in the date format {info['format']}."
        if info.get("storedAs"):
            return (f"Stored as text: {info['storedAs']}. Min and Max compare these values as text, "
                    "not by size (`9.5` comes after `10.2`).")
        if info.get("shapes"):
            forms = info["shapes"]["forms"]
            listed = ", ".join(f"like `{_md_escape(v)}` ({n} rows)" for v, n in forms)
            return (f"Stored as text in {len(forms)} form{'s' if len(forms) > 1 else ''} "
                    f"(of {info['shapes']['rows']} non-NULL rows): {listed}. Min and Max compare these "
                    f"values as text, not by size.")
        return None

    @staticmethod
    def bound(info: dict[str, Any], key: str) -> str:
        """The Min or Max cell; marked when it compares numbers stored as text as text (2026-11-21:
        formula_1 `fastestlapspeed` showed min 100.615 and max 91.610)."""
        cell = _md_escape(_short(info.get(key)))
        return f"{cell} (as text)" if cell and (info.get("storedAs") or info.get("shapes")) else cell

    def frequent_values(self, info: dict[str, Any], key_column: bool = False) -> tuple[list[list[Any]], bool]:
        """Which measured frequent values of a column are published, and whether they are all
        its distinct values (docs/METHOD.md §7). A key or reference column lists its values only
        when the list is complete, because a selection of identifiers says nothing. Apart from
        that the decision uses measured numbers only:
        - up to `top_values` distinct values: the complete list;
        - (nearly) every value occurs once: nothing, the column identifies rows;
        - the most frequent values cover `frequent_min_coverage` of the non-NULL rows: that list;
        - otherwise a few most frequent values of a text column show how it is spelled, if the most
          frequent one occurs at least `frequent_min_top_count` times; numbers, dates and number
          text get nothing, because minimum and maximum say more.
        An incomplete list leaves out values that occur only once: they are not frequent, their
        choice among equally rare values would be arbitrary, and rare values can be sensitive.
        Free text (long, multi-line or unprintable values) is never listed."""
        lim = self.ctx.cfg.limits
        values = info.get("frequentValues") or []
        non_null = (info.get("populationSize") or 0) - (info.get("nullCount") or 0)
        distinct = info.get("distinctCount") or 0
        if not values or non_null <= 0:
            return [], False

        def listable(value: Any) -> bool:
            return not isinstance(value, str) or (len(value) <= lim.frequent_value_chars and value.isprintable())

        complete = distinct <= lim.top_values and len(values) == distinct
        if not complete:
            if key_column or values[0][1] < lim.frequent_min_top_count:
                return [], False
            if distinct >= lim.frequent_max_distinct_share * non_null:
                return [], False
            covered = sum(n for _, n in values) / non_null
            limit = lim.top_values
            if covered < lim.frequent_min_coverage:
                if not all(isinstance(v, str) for v, _ in values) or date_like(info) or info.get("storedAs"):
                    return [], False
                limit = lim.frequent_text_examples
            values = [[v, n] for v, n in values if n > 1][:limit]
        shown = [[v, n] for v, n in values if listable(v)]
        return shown, complete and len(shown) == len(values)

    @staticmethod
    def value_text(value: Any) -> str:
        if value == "":
            return "(empty string)"
        text = str(value)
        return f"`` {text} ``" if "`" in text else f"`{text}`"

    CODES_IN_ROW = 12
    ROLE_WORDS = {"reference": "refers to", "label": "names", "identifier": "identifies",
                  "measurement": "measurement of", "time": "time of"}

    def concept_roles(self, table: str) -> tuple[list[dict[str, Any]], dict[str, list[str]]]:
        """The entity concepts whose instances are rows of `table`, and per column of it the roles
        it plays in concepts, for the column's row on the table page."""
        entities = [r for r in self.decided if r["kind"] == "concept" and table in concept_tables(r)]
        roles: dict[str, list[str]] = {}
        for r in self.decided:
            if r["kind"] != "concept":
                continue
            # the entity's naming columns, so that a page that only refers to it still says how
            # an instance is named (the agent often reads only the referring table)
            names = [x["column"] for x in r.get("bindings") or []
                     if x.get("role") == "label" and r.get("table") and x["column"].split(".", 1)[0] == r["table"]]
            for b in r.get("bindings") or []:
                t, column = b["column"].split(".", 1)
                if t == table and b.get("role"):
                    named = (f"; a {r['label']} is named by {', '.join(f'`{n}`' for n in names)}"
                             if b["role"] == "reference" and names else "")
                    roles.setdefault(column, []).append(
                        f"{self.ROLE_WORDS.get(b['role'], b['role'])} concept [{self.concept_title(r)}](../{r['id']}.md): "
                        f"{b['records'].rstrip('.')} ({r['lifecycle']}){named}")
        return entities, roles

    def relationship_meaning(self, rel: dict[str, Any]) -> tuple[dict[str, Any], str] | None:
        """What a referenced row is for a referring row, e.g. "driver who achieved the race result":
        the reference binding of the referring column in the concept of the referenced table."""
        if len(rel["pairs"]) != 1:
            return None
        column = f"{rel['sourceTable']}.{rel['pairs'][0][0]}"
        for r in self.decided:
            if r["kind"] == "concept" and rel["targetTable"] in concept_tables(r):
                for b in r.get("bindings") or []:
                    if b["column"] == column and b.get("role") == "reference" and b.get("records"):
                        return r, b["records"].rstrip(".")
        return None

    def code_summaries(self, table: str) -> dict[str, str]:
        """Column -> one line with its documented codes and meanings, linked to the values page.
        A code that is not accepted carries its lifecycle; a long list shows its first codes."""
        by_column: dict[str, list[dict[str, Any]]] = {}
        for r in self.decided:
            if r["kind"] == "dictionary-entry" and r["table"] == table:
                by_column.setdefault(r["column"], []).append(r)
        lines = {}
        for column, entries in by_column.items():
            shown = []
            for r in entries[:self.CODES_IN_ROW]:
                text = self.value_text(r["code"]) + (f" = {r['meaning']}" if r.get("meaning") else "")
                if r["lifecycle"] != "accepted":
                    text += f" ({r['lifecycle']})"
                if r.get("criticNotes"):
                    # the stored code passed its data check; the meaning was disputed, and the
                    # summary must not read as settled where the values page does not
                    text += " (meaning disputed, see the values page)"
                shown.append(text)
            more = len(entries) - len(shown)
            link = f"[{'all ' + str(len(entries)) + ' codes' if more else 'codes with quotes'}](../{entries[0]['page']}.md)"
            lines[column] = (f"documented codes: {'; '.join(shown)}{f'; … {more} more' if more else ''} ({link})")
        return lines

    def table_page(self, table: dict[str, Any]) -> None:
        name = table["name"]
        rid = f"tables/{self.t_slug[name]}"
        prof = self.ctx.profiles.get(name, {})
        records = [r for r in self.decided if r.get("table") == name and r["kind"] in ("table-claim", "column-claim", "alias", "gap")]
        fk_cols = {c for fk in table["foreignKeys"] for c in fk["sourceColumns"]}
        ref_cols = {a for r in self.decided if r["kind"] == "relationship" and r["sourceTable"] == name
                    and r["source"] != "declared" for a, _ in r["pairs"]} - fk_cols
        # columns that identify rows or refer to them: primary key parts and both sides of every
        # published relationship. Their values are identifiers; only a complete list is published.
        key_cols = set(table["primaryKey"]) | fk_cols
        for r in self.decided:
            if r["kind"] == "relationship":
                key_cols |= {a for a, _ in r["pairs"]} if r["sourceTable"] == name else set()
                key_cols |= {b for _, b in r["pairs"]} if r["targetTable"] == name else set()
        aliases = {r["column"]: r["text"] for r in records if r["kind"] == "alias"}
        columns = []
        body_cols = ["| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |",
                     "|---|---|---|---|---|---|---|---|---|"]
        variant_notes: list[str] = []
        # every statement about a column, with its status, quote and qualifications, for the column's row
        cells: dict[str, list[str]] = {}
        shared = self.shared_notes([r for r in records if r["kind"] in ("column-claim", "table-claim")])
        used: set[str] = set()
        column_claims: dict[str, list[dict[str, Any]]] = {}   # the same statements for the header
        for r in sorted((r for r in records if r["kind"] == "column-claim"), key=lambda r: r["field"] != "description"):
            text = " ".join(x for x in (r["text"], r.get("measured")) if x)
            column_claims.setdefault(r["column"], []).append(self.claim(r, text, self.col_id(name, r["column"]), name))
            quote = f" Quote: “{r['quote']}”" if r.get("quote") else ""
            prefix = f"{r['field'].replace('_', ' ')}: "
            label = "" if r["field"] == "description" or r["text"].lower().startswith(prefix) else prefix
            cells.setdefault(r["column"], []).append(f"{label}{text} ({self.status(r)}){quote}{self.cell_note(r, shared, used)}")
        # Documented code meanings also stand in the column's row, where a reader of the table looks;
        # the values page keeps every code with its quote, status and data check.
        for column, line in self.code_summaries(name).items():
            cells.setdefault(column, []).append(line)
        entities, concept_roles = self.concept_roles(name)
        for column, lines in concept_roles.items():
            cells.setdefault(column, []).extend(lines)
        for c in table["columns"]:
            info = prof.get("columns", {}).get(c["name"], {})
            values_cell = ""
            col: dict[str, Any] = {"@id": self.col_id(name, c["name"]), "@type": "Column", "name": c["name"],
                                   "belongsToTable": rid, "sqlType": c["sqlType"], "position": c["position"],
                                   "required": c["provenNotNull"], "declaredNotNull": c["declaredNotNull"],
                                   "datatype": xsd_datatype(c), "label": f"{name}.{c['name']}",
                                   "evidence": [f"references/database-schema#{self.t_slug[name]}"]}
            if c["pkPosition"]:
                col["primaryKeyPosition"] = c["pkPosition"]
            role = ("identifier" if c["name"] in table["primaryKey"] else "reference" if c["name"] in fk_cols
                    else "time" if date_like(info) else None)
            if role:
                col["semanticRole"] = role
            if c["name"] in aliases:
                col["altLabel"] = aliases[c["name"]]
            if info and not info.get("inconclusive"):
                p: dict[str, Any] = {"@type": "Profile",
                                     "snapshot": "references/database-snapshot",
                                     "populationSize": info["populationSize"], "nullCount": info["nullCount"],
                                     "distinctCount": info["distinctCount"], "sampled": bool(info.get("sampled"))}
                p["profileTemplate"] = column_template()
                if info.get("sampled"):
                    p.update({"sampleMethod": prof["sample"]["method"], "sampleSize": info["populationSize"]})
                for k in ("minValue", "maxValue"):
                    if info.get(k) is not None:
                        p[k] = _num(info[k])
                stored = self.stored_note(info)
                if stored:
                    p["description"] = stored
                shown, complete = self.frequent_values(info, key_column=c["name"] in key_cols)
                if shown:
                    p["frequentValue"] = [_OneLine({"@type": "ValueCount",
                                                    "storedValue": _num(v), "valueRowCount": n})
                                          for v, n in shown]
                    p["frequentValuesComplete"] = complete
                    non_null = info["populationSize"] - info["nullCount"]
                    share = sum(n for _, n in shown) * 100 // non_null
                    scope = ("the only value" if complete and info["distinctCount"] == 1 else
                             f"all {info['distinctCount']} values" if complete else
                             f"{'the' if len(shown) == 1 else len(shown)} most frequent of {info['distinctCount']} values, "
                             f"{share if share else 'under 1'}% of the non-NULL rows")
                    values_cell = f"{scope}: " + ", ".join(f"{self.value_text(v)} ({n})" for v, n in shown)
                folded = info.get("foldedDistinctCount")
                if folded and folded < info["distinctCount"]:
                    p["foldedDistinctCount"] = folded
                    variant_notes.append(f"`{c['name']}` has {info['distinctCount']} distinct values, "
                                         f"{folded} when case and surrounding spaces are ignored")
                equal = info.get("collationDistinctCount")
                if equal and equal < info["distinctCount"]:
                    p["collationDistinctCount"] = equal
                    p["comparisonCollation"] = info["collation"]
                    variant_notes.append(f"{active().name} compares `{c['name']}` under its collation "
                                         f"{info['collation']}, in which `=`, `IN`, `GROUP BY` and `DISTINCT` treat its "
                                         f"{info['distinctCount']} stored values as {equal} (case and accents ignored)")
                col["profile"] = p
            if c["name"] in column_claims:
                col["claim"] = column_claims.pop(c["name"])
            columns.append(col)
            key = ", ".join(k for k, on in (("PK", c["pkPosition"]), ("FK", c["name"] in fk_cols),
                                            ("ref", c["name"] in ref_cols)) if on)
            body_cols.append(f"| `{_md_escape(c['name'])}` | {c['sqlType'] or '–'} | {key} | "
                             f"{info.get('nullCount', '?')} | {info.get('distinctCount', '?')} | "
                             f"{self.bound(info, 'minValue')} | {self.bound(info, 'maxValue')} | "
                             f"{_md_escape(values_cell)} | {_md_escape(' <br> '.join(cells.pop(c['name'], [])))} |")
        fm = self.header("table", rid, "Table", name, f"{active().name} table {name} with {len(table['columns'])} columns.")
        fm.update({"resource": f"{active().key}://{self.db_slug}/{name}",
                   "tableSchema": {"@type": "Schema", "hasColumn": columns,
                                   **({"primaryKey": table["primaryKey"]} if table["primaryKey"] else {})},
                   "foreignKey": [r["id"] for r in self.decided if r["kind"] == "relationship"
                                  and r.get("source") == "declared" and r["sourceTable"] == name] or None,
                   "snapshot": "references/database-snapshot", "lifecycle": "accepted"})
        if fm["foreignKey"] is None:
            del fm["foreignKey"]
        if prof.get("rowCount") is not None:
            fm["rowCount"] = prof["rowCount"]
        keys = [{"@id": f"{rid}#key-{i}", "@type": "Key", "label": f"Declared unique key {', '.join(k)}",
                 "keyKind": "alternate", "keyColumn": [self.col_id(name, c) for c in k], "declared": True,
                 "evidence": [f"references/database-schema#{self.t_slug[name]}"]}
                for i, k in enumerate(table["uniqueKeys"], start=1)]
        if keys:
            fm["alternateKey"] = keys
        claims, table_lines = [], []
        for r in records:
            if r["kind"] == "table-claim":
                claims.append(self.claim(r, r["text"], rid, name))
                table_lines.append(f"- **{r['field'].replace('_', ' ')}** ({self.status(r)}): {r['text']}"
                                   f"{self.cell_note(r, shared, used)}")
        claims += [c for left in column_claims.values() for c in left]   # a column the table does not have
        if claims:
            fm["claim"] = claims
        gaps = [r for r in records if r["kind"] == "gap"]
        if gaps:
            fm["knowledgeGap"] = [{"@id": g["id"], "@type": "KnowledgeGap", "label": g["label"],
                                   "description": g["question"], "scope": self.scope,
                                   "about": [self.col_id(*a.split(".", 1)) for a in g["affected"]]} for g in gaps]
        # what the table is and what one row represents come first; then one row per column
        # with its measured profile, its frequent values and every statement about it
        body = [f"# Table `{name}`\n"]
        if table_lines:
            body.append("\n".join(table_lines) + "\n")
        for e in entities:
            names = [b["column"].split(".", 1)[1] for b in e.get("bindings") or []
                     if b.get("role") == "label" and b["column"].split(".", 1)[0] == name]
            body.append(f"Each row is one [{self.concept_title(e)}](../{e['id']}.md) ({e['lifecycle']}): {e['definition']}"
                        + (f" Named by {', '.join(f'`{n}`' for n in names)}." if names else "") + "\n")
        body += [f"Rows: {prof.get('rowCount', 'unknown')}."
                 + (f" Profiles use a sample ({prof['sample']['method']})." if prof.get("sampled") else "") + "\n",
                 "## Columns\n", "\n".join(body_cols) + "\n",
                 "Frequent values are given as stored, with the number of rows that hold them"
                 + (" in the sample" if prof.get("sampled") else "") + "; NULL is not counted. Long text values are "
                 "shortened (…). Key: PK primary key, "
                 "FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). "
                 "Each description carries its status: lifecycle, evidence basis and how it was obtained."
                 + (" " + self.legend_text(shared, used) if used else "") + "\n"]
        stored = [(c["name"], self.stored_note(prof.get("columns", {}).get(c["name"], {}))) for c in table["columns"]]
        if any(note for _, note in stored):
            body.append("Measured storage patterns: " + " ".join(f"`{n}`: {note}" for n, note in stored if note) + "\n")
        if aliases:
            body.append("Documented alternative names: " + "; ".join(f"`{k}`: {v}" for k, v in aliases.items()) + "\n")
        if table["uniqueKeys"]:
            body.append("Declared unique keys: " + "; ".join(", ".join(k) for k in table["uniqueKeys"]) + "\n")
        if table.get("originalKeys"):
            body.append("Keys from the original SQLite schema of the database, not declared by this server; the "
                        "server's data hold them at this snapshot (no duplicate, and no NULL in a primary key): "
                        + "; ".join(f"{'primary key' if k['kind'] == 'primaryKey' else 'unique key'} "
                                    f"{', '.join(f'`{c}`' for c in k['columns'])}"
                                    + (f" (the server declares it as a {k['declaredByServerAs']})"
                                       if k.get("declaredByServerAs") else "") for k in table["originalKeys"])
                        + " ([original schema](../references/original-schema.md)).\n")
        if variant_notes:
            # the measurement shows that values fold together, not that they mean the same
            # what SQL does with them, and that their meaning is open; no advice to merge them
            if active() is SQLITE or active() is POSTGRESQL:
                behaviour = ("SQL compares the stored strings, so a filter or GROUP BY treats them as different "
                             "values; that they mean the same is not documented.")
            else:  # MySQL: the column's collation decides; the counts above say how far it merges
                behaviour = ("Where the collation merges spellings, a filter or GROUP BY treats them as one value; "
                             "everywhere else SQL compares the stored strings. That they mean the same is not "
                             "documented.")
            body.append("Values that differ only in case or surrounding spaces: " + "; ".join(variant_notes)
                        + ". " + behaviour + "\n")
        if cells:  # statements about a column the table does not have; never dropped silently
            body += ["## Further statements\n",
                     "\n".join(f"- `{c}`: {' '.join(texts)}" for c, texts in cells.items()) + "\n"]
        rels = [r for r in self.decided if r["kind"] == "relationship" and name in (r["sourceTable"], r["targetTable"])]
        if rels:
            body += ["## Relationships\n", "\n".join(f"- [{self.relationship_title(r)}](../{r['id']}.md) "
                                                    f"({r['lifecycle']}, {r['source']})" + self.meaning_suffix(r)
                                                    for r in rels) + "\n"]
        paths = self.paths_through(name)
        if paths:
            body += ["## Paths through other tables\n",
                     "Tables reached through a table that refers to both. Each relationship of the path is on its "
                     "own page; a linking table with several rows per row of this table multiplies rows in a join.\n",
                     "\n".join(paths) + "\n"]
        if gaps:
            body += ["## Open questions\n", "Raised by the builder model; the documentation does not answer them.\n", "\n".join(f"- {g['question']} Affects: {', '.join(g['affected'])}."
                                                     for g in gaps) + "\n"]
        value_pages = sorted({(r["page"], r["column"]) for r in self.decided
                              if r["kind"] == "dictionary-entry" and r["table"] == name})
        rules = sorted((r for r in self.decided if r["kind"] == "rule"
                        and any(c.split(".", 1)[0] == name for c in r.get("columns", []))), key=lambda r: r["id"])
        if value_pages or rules:
            body += ["## Values and rules\n", "\n".join(
                [f"- Values: [Codes of {name}.{column}](../{page}.md)" for page, column in value_pages]
                + [f"- Rule: [{self.rule_title(r)}](../{r['id']}.md)" for r in rules]) + "\n"]
        self.write(rid, fm, "\n".join(body))

    @staticmethod
    def _how_many(minimum: Any, maximum: Any) -> str:
        if maximum is None:
            return "any number of" if not minimum else f"at least {minimum}"
        if minimum == maximum:
            return f"exactly {maximum}"
        return f"{minimum or 0} or {maximum}" if maximum == 1 else f"{minimum or 0} to {maximum}"

    @staticmethod
    def relationship_title(r: dict[str, Any]) -> str:
        """`orders.customerid → customers.customerid`; a composite key lists its columns in brackets."""
        left = [a for a, _ in r["pairs"]]
        right = [b for _, b in r["pairs"]]
        side = lambda table, cols: f"{table}.{cols[0]}" if len(cols) == 1 else f"{table} ({', '.join(cols)})"  # noqa: E731
        return f"{side(r['sourceTable'], left)} → {side(r['targetTable'], right)}"

    def rule_title(self, r: dict[str, Any]) -> str:
        """The rule's label; where several rules of this bundle share it, the tables it uses are
        added, and where they also share the tables, the columns that tell them apart (e.g. the
        K-12 and the Ages 5-17 variant of the same documented rate)."""
        same = [x for x in self.decided if x["kind"] == "rule" and x["label"] == r["label"]]
        if len(same) < 2:
            return r["label"]
        tables_of = lambda x: sorted({c.split(".", 1)[0] for c in x["columns"]})  # noqa: E731
        tables = tables_of(r)
        twins = [x for x in same if x is not r and tables_of(x) == tables]
        if not twins:
            return f"{r['label']} ({', '.join(tables)})"
        own = [c.split(".", 1)[1] for c in r["columns"] if not all(c in x["columns"] for x in twins)]
        return f"{r['label']} ({', '.join(own) if own else r['id'].rsplit('/', 1)[-1]})"

    def concept_title(self, r: dict[str, Any]) -> str:
        """The concept's label; where several concepts of this bundle share it, the table whose rows are
        its instances, or else the tables of its columns, are added."""
        same = [x for x in self.decided if x["kind"] == "concept" and x["label"].lower() == r["label"].lower()]
        if len(same) < 2:
            return r["label"]
        tables = concept_tables(r) or sorted({c.split(".", 1)[0] for c in r["columns"]})
        return f"{r['label']} ({', '.join(tables)})"

    def rule_grain(self, r: dict[str, Any]) -> tuple[dict[str, Any] | None, str]:
        """The concept a rule is computed per, derived from keys, and the reason in words.
        - grouped rule: the concept the grouping column identifies or refers to;
        - row-level rule on one table: the concept whose instances are its rows, or the concept
          its whole primary key refers to (each row then belongs to exactly one instance).
        A step through a relationship counts only where the relationship is established: it is
        accepted and its full measurement shows that every row has a key, every key finds a row
        and the referenced key is unique (`_exactly_one`). Otherwise the grain stays open, as for
        rules on several tables or on rows that are no concept's instances."""
        if r.get("appliesToEachTable"):   # the same rule on each table: a grain only if every table gives the same
            tables_of = r["appliesToEachTable"]
            per = [self.rule_grain(self._rule_on(r, t)) for t in tables_of]
            if per[0][0] and all(g and g["id"] == per[0][0]["id"] for g, _ in per):
                return per[0][0], f"{per[0][1]}; likewise for " + ", ".join(f"`{t}`" for t in tables_of[1:])
            return None, ""
        concepts = {t: c for c in self.decided if c["kind"] == "concept" for t in concept_tables(c)}
        tables = {t["name"]: t for t in self.ctx.struct["tables"]}
        rels = [x for x in self.decided if x["kind"] == "relationship" and self._exactly_one(x)]
        if r.get("groupBy"):
            if len(r["groupBy"]) != 1:
                return None, ""
            t, col = r["groupBy"][0].split(".", 1)
            if t in concepts and tables[t]["primaryKey"] == [col]:
                return concepts[t], f"one value per `{t}` row, grouped by its key `{col}`"
            for x in rels:
                if x["sourceTable"] == t and [a for a, _ in x["pairs"]] == [col] and x["targetTable"] in concepts:
                    return concepts[x["targetTable"]], f"grouped by `{t}.{col}`, which refers to `{x['targetTable']}`"
            return None, ""
        used = {c.split(".", 1)[0] for c in r["columns"]}
        if len(used) != 1:
            return None, ""
        t = next(iter(used))
        if t in concepts:
            return concepts[t], f"one value per `{t}` row"
        key = sorted(tables[t]["primaryKey"]) if t in tables else []
        for x in rels:
            if x["sourceTable"] == t and key and sorted(a for a, _ in x["pairs"]) == key and x["targetTable"] in concepts:
                return (concepts[x["targetTable"]], f"one value per `{t}` row; each `{t}` row belongs to exactly one "
                        f"`{x['targetTable']}` row, because its whole key refers to it and the measurement finds no NULL, "
                        "unmatched or ambiguous key")
        return None, ""

    @staticmethod
    def _rule_on(r: dict[str, Any], table: str) -> dict[str, Any]:
        """A merged rule as it applies to one of its tables: that table's columns only."""
        i = r["appliesToEachTable"].index(table)
        own = lambda c: c.split(".", 1)[0] == table or c.split(".", 1)[0] not in r["appliesToEachTable"]  # noqa: E731
        return {"columns": [c for c in r["columns"] if own(c)],
                "groupBy": [g for g in r.get("groupBy", []) if own(g)],
                "operands": [{**o, "column": o["columns"][i]} for o in r.get("operands", [])]}

    @staticmethod
    def _exactly_one(x: dict[str, Any]) -> bool:
        """Whether every row of a relationship's source refers to exactly one target row: the
        relationship is accepted, measured on all rows, and no key is NULL, unmatched or
        ambiguous on the referenced side."""
        m = x.get("measurement") or {}
        needed = ("sourceRowCount", "nullKeyRowCount", "orphanRowCount", "targetRowCount", "targetDistinctKeyCount")
        if x.get("lifecycle") != "accepted" or m.get("sampled") or m.get("inconclusive") or any(k not in m for k in needed):
            return False
        return (m["nullKeyRowCount"] == 0 and m["orphanRowCount"] == 0
                and m["targetDistinctKeyCount"] == m["targetRowCount"] - m.get("targetNullKeyRowCount", 0))

    def cardinality_text(self, r: dict[str, Any]) -> str:
        """The declared cardinality in words instead of property names."""
        c, s, t = r["cardinality"], r["sourceTable"], r["targetTable"]
        to_target = self._how_many(c.get("sourceToTargetMinimum"), c.get("sourceToTargetMaximum"))
        to_source = self._how_many(c.get("targetToSourceMinimum"), c.get("targetToSourceMaximum"))
        plural = lambda n: "" if n.endswith(" 1") else "s"   # noqa: E731
        if s == t:  # a table that refers to itself
            return (f"Declared cardinality: each `{s}` row refers to {to_target} row{plural(to_target)} of the same table; "
                    f"each row is referred to by {to_source} row{plural(to_source)}.\n")
        return (f"Declared cardinality: each `{s}` row refers to {to_target} `{t}` row{plural(to_target)}; "
                f"each `{t}` row is referred to by {to_source} `{s}` row{plural(to_source)}.\n")

    @staticmethod
    def _key(columns: list[str]) -> str:
        return f"`{columns[0]}`" if len(columns) == 1 else "the combination (" + ", ".join(f"`{c}`" for c in columns) + ")"

    @classmethod
    def join_facts(cls, r: dict[str, Any], m: dict[str, Any]) -> list[str]:
        """What the measured counts mean for a join, in plain sentences: how many rows carry a
        key, how many find a match, and whether the key is unique on the referenced side (only
        then the join returns at most one referenced row per referring row). Every number is a
        measured count of the header's profile; nothing is inferred beyond it."""
        s, t = r["sourceTable"], r["targetTable"]
        key, target_key = cls._key([a for a, _ in r["pairs"]]), cls._key([b for _, b in r["pairs"]])
        referenced = "referenced row" if s == t else f"`{t}` row"
        rows, nulls = m["sourceRowCount"], m["nullKeyRowCount"]
        with_key, orphans = rows - nulls, m["orphanRowCount"]
        lines = [f"- `{s}` has {rows} rows{' in the sample' if m.get('sampled') else ''}; "
                 + (f"{nulls} with NULL in {key} match{'es' if nulls == 1 else ''} nothing." if nulls
                    else f"all have a value in {key}."),
                 f"- {m['matchedSourceRowCount']} of the {with_key} rows with a value match a row in `{t}`; "
                 + (f"{orphans} do not, so an inner join drops them." if orphans else "none is unmatched.")]
        target_rows, target_distinct = m["targetRowCount"], m["targetDistinctKeyCount"]
        target_nulls = m.get("targetNullKeyRowCount", 0)
        counts = (f"{target_rows} rows, {target_distinct} distinct values" + (f", {target_nulls} NULL" if target_nulls else ""))
        subject = target_key[0].upper() + target_key[1:]
        if target_distinct == target_rows - target_nulls:
            lines.append(f"- {subject} is unique in `{t}` ({counts}): the join returns at most one {referenced} "
                         f"for each `{s}` row.")
        else:
            lines.append(f"- {subject} is not unique in `{t}` ({counts}): one `{s}` row can match several rows, "
                         "so the join can multiply rows.")
        unmatched_values = m["sourceDistinctKeyCount"] - m["matchedDistinctKeyCount"]
        lines.append(f"- The rows of `{s}` use {m['matchedDistinctKeyCount']} of these {target_distinct} values"
                     + (f"; {unmatched_values} further value{'s' if unmatched_values != 1 else ''} of {key} "
                        f"{'have' if unmatched_values != 1 else 'has'} no match." if unmatched_values > 0 else "."))
        return lines

    @staticmethod
    def counterexample_text(example: dict[str, Any], markdown: bool = True) -> str:
        values = example.get("value")
        values = values if isinstance(values, list) else [values]
        shown = ", ".join(f"`{v}`" if markdown else str(v) for v in values)
        return (f"Example of a value without a match: {shown}." if example.get("kind") == "orphan"
                else f"Example ({example.get('kind')}): {shown}.")

    def paths_through(self, table: str) -> list[str]:
        """Tables this one reaches through a third table that refers to both, e.g. `drivers` to
        `races` through `results`, one line per linking table, with the measured number of linking
        rows per row of this table: above 1, a join through it multiplies rows."""
        rels = [r for r in self.decided if r["kind"] == "relationship" and len(r["pairs"]) == 1
                and r["sourceTable"] != r["targetTable"]]
        lines = []
        for via in sorted({r["sourceTable"] for r in rels if r["targetTable"] == table and r["sourceTable"] != table}):
            mine = [r for r in rels if r["sourceTable"] == via and r["targetTable"] == table]
            others = sorted({r["targetTable"] for r in rels if r["sourceTable"] == via and r["targetTable"] != table})
            if not others:
                continue
            counts = []
            for r in mine:
                m = r.get("measurement") or {}
                filled = (m.get("sourceRowCount") or 0) - (m.get("nullKeyRowCount") or 0)
                if m.get("sourceDistinctKeyCount") and filled and not m.get("sampled"):
                    counts.append(f"`{via}.{r['pairs'][0][0]}`: {filled / m['sourceDistinctKeyCount']:.1f} on average")
            lines.append(f"- through [`{via}`](../tables/{self.t_slug[via]}.md) to "
                         + ", ".join(f"[`{o}`](../tables/{self.t_slug[o]}.md)" for o in others)
                         + (f"; `{via}` rows per `{table}` row that has any ({'; '.join(counts)})" if counts else "") + ".")
        return lines

    def name_words(self, name: str) -> str:
        """words() of the name as the SQLite twin spells it."""
        return self.words(getattr(self, "original_spelling", {}).get(name.lower(), name))

    @staticmethod
    def words(name: str) -> str:
        """`home_team_api_id` -> "home team api id", `lapTimes` -> "lap times"."""
        name = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", name)
        return " ".join(re.split(r"[_\s]+", name)).strip().lower()

    def predicate(self, rel: dict[str, Any]) -> dict[str, Any]:
        """The relationship as a named predicate in both directions: the names a concept gives the
        referring column, or else names derived from the column and the referring table."""
        subject = next((r for r in self.decided if r["kind"] == "concept" and rel["sourceTable"] in concept_tables(r)), None)
        obj = next((r for r in self.decided if r["kind"] == "concept" and rel["targetTable"] in concept_tables(r)), None)
        binding = None
        if len(rel["pairs"]) == 1 and obj:
            column = f"{rel['sourceTable']}.{rel['pairs'][0][0]}"
            binding = next((b for b in obj.get("bindings") or [] if b["column"] == column and b.get("roleName")), None)
        if binding:
            label, inverse, basis = binding["roleName"], binding["inverseName"], "concept-binding"
        else:
            base = self.name_words(rel["pairs"][0][0]) if len(rel["pairs"]) == 1 else ""
            base = re.sub(r"(\s*\b(api\s+)?id|\s*\bno|\s*\bcode)$", "", base).strip() or self.name_words(rel["targetTable"])
            label, inverse, basis = base, self.name_words(rel["sourceTable"]), "column-name"
        return {"label": label, "inverse": inverse, "basis": basis, "subject": subject, "object": obj}

    def predicate_text(self, rel: dict[str, Any]) -> str:
        """One sentence with both names and the measured multiplicity in both directions."""
        p, m = self.predicate(rel), rel.get("measurement") or {}
        src, dst = rel["sourceTable"], rel["targetTable"]
        text = (f"Predicate *{p['label']}* (`{src}` → `{dst}`), inverse *{p['inverse']}* (`{dst}` → `{src}`); "
                + ("named in the concept " + f"[{self.concept_title(p['object'])}](../{p['object']['id']}.md)"
                   if p["basis"] == "concept-binding" else "named from the column, not by a concept") + ".")
        rows, nulls = m.get("sourceRowCount"), m.get("nullKeyRowCount") or 0
        keys, used = m.get("targetDistinctKeyCount"), m.get("matchedDistinctKeyCount")
        if rows and not m.get("sampled") and keys and used is not None:
            # the same condition as join_facts: a full match says nothing about how many rows match
            target_unique = (m.get("targetUnique") is not False and "targetRowCount" in m
                             and keys == m["targetRowCount"] - (m.get("targetNullKeyRowCount") or 0))
            complete = not nulls and not m.get("orphanRowCount")
            each = (("exactly one" if complete else "at most one") if target_unique
                    else "at least one" if complete else "zero or more")
            filled = rows - nulls
            per = f", {filled / m['sourceDistinctKeyCount']:.1f} on average" if m.get("sourceDistinctKeyCount") else ""
            text += (f" Measured: each `{src}` row has {each} {p['label']}"
                     + ("" if target_unique else f" (the key is not unique in `{dst}`, so the join can multiply rows)")
                     + f"; {used} of {keys} `{dst}` keys have {p['inverse']}{per}.")
        return text

    def meaning_suffix(self, rel: dict[str, Any]) -> str:
        found = self.relationship_meaning(rel)
        if not found:
            return ""
        concept, text = found
        p = self.predicate(rel)
        return (f": *{p['label']}* (inverse *{p['inverse']}*), the `{rel['targetTable']}` row is the {text} "
                f"([{self.concept_title(concept)}](../{concept['id']}.md))")

    def relationship_page(self, r: dict[str, Any]) -> None:
        rid = r["id"]
        title = self.relationship_title(r)
        origin = {"declared": "declared in the schema",
                  "original-schema": "declared in the original SQLite schema of the database, not in this server's",
                  "source-proposal": "proposed from the database documentation",
                  "data-proposal": "proposed from the data"}.get(r["source"], r["source"])
        meaning = self.relationship_meaning(r)
        fm = self.header("relationship", rid, "Relationship", title,
                         f"Rows of {r['sourceTable']} refer to rows of {r['targetTable']}"
                         + (f", the {meaning[1]}" if meaning else "") + f"; {origin}.")
        m = r.get("measurement", {})
        profile: dict[str, Any] = {"@id": f"{rid}#profile", "@type": "Profile", "snapshot": "references/database-snapshot",
                                   "sampled": bool(m.get("sampled"))}
        templated = (not m.get("sampled") and len(r["pairs"]) == 1 and m.get("sqlQuery") == fill_measurement_template(
            measurement_template(), r["sourceTable"], r["targetTable"], r["pairs"][0][0], r["pairs"][0][1]))
        if templated:
            profile["profileTemplate"] = join_template()
        elif m.get("sqlQuery"):
            profile["sqlQuery"] = m["sqlQuery"]
        for k in ("sourceRowCount", "nullKeyRowCount", "sourceDistinctKeyCount", "matchedSourceRowCount",
                  "matchedDistinctKeyCount", "orphanRowCount", "targetRowCount", "targetDistinctKeyCount",
                  "targetNullKeyRowCount", "sampleMethod", "sampleSize"):
            if k in m:
                profile[k] = m[k]
        examples = [ce for ce in (m.get("counterexample"), m.get("targetCounterexample")) if ce]
        if examples:
            profile["counterexample"] = [self.counterexample_text(ce, markdown=False) for ce in examples]
        fm.update({"sourceTable": f"tables/{self.t_slug[r['sourceTable']]}",
                   "referencedTable": f"tables/{self.t_slug[r['targetTable']]}", "candidateSource": r["source"],
                   "columnPairs": [{"@type": "ColumnPair", "position": i,
                                    "leftColumn": self.col_id(r["sourceTable"], a),
                                    "rightColumn": self.col_id(r["targetTable"], b)}
                                   for i, (a, b) in enumerate(r["pairs"], start=1)],
                   "profile": profile, "lifecycle": r["lifecycle"]})
        if r.get("cardinality"):
            fm["cardinality"] = {"@type": "Cardinality", **r["cardinality"]}
        pred = self.predicate(r)
        fm["predicate"] = {"@id": f"{rid}#predicate", "@type": "ObjectProperty", "label": pred["label"],
                           "namingBasis": pred["basis"],
                           "inverseOf": {"@id": f"{rid}#inverse", "@type": "ObjectProperty", "label": pred["inverse"],
                                         "namingBasis": pred["basis"]}}
        if pred["subject"]:
            fm["predicate"]["subjectConcept"] = pred["subject"]["id"]
        if pred["object"]:
            fm["predicate"]["objectConcept"] = pred["object"]["id"]
        assessments = []
        if not m.get("inconclusive"):
            for a in r.get("assessments", []):
                la: dict[str, Any] = {"@type": "LookupAssessment", "binding": rid,
                                      "lookupPolicy": a["policy"], "profile": _OneLine({"@id": f"{rid}#profile"}),
                                      "scope": self.scope,
                                      "checkResult": a["checkResult"]}
                for k in ("rowCoverage", "distinctKeyCoverage"):
                    if k in a:
                        la[k] = _decimal_text(f"{a[k]:.6f}")   # the context types both as xsd:decimal
                for src, dst in (("observations", "observation"), ("violations", "violation"),
                                 ("insufficientEvidence", "insufficientEvidence")):
                    if a.get(src):
                        la[dst] = a[src]
                assessments.append(la)
        if assessments:
            fm["lookupAssessment"] = assessments
        pairs_txt = ", ".join(f"{r['sourceTable']}.{a} = {r['targetTable']}.{b}" for a, b in r["pairs"])
        statement = f"{r['sourceTable']} rows refer to {r['targetTable']} rows through {pairs_txt}."
        claim_record = {"id": f"{rid}#membership", "lifecycle": r["lifecycle"], "evidenceBasis": r["evidenceBasis"],
                        "extractionMethod": r.get("extractionMethod"), "supportState": r.get("supportState", "unknown"),
                        "supportNote": r.get("supportNote"), "criticNotes": r.get("criticNotes", [])}
        if r["source"] == "declared":
            claim_record["passage"] = f"references/database-schema#{self.t_slug[r['sourceTable']]}"
        elif r["source"] == "original-schema":
            claim_record["passage"] = r["passage"]
        elif r["source"] == "source-proposal":
            claim_record.update({"passage": r["passage"], "quote": r["quote"], "quoteIntegrity": "passed"})
        claim = self.claim(claim_record, statement, rid, r["sourceTable"])
        if r.get("judgement"):
            j = r["judgement"]
            judgement = {"@id": f"{rid}#judgement", "@type": "Assessment", "judgement": j["judgement"]}
            if j.get("rationale"):
                judgement["rationale"] = j["rationale"]
            fm["assessment"] = _OneLine(judgement) if len(str(j.get("rationale") or "")) < 200 else judgement
        fm["claim"] = [claim]
        body = [f"# Relationship {title}\n", f"{statement}\n", f"{self.predicate_text(r)}\n",
                *([f"Meaning: for a `{r['sourceTable']}` row, the referenced `{r['targetTable']}` row is the "
                   f"{meaning[1]}, as the concept [{self.concept_title(meaning[0])}](../{meaning[0]['id']}.md) "
                   f"({meaning[0]['lifecycle']}) states for `{r['sourceTable']}.{r['pairs'][0][0]}`.\n"] if meaning else []),
                f"Status: {self.status(r)}; {origin} (`{r['source']}`).\n", *self.note_paragraph(claim_record)]
        if r.get("quote"):
            body.append(self.documented_in(r))
        if r.get("cardinality"):
            body.append(self.cardinality_text(r))
        if m.get("inconclusive") or "sourceRowCount" not in m:
            body.append("The measurement timed out and is inconclusive.\n")
        else:
            body.append("## What the data shows\n\n" + "\n".join(self.join_facts(r, m)) + "\n")
            if examples:
                body.append(" ".join(self.counterexample_text(e) for e in examples) + "\n")
            if templated:
                body.append(f"Measured on the full tables with the query template `{join_template()}` of the profile "
                            "vocabulary; the counts are in the page header under `profile`.\n")
            else:
                body.append("Measured with this query"
                            + (f" on a sample of the source ({m['sampleMethod']})" if m.get("sampled") and m.get("sampleMethod") else "")
                            + f"; the counts are in the page header under `profile`.\n\n```sql\n{m['sqlQuery']}\n```\n")
        if r.get("judgement"):
            j = r["judgement"]
            body.append(f"## Model judgement\n\n{j['judgement']}" + (f": {j['rationale']}" if j.get("rationale") else ".") + "\n")
        if assessments:
            policies = {pol.id: pol for pol in self.ctx.cfg.policies}

            def policy_line(a: dict[str, Any]) -> str:
                policy = policies.get(a["lookupPolicy"])
                link = f"[{policy.label if policy else a['lookupPolicy']}](../{a['lookupPolicy']}.md)"
                meaning = policy_meaning(policies[a["lookupPolicy"]]) if a["lookupPolicy"] in policies else ""
                if a["checkResult"] == "compatible":
                    return f"- Passes the {link} ({a['checkResult']}): {meaning}"   # meaning starts in lower case
                if a["checkResult"] == "incompatible":
                    return (f"- Fails the {link} ({a['checkResult']})"
                            + (f": {policy_findings(a['violation'])}." if a.get("violation") else "."))
                return (f"- Too few observations for the {link} ({a['checkResult']})"
                        + (f": {policy_findings(a['insufficientEvidence'])}." if a.get("insufficientEvidence") else "."))

            body.append("## Lookup policies\n\nWhether the measured counts pass the [lookup policies](../index.md#policies); "
                        "passing means the counts fit, not that the relationship is meant.\n\n"
                        + "\n".join(policy_line(a) for a in assessments) + "\n")
        self.write(rid, fm, "\n".join(body))

    def concept_page(self, r: dict[str, Any]) -> None:
        rid = r["id"]
        title = self.concept_title(r)
        # title and description are the concept's skos:prefLabel and skos:definition (type-scoped
        # context); the columns stand once, in `mapping`
        fm = self.header("concept", rid, "Concept", title, r["definition"])
        implemented = [f"tables/{self.t_slug[t]}" for t in concept_tables(r)]  # rows are its instances
        if not r.get("bindings"):   # without a mapping, the columns are named here
            implemented += [self.col_id(*c.split(".", 1)) for c in r["columns"]]
        if implemented:
            fm["implementedBy"] = implemented
        fm.update({"scope": self.scope, "lifecycle": r["lifecycle"]})
        if r.get("bindings"):  # role and meaning of every column, the same as in the body
            fm["mapping"] = [{"@type": "Mapping",
                              "mapsColumn": self.col_id(*b["column"].split(".", 1)),
                              "scopeTable": f"tables/{self.t_slug[b['column'].split('.', 1)[0]]}",
                              "role": b["role"], "description": b["records"], "label": b["column"]}
                             for b in r["bindings"]]
        claim = self.claim({**r, "id": f"{rid}#definition"}, r["definition"], rid, None)
        fm["claim"] = [claim]
        body = [f"# {title}\n", f"{r['definition']}\n", *self.note_paragraph(r), f"Status: {self.status(r)}.\n"]
        if r.get("quote"):
            body.append(self.documented_in(r))
        if r.get("table"):
            names = [b["column"].split(".", 1)[1] for b in r.get("bindings") or []
                     if b.get("role") == "label" and b["column"].split(".", 1)[0] == r["table"]]
            body.append(f"Instances: rows of [`{r['table']}`](../tables/{self.t_slug[r['table']]}.md)"
                        + (f", named by {', '.join(f'`{n}`' for n in names)}" if names else "")
                        + "; its other columns are on the table page.\n")
        elif r.get("tables"):   # the class of parallel tables: its instances are the rows of each
            body.append("Instances: rows of " + ", ".join(f"[`{t}`](../tables/{self.t_slug[t]}.md)" for t in r["tables"])
                        + ", which have the same columns; a question about all of them reads each table.\n")
        lines = [self.binding_line(b) for b in r.get("bindings") or [{"column": c} for c in r["columns"]]]
        if lines:   # an entity named only by its table has no columns in other tables
            body.append("## Columns\n\n" + "\n".join(lines) + "\n")
        values = [b for b in r.get("bindings", []) if b.get("role") in ("label", "measurement", "time")]
        if len({b["column"].split(".", 1)[0] for b in values} | ({r["table"]} if r.get("table") and values else set())) > 1:
            body.append("The label, measurement and time columns of different tables are not interchangeable: each "
                        "gives the value of its own table, reached through its own relationship path. The shared "
                        "concept is no join condition.\n")
        per = [x for x in self.decided if x["kind"] == "rule" and (self.rule_grain(x)[0] or {}).get("id") == rid]
        if per:
            body.append(f"## Rules computed per {title}\n\n" + "\n".join(
                f"- [{self.rule_title(x)}](../{x['id']}.md) ({x['lifecycle']}): {x['formula']}" for x in per) + "\n")
        body.extend(self.concept_context(r))
        self.write(rid, fm, "\n".join(body))

    def concept_context(self, r: dict[str, Any]) -> list[str]:
        """What else the bundle states about the instances of an entity concept: the relationships
        of its table, the code lists of its columns and the open questions about them. Each is a
        link to the page that states it with its evidence; the graph holds the same links in the
        other direction (relationship, dictionaryFor, knowledgeGap)."""
        tables = concept_tables(r)
        if not tables:
            return []
        out = []
        its = "its table" if len(tables) == 1 else "its tables"
        rels = sorted((x for x in self.decided if x["kind"] == "relationship"
                       and {x["sourceTable"], x["targetTable"]} & set(tables)), key=lambda x: x["id"])
        if rels:
            out.append(f"## Relationships of {its}\n\n" + "\n".join(
                f"- [{self.relationship_title(x)}](../{x['id']}.md) ({x['lifecycle']})" for x in rels) + "\n")
        pages = {x["page"]: (x["table"], x["column"]) for x in self.decided
                 if x["kind"] == "dictionary-entry" and x.get("table") in tables}
        if pages:
            out.append("## Code lists of its columns\n\n" + "\n".join(
                f"- [`{table}.{column}`](../{page}.md)" for page, (table, column) in sorted(pages.items())) + "\n")
        gaps = [x for x in self.decided if x["kind"] == "gap" and x.get("table") in tables]
        if gaps:
            out.append(f"## Open questions about {its}\n\n" + "\n".join(
                f"- {x['question']} ([table page](../tables/{self.t_slug[x['table']]}.md))" for x in gaps) + "\n")
        return out

    def binding_line(self, b: dict[str, Any]) -> str:
        """One implementing column with its role, what it records and how its table is reached."""
        table = b["column"].split(".", 1)[0]
        line = f"- {self.col_link(b['column'])}" + (f" ({b['role']}): {b['records'].rstrip('.')}." if b.get("role") else "")
        rels = [x for x in self.decided if x["kind"] == "relationship"]
        if b.get("role") == "reference":
            out = [x for x in rels if x["sourceTable"] == table and any(a == b["column"].split(".", 1)[1] for a, _ in x["pairs"])]
            line += "".join(f" Refers to `{x['targetTable']}` through [{x['id']}](../{x['id']}.md) ({x['lifecycle']})." for x in out)
        elif b.get("role") in ("label", "measurement", "time"):
            into = [x for x in rels if x["targetTable"] == table and x["sourceTable"] != table]
            if into:
                line += " Reached from " + "; ".join(
                    f"`{x['sourceTable']}` via {', '.join(f'`{a}`' for a, _ in x['pairs'])} "
                    f"([{x['id']}](../{x['id']}.md), {x['lifecycle']})" for x in into) + "."
        return line

    @staticmethod
    def execution_text(r: dict[str, Any]) -> str:
        """How the rule computes in this database, or why it does not; the same fields as the header."""
        if r["executionState"] != "executable":
            return f"Execution: {r['executionState']}. {r['executionLimit']}.\n"
        what = {"value": "the value for one row of its table", "condition": "the condition for one row of its table",
                "class": "the class of one row of its table", "aggregate": "the value per group"}.get(
            r.get("executionKind"), "the rule")
        disputed = (" The Critic disputes this rule (see the note above); the SQL implements the rule as it is "
                    "structured here." if r.get("criticNotes") else "")
        return (f"Execution: executable. This {active().name} SQL computes {what}, derived from the rule's structure "
                f"and run on this snapshot:\n\n```sql\n{r['sqlExpression']}\n```\n\n"
                f"Execution check: {r['executionCheck']}.{disputed}\n")

    def rule_page(self, r: dict[str, Any]) -> None:
        rid = r["id"]
        title = self.rule_title(r)
        grain, grain_reason = self.rule_grain(r)
        fm = self.header("rule", rid, "Rule", title, r["formula"])
        if grain:  # derived from keys, see rule_grain; the text gives the reason
            fm["outputGrain"] = grain["id"]
            if not r.get("groupBy"):
                fm["inputGrain"] = grain["id"]
        fm.update({"operator": r["operator"],   # the formula is the page's description
                   "usesColumn": [self.col_id(*c.split(".", 1)) for c in r["columns"]],
                   "executionState": r["executionState"], "lifecycle": r["lifecycle"], "scope": self.scope})
        if r.get("executionLimit"):
            fm["executionLimit"] = r["executionLimit"]
        if r["executionState"] == "executable":   # run on this snapshot in Decide (pipeline/execute.py)
            fm.update({"sqlExpression": r["sqlExpression"], "executionCheck": r["executionCheck"]})
        operands = []
        if r.get("appliesToEachTable"):
            fm["appliesToEachTable"] = [f"tables/{self.t_slug[t]}" for t in r["appliesToEachTable"]]
        for o in r.get("operands", []):
            cols = o.get("columns") or [o["column"]]   # a merged rule: the column of each of its tables
            used = [self.col_id(*c.split(".", 1)) for c in cols]
            node = {"@id": f"{rid}#operand-{o['position']}", "@type": "Operand", "position": o["position"],
                    "role": o["role"], "usesColumn": used if len(used) > 1 else used[0]}
            if o.get("convertedByCodes"):
                pages = [self.value_page(*c.split(".", 1)) for c in cols]
                node["conversionRule"] = pages if len(pages) > 1 else pages[0]
            operands.append(node)
        if operands:
            fm["operand"] = operands
        if r.get("groupBy"):
            fm["groupingKey"] = [self.col_id(*g.split(".", 1)) for g in r["groupBy"]]
        bounds = []
        for i, b in enumerate(r.get("bounds", []), start=1):
            node: dict[str, Any] = {"@id": f"{rid}#bound-{i}", "comparison": b["comparison"],
                                    "threshold": _decimal_text(b["value"])}
            if b.get("inclusive") is not None:
                node["inclusive"] = b["inclusive"]
            if b.get("label"):
                node["label"] = b["label"]
            bounds.append(node)
        if bounds:
            fm["bound"] = bounds
        if r.get("unitText"):
            fm["unitText"] = r["unitText"]
        if r.get("missingValues"):
            fm["nullPolicy"] = r["missingValues"]
        def condition_column(c: dict[str, Any]) -> Any:
            used = [self.col_id(*x.split(".", 1)) for x in (c.get("columns") or [c["column"]])]
            return used if len(used) > 1 else used[0]
        conditions = [{"@id": f"{rid}#condition-{i}", "conditionColumn": condition_column(c),
                       "comparison": c["comparison"], "conditionValue": c["value"]}
                      for i, c in enumerate(r.get("conditions", []), start=1)]
        if conditions:
            fm["condition"] = conditions
        if r.get("unresolvedConditions"):
            fm["missingPrerequisite"] = [{"@id": f"{rid}#unresolved-condition-{i}", "@type": "KnowledgeGap",
                                          "label": "Unresolved applicability condition", "description": text,
                                          "scope": self.scope}
                                         for i, text in enumerate(r["unresolvedConditions"], start=1)]
        if r.get("openQuestions"):   # found by the deterministic consistency checks of decide.check_rules
            fm.setdefault("missingPrerequisite", []).extend(
                {"@id": f"{rid}#open-question-{i}", "@type": "KnowledgeGap",
                 "label": "Open question from a consistency check", "description": _sentence(text), "scope": self.scope}
                for i, text in enumerate(r["openQuestions"], start=1))
        if r.get("requiredConversions"):   # numbers stored as text, measured by decide.check_operand_values
            fm.setdefault("missingPrerequisite", []).extend(
                {"@id": f"{rid}#numeric-interpretation-{i}", "@type": "KnowledgeGap",
                 "label": "Numeric interpretation required", "description": _sentence(text), "scope": self.scope}
                for i, text in enumerate(r["requiredConversions"], start=1))
        fm["claim"] = [self.claim({**r, "id": f"{rid}#documented"}, f"Documented rule: {r['formula']}", rid,
                                  r["columns"][0].split(".", 1)[0])]
        body = [f"# {title}\n", f"Documented rule: {r['formula']}\n", *self.note_paragraph(r),
                f"Operator: `{r['operator']}`. Columns: {', '.join(self.col_link(c) for c in r['columns'])}.\n",
                f"Status: {self.status(r)}.\n", self.execution_text(r)]
        if r.get("appliesToEachTable"):
            names = [f"`{t}`" for t in r["appliesToEachTable"]]
            body.append(f"Applies to each of the tables {', '.join(names[:-1])} and {names[-1]} on its own: they have "
                        "the same columns, and the documentation states this rule in the same words for each. "
                        "Where several columns are listed for one operand or condition, use the column of the table "
                        "the rule is applied to.\n")
        if r.get("operands"):
            body.append("Operands: " + "; ".join(
                f"{o['position']}. {o['role']} = {', '.join(self.col_link(c) for c in (o.get('columns') or [o['column']]))}"
                + ((f" (stored codes converted with [the documented codes](../{self.value_page(*o['column'].split('.', 1))}.md))"
                    if not o.get("columns") else " (stored codes converted with the documented codes: " + ", ".join(
                        f"[{c}](../{self.value_page(*c.split('.', 1))}.md)" for c in o["columns"]) + ")")
                   if o.get("convertedByCodes") else "")
                for o in r["operands"]) + ".\n")
        if r.get("groupBy"):
            body.append("Computed per group of: " + ", ".join(self.col_link(g) for g in r["groupBy"]) + ".\n")
        if grain:
            body.append(f"Computed per instance of [{self.concept_title(grain)}](../{grain['id']}.md): {grain_reason}.\n")
        if bounds:
            body.append("Bounds: " + "; ".join(
                f"{b.get('label') or 'value'} {b['comparison']} {b['value']}"   # the number as documented
                + ("" if b.get("inclusive") is None else (" (inclusive)" if b["inclusive"] else " (exclusive)"))
                for b in r["bounds"]) + ".\n")
        if r.get("conditions"):
            body.append("Applies only where: " + "; ".join(
                f"{', '.join(self.col_link(x) for x in (c.get('columns') or [c['column']]))} {c['comparison']} {c['value']}"
                for c in r["conditions"]) + ".\n")
        if r.get("unresolvedConditions"):
            body.append("Unresolved applicability conditions (no column identified): "
                        + "; ".join(r["unresolvedConditions"]) + "\n")
        if r.get("requiredConversions"):
            body.append("Numeric interpretation required (found by a consistency check against the stored "
                        "values):\n\n" + "".join(f"- {_sentence(q)}\n" for q in r["requiredConversions"]))
        if r.get("openQuestions"):
            body.append("Open questions (found by a consistency check of this rule against itself, its quote "
                        "and the stored values):\n\n" + "".join(f"- {_sentence(q)}\n" for q in r["openQuestions"]))
        if r.get("unitText"):
            body.append(f"Unit as written: {r['unitText']}.\n")
        if r.get("missingValues"):
            body.append(f"Missing values: {r['missingValues'].rstrip('.')}.\n")
        body.append(self.documented_in(r))
        self.write(rid, fm, "\n".join(body))

    def dictionary_pages(self) -> None:
        entries: dict[str, list[dict[str, Any]]] = {}
        for r in self.decided:
            if r["kind"] == "dictionary-entry":
                entries.setdefault(r["page"], []).append(r)
        for page, items in entries.items():
            table, column = items[0]["table"], items[0]["column"]
            fm = self.header("value_dictionary", page, "ValueDictionary", f"Codes of {table}.{column}",
                             f"Documented stored codes of {table}.{column}.")
            fm.update({"dictionaryFor": self.col_id(table, column), "valuesComplete": False, "entry": []})
            coverage, complete = self.code_coverage(table, column, [e["code"] for e in items])
            if complete:  # every value stored in the snapshot is documented here
                fm.update({"valuesComplete": True, "completenessScope": _OneLine({"@id": self.scope})})
            lines = ["| Code | Meaning | Status | Quote |", "|---|---|---|---|"]
            shared, used = self.shared_notes(items), set()
            for e in items:
                meaning = e.get("meaning")
                statement = (f"Stored code {e['code']} means {meaning} in {table}.{column}." if meaning else
                             f"{e['code']} is a documented value of {table}.{column}; the documentation gives "
                             f"no separate meaning.")
                fm["entry"].append({"@id": f"{e['id']}-entry", "@type": "ValueEntry", "code": e["code"],
                                    "prefLabel": meaning or e["code"], "inScheme": page,
                                    "claim": [self.claim(e, statement, f"{e['id']}-entry", table)]})
                lines.append(f"| `{_md_escape(e['code'])}` | {_md_escape(meaning or '(value only)')} | "
                             f"{self.status(e)} | “{_md_escape(e['quote'])}”{_md_escape(self.cell_note(e, shared, used))} |")
            self.write(page, fm, f"# Codes of `{table}.{column}`\n\nSource passage: `{items[0]['passage']}`. "
                                 f"{coverage} Each row "
                                 f"states that the stored code has this meaning in `{table}.{column}`; "
                                 "\"(value only)\" marks a documented value without a separate meaning.\n\n"
                                 + "\n".join(lines) + "\n" + ("\n" + self.legend_text(shared, used) + "\n" if used else ""))

    def code_coverage(self, table: str, column: str, codes: list[Any]) -> tuple[str, bool]:
        """How the documented codes relate to the stored values, from the column profile. Only a
        complete list of stored values (unsampled, at most `top_values` distinct values) allows
        a statement about every value; otherwise only the counts are given."""
        info = self.ctx.profiles.get(table, {}).get("columns", {}).get(column, {})
        values = info.get("frequentValues") or []
        distinct = info.get("distinctCount")
        documented = {str(c) for c in codes}
        if distinct is None:
            return "The list holds documented codes; whether the column stores further values was not measured.", False
        if info.get("sampled") or len(values) < distinct:
            return (f"The column stores {distinct} distinct values; this list documents {len(documented)} codes, "
                    "so further stored values may have no documented meaning."), False
        missing = [(v, n) for v, n in values if str(v) not in documented]
        if not missing:
            return f"All {distinct} distinct values stored in `{table}.{column}` are documented here.", True
        shown = ", ".join(f"{self.value_text(v)} ({n} rows)" for v, n in missing)
        text = (f"The column stores {distinct} distinct values; {len(missing)} of them "
                f"{'has' if len(missing) == 1 else 'have'} no documented code here: {shown}.")
        lists = [str(v) for v, _ in missing if self.code_list(v, documented)]
        if lists and len(lists) == len(missing):
            # card_games `cards.availability` stores `mtgo,paper`: a value lists several codes
            example = lists[0]
            parts = " and ".join(f"`{x.strip()}`" for x in example.split(","))
            text += (f" Each of them lists documented codes separated by commas (`{example}` is {parts}), "
                     "so a code may be one item of the stored value rather than the whole value.")
        return text, False

    @staticmethod
    def code_list(value: Any, documented: set[str]) -> bool:
        """Whether a stored value is a comma-separated list of at least two documented codes."""
        parts = [x.strip() for x in str(value).split(",")] if isinstance(value, str) else []
        return len(parts) >= 2 and all(x in documented for x in parts)

    def policy_pages(self) -> None:
        """One page per lookup policy. Relationship pages name the policies they were checked
        against; the ids are page paths, so every such reference resolves to a readable page."""
        for p in self.ctx.cfg.policies:
            fm = self.header("lookup_policy", p.id, "LookupPolicy", p.label, p.description)
            fm.update({"allowSourceNulls": p.allowSourceNulls, "requireNonNullTarget": p.requireNonNullTarget,
                       "minimumCoverage": _OneLine({"@value": _decimal_text(p.minimumCoverage), "@type": "xsd:decimal"}),
                       "minimumNonNullRows": p.minimumNonNullRows, "minimumDistinctKeys": p.minimumDistinctKeys,
                       "version": p.version, "scope": self.scope})
            body = [f"# {p.label}\n", f"{POLICY_INTRO}\n", f"Passing this policy means that {policy_meaning(p)}\n",
                    f"{p.description}\n",
                    "| Requirement | Value |", "|---|---|",
                    f"| NULL keys in the referring table | {'allowed' if p.allowSourceNulls else 'not allowed'} |",
                    f"| NULL keys in the referenced table | {'not allowed' if p.requireNonNullTarget else 'allowed'} |",
                    f"| Minimum share of referring rows and keys that match | {p.minimumCoverage} |",
                    f"| Minimum non-NULL referring rows | {p.minimumNonNullRows} |",
                    f"| Minimum distinct referring keys | {p.minimumDistinctKeys} |",
                    "", "Relationship pages state whether their measurement is compatible with this policy. "
                    "The thresholds are uncalibrated development defaults; compatibility is a measured property, "
                    "not proof that the relationship is meant."]
            self.write(p.id, fm, "\n".join(body))

    def dataset(self) -> None:
        ctx = self.ctx
        profile = PROFILE_DIR / "vocab.jsonld"
        profile_text = PROFILE_DIR / "vocab.md"
        rel_profile = os.path.relpath(PROFILE_DIR, self.final_dir)
        llm_states = sorted({r.get("producer") for r in self.decided if r.get("producer")})
        data: dict[str, Any] = {
            "@context": ["context.jsonld", {"@base": self.base}], "@id": "./",
            "@type": ["schema:Dataset", "dcat:Dataset"],
            "title": f"{ctx.cfg.benchmark} {ctx.db_name}",
            "version": ctx.cfg.run_id,   # the build that produced this state; its activity is activities/build-<run_id>

            "description": (f"Automatically built bundle for database {ctx.db_name} from {ctx.cfg.benchmark}. "
                            "Model proposals are published as candidates; no independent human review. "
                            "Derived from the BIRD benchmark (bird-bench.github.io), licensed CC BY-SA 4.0."),
            "license": "https://creativecommons.org/licenses/by-sa/4.0/",
            "synthetic": False,
            "publicationProfile": f"{rel_profile}/vocab.jsonld", "profileSha256": sha256_file(profile),
            "profileText": f"{rel_profile}/vocab.md", "profileTextSha256": sha256_file(profile_text),
            "contextSha256": sha256_file(self.out_dir / "context.jsonld"),
            "snapshotSha256": ctx.snapshot["sha256"],
            "environment": {"@id": "environment", "@type": "ExecutionEnvironment", "sqlDialect": active().key,
                            "engineName": active().name,
                            "inspectionEngineVersion": ctx.snapshot.get("sqliteVersion") or ctx.snapshot.get("engineVersion"),
                            "label": f"{ctx.db_name} {active().name} environment",
                            "evidence": ["references/database-snapshot"]},
            "scope": {"@id": self.scope, "@type": "Scope", "label": f"{ctx.db_name} snapshot scope",
                      "description": (("The pinned database file and its description files only." if active() is SQLITE
                                       else "The pinned database namespace and its description files only.")
                                      + (" The description files were written for another snapshot; see "
                                         "references/database-description."
                                         if ctx.sources.get("provenance") else "")),
                      "snapshot": "references/database-snapshot",
                      "source": [p for p in ("references/database-schema", "references/original-schema",
                                             "references/database-description", "references/database-snapshot")
                                 if p in self.pages]},
            "generated": {"@id": self.activity, "@type": "prov:Activity",
                          "at": build_time(),
                          "associatedWith": "agents/kord-pipeline", "label": f"Build run {ctx.cfg.run_id}",
                          "description": f"Pipeline build; model steps whose proposals are published: {', '.join(llm_states) or 'none'}.",
                          "model": ctx.cfg.model if answer_mode(ctx.cfg) == "live" else f"{ctx.cfg.llm_mode} (no live model)",
                          "promptVersion": [f"{k}:{v}" for k, v in sorted(ctx.prompt_hashes.items())]},
            "agent": {"@id": "agents/kord-pipeline", "@type": "prov:SoftwareAgent",
                      "label": "KORD build pipeline", "description": f"pipeline code {ctx.code_hash[:12]}"},
            "lookupPolicy": [p.id for p in ctx.cfg.policies],   # each policy is a page under policies/
            "hasPart": sorted(self.pages),
        }
        (self.out_dir / "dataset.jsonld").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n",
                                                     encoding="utf-8")

    def index(self) -> None:
        """The entry page: what the database contains, in one read, with one section per page
        directory and named after it: tables with their row count and what one row is, mappings
        (relationships) with their column pairs, concepts with their definition, values (code
        lists) with their codes, rules with their wording, references and policies with their
        description. Everything shown here is stated with its evidence on the linked page."""
        ctx = self.ctx
        # OKF v0.3 §8.1: the bundle-root index names the OKF version, title, description and license
        # of the bundle; plain OKF keys, outside the graph (dataset.jsonld states the same in RDF)
        okf = {"okf_version": "0.3", "title": f"{ctx.cfg.benchmark} {ctx.db_name}",
               "description": f"Knowledge bundle for writing SQL against the {active().name} database "
                              f"{ctx.db_name} ({ctx.cfg.benchmark}), built automatically from its schema, data and "
                              "documentation.",
               "license": "CC-BY-SA-4.0"}
        head = yaml.dump(okf, Dumper=_HeaderDumper, sort_keys=False, allow_unicode=True, width=1 << 20)
        lines = [f"---\n{head}---\n", f"# {ctx.db_name}\n", f"Automatically built bundle for `{ctx.db_name}` ({ctx.cfg.benchmark}). "
                 f"SQL dialect: {active().name}. Model proposals are published as candidates with their status; "
                 "there was no independent human review. The same records are an RDF graph "
                 "(`graph/context.ttl`, written once the bundle is validated) and, as a conceptual model in RDF/OWL terms, with a class per "
                 "table and a property per relationship and column ([graph/conceptual-model.ttl](graph/conceptual-model.ttl)).\n"]
        row_meaning = {r["table"]: r for r in self.decided if r["kind"] == "table-claim" and r["field"] == "row_meaning"}
        lines += ["## Tables\n", "| Table | Rows | One row is |", "|---|---|---|"]
        for t in sorted(ctx.struct["tables"], key=lambda t: t["name"].lower()):
            meaning = row_meaning.get(t["name"])
            lines.append(f"| [`{_md_escape(t['name'])}`](tables/{self.t_slug[t['name']]}.md) | "
                         f"{ctx.profiles.get(t['name'], {}).get('rowCount', '?')} | "
                         + (_md_escape(f"{meaning['text']} ({meaning['lifecycle']})") if meaning else "") + " |")
        lines.append("")
        rels = [r for r in self.decided if r["kind"] == "relationship"]
        if rels:
            lines.append("## Mappings\n\nRelationships between tables: which column refers to which.\n")
            lines.append("\n".join(f"- [{self.relationship_title(r)}]({r['id']}.md) ({r['lifecycle']}, {r['source']})"
                                   for r in sorted(rels, key=lambda r: r["id"])) + "\n")
        concepts = [r for r in self.decided if r["kind"] == "concept"]
        if concepts:
            lines.append("## Concepts\n")
            lines.append("\n".join(f"- [{self.concept_title(r)}]({r['id']}.md) ({r['lifecycle']}): {r['definition']}"
                                   for r in sorted(concepts, key=lambda r: r["id"])) + "\n")
        codes: dict[str, list[dict[str, Any]]] = {}
        for r in self.decided:
            if r["kind"] == "dictionary-entry":
                codes.setdefault(r["page"], []).append(r)
        if codes:
            lines.append("## Values\n\nDocumented codes of a column and their meaning.\n")
            for page, items in sorted(codes.items()):
                shown = ", ".join(self.value_text(e["code"]) for e in items[:10])
                more = f" and {len(items) - 10} more" if len(items) > 10 else ""
                lines.append(f"- [`{items[0]['table']}.{items[0]['column']}`]({page}.md): {shown}{more}")
            lines.append("")
        rules = [r for r in self.decided if r["kind"] == "rule"]
        if rules:
            lines.append("## Rules\n\nDocumented calculations, categories and thresholds.\n")
            lines.append("\n".join(f"- [{self.rule_title(r)}]({r['id']}.md) ({r['lifecycle']}): {r['formula']}"
                                   for r in sorted(rules, key=lambda r: r["id"])) + "\n")
        policies = {pol.id: pol for pol in self.ctx.cfg.policies}
        for heading, prefix in (("References", "references/"), ("Policies", "policies/")):
            listed = sorted(p for p in self.pages if p.startswith(prefix))
            if listed:
                lines.append(f"## {heading}\n")
                if prefix == "policies/":
                    lines.append(POLICY_INTRO + "\n")
                lines.append("\n".join(f"- [{self.page_meta[p][0]}]({p}.md): "
                                       + (f"passing means that {policy_meaning(policies[p])}" if p in policies else self.page_meta[p][1])
                                       for p in listed) + "\n")
        (self.out_dir / "index.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    def log(self) -> None:
        ctx = self.ctx
        counts: dict[str, int] = {}
        for r in self.decided:
            counts[f"{r['kind']} ({r.get('lifecycle', '?')})"] = counts.get(f"{r['kind']} ({r.get('lifecycle', '?')})", 0) + 1
        # OKF v0.3 §9: entries grouped under ISO 8601 date headings
        text = ["# Bundle change log\n", f"## {build_time()[:10]}\n",
                f"- **Build** run `{ctx.cfg.run_id}`.",
                f"- Benchmark: {ctx.cfg.benchmark}; database file SHA-256 `{ctx.snapshot['sha256']}`.",
                f"- LLM mode: {ctx.cfg.llm_mode}; model: {ctx.cfg.model if answer_mode(ctx.cfg) == 'live' else 'none'}"
                f"{' (its recorded answers, no call)' if ctx.cfg.llm_mode == 'replay' else ''}.",
                f"- Pipeline code: `{ctx.code_hash[:12]}`; profile: `{PROFILE_DIR.name}`."]
        if getattr(ctx.cfg, "twin_run", ""):
            stats = [o.get("twin") for o in ctx.outputs.values() if isinstance(o, dict) and o.get("twin")]
            taken = sum(t["taken"] for t in stats)
            asked = sum(len(t["asked"]) for t in stats)
            text.append(f"- Model answers taken from the SQLite build `{ctx.cfg.twin_run}` of this database "
                        f"(pipeline/twin.py): {taken}; requests without a matching answer there, asked the model: {asked}.")
        text += [f"- {k}: {v}" for k, v in sorted(counts.items())]
        failed: dict[tuple[str, str], dict[str, Any]] = {}
        for e in getattr(ctx, "llm_errors", []) or []:
            failed[(e["state"], e["unit"])] = e
        # only the kind of failure: an endpoint's message may name the account and stays in the run report
        def kind(e: dict[str, Any]) -> str:
            if e.get("truncated"):
                return "the answer was cut at the output limit"
            return "the input was too large" if e.get("tooLarge") else "the answer could not be used"
        text += [f"- No usable model answer for {state} ({unit}): {kind(e)}"
                 + ("; asked again in smaller table groups" if e.get("truncated") and state == "Concepts" else
                    "; a chunk of several records is asked again in halves" if e.get("truncated") and state == "Critic"
                    else "; nothing from this step is published for it")
                 for (state, unit), e in sorted(failed.items())]
        text += [f"- Rule `{r['id']}` published once for {len(r['appliesToEachTable'])} tables of the same structure, "
                 f"from the extractions {', '.join(f'`{m}`' for m in r['mergedFrom'])}."
                 for r in self.decided if r.get("mergedFrom") and r.get("appliesToEachTable")]
        text += [f"- Rule `{r['id']}` documented in {1 + len(r['alsoDocumentedIn'])} passages with the same computation "
                 f"and published once, from the extractions {', '.join(f'`{m}`' for m in r['mergedFrom'])}."
                 for r in self.decided if r.get("mergedFrom") and r.get("alsoDocumentedIn")]
        text += [f"- Concept `{r['id']}` was proposed again in the table groups "
                 f"{', '.join(f'`{u}`' for u in r['alsoProposedIn'])} and published once, with the columns of all proposals."
                 for r in self.decided if r.get("kind") == "concept" and r.get("alsoProposedIn")]
        (self.out_dir / "log.md").write_text("\n".join(text) + "\n", encoding="utf-8")
