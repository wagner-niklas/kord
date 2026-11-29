"""The conceptual model of a bundle (docs/METHOD.md §8a): the entities, relationships and
attributes of the database as RDF/OWL classes and properties, written to
graph/conceptual-model.ttl.

Nothing in it is designed by hand, and it states nothing the bundle's records do not. Its
elements come from three sources:

- the language model's records: entity concepts and their definitions (Concepts), the names of
  relationships in both directions, column meanings and units, and the structure decisions of
  the ConceptualModel step: which link table is a relationship between two entities, which
  one-to-one table is a subclass or a facet, which parallel tables hold one class;
- the measured and declared schema: tables, keys, relationships, the datatypes of stored values;
- fixed rules for writing them in OWL terms, the same for every database: a class per table, an
  object property per relationship in each direction with `owl:inverseOf`, a datatype property
  per column, `owl:FunctionalProperty` where a key makes a property single-valued.

Every element names the records it comes from with `rdfs:isDefinedBy`; there each record keeps
its status (accepted or candidate), evidence and checks, so a model decision stays a candidate."""
from __future__ import annotations

import re
from typing import Any

from rdflib import RDF, RDFS, XSD, Graph, Literal, Namespace, URIRef
from rdflib.namespace import DCTERMS, OWL, PROV, SKOS

from pipeline.inventory import xsd_datatype

KORD = Namespace("https://w3id.org/kord/vocab/")
FILE = "graph/conceptual-model.ttl"


def _words(text: str) -> list[str]:
    return [w for w in re.split(r"[^0-9A-Za-z]+", re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", text)) if w]


def class_name(label: str) -> str:
    return "".join(w[:1].upper() + w[1:] for w in _words(label)) or "Thing"


def property_name(label: str) -> str:
    words = _words(label)
    return (words[0].lower() + "".join(w[:1].upper() + w[1:] for w in words[1:])) if words else "property"


def build(renderer: Any) -> Graph:
    """The conceptual model of the renderer's bundle."""
    ctx, decided, base = renderer.ctx, renderer.decided, renderer.base
    model = URIRef(base + "conceptual-model")
    ns = Namespace(base + "conceptual-model#")
    page = lambda rid: URIRef(base + rid)   # noqa: E731
    g = Graph()
    for prefix, namespace in (("owl", OWL), ("rdfs", RDFS), ("skos", SKOS), ("xsd", XSD), ("dcterms", DCTERMS),
                              ("prov", PROV), ("kord", KORD), ("", ns)):
        g.bind(prefix, namespace)
    g.add((model, RDF.type, OWL.Ontology))   # the OWL document header of the model
    g.add((model, RDFS.label, Literal(f"Conceptual model of {ctx.db_name}", lang="en")))
    g.add((model, DCTERMS.description, Literal(
        "The entities, relationships and attributes of this database in RDF/OWL terms, derived automatically "
        "from the bundle's records; it states nothing the records do not. Each element is defined by records "
        "(rdfs:isDefinedBy) that keep their status, evidence and checks: model proposals remain candidates there.",
        lang="en")))
    g.add((model, PROV.wasDerivedFrom, URIRef(base)))
    g.add((model, OWL.versionInfo, Literal(ctx.cfg.run_id)))
    g.add((model, DCTERMS.license, URIRef("https://creativecommons.org/licenses/by-sa/4.0/")))

    entity = {r["table"]: r for r in decided if r["kind"] == "concept" and r.get("table")}
    row_meaning = {r["table"]: r for r in decided if r["kind"] == "table-claim" and r.get("field") == "row_meaning"}
    roles = {r["table"]: r for r in decided if r["kind"] == "table-claim" and r.get("field") == "conceptual_role"}
    descriptions = {(r["table"], r["column"]): r for r in decided
                    if r["kind"] == "column-claim" and r.get("field") == "description"}
    units = {(r["table"], r["column"]): r for r in decided if r["kind"] == "column-claim" and r.get("field") == "unit"}
    profiles = getattr(ctx, "profiles", {}) or {}
    tables = {t["name"]: t for t in ctx.struct["tables"]}

    classes: dict[str, URIRef] = {}
    columns: dict[tuple[str, str], URIRef] = {}
    used: set[str] = set()

    def unique(name: str) -> str:
        candidate, i = name, 2
        while candidate in used:
            candidate, i = f"{name}{i}", i + 1
        used.add(candidate)
        return candidate

    # classes: one per table
    for name, t in tables.items():
        concept = entity.get(name)
        label = concept["label"] if concept else renderer.name_words(name)
        iri = ns[unique(class_name(label))]
        classes[name] = iri
        g.add((iri, RDF.type, OWL.Class))
        g.add((iri, RDFS.label, Literal(label, lang="en")))
        g.add((iri, RDFS.isDefinedBy, page(f"tables/{renderer.t_slug[name]}")))
        if concept:
            g.add((iri, RDFS.isDefinedBy, page(concept["id"])))
            g.add((iri, SKOS.definition, Literal(concept["definition"], lang="en")))
        elif name in row_meaning:
            g.add((iri, SKOS.definition, Literal(row_meaning[name]["text"], lang="en")))

    # the model's structure decisions: subclasses, facets, classes of parallel tables
    superclasses: dict[tuple[str, ...], URIRef] = {}
    for name, r in sorted(roles.items()):
        g.add((classes[name], RDFS.isDefinedBy, page(r["id"])))
        g.add((classes[name], RDFS.comment, Literal(r["text"], lang="en")))
        if r["decision"] == "subclass" and r.get("of") in classes:
            g.add((classes[name], RDFS.subClassOf, classes[r["of"]]))
        elif r["decision"] == "same-class" and r.get("members"):
            members = tuple(r["members"])
            if members not in superclasses:
                superclasses[members] = ns[unique(class_name(r["label"]))]
                sup = superclasses[members]
                g.add((sup, RDF.type, OWL.Class))
                g.add((sup, RDFS.label, Literal(r["label"], lang="en")))
                group = next((c for c in decided if c["kind"] == "concept" and set(c.get("tables") or []) == set(members)), None)
                if group:   # the concept of the parallel tables' class (Conceptual model, same-class)
                    g.add((sup, RDFS.isDefinedBy, page(group["id"])))
                    g.add((sup, SKOS.definition, Literal(group["definition"], lang="en")))
            g.add((classes[name], RDFS.subClassOf, superclasses[members]))
            g.add((superclasses[members], RDFS.isDefinedBy, page(r["id"])))

    # datatype properties: one per column
    for name, t in tables.items():
        info = (profiles.get(name) or {}).get("columns", {})
        for c in t["columns"]:
            col = c["name"]
            iri = ns[unique(property_name(f"{name} {col}"))]
            columns[(name, col)] = iri
            g.add((iri, RDF.type, OWL.DatatypeProperty))
            g.add((iri, RDFS.label, Literal(f"{renderer.name_words(col)} ({name})", lang="en")))
            g.add((iri, RDFS.domain, classes[name]))
            stored = info.get(col, {})
            datatype = "xsd:string" if stored.get("storedAs") or stored.get("format") else xsd_datatype(c)
            g.add((iri, RDFS.range, XSD[datatype.split(":", 1)[1]]))
            g.add((iri, RDFS.isDefinedBy, page(renderer.col_id(name, col))))
            if len(t["primaryKey"]) == 1 and t["primaryKey"][0] == col:
                g.add((iri, RDF.type, OWL.FunctionalProperty))   # a key column has one value per row
            if (name, col) in descriptions:
                g.add((iri, SKOS.definition, Literal(descriptions[(name, col)]["text"], lang="en")))
            if (name, col) in units:
                g.add((iri, RDFS.comment, Literal(units[(name, col)]["text"], lang="en")))
                g.add((iri, RDFS.isDefinedBy, page(units[(name, col)]["id"])))
    for members, sup in superclasses.items():   # a column of every parallel table: one shared property
        shared = set.intersection(*({c["name"] for c in tables[m]["columns"]} for m in members))
        for col in sorted(shared):
            iri = ns[unique(property_name(f"{g.value(sup, RDFS.label)} {col}"))]
            g.add((iri, RDF.type, OWL.DatatypeProperty))
            g.add((iri, RDFS.label, Literal(f"{renderer.name_words(col)} ({g.value(sup, RDFS.label)})", lang="en")))
            g.add((iri, RDFS.domain, sup))
            g.add((iri, RDFS.isDefinedBy, g.value(sup, RDFS.isDefinedBy)))
            for m in members:
                g.add((columns[(m, col)], RDFS.subPropertyOf, iri))

    # object properties: each published relationship between two tables, in both directions
    def unique_columns(table: str) -> set[str]:
        t = tables[table]
        return {k[0] for k in [t["primaryKey"], *t.get("uniqueKeys", [])] if len(k) == 1}
    for r in decided:
        if r["kind"] != "relationship" or r["sourceTable"] == r["targetTable"] \
                or r["sourceTable"] not in classes or r["targetTable"] not in classes:
            continue
        p = renderer.predicate(r)
        forward, inverse = ns[unique(property_name(p["label"]))], ns[unique(property_name(p["inverse"]))]
        for iri, label, domain, rng in ((forward, p["label"], r["sourceTable"], r["targetTable"]),
                                        (inverse, p["inverse"], r["targetTable"], r["sourceTable"])):
            g.add((iri, RDF.type, OWL.ObjectProperty))
            g.add((iri, RDFS.label, Literal(label, lang="en")))
            g.add((iri, RDFS.domain, classes[domain]))
            g.add((iri, RDFS.range, classes[rng]))
            g.add((iri, RDFS.isDefinedBy, page(r["id"])))
        g.add((forward, OWL.inverseOf, inverse))
        if len(r["pairs"]) == 1:
            source, target = r["pairs"][0]
            g.add((forward, SKOS.definition, Literal(f"{r['sourceTable']}.{source} refers to "
                                                     f"{r['targetTable']}.{target}", lang="en")))
            # a referring row has at most one referenced row when the target key is unique, and a
            # referenced row at most one referring row when the referring column is unique too
            if (r.get("cardinality") or {}).get("sourceToTargetMaximum") == 1:
                g.add((forward, RDF.type, OWL.FunctionalProperty))
                if source in unique_columns(r["sourceTable"]):
                    g.add((inverse, RDF.type, OWL.FunctionalProperty))

    # a link table read as a relationship: a direct property between the two entities it links
    for name, r in sorted(roles.items()):
        if r["decision"] == "relationship" and r.get("fromTable") in classes and r.get("toTable") in classes:
            forward = ns[unique(property_name(r["label"]))]
            inverse = ns[unique(property_name(r["inverseLabel"]))]
            for iri, label, domain, rng in ((forward, r["label"], r["fromTable"], r["toTable"]),
                                            (inverse, r["inverseLabel"], r["toTable"], r["fromTable"])):
                g.add((iri, RDF.type, OWL.ObjectProperty))
                g.add((iri, RDFS.label, Literal(label, lang="en")))
                g.add((iri, RDFS.domain, classes[domain]))
                g.add((iri, RDFS.range, classes[rng]))
                g.add((iri, RDFS.isDefinedBy, page(r["id"])))
            g.add((forward, OWL.inverseOf, inverse))
            g.add((forward, SKOS.definition, Literal(f"Stated by a row of {name}", lang="en")))

    # a property stored in several tables (a shared-property concept): one super-property
    for r in decided:
        if r["kind"] == "concept" and not r.get("table") and not r.get("tables"):
            iri = ns[unique(property_name(r["label"]))]
            g.add((iri, RDF.type, OWL.DatatypeProperty))
            g.add((iri, RDFS.label, Literal(r["label"], lang="en")))
            g.add((iri, SKOS.definition, Literal(r["definition"], lang="en")))
            g.add((iri, RDFS.isDefinedBy, page(r["id"])))
            for column in r.get("columns") or []:
                key = tuple(column.split(".", 1))
                if key in columns:
                    g.add((columns[key], RDFS.subPropertyOf, iri))
    return g


def problems(model: Graph, graph: Graph) -> list[str]:
    """Structural checks of a conceptual model against the bundle's graph: every property has a
    label; an object property has one declared domain and range; a datatype property has a
    declared domain or is a super-property; every super-class, super-property and inverse is
    declared; every rdfs:isDefinedBy names a node of the bundle's graph."""
    out = []
    classes = set(model.subjects(RDF.type, OWL.Class))
    for kind in (OWL.ObjectProperty, OWL.DatatypeProperty):
        for p in model.subjects(RDF.type, kind):
            if not model.value(p, RDFS.label):
                out.append(f"{p} has no label")
            domains, ranges = list(model.objects(p, RDFS.domain)), list(model.objects(p, RDFS.range))
            if any(d not in classes for d in domains):
                out.append(f"{p} has an undeclared domain")
            if kind == OWL.ObjectProperty and (len(domains) != 1 or len(ranges) != 1 or ranges[0] not in classes):
                out.append(f"{p} needs one declared domain and range")
            if kind == OWL.DatatypeProperty and not domains and not list(model.subjects(RDFS.subPropertyOf, p)):
                out.append(f"{p} has no domain")
            for s in model.objects(p, RDFS.subPropertyOf):
                if (s, RDF.type, OWL.DatatypeProperty) not in model:
                    out.append(f"{p} is a sub-property of the undeclared {s}")
    for c, s in model.subject_objects(RDFS.subClassOf):
        if s not in classes:
            out.append(f"{c} is a subclass of the undeclared {s}")
    for p, q in model.subject_objects(OWL.inverseOf):
        if (q, RDF.type, OWL.ObjectProperty) not in model:
            out.append(f"{p} has the undeclared inverse {q}")
    known = {str(n) for n in graph.subjects()} | {str(o) for o in graph.objects() if isinstance(o, URIRef)}
    for s, o in model.subject_objects(RDFS.isDefinedBy):
        if str(o) not in known:
            out.append(f"{s} is defined by {o}, which is not in the bundle's graph")
    return out
