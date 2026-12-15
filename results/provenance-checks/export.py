"""Compare default KORD v1.1.0 mappings with a declaration-only SPARQL variant.

Usage: python export.py /path/to/kord /path/to/mini-dev/sqlite
The first argument must point to a trusted v1.1.0 checkout. The second holds
the 11 Mini-Dev snapshots in the same layout as the release's --check option.
Run with RDFLib. No model or changes to KORD or its snapshots are required.
"""
from collections import Counter
import hashlib
from pathlib import Path
import sqlite3
import sys
from unittest.mock import patch

import rdflib as rdf
from rdflib.compare import isomorphic

if len(sys.argv) != 3:
    raise SystemExit(__doc__)
repo, snapshots = map(Path, sys.argv[1:])
sys.path.insert(0, str(repo.resolve()))
from evaluation import r2rml_export as ex

k = rdf.Namespace("https://w3id.org/kord/vocab/")
rr = ex.RR
pattern = '?claim k:about ?r ; k:evidenceBasis "declared" .'


def restrict(query):
    assert query.count(ex.LINK) == 1
    return query.replace(ex.LINK, ex.LINK + "\n  " + pattern + "\n")


def links(mapping):
    """Key each generated link map by its source triples map and predicate."""
    result = {}
    for tm, pom in mapping.subject_objects(rr.predicateObjectMap):
        obj = mapping.value(pom, rr.objectMap)
        if mapping.value(obj, rr.column) is None:
            predicate = mapping.value(pom, rr.predicate)
            assert (tm, predicate) not in result
            result[tm, predicate] = pom
    return result


def count_outputs(mapping, db):
    """Count link rows independently from the generated R2RML structure."""
    def table(tm):
        logical = mapping.value(tm, rr.logicalTable)
        return ex._ident(str(mapping.value(logical, rr.tableName)))

    counts = {}
    for (tm, predicate), pom in links(mapping).items():
        obj = mapping.value(pom, rr.objectMap)
        tpl = mapping.value(obj, rr.template)
        if tpl is not None:
            col, = ex._template_columns(str(tpl))
            sql = f"SELECT COUNT(*) FROM {table(tm)} WHERE {ex._ident(col)} IS NOT NULL"
        else:
            jc = mapping.value(obj, rr.joinCondition)
            parent = mapping.value(obj, rr.parentTriplesMap)
            child_key = ex._ident(str(mapping.value(jc, rr.child)))
            parent_key = ex._ident(str(mapping.value(jc, rr.parent)))
            sql = (f"SELECT COUNT(*) FROM {table(tm)} s JOIN {table(parent)} t "
                   f"ON s.{child_key} = t.{parent_key}")
        counts[tm, predicate] = db.execute(sql).fetchone()[0]
    return counts


full_total, restricted_total = Counter(), Counter()
bundles = sorted((repo / "bundles/bird-mini-dev-sqlite").glob("*/graph/context.ttl"))
assert len(bundles) == 11
print("Additional SPARQL pattern in both link queries:", pattern)
for file in bundles:
    folder = file.parent.parent
    name = folder.name.replace("-", "_")
    dbfile = snapshots / name / (name + ".sqlite")
    graph = ex.bundle_graph(folder)
    with dbfile.open("rb") as f:
        digest = hashlib.file_digest(f, "sha256").hexdigest()
    assert digest in {str(x) for x in graph.objects(None, k.snapshotSha256)}, name
    base = f"https://example.org/{folder.name}/"
    default = ex.mapping(folder, base)
    with patch.object(ex, "TEMPLATE_LINKS", restrict(ex.TEMPLATE_LINKS)), \
         patch.object(ex, "JOIN_LINKS", restrict(ex.JOIN_LINKS)):
        declared = ex.mapping(folder, base)
    full_total.update(ex.summary(default))
    restricted_total.update(ex.summary(declared))
    db = sqlite3.connect(dbfile.resolve().as_uri() + "?mode=ro&immutable=1", uri=True)
    full = count_outputs(default, db)
    subset = count_outputs(declared, db)
    db.close()
    assert subset.items() <= full.items()
    full_total["linkRows"] += sum(full.values())
    restricted_total["linkRows"] += sum(subset.values())

    # Confirm that dropping precisely the excluded predicate-object maps
    # gives an RDF graph isomorphic to the filtered export.
    by_predicate = links(default)
    for tm, predicate in sorted(full.keys() - subset.keys()):
        relationship = graph.value(predicate, rdf.RDFS.isDefinedBy)
        claim, = graph.subjects(k.about, relationship)
        assert str(graph.value(claim, k.lifecycle)) == "candidate"
        assert str(graph.value(claim, k.evidenceBasis)) == "observed"
        print(relationship, full[tm, predicate])
        pom = by_predicate[tm, predicate]
        obj = default.value(pom, rr.objectMap)
        join = default.value(obj, rr.joinCondition)
        if join is not None:
            default.remove((join, None, None))
        default.remove((obj, None, None))
        default.remove((pom, None, None))
        default.remove((tm, rr.predicateObjectMap, pom))
    assert isomorphic(default, declared), name
print("Default:", dict(full_total))
print("Declared:", dict(restricted_total))
print("Difference:", dict(full_total - restricted_total))
assert full_total["linkRows"] == 5644409
assert restricted_total["linkRows"] == 5583991
