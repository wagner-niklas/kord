"""Every controlled value of the shapes and of the published Mini-Dev SQLite graphs has a SKOS concept."""
import unittest
from pathlib import Path

import rdflib
from rdflib.collection import Collection
from rdflib.namespace import RDF, SH, SKOS

ROOT = Path(__file__).resolve().parents[2]
PROFILES = ROOT / "bundles" / "profiles"
KORD = rdflib.Namespace("https://w3id.org/kord/vocab/")
DCT = rdflib.Namespace("http://purl.org/dc/terms/")
FIELDS = ("evidenceBasis", "extractionMethod", "quoteIntegrity", "dataCrossCheck", "supportState",
          "lifecycle", "candidateSource", "checkResult", "executionState")


class StatusConceptsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        g = rdflib.Graph().parse(PROFILES / "kord-status.ttl")
        cls.notations = {}
        for scheme in g.subjects(RDF.type, SKOS.ConceptScheme):
            field = g.value(scheme, DCT.subject)
            cls.notations[field] = [str(g.value(c, SKOS.notation)) for c in g.subjects(SKOS.inScheme, scheme)]

    def test_one_concept_per_shape_value(self):
        shapes = rdflib.Graph().parse(PROFILES / "kord" / "shapes.ttl")
        allowed = {}
        for ps in shapes.subjects(SH["in"], None):
            allowed.setdefault(shapes.value(ps, SH.path), set()).update(
                str(v) for v in Collection(shapes, shapes.value(ps, SH["in"])))
        for field in FIELDS:
            values = self.notations[KORD[field]]
            self.assertEqual(len(values), len(set(values)), field)
            self.assertEqual(set(values), allowed[KORD[field]], field)

    def test_published_values_resolve(self):
        for graph in sorted((ROOT / "bundles" / "bird-mini-dev-sqlite").glob("*/graph/context.ttl")):
            g = rdflib.Graph().parse(graph)
            for field in FIELDS:
                for value in set(g.objects(None, KORD[field])):
                    self.assertIn(str(value), self.notations[KORD[field]], f"{graph.parent.parent.name} {field}")


if __name__ == "__main__":
    unittest.main()
