"""R2RML generation from a small bundle graph: orphan counts choose between template and join."""
import sqlite3
import tempfile
import unittest
from pathlib import Path

import rdflib

from evaluation.r2rml_export import RR, counterfactual_dangling, execute, mapping, summary

B = "https://w3id.org/kord/bundle/test/shop/"
CONTEXT = f"""@prefix k: <https://w3id.org/kord/vocab/> . @prefix csvw: <http://www.w3.org/ns/csvw#> .
@prefix dct: <http://purl.org/dc/terms/> .
<{B}tables/customer> a csvw:Table ; dct:title "customer" .
<{B}tables/customer#col-id> k:belongsToTable <{B}tables/customer> ; csvw:name "id" ; k:primaryKeyPosition 1 .
<{B}tables/customer#col-name> k:belongsToTable <{B}tables/customer> ; csvw:name "name" .
<{B}tables/orders> a csvw:Table ; dct:title "orders" .
<{B}tables/orders#col-id> k:belongsToTable <{B}tables/orders> ; csvw:name "order id" ; k:primaryKeyPosition 1 .
<{B}tables/orders#col-buyer> k:belongsToTable <{B}tables/orders> ; csvw:name "buyer" .
<{B}tables/orders#col-payer> k:belongsToTable <{B}tables/orders> ; csvw:name "payer" .
<{B}mappings/buyer> a k:Relationship ; k:sourceTable <{B}tables/orders> ; k:referencedTable <{B}tables/customer> ;
  k:profile [ k:orphanRowCount 0 ] ;
  k:columnPairs [ k:position 1 ; k:leftColumn <{B}tables/orders#col-buyer> ; k:rightColumn <{B}tables/customer#col-id> ] .
<{B}mappings/payer> a k:Relationship ; k:sourceTable <{B}tables/orders> ; k:referencedTable <{B}tables/customer> ;
  k:profile [ k:orphanRowCount 1 ] ;
  k:columnPairs [ k:position 1 ; k:leftColumn <{B}tables/orders#col-payer> ; k:rightColumn <{B}tables/customer#col-id> ] .
"""
MODEL = f"""@prefix owl: <http://www.w3.org/2002/07/owl#> . @prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix : <{B}conceptual-model#> .
:Customer a owl:Class ; rdfs:isDefinedBy <{B}tables/customer> .
:Order a owl:Class ; rdfs:isDefinedBy <{B}tables/orders> .
:name a owl:DatatypeProperty ; rdfs:domain :Customer ; rdfs:isDefinedBy <{B}tables/customer#col-name> .
:buyer a owl:ObjectProperty ; rdfs:domain :Order ; rdfs:range :Customer ; rdfs:isDefinedBy <{B}mappings/buyer> .
:payer a owl:ObjectProperty ; rdfs:domain :Order ; rdfs:range :Customer ; rdfs:isDefinedBy <{B}mappings/payer> .
:buyerOf a owl:ObjectProperty ; rdfs:domain :Customer ; owl:inverseOf :buyer ; rdfs:isDefinedBy <{B}mappings/buyer> .
"""


class R2rmlExportTest(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        root = Path(self.dir.name)
        self.bundle = root / "shop"
        (self.bundle / "graph").mkdir(parents=True)
        (self.bundle / "graph" / "context.ttl").write_text(CONTEXT)
        (self.bundle / "graph" / "conceptual-model.ttl").write_text(MODEL)
        self.conn = sqlite3.connect(root / "shop.sqlite")
        self.conn.executescript("""
            CREATE TABLE customer (id INTEGER PRIMARY KEY, name TEXT);
            CREATE TABLE orders ("order id" INTEGER PRIMARY KEY, buyer INTEGER, payer INTEGER);
            INSERT INTO customer VALUES (1, 'Ada'), (2, 'Grace');
            INSERT INTO orders VALUES (10, 1, 1), (11, 2, 9), (12, NULL, 2);""")

    def tearDown(self):
        self.conn.close()
        self.dir.cleanup()

    def test_orphans_choose_join_and_no_link_dangles(self):
        m = mapping(self.bundle, "https://example.org/shop/")
        self.assertEqual(summary(m), {"triplesMaps": 2, "columnMaps": 1, "templateLinkMaps": 1, "joinLinkMaps": 1})
        templates = {str(t) for t in m.objects(None, RR.template)}
        self.assertIn('https://example.org/shop/customer/{"buyer"}', templates)
        self.assertIn('https://example.org/shop/orders/{"order id"}', templates)
        r = execute(m, self.conn)
        # buyer: two non-null values as templates; payer: the orphan 9 drops out of the join
        self.assertEqual((r["templateLinks"], r["joinLinks"], r["danglingLinks"]), (2, 2, 0))
        self.assertEqual(counterfactual_dangling(self.bundle, self.conn), 1)


if __name__ == "__main__":
    unittest.main()
