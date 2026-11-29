---
type: relationship
title: central_superstore (Customer ID, region) → people (Customer ID, region)
description: Rows of central_superstore refer to rows of people; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/superstore/
'@id': mappings/central-superstore-customer-id-region-to-people
'@type': Relationship
isPartOf: ./
page: mappings/central-superstore-customer-id-region-to-people.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/central-superstore
referencedTable: tables/people
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/central-superstore#col-customer-id
  rightColumn: tables/people#col-customer-id
- '@type': ColumnPair
  position: 2
  leftColumn: tables/central-superstore#col-region
  rightColumn: tables/people#col-region
profile:
  '@id': mappings/central-superstore-customer-id-region-to-people#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  sqlQuery: "SELECT\n (SELECT COUNT(*) FROM \"central_superstore\" s) AS sourceRowCount,\n (SELECT COUNT(*) FROM \"central_superstore\" s WHERE s.\"Customer ID\" IS NULL OR s.\"region\" IS NULL) AS nullKeyRowCount,\n (SELECT COUNT(*) FROM (SELECT DISTINCT \"Customer ID\", \"region\" FROM \"central_superstore\" s WHERE s.\"Customer ID\" IS NOT NULL AND s.\"region\" IS NOT NULL) AS kord_derived) AS sourceDistinctKeyCount,\n (SELECT COUNT(*) FROM \"central_superstore\" s WHERE s.\"Customer ID\" IS NOT NULL AND s.\"region\" IS NOT NULL AND EXISTS (SELECT 1 FROM \"people\" t WHERE t.\"Customer ID\" = s.\"Customer ID\" AND t.\"region\" = s.\"region\")) AS matchedSourceRowCount,\n (SELECT COUNT(*) FROM (SELECT DISTINCT \"Customer ID\", \"region\" FROM \"central_superstore\" s WHERE s.\"Customer ID\" IS NOT NULL AND s.\"region\" IS NOT NULL AND EXISTS (SELECT 1 FROM \"people\" t WHERE t.\"Customer ID\" = s.\"Customer ID\" AND t.\"region\" = s.\"region\")) AS kord_derived) AS matchedDistinctKeyCount,\n (SELECT COUNT(*) FROM \"central_superstore\" s WHERE s.\"Customer ID\" IS NOT NULL AND s.\"region\" IS NOT NULL) - (SELECT COUNT(*) FROM \"central_superstore\" s WHERE s.\"Customer ID\" IS NOT NULL AND s.\"region\" IS NOT NULL AND EXISTS (SELECT 1 FROM \"people\" t WHERE t.\"Customer ID\" = s.\"Customer ID\" AND t.\"region\" = s.\"region\"))\n   AS orphanRowCount,\n (SELECT COUNT(*) FROM \"people\") AS targetRowCount,\n (SELECT COUNT(*) FROM (SELECT DISTINCT \"Customer ID\", \"region\" FROM \"people\" WHERE \"Customer ID\" IS NOT NULL AND \"region\" IS NOT NULL) AS kord_derived) AS targetDistinctKeyCount,\n (SELECT COUNT(*) FROM \"people\" WHERE \"Customer ID\" IS NULL OR \"region\" IS NULL) AS targetNullKeyRowCount"
  sourceRowCount: 4646
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 629
  matchedSourceRowCount: 4646
  matchedDistinctKeyCount: 629
  orphanRowCount: 0
  targetRowCount: 2501
  targetDistinctKeyCount: 2501
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/central-superstore-customer-id-region-to-people#predicate
  '@type': ObjectProperty
  label: people
  namingBasis: column-name
  inverseOf:
    '@id': mappings/central-superstore-customer-id-region-to-people#inverse
    '@type': ObjectProperty
    label: central superstore
    namingBasis: column-name
  subjectConcept: concepts/order-line
  objectConcept: concepts/customer
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/central-superstore-customer-id-region-to-people
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/central-superstore-customer-id-region-to-people#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/central-superstore-customer-id-region-to-people
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/central-superstore-customer-id-region-to-people#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/central-superstore-customer-id-region-to-people#membership
  '@type': Claim
  statement: central_superstore rows refer to people rows through central_superstore.Customer ID = people.Customer ID, central_superstore.region = people.region.
  about: mappings/central-superstore-customer-id-region-to-people
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#central-superstore]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship central_superstore (Customer ID, region) → people (Customer ID, region)

central_superstore rows refer to people rows through central_superstore.Customer ID = people.Customer ID, central_superstore.region = people.region.

Predicate *people* (`central_superstore` → `people`), inverse *central superstore* (`people` → `central_superstore`); named from the column, not by a concept. Measured: each `central_superstore` row has exactly one people; 629 of 2501 `people` keys have central superstore, 7.4 on average.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `central_superstore` row refers to 0 or 1 `people` row; each `people` row is referred to by any number of `central_superstore` rows.

## What the data shows

- `central_superstore` has 4646 rows; all have a value in the combination (`Customer ID`, `region`).
- 4646 of the 4646 rows with a value match a row in `people`; none is unmatched.
- The combination (`Customer ID`, `region`) is unique in `people` (2501 rows, 2501 distinct values): the join returns at most one `people` row for each `central_superstore` row.
- The rows of `central_superstore` use 629 of these 2501 values.

Measured with this query; the counts are in the page header under `profile`.

```sql
SELECT
 (SELECT COUNT(*) FROM "central_superstore" s) AS sourceRowCount,
 (SELECT COUNT(*) FROM "central_superstore" s WHERE s."Customer ID" IS NULL OR s."region" IS NULL) AS nullKeyRowCount,
 (SELECT COUNT(*) FROM (SELECT DISTINCT "Customer ID", "region" FROM "central_superstore" s WHERE s."Customer ID" IS NOT NULL AND s."region" IS NOT NULL) AS kord_derived) AS sourceDistinctKeyCount,
 (SELECT COUNT(*) FROM "central_superstore" s WHERE s."Customer ID" IS NOT NULL AND s."region" IS NOT NULL AND EXISTS (SELECT 1 FROM "people" t WHERE t."Customer ID" = s."Customer ID" AND t."region" = s."region")) AS matchedSourceRowCount,
 (SELECT COUNT(*) FROM (SELECT DISTINCT "Customer ID", "region" FROM "central_superstore" s WHERE s."Customer ID" IS NOT NULL AND s."region" IS NOT NULL AND EXISTS (SELECT 1 FROM "people" t WHERE t."Customer ID" = s."Customer ID" AND t."region" = s."region")) AS kord_derived) AS matchedDistinctKeyCount,
 (SELECT COUNT(*) FROM "central_superstore" s WHERE s."Customer ID" IS NOT NULL AND s."region" IS NOT NULL) - (SELECT COUNT(*) FROM "central_superstore" s WHERE s."Customer ID" IS NOT NULL AND s."region" IS NOT NULL AND EXISTS (SELECT 1 FROM "people" t WHERE t."Customer ID" = s."Customer ID" AND t."region" = s."region"))
   AS orphanRowCount,
 (SELECT COUNT(*) FROM "people") AS targetRowCount,
 (SELECT COUNT(*) FROM (SELECT DISTINCT "Customer ID", "region" FROM "people" WHERE "Customer ID" IS NOT NULL AND "region" IS NOT NULL) AS kord_derived) AS targetDistinctKeyCount,
 (SELECT COUNT(*) FROM "people" WHERE "Customer ID" IS NULL OR "region" IS NULL) AS targetNullKeyRowCount
```

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
