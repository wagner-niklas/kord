"""Validate state: term coverage, RDF projection with two processors, SHACL, links and a
bounded parity check (docs/METHOD.md §9). Findings name the record and the state
that produced it, so Repair can retry exactly that state."""
from __future__ import annotations

import copy
import json
import re
from pathlib import Path
from typing import Any

import yaml

from pipeline.config import PROFILE_DIR


def _as_list(value: Any) -> list[Any]:
    return value if isinstance(value, list) else ([] if value is None else [value])


class _StrictLoader(yaml.SafeLoader):
    """A safe loader that records every key a mapping repeats, at any depth. PyYAML keeps the
    last value of a repeated key without notice; a header must not hide a second value."""

    def __init__(self, stream: str) -> None:
        super().__init__(stream)
        self.duplicates: list[str] = []

    def construct_mapping(self, node: yaml.MappingNode, deep: bool = False) -> dict[Any, Any]:
        seen: set[Any] = set()
        for key_node, _ in node.value:
            key = self.construct_object(key_node, deep=True)
            if key in seen:
                self.duplicates.append(f"{key} (line {key_node.start_mark.line + 2})")   # +1 for 0-based, +1 for '---'
            seen.add(key)
        return super().construct_mapping(node, deep=deep)


def _frontmatter(path: Path) -> tuple[dict[str, Any], str, list[str]]:
    """(header, body, keys the header repeats)."""
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return {}, text, []
    head, body = text[4:].split("\n---\n", 1)
    loader = _StrictLoader(head)
    try:
        return loader.get_single_data(), body, loader.duplicates
    finally:
        loader.dispose()


_YAML12_TAG = {"tag:yaml.org,2002:null": "null", "tag:yaml.org,2002:bool": "bool", "tag:yaml.org,2002:int": "int",
               "tag:yaml.org,2002:float": "float", "tag:yaml.org,2002:str": "str"}


def yaml12_divergences(head: str) -> list[str]:
    """Plain scalars of a YAML header that YAML 1.1 (PyYAML) and the YAML 1.2 core schema, which
    YAML-LD and OKF require, read as different types (`08`: text in 1.1, the integer 8 in 1.2)."""
    from pipeline.render import YAML12_NON_STRING
    core = [("null", re.compile(r"~|null|Null|NULL")), ("bool", re.compile(r"true|True|TRUE|false|False|FALSE"))]
    found: list[str] = []

    def walk(node: Any) -> None:
        if isinstance(node, yaml.ScalarNode):
            if node.style is None and node.value:
                in_12 = next((k for k, rx in core if rx.fullmatch(node.value)), None) or (
                    "number" if YAML12_NON_STRING.fullmatch(node.value) else "str")
                in_11 = _YAML12_TAG.get(node.tag, node.tag)
                in_11 = "number" if in_11 in ("int", "float") else in_11
                if in_11 != in_12:
                    found.append(node.value)
        elif isinstance(node, yaml.MappingNode):
            for k, v in node.value:
                walk(k)
                walk(v)
        elif isinstance(node, yaml.SequenceNode):
            for v in node.value:
                walk(v)
    walk(yaml.compose(head))
    return found


def okf_problems(bundle: Path) -> list[str]:
    """What Open Knowledge Format v0.3 requires of this bundle (§3.1, §8, §9, §11.1): a header that
    parses as a YAML mapping with a non-empty `type` on every concept file; reserved files that
    are no concepts, a bundle-root `index.md` that names `okf_version`, and a `log.md` without
    header whose headings below the title are ISO 8601 dates."""
    problems = []
    for page in sorted(bundle.rglob("*.md")):
        rel = page.relative_to(bundle).as_posix()
        text = page.read_text(encoding="utf-8")
        if rel == "index.md":
            head = yaml.safe_load(text[4:].split("\n---\n", 1)[0]) if text.startswith("---\n") else None
            if not isinstance(head, dict) or not str(head.get("okf_version") or "").strip():
                problems.append("index.md: the bundle-root index names no okf_version")
        elif rel == "log.md":
            if text.startswith("---\n"):
                problems.append("log.md has a header")
            for heading in re.findall(r"^#{2,6}\s+(.+?)\s*$", text, re.M):
                if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", heading):
                    problems.append(f"log.md: heading {heading!r} is no ISO 8601 date")
        elif page.name in ("index.md", "log.md"):
            problems.append(f"{rel}: reserved file name below the bundle root")
        elif not text.startswith("---\n"):
            problems.append(f"{rel} has no header")
        else:
            head = yaml.safe_load(text[4:].split("\n---\n", 1)[0])
            if not isinstance(head, dict) or not str(head.get("type") or "").strip():
                problems.append(f"{rel}: the header is no mapping with a non-empty type")
    return problems


_LINK = re.compile(r"\]\(([^)\s]+)\)")
_HEADING = re.compile(r"^#{1,6}\s+(.+?)\s*#*\s*$")


def canonical_graph(graph: Any) -> Any:
    """The graph with canonical blank node labels (RGDA1, rdflib.compare.to_canonical_graph) and
    the same prefixes. Its serialization is the same for every build of the same graph, so that a
    rebuild can reproduce the graph files byte for byte (docs/METHOD.md §12); without it, the
    random labels of blank nodes reorder the written triples."""
    from rdflib import Graph
    from rdflib.compare import to_canonical_graph
    out = Graph()
    for prefix, namespace in graph.namespaces():
        out.bind(prefix, namespace)
    for triple in to_canonical_graph(graph):
        out.add(triple)
    return out


def _same_bound(part: str, prefix: str, threshold: str, inclusive: str) -> bool:
    """A bound in the readable body states the header's bound when label, comparison and
    inclusiveness match and the number equals the threshold as a decimal. The text keeps the
    number as documented, which need not be the canonical form ("00" in the text, 0 in the
    header)."""
    from decimal import Decimal, InvalidOperation
    for suffix in (" (inclusive)", " (exclusive)"):
        if part.endswith(suffix):
            if suffix != inclusive:
                return False
            part = part[:-len(suffix)]
            break
    else:
        if inclusive:
            return False
    if not part.startswith(prefix):
        return False
    try:
        return Decimal(part[len(prefix):].strip()) == Decimal(threshold)
    except InvalidOperation:
        return False


def _anchor(heading: str) -> str:
    """The anchor a Markdown renderer (GitHub style) gives a heading: lower case, markup and
    punctuation dropped except hyphens and underscores, spaces as hyphens."""
    text = re.sub(r"[`*_\[\]()]", lambda m: "_" if m.group(0) == "_" else "", heading.strip().lower())
    return re.sub(r"\s", "-", re.sub(r"[^\w\s-]", "", text))


def _anchors(text: str) -> set[str]:
    found, fence = set(), False
    for line in text.splitlines():
        if line.startswith("```"):
            fence = not fence
        elif not fence and (m := _HEADING.match(line)):
            found.add(_anchor(m.group(1)))
    return found


def broken_links(bundle: Path) -> list[str]:
    """Every Markdown link of every file in the bundle, index and log included, that does not
    lead to a file of this bundle, or to a heading of that file when it names an anchor.
    External links (with a scheme) are not followed."""
    root = bundle.resolve()
    texts = {p.resolve(): p.read_text(encoding="utf-8") for p in bundle.rglob("*.md")}
    anchors: dict[Path, set[str]] = {}
    broken = []
    for path, text in sorted(texts.items()):
        fence = False
        for line in text.splitlines():
            if line.startswith("```"):
                fence = not fence
                continue
            if fence:
                continue
            for target in _LINK.findall(line):
                if re.match(r"^[a-z][a-z0-9+.-]*:", target):
                    continue
                file_part, _, anchor = target.partition("#")
                dest = (path.parent / file_part).resolve() if file_part else path
                where = f"{path.relative_to(root)}: {target}"
                if not dest.is_relative_to(root) or not dest.is_file():
                    broken.append(where)
                elif anchor and dest.suffix == ".md":
                    if dest not in anchors:
                        anchors[dest] = _anchors(texts.get(dest) or dest.read_text(encoding="utf-8"))
                    if anchor not in anchors[dest]:
                        broken.append(where)
    return broken


def duplicate_titles(records: list[dict[str, Any]]) -> dict[str, list[str]]:
    """Titles that more than one page of the same page type carries, with those pages. A
    table and the concept whose instances are its rows may share a name ("student"): they
    stand in different folders and index sections. Two rules or two tables may not."""
    pages: dict[str, list[str]] = {}
    for r in records:
        if r.get("title") and r.get("page"):
            pages.setdefault(f"{r.get('type')}: {r['title']}", []).append(r["@id"])
    return {t: ids for t, ids in pages.items() if len(ids) > 1}


def _keys(value: Any, found: set[str]) -> None:
    if isinstance(value, dict):
        for k, v in value.items():
            if not k.startswith("@"):
                found.add(k)
            _keys(v, found)
    elif isinstance(value, list):
        for v in value:
            _keys(v, found)


def _producer_index(decided: list[dict[str, Any]]) -> dict[str, tuple[str, str]]:
    """IRI fragment prefix -> (producing state, unit) for LLM-produced records."""
    index = {}
    for r in decided:
        if r.get("producer"):
            index[r["id"]] = (r["producer"], r.get("unit", ""))
    return index


def aggregation_mismatch(claim: dict[str, Any], column_labels: dict[str, str]) -> str | None:
    """The structured fields of an aggregation claim (kind, order, entity, running total, rank
    group, numerator, denominator, scale) must give exactly the statement the body shows: the
    statement is rebuilt from the fields with the renderer's own wording. None if they agree."""
    from pipeline.llm_states import aggregation_text

    def name(iri: Any) -> str:
        return str(column_labels.get(iri, iri)).split(".", 1)[-1]
    fields = {"aggregation": claim["aggregation"],
              "over": name(claim["aggregatedOver"]) if claim.get("aggregatedOver") else None,
              "per": [name(c) for c in _as_list(claim.get("aggregatedPer"))], "cumulative": claim.get("cumulative"),
              "rankWithin": [name(c) for c in _as_list(claim.get("rankWithin"))],
              "ratioOf": [name(claim["ratioNumerator"]), name(claim["ratioDenominator"])]
              if claim.get("ratioNumerator") and claim.get("ratioDenominator") else None,
              "ratioScale": claim.get("ratioScale"),
              "unitSelector": name(claim["unitSelector"]) if claim.get("unitSelector") else None}
    expected = aggregation_text(fields, "")
    if str(claim.get("statement") or "").startswith(expected):
        return None
    return f"aggregation fields say {expected!r}, the statement does not"


def validate(bundle: Path, decided: list[dict[str, Any]], base: str) -> dict[str, Any]:
    findings: list[dict[str, Any]] = []
    producers = _producer_index(decided)

    def attribute(node: str) -> tuple[str | None, str | None]:
        rel = node[len(base):] if node.startswith(base) else node
        for rid, (state, unit) in producers.items():
            if rel == rid or rel.startswith(rid + "-") or rel.startswith(rid + "#"):
                return state, unit
        return None, None

    context = json.loads((bundle / "context.jsonld").read_text(encoding="utf-8"))["@context"]
    dataset = json.loads((bundle / "dataset.jsonld").read_text(encoding="utf-8"))
    records, bodies = [dataset], {}
    for problem in okf_problems(bundle):
        findings.append({"kind": "okf-v0.3", "blocking": True, "detail": problem})
    for page in sorted(bundle.rglob("*.md")):
        if page.parent == bundle and page.name in ("index.md", "log.md"):   # OKF reserved files, not in the graph
            continue
        text = page.read_text(encoding="utf-8")
        if text.startswith("---\n"):
            diverging = yaml12_divergences(text[4:].split("\n---\n", 1)[0])
            if diverging:
                findings.append({"kind": "yaml-1.2", "blocking": True, "page": str(page.relative_to(bundle)),
                                 "detail": f"{page.relative_to(bundle)}: YAML 1.2 reads {diverging[:5]} as another "
                                           "type than YAML 1.1; such strings must be quoted"})
        fm, body, duplicates = _frontmatter(page)
        if duplicates:
            findings.append({"kind": "duplicate-key", "blocking": True, "page": str(page.relative_to(bundle)),
                             "detail": f"{page.relative_to(bundle)} repeats the keys {duplicates}; "
                                       "only the last value would reach the graph"})
        if fm:
            records.append(fm)
            bodies[fm["@id"]] = body
    # 1. every page in hasPart and vice versa
    ids = {r["@id"] for r in records[1:]}
    if ids != set(dataset["hasPart"]):
        findings.append({"kind": "membership", "blocking": True,
                         "detail": f"hasPart mismatch: {sorted(ids ^ set(dataset['hasPart']))[:10]}"})
    # 2. term coverage: an undefined key would silently disappear from the graph
    used: set[str] = set()
    for r in records:
        _keys(r, used)
    undefined = sorted(k for k in used if k not in context and ":" not in k)
    if undefined:
        findings.append({"kind": "term-coverage", "blocking": True, "detail": f"undefined keys {undefined}"})
    # 3. RDF projection with RDFLib and PyLD
    from rdflib import Graph
    from rdflib.compare import isomorphic
    graph = Graph()
    nquads = []
    try:
        from pyld import jsonld
        have_pyld = True
    except ImportError:
        have_pyld = False
    for r in records:
        doc = copy.deepcopy(r)
        doc["@context"] = [context, {"@base": base}]
        graph.parse(data=json.dumps(doc), format="json-ld", publicID=base)
        if have_pyld:
            nquads.append(jsonld.to_rdf(doc, {"format": "application/n-quads", "base": base}))
    profile = json.loads((PROFILE_DIR / "vocab.jsonld").read_text(encoding="utf-8"))
    graph.parse(data=json.dumps(profile), format="json-ld")
    if have_pyld:
        from rdflib import BNode
        other = Graph()
        for i, text in enumerate(nquads):
            part = Graph().parse(data=text, format="nquads")
            rename = lambda n: BNode(f"r{i}x{n}") if isinstance(n, BNode) else n  # noqa: E731
            for s, p, o in part:
                other.add((rename(s), p, rename(o)))
        mine = Graph()
        for r in records:
            doc = copy.deepcopy(r)
            doc["@context"] = [context, {"@base": base}]
            mine.parse(data=json.dumps(doc), format="json-ld", publicID=base)
        if not isomorphic(Graph() + mine, Graph() + other):
            findings.append({"kind": "processor-disagreement", "blocking": True,
                             "detail": f"RDFLib {len(mine)} vs PyLD {len(other)} triples"})
    else:
        findings.append({"kind": "processor-check-skipped", "blocking": False, "detail": "PyLD not installed"})
    # 4. SHACL: core shapes for all records, execution shapes (they gate on executionState themselves)
    from pyshacl import validate as shacl
    for name, shapes_file in (("core", bundle / "graph/shapes.ttl"), ("execution", bundle / "graph/profile.shapes.ttl")):
        shapes = Graph().parse(shapes_file)
        conforms, report_graph, _ = shacl(graph, shacl_graph=shapes, inference="none")
        if conforms:
            continue
        from rdflib.namespace import SH
        for result in report_graph.subjects(predicate=SH.focusNode):
            node = str(report_graph.value(result, SH.focusNode))
            message = str(report_graph.value(result, SH.resultMessage))
            path = str(report_graph.value(result, SH.resultPath))
            state, unit = attribute(node)
            findings.append({"kind": f"shacl-{name}", "blocking": True, "node": node, "detail": f"{path}: {message}",
                             "producer": state, "unit": unit})
    # 5. dangling links to fragments of this bundle
    subjects = {str(s) for s in graph.subjects()}
    for o in set(graph.objects()):
        so = str(o)
        if so.startswith(base) and not so.endswith(".md") and so not in subjects and so != base:
            findings.append({"kind": "dangling-link", "blocking": True, "detail": so})
    # 6. readable navigation: titles are unique per page type, and every Markdown link of
    #    every file (index and log included) leads to a file and heading of this bundle
    # titles come from the renderer, so a duplicate is a rendering fault, not one a model repair fixes
    for title, ids in duplicate_titles(records[1:]).items():
        findings.append({"kind": "duplicate-title", "blocking": True, "page": ids[0],
                         "detail": f"{len(ids)} pages carry the title {title!r}: {', '.join(sorted(ids))}"})
    for where in broken_links(bundle):
        findings.append({"kind": "broken-link", "blocking": True, "detail": f"link does not resolve: {where}"})
    # 7. bounded parity, per page: what the header states about a claim must be readable
    #    on the same page: statement, lifecycle, quote and every qualification (rationale).
    def claims_in(value: Any, found: list[dict[str, Any]]) -> list[dict[str, Any]]:
        if isinstance(value, dict):
            if value.get("@type") == "Claim":
                found.append(value)
            for v in value.values():
                claims_in(v, found)
        elif isinstance(value, list):
            for v in value:
                claims_in(v, found)
        return found

    def cell(text: Any) -> str:
        """A text as it stands in a Markdown table cell: line breaks become spaces, bars are escaped."""
        return str(text).replace("|", "\\|").replace("\n", " ")

    def require(page_id: str, node: str, text: Any, what: str) -> None:
        # a Markdown body keeps no carriage returns (e.g. DDL written with CRLF line ends);
        # a text may stand in the body as it is or in the form of a table cell
        plain = str(text).replace("\r\n", "\n").replace("\r", "\n") if text else ""
        if text and plain not in bodies.get(page_id, "") and cell(plain) not in bodies.get(page_id, ""):
            state, unit = attribute(node)
            findings.append({"kind": "parity", "blocking": True, "node": node, "page": page_id,
                             "detail": f"{what} missing from the readable body of {page_id}",
                             "producer": state, "unit": unit})

    def aggregation_parity(page_id: str, claim: dict[str, Any]) -> None:
        problem = aggregation_mismatch(claim, column_labels)
        if problem:
            state, unit = attribute(claim["@id"])
            findings.append({"kind": "parity", "blocking": True, "node": claim["@id"], "page": page_id,
                             "detail": problem, "producer": state, "unit": unit})

    table_names = {r["@id"]: r.get("title") for r in records[1:] if r.get("type") == "table"}
    column_labels = {c["@id"]: c["label"] for r in records
                     for c in ((r.get("tableSchema") or {}).get("hasColumn") or [])}
    for r in records[1:]:
        page_id = r["@id"]
        # a code list states each entry as a table row: the code and its meaning are the statement
        entry_of = {c["@id"]: e for e in (r.get("entry") or []) if r.get("@type") == "ValueDictionary"
                    for c in e.get("claim", [])}
        for claim in claims_in(r, []):
            entry = entry_of.get(claim["@id"])
            if entry:
                row = f"| `{cell(entry['code'])}` | "
                meanings = [cell(entry.get("prefLabel")), "(value only)"]
                if not any(row + m + " |" in bodies.get(page_id, "") for m in meanings):
                    require(page_id, claim["@id"], row + meanings[0] + " |", "code and meaning")
            else:
                require(page_id, claim["@id"], claim.get("statement"), "statement")
            require(page_id, claim["@id"], claim.get("lifecycle"), "lifecycle")
            require(page_id, claim["@id"], claim.get("quote"), "quote")
            require(page_id, claim["@id"], (claim.get("assessment") or {}).get("rationale"), "qualification")
            if claim.get("aggregation"):
                aggregation_parity(page_id, claim)
        for gap in r.get("knowledgeGap", []) or []:
            require(page_id, gap["@id"], gap.get("description"), "open question")
        for passage in r.get("passage", []) or []:
            require(page_id, passage["@id"], passage.get("text"), "passage text")
        if r.get("@type") == "Concept":
            for target in _as_list(r.get("implementedBy")):
                if "#" not in str(target):  # a table: its link must be readable
                    require(page_id, page_id, "Instances: rows of [`", "concept table")
                    require(page_id, page_id, f"(../{target}.md)", "concept table link")
            for m in r.get("mapping", []) or []:
                require(page_id, m.get("label"), f"[`{m.get('label')}`]", "mapped column")
                require(page_id, m.get("label"), f"({m.get('role')}): {m.get('description')}", "column role and meaning")
        if r.get("@type") == "Rule":
            body_lines = bodies.get(page_id, "").splitlines()
            group_line = next((x for x in body_lines if x.startswith("Computed per group of:")), "")
            groups = [column_labels.get(g, g) for g in _as_list(r.get("groupingKey"))]
            if sorted(groups) != sorted(re.findall(r"\[`([^`]+)`\]", group_line)):
                state, unit = attribute(page_id)
                findings.append({"kind": "parity", "blocking": True, "node": page_id, "page": page_id,
                                 "detail": f"grouping {groups} differs from the readable body of {page_id}",
                                 "producer": state, "unit": unit})
            # the operation, its operands in order, its bounds and its grain are what an agent computes
            # from; each must read the same in the text (docs/METHOD.md §9)
            require(page_id, page_id, f"Operator: `{r.get('operator')}`.", "operator")
            operand_line = next((x for x in body_lines if x.startswith("Operands: ")), "")
            for o in r.get("operand", []) or []:
                labels = [column_labels.get(c, c) for c in _as_list(o.get("usesColumn"))]
                require(page_id, o["@id"], f"{o.get('position')}. {o.get('role')} = [`{labels[0]}`]",
                        "operand and its position")
                for label in labels[1:]:   # a rule on several tables of the same structure: one column each
                    if f"[`{label}`]" not in operand_line:
                        require(page_id, o["@id"], f"[`{label}`] in the operands", "operand column")
            tables_line = next((x for x in body_lines if x.startswith("Applies to each of the tables ")), "")
            each = _as_list(r.get("appliesToEachTable"))
            stated = re.findall(r"`([^`]+)`", tables_line.split(" on its own:", 1)[0])
            if sorted(stated) != sorted(table_names.get(t, t) for t in each):
                state, unit = attribute(page_id)
                findings.append({"kind": "parity", "blocking": True, "node": page_id, "page": page_id,
                                 "detail": f"tables {each} the rule applies to differ from the readable body of {page_id}",
                                 "producer": state, "unit": unit})
            grain_line = next((x for x in body_lines if x.startswith("Computed per instance of [")), "")
            grain = r.get("outputGrain")
            if (grain and f"](../{grain}.md)" not in grain_line) or (grain_line and not grain) \
                    or (r.get("inputGrain") and (r.get("inputGrain") != grain or r.get("groupingKey"))):
                state, unit = attribute(page_id)
                findings.append({"kind": "parity", "blocking": True, "node": page_id, "page": page_id,
                                 "detail": f"grain (output {grain}, input {r.get('inputGrain')}) differs from the "
                                           f"readable body of {page_id}", "producer": state, "unit": unit})
            require(page_id, page_id, r.get("description"), "formula")   # a rule's description is its formula
            require(page_id, page_id, r.get("executionLimit"), "execution limit")
            require(page_id, page_id, r.get("sqlExpression"), "SQL expression")
            require(page_id, page_id, r.get("executionCheck"), "execution check")
            for cond in r.get("condition", []) or []:
                require(page_id, cond["@id"], f"{cond.get('comparison')} {cond.get('conditionValue')}", "condition")
            for gap in r.get("missingPrerequisite", []) or []:
                require(page_id, gap["@id"], gap.get("description"), "unresolved condition")
            for b in r.get("bound", []) or []:
                value = b.get("threshold")
                value = str(value.get("@value") if isinstance(value, dict) else value)
                # the header holds the canonical decimal ("140.0"), the text the number as documented ("140")
                documented = value[:-2] if value.endswith(".0") else value
                inclusive = {True: " (inclusive)", False: " (exclusive)"}.get(b.get("inclusive"), "")
                stated = [f"{b.get('label') or 'value'} {b.get('comparison')} {n}{inclusive}" for n in (documented, value)]
                bound_line = next((x for x in body_lines if x.startswith("Bounds: ")), "")
                parts = [x.strip().rstrip(".") for x in bound_line[len("Bounds: "):].split("; ")]
                if not any(text in parts for text in stated) and not any(
                        _same_bound(part, f"{b.get('label') or 'value'} {b.get('comparison')} ", value, inclusive)
                        for part in parts):
                    state, unit = attribute(page_id)
                    findings.append({"kind": "parity", "blocking": True, "node": b.get("@id", page_id), "page": page_id,
                                     "detail": f"bound '{stated[0]}' missing from the readable body of {page_id}",
                                     "producer": state, "unit": unit})
    conforms = not any(f["blocking"] for f in findings)
    if conforms:
        # the compiled distributions belong to the frozen bundle (as in the Parcel Lab layout)
        from rdflib import Dataset, URIRef
        canonical = canonical_graph(graph)
        canonical.serialize(bundle / "graph/context.ttl", format="turtle")
        ds = Dataset()
        for prefix, namespace in graph.namespaces():
            ds.bind(prefix, namespace)
        named = ds.graph(URIRef(base + "graph/context"))
        for triple in canonical:
            named.add(triple)
        ds.serialize(bundle / "graph/context.trig", format="trig")
        # 8. the written files are the graph: read both again and compare them with what was
        #    validated, term by term (a literal whose lexical form the writer changes would differ)
        reread = Graph().parse(bundle / "graph/context.ttl", format="turtle")
        if not isomorphic(graph, reread):
            findings.append({"kind": "serialization-roundtrip", "blocking": True,
                             "detail": f"graph/context.ttl reads back as a different graph ({len(reread)} vs {len(graph)} triples)"})
        back = Dataset()
        back.parse(bundle / "graph/context.trig", format="trig")
        named_back = Graph()
        for triple in back.graph(URIRef(base + "graph/context")):
            named_back.add(triple)
        if not isomorphic(graph, named_back):
            findings.append({"kind": "serialization-roundtrip", "blocking": True,
                             "detail": f"graph/context.trig reads back as a different graph ({len(named_back)} vs {len(graph)} triples)"})
        conforms = not any(f["blocking"] for f in findings)
    # 9. the conceptual model (graph/conceptual-model.ttl) reads as RDF, its properties have
    #    declared domains and ranges, and everything in it is defined by a node of this graph
    #    (pipeline/conceptual_model.py)
    from pipeline import conceptual_model
    model_file = bundle / conceptual_model.FILE
    if model_file.is_file():
        try:
            model = Graph().parse(model_file, format="turtle")
            for problem in conceptual_model.problems(model, graph):
                findings.append({"kind": "conceptual-model", "blocking": True, "detail": problem})
        except Exception as exc:
            findings.append({"kind": "conceptual-model", "blocking": True,
                             "detail": f"{conceptual_model.FILE} does not parse: {exc}"})
        conforms = not any(f["blocking"] for f in findings)
    return {"triples": len(graph), "findings": findings, "conforms": conforms}
