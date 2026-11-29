---
type: relationship
title: central_superstore (Product ID, region) → product (Product ID, region)
description: Rows of central_superstore refer to rows of product; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/superstore/
'@id': mappings/central-superstore-product-id-region-to-product
'@type': Relationship
isPartOf: ./
page: mappings/central-superstore-product-id-region-to-product.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/central-superstore
referencedTable: tables/product
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/central-superstore#col-product-id
  rightColumn: tables/product#col-product-id
- '@type': ColumnPair
  position: 2
  leftColumn: tables/central-superstore#col-region
  rightColumn: tables/product#col-region
profile:
  '@id': mappings/central-superstore-product-id-region-to-product#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  sqlQuery: "SELECT\n (SELECT COUNT(*) FROM \"central_superstore\" s) AS sourceRowCount,\n (SELECT COUNT(*) FROM \"central_superstore\" s WHERE s.\"Product ID\" IS NULL OR s.\"region\" IS NULL) AS nullKeyRowCount,\n (SELECT COUNT(*) FROM (SELECT DISTINCT \"Product ID\", \"region\" FROM \"central_superstore\" s WHERE s.\"Product ID\" IS NOT NULL AND s.\"region\" IS NOT NULL) AS kord_derived) AS sourceDistinctKeyCount,\n (SELECT COUNT(*) FROM \"central_superstore\" s WHERE s.\"Product ID\" IS NOT NULL AND s.\"region\" IS NOT NULL AND EXISTS (SELECT 1 FROM \"product\" t WHERE t.\"Product ID\" = s.\"Product ID\" AND t.\"region\" = s.\"region\")) AS matchedSourceRowCount,\n (SELECT COUNT(*) FROM (SELECT DISTINCT \"Product ID\", \"region\" FROM \"central_superstore\" s WHERE s.\"Product ID\" IS NOT NULL AND s.\"region\" IS NOT NULL AND EXISTS (SELECT 1 FROM \"product\" t WHERE t.\"Product ID\" = s.\"Product ID\" AND t.\"region\" = s.\"region\")) AS kord_derived) AS matchedDistinctKeyCount,\n (SELECT COUNT(*) FROM \"central_superstore\" s WHERE s.\"Product ID\" IS NOT NULL AND s.\"region\" IS NOT NULL) - (SELECT COUNT(*) FROM \"central_superstore\" s WHERE s.\"Product ID\" IS NOT NULL AND s.\"region\" IS NOT NULL AND EXISTS (SELECT 1 FROM \"product\" t WHERE t.\"Product ID\" = s.\"Product ID\" AND t.\"region\" = s.\"region\"))\n   AS orphanRowCount,\n (SELECT COUNT(*) FROM \"product\") AS targetRowCount,\n (SELECT COUNT(*) FROM (SELECT DISTINCT \"Product ID\", \"region\" FROM \"product\" WHERE \"Product ID\" IS NOT NULL AND \"region\" IS NOT NULL) AS kord_derived) AS targetDistinctKeyCount,\n (SELECT COUNT(*) FROM \"product\" WHERE \"Product ID\" IS NULL OR \"region\" IS NULL) AS targetNullKeyRowCount"
  sourceRowCount: 4646
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 1310
  matchedSourceRowCount: 4646
  matchedDistinctKeyCount: 1310
  orphanRowCount: 0
  targetRowCount: 5298
  targetDistinctKeyCount: 5298
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/central-superstore-product-id-region-to-product#predicate
  '@type': ObjectProperty
  label: product
  namingBasis: column-name
  inverseOf:
    '@id': mappings/central-superstore-product-id-region-to-product#inverse
    '@type': ObjectProperty
    label: central superstore
    namingBasis: column-name
  subjectConcept: concepts/order-line
  objectConcept: concepts/product
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/central-superstore-product-id-region-to-product
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/central-superstore-product-id-region-to-product#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/central-superstore-product-id-region-to-product
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/central-superstore-product-id-region-to-product#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/central-superstore-product-id-region-to-product#membership
  '@type': Claim
  statement: central_superstore rows refer to product rows through central_superstore.Product ID = product.Product ID, central_superstore.region = product.region.
  about: mappings/central-superstore-product-id-region-to-product
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#central-superstore]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship central_superstore (Product ID, region) → product (Product ID, region)

central_superstore rows refer to product rows through central_superstore.Product ID = product.Product ID, central_superstore.region = product.region.

Predicate *product* (`central_superstore` → `product`), inverse *central superstore* (`product` → `central_superstore`); named from the column, not by a concept. Measured: each `central_superstore` row has exactly one product; 1310 of 5298 `product` keys have central superstore, 3.5 on average.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `central_superstore` row refers to 0 or 1 `product` row; each `product` row is referred to by any number of `central_superstore` rows.

## What the data shows

- `central_superstore` has 4646 rows; all have a value in the combination (`Product ID`, `region`).
- 4646 of the 4646 rows with a value match a row in `product`; none is unmatched.
- The combination (`Product ID`, `region`) is unique in `product` (5298 rows, 5298 distinct values): the join returns at most one `product` row for each `central_superstore` row.
- The rows of `central_superstore` use 1310 of these 5298 values.

Measured with this query; the counts are in the page header under `profile`.

```sql
SELECT
 (SELECT COUNT(*) FROM "central_superstore" s) AS sourceRowCount,
 (SELECT COUNT(*) FROM "central_superstore" s WHERE s."Product ID" IS NULL OR s."region" IS NULL) AS nullKeyRowCount,
 (SELECT COUNT(*) FROM (SELECT DISTINCT "Product ID", "region" FROM "central_superstore" s WHERE s."Product ID" IS NOT NULL AND s."region" IS NOT NULL) AS kord_derived) AS sourceDistinctKeyCount,
 (SELECT COUNT(*) FROM "central_superstore" s WHERE s."Product ID" IS NOT NULL AND s."region" IS NOT NULL AND EXISTS (SELECT 1 FROM "product" t WHERE t."Product ID" = s."Product ID" AND t."region" = s."region")) AS matchedSourceRowCount,
 (SELECT COUNT(*) FROM (SELECT DISTINCT "Product ID", "region" FROM "central_superstore" s WHERE s."Product ID" IS NOT NULL AND s."region" IS NOT NULL AND EXISTS (SELECT 1 FROM "product" t WHERE t."Product ID" = s."Product ID" AND t."region" = s."region")) AS kord_derived) AS matchedDistinctKeyCount,
 (SELECT COUNT(*) FROM "central_superstore" s WHERE s."Product ID" IS NOT NULL AND s."region" IS NOT NULL) - (SELECT COUNT(*) FROM "central_superstore" s WHERE s."Product ID" IS NOT NULL AND s."region" IS NOT NULL AND EXISTS (SELECT 1 FROM "product" t WHERE t."Product ID" = s."Product ID" AND t."region" = s."region"))
   AS orphanRowCount,
 (SELECT COUNT(*) FROM "product") AS targetRowCount,
 (SELECT COUNT(*) FROM (SELECT DISTINCT "Product ID", "region" FROM "product" WHERE "Product ID" IS NOT NULL AND "region" IS NOT NULL) AS kord_derived) AS targetDistinctKeyCount,
 (SELECT COUNT(*) FROM "product" WHERE "Product ID" IS NULL OR "region" IS NULL) AS targetNullKeyRowCount
```

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
