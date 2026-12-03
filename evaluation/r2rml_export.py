"""R2RML mappings generated from published bundles, with measured coverage choosing each link.

A bundle's conceptual model (graph/conceptual-model.ttl) defines OWL classes and properties by
the tables, columns and relationships behind them (rdfs:isDefinedBy), and its graph
(graph/context.ttl) gives their SQL names, primary keys and join measurements. SPARQL queries over
the union of both graphs turn them into an R2RML mapping that, together
with the conceptual model, forms an ontology-based data access specification:

- each class defined by a table with a primary key gets a triples map whose subject IRIs are
  built from the key columns in key order;
- each datatype property defined by a column maps that column;
- each object property defined by a single-column relationship becomes a link. If the
  relationship has no orphan rows and refers to the target's single-column primary key, an IRI
  template on the source column suffices, since every non-null value names an existing target.
  Otherwise the link uses a join condition, so unmatched rows yield no triple instead of a link
  to a resource that does not exist.

No database connection is needed to generate the mapping. With --check, the mapping is executed
on the SQLite snapshots by the small executor below, which supports exactly the R2RML subset the
queries produce, and every link is tested against the generated subjects. As a counterfactual,
the check also counts the dangling links that IRI templates for every relationship would create.

  .venv/bin/python -m evaluation.r2rml_export bundles/bird-mini-dev-sqlite --out work/r2rml \\
      --check external/data/bird-mini-dev/sqlite

The written mappings run unchanged in a standard R2RML processor. Morph-KGC 2.10, given each
mapping with db_url=sqlite:///<db>.sqlite, materializes the same subjects and links on the 11
Mini-Dev SQLite databases (3,888,445 typed subjects, 5,644,409 links, none dangling). Its
attribute triples are fewer only because its default na_values treats the strings "" and "nan"
as missing, whereas R2RML keeps them as literals.
"""
from __future__ import annotations

import argparse
import json
import re
import sqlite3
import sys
from pathlib import Path
from urllib.parse import quote

import rdflib
from rdflib.namespace import RDF

RR = rdflib.Namespace("http://www.w3.org/ns/r2rml#")
PREFIXES = """PREFIX k: <https://w3id.org/kord/vocab/>
PREFIX rr: <http://www.w3.org/ns/r2rml#>
PREFIX owl: <http://www.w3.org/2002/07/owl#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX dct: <http://purl.org/dc/terms/>
PREFIX csvw: <http://www.w3.org/ns/csvw#>
"""
# The triples map of a table.
TABLE = """?t a csvw:Table ; dct:title ?tn .
  BIND(IRI(CONCAT(STR(?t), "#triples-map")) AS ?map)"""

# Classes defined by a table, with the table's primary-key columns in key order.
SUBJECTS = PREFIXES + f"""SELECT ?map ?c ?tn ?pkn ?pos WHERE {{
  ?c a owl:Class ; rdfs:isDefinedBy ?t . {TABLE}
  ?pk k:belongsToTable ?t ; k:primaryKeyPosition ?pos ; csvw:name ?pkn .
}} ORDER BY ?map ?pos"""

ATTRIBUTES = PREFIXES + f"""CONSTRUCT {{
  ?map rr:predicateObjectMap [ rr:predicate ?d ; rr:objectMap [ rr:column ?qcn ] ] .
}} WHERE {{
  ?d a owl:DatatypeProperty ; rdfs:isDefinedBy ?col ; rdfs:domain ?c .
  ?c rdfs:isDefinedBy ?t . ?col k:belongsToTable ?t ; csvw:name ?cn . {TABLE}
  BIND(CONCAT('"', ?cn, '"') AS ?qcn)
}}"""


# Links. A relationship from the source table ?s to ?t, by a single column pair, behind an
# object property whose domain is the class of ?s.
LINK = """?p a owl:ObjectProperty ; rdfs:isDefinedBy ?r ; rdfs:domain ?c .
  ?c rdfs:isDefinedBy ?s .
  ?r a k:Relationship ; k:sourceTable ?s ; k:referencedTable ?t ;
     k:profile/k:orphanRowCount ?orphans ;
     k:columnPairs [ k:leftColumn/csvw:name ?cn ; k:rightColumn ?key ] .
  FILTER NOT EXISTS { ?r k:columnPairs/k:position 2 }
  ?key csvw:name ?kn . ?t dct:title ?tn .
  BIND(EXISTS { ?key k:primaryKeyPosition 1 .
    FILTER NOT EXISTS { ?k2 k:belongsToTable ?t ; k:primaryKeyPosition 2 } } AS ?toKey)
  BIND(IRI(CONCAT(STR(?s), "#triples-map")) AS ?map)"""

# No orphan rows and a reference to the target's key: every non-null value names a target.
TEMPLATE_LINKS = PREFIXES + f"""CONSTRUCT {{
  ?map rr:predicateObjectMap [ rr:predicate ?p ; rr:objectMap [ rr:template ?tpl ] ] .
}} WHERE {{
  {LINK}
  FILTER(?orphans = 0 && ?toKey)
  BIND(CONCAT(?base, ?tn, '/{{"', ?cn, '"}}') AS ?tpl)
}}"""

# Otherwise a join condition, so unmatched rows yield no triple rather than a dangling link.
JOIN_LINKS = PREFIXES + f"""CONSTRUCT {{
  ?map rr:predicateObjectMap [ rr:predicate ?p ; rr:objectMap [ rr:parentTriplesMap ?parent ;
       rr:joinCondition [ rr:child ?qc ; rr:parent ?qk ] ] ] .
}} WHERE {{
  {LINK}
  FILTER(!(?orphans = 0 && ?toKey))
  BIND(IRI(CONCAT(STR(?t), "#triples-map")) AS ?parent)
  BIND(CONCAT('"', ?cn, '"') AS ?qc)
  BIND(CONCAT('"', ?kn, '"') AS ?qk)
}}"""


def bundle_graph(bundle: Path) -> rdflib.Graph:
    g = rdflib.Graph()
    g.parse(bundle / "graph" / "context.ttl")
    g.parse(bundle / "graph" / "conceptual-model.ttl")
    return g


def mapping(bundle: Path, base: str) -> rdflib.Graph:
    g, out = bundle_graph(bundle), rdflib.Graph()
    out.bind("rr", RR)
    keys: dict = {}
    for tm, c, tn, pkn, _ in g.query(SUBJECTS):
        keys.setdefault((tm, c, str(tn)), []).append(str(pkn))
    for (tm, c, tn), cols in keys.items():
        lt, sm = rdflib.BNode(), rdflib.BNode()
        tpl = base + tn + "".join(f'/{{"{col}"}}' for col in cols)
        out.add((tm, RDF.type, RR.TriplesMap))
        out.add((tm, RR.logicalTable, lt)); out.add((lt, RR.tableName, rdflib.Literal(f'"{tn}"')))
        out.add((tm, RR.subjectMap, sm)); out.add((sm, RR.template, rdflib.Literal(tpl))); out.add((sm, RR["class"], c))
    for q in (ATTRIBUTES, TEMPLATE_LINKS, JOIN_LINKS):
        for t in g.query(q, initBindings={"base": rdflib.Literal(base)}):
            out.add(t)
    # a link whose source table has no triples map has no subject to attach to
    for tm in set(out.subjects(RR.predicateObjectMap, None)) - set(out.subjects(RDF.type, RR.TriplesMap)):
        for pom in list(out.objects(tm, RR.predicateObjectMap)):
            out.remove((tm, RR.predicateObjectMap, pom))
    # a join condition needs a parent triples map
    for om in list(out.subjects(RR.parentTriplesMap, None)):
        if (out.value(om, RR.parentTriplesMap), RDF.type, RR.TriplesMap) not in out:
            for pom in list(out.subjects(RR.objectMap, om)):
                for tm in list(out.subjects(RR.predicateObjectMap, pom)):
                    out.remove((tm, RR.predicateObjectMap, pom))
    return out


# --- a minimal executor for the R2RML subset produced above (SQLite) ---------------------------

def _unquote(name: str) -> str:
    return name[1:-1] if name.startswith('"') and name.endswith('"') else name


def _ident(name: str) -> str:
    return '"' + _unquote(name).replace('"', '""') + '"'


def _template_columns(tpl: str) -> list[str]:
    return [_unquote(c) for c in re.findall(r"\{([^}]*)\}", tpl)]


def _fill(tpl: str, row: dict) -> str | None:
    def value(m):
        v = row[_unquote(m.group(1))]
        if v is None:
            raise KeyError
        return quote(str(v), safe="")
    try:
        return re.sub(r"\{([^}]*)\}", value, tpl)
    except KeyError:
        return None


def execute(m: rdflib.Graph, conn: sqlite3.Connection) -> dict:
    conn.row_factory = sqlite3.Row
    subjects, links, attrs = {}, [], 0
    maps = list(m.subjects(RDF.type, RR.TriplesMap))
    info = {}
    for tm in maps:
        table = _unquote(str(m.value(m.value(tm, RR.logicalTable), RR.tableName)))
        sm = m.value(tm, RR.subjectMap)
        info[tm] = (table, str(m.value(sm, RR.template)))
    for tm, (table, tpl) in info.items():
        rows = conn.execute(f"SELECT * FROM {_ident(table)}").fetchall()
        subjects[tm] = {s for r in rows if (s := _fill(tpl, dict(r)))}
        for pom in m.objects(tm, RR.predicateObjectMap):
            om = m.value(pom, RR.objectMap)
            if (om, RR.column, None) in m:
                col = _unquote(str(m.value(om, RR.column)))
                attrs += sum(1 for r in rows if r[col] is not None)
            elif (om, RR.template, None) in m:
                otpl = str(m.value(om, RR.template))
                target = next(t for t, (_, st) in info.items() if st.rsplit("/", 1)[0] == otpl.rsplit("/", 1)[0])
                links += [("template", target, o) for r in rows if (o := _fill(otpl, dict(r)))]
            else:
                parent = m.value(om, RR.parentTriplesMap)
                jc = m.value(om, RR.joinCondition)
                child, key = _ident(str(m.value(jc, RR.child))), _ident(str(m.value(jc, RR.parent)))
                ptable, ptpl = info[parent]
                cols = ", ".join(f"p.{_ident(c)} AS {_ident(c)}" for c in _template_columns(ptpl))
                joined = conn.execute(f"SELECT {cols} FROM {_ident(table)} c JOIN {_ident(ptable)} p "
                                      f"ON c.{child} = p.{key}").fetchall()
                links += [("join", parent, o) for r in joined if (o := _fill(ptpl, dict(r)))]
    dangling = sum(1 for _, target, o in links if o not in subjects[target])
    return {"subjects": sum(len(s) for s in subjects.values()), "attributeTriples": attrs, "links": len(links),
            "templateLinks": sum(1 for k, *_ in links if k == "template"),
            "joinLinks": sum(1 for k, *_ in links if k == "join"), "danglingLinks": dangling}


def counterfactual_dangling(bundle: Path, conn: sqlite3.Connection) -> int:
    """Dangling links if every single-column relationship to a single-column primary key used an IRI template."""
    g = bundle_graph(bundle)
    q = PREFIXES + """SELECT ?sn ?cn ?tn ?kn WHERE {
      ?r a k:Relationship ; k:sourceTable ?s ; k:referencedTable ?t ;
         k:columnPairs [ k:leftColumn/csvw:name ?cn ; k:rightColumn ?key ] .
      FILTER NOT EXISTS { ?r k:columnPairs/k:position 2 }
      ?key csvw:name ?kn ; k:primaryKeyPosition 1 .
      FILTER NOT EXISTS { ?k2 k:belongsToTable ?t ; k:primaryKeyPosition 2 }
      ?s dct:title ?sn . ?t dct:title ?tn }"""
    total = 0
    for sn, cn, tn, kn in g.query(q):
        total += conn.execute(f"SELECT COUNT(*) FROM {_ident(str(sn))} c WHERE c.{_ident(str(cn))} IS NOT NULL "
                              f"AND NOT EXISTS (SELECT 1 FROM {_ident(str(tn))} p WHERE p.{_ident(str(kn))} = "
                              f"c.{_ident(str(cn))})").fetchone()[0]
    return total


def summary(m: rdflib.Graph) -> dict:
    oms = [m.value(pom, RR.objectMap) for pom in m.objects(None, RR.predicateObjectMap)]
    return {"triplesMaps": len(set(m.subjects(RDF.type, RR.TriplesMap))),
            "columnMaps": sum(1 for om in oms if (om, RR.column, None) in m),
            "templateLinkMaps": sum(1 for om in oms if (om, RR.template, None) in m),
            "joinLinkMaps": sum(1 for om in oms if (om, RR.parentTriplesMap, None) in m)}


def coverage(bundle: Path) -> dict:
    """Tables and relationships of the bundle, as the reference for what the mapping covers."""
    g = bundle_graph(bundle)
    one = lambda q: int(next(iter(g.query(PREFIXES + q)))[0])
    return {"tables": one("SELECT (COUNT(DISTINCT ?t) AS ?n) WHERE { ?t a csvw:Table }"),
            "relationships": one("SELECT (COUNT(DISTINCT ?r) AS ?n) WHERE { ?r a k:Relationship }")}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("split", type=Path, help="folder of bundles, e.g. bundles/bird-mini-dev-sqlite")
    ap.add_argument("--base", default="https://example.org/{db}/", help="base IRI of the generated resources")
    ap.add_argument("--out", type=Path, help="folder for <bundle>.r2rml.ttl")
    ap.add_argument("--check", type=Path, help="folder with <db>/<db>.sqlite files to execute the mappings on")
    args = ap.parse_args()
    results = []
    for bundle in sorted(p for p in args.split.iterdir() if (p / "graph" / "conceptual-model.ttl").exists()):
        m = mapping(bundle, args.base.format(db=bundle.name))
        r = {"bundle": bundle.name, **coverage(bundle), **summary(m)}
        if args.out:
            args.out.mkdir(parents=True, exist_ok=True)
            m.serialize(args.out / f"{bundle.name}.r2rml.ttl", format="turtle")
        if args.check:
            db = args.check / bundle.name.replace("-", "_") / f"{bundle.name.replace('-', '_')}.sqlite"
            conn = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
            r.update(execute(m, conn))
            r["danglingIfAllTemplates"] = counterfactual_dangling(bundle, conn)
            conn.close()
        results.append(r)
        print(json.dumps(r), flush=True)
    keys = [k for k in results[0] if k != "bundle"] if results else []
    print("total", json.dumps({k: sum(r[k] for r in results) for k in keys}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
