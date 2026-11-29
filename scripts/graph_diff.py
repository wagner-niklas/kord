"""Phase 1 graph proof: published graph G0 vs rebuilt graph G1 per bundle, differences by predicate."""
import sys, glob, collections, warnings
warnings.filterwarnings("ignore")
import rdflib
from rdflib.compare import to_isomorphic, graph_diff
old_root, new_root = sys.argv[1], sys.argv[2]
rem, add = collections.Counter(), collections.Counter()
ex = {}
def short(p): return str(p).replace("https://w3id.org/kord/vocab/", "kord:").replace("http://www.w3.org/2004/02/skos/core#", "skos:").replace("http://purl.org/dc/terms/", "dcterms:").replace("http://www.w3.org/ns/prov#", "prov:")
for d in sorted(glob.glob(f"{old_root}/*/graph/context.ttl")):
    name = d.split("/")[-3]
    g0 = rdflib.Graph().parse(d); g1 = rdflib.Graph().parse(f"{new_root}/{name}/graph/context.ttl")
    _, only0, only1 = graph_diff(to_isomorphic(g0), to_isomorphic(g1))
    for s, p, o in only0:
        k = short(p) if not isinstance(s, rdflib.BNode) else "(bnode) " + short(p)
        rem[k] += 1; ex.setdefault(("-", k), (name, short(s)[-50:], short(o)[:70]))
    for s, p, o in only1:
        k = short(p) if not isinstance(s, rdflib.BNode) else "(bnode) " + short(p)
        add[k] += 1; ex.setdefault(("+", k), (name, short(s)[-50:], short(o)[:70]))
print("REMOVED (in published, not in rebuilt):")
for k, v in rem.most_common(): print(f"  {v:6} {k}   e.g. {ex[('-', k)]}")
print("ADDED (in rebuilt, not in published):")
for k, v in add.most_common(): print(f"  {v:6} {k}   e.g. {ex[('+', k)]}")
