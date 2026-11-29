---
type: relationship
title: west_superstore (Customer ID, Region) → people (Customer ID, Region)
description: Rows of west_superstore refer to rows of people; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-mysql/superstore/
'@id': mappings/west-superstore-customer-id-region-to-people
'@type': Relationship
isPartOf: ./
page: mappings/west-superstore-customer-id-region-to-people.md
generated: {'@id': activities/build-bird-train-subset-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/west-superstore
referencedTable: tables/people
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/west-superstore#col-customer-id
  rightColumn: tables/people#col-customer-id
- '@type': ColumnPair
  position: 2
  leftColumn: tables/west-superstore#col-region
  rightColumn: tables/people#col-region
profile:
  '@id': mappings/west-superstore-customer-id-region-to-people#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  sqlQuery: "SELECT\n (SELECT COUNT(*) FROM `west_superstore` s) AS sourceRowCount,\n (SELECT COUNT(*) FROM `west_superstore` s WHERE s.`Customer ID` IS NULL OR s.`Region` IS NULL) AS nullKeyRowCount,\n (SELECT COUNT(*) FROM (SELECT DISTINCT `Customer ID`, `Region` FROM `west_superstore` s WHERE s.`Customer ID` IS NOT NULL AND s.`Region` IS NOT NULL) AS kord_derived) AS sourceDistinctKeyCount,\n (SELECT COUNT(*) FROM `west_superstore` s WHERE s.`Customer ID` IS NOT NULL AND s.`Region` IS NOT NULL AND EXISTS (SELECT 1 FROM `people` t WHERE t.`Customer ID` = s.`Customer ID` AND t.`Region` = s.`Region`)) AS matchedSourceRowCount,\n (SELECT COUNT(*) FROM (SELECT DISTINCT `Customer ID`, `Region` FROM `west_superstore` s WHERE s.`Customer ID` IS NOT NULL AND s.`Region` IS NOT NULL AND EXISTS (SELECT 1 FROM `people` t WHERE t.`Customer ID` = s.`Customer ID` AND t.`Region` = s.`Region`)) AS kord_derived) AS matchedDistinctKeyCount,\n (SELECT COUNT(*) FROM `west_superstore` s WHERE s.`Customer ID` IS NOT NULL AND s.`Region` IS NOT NULL) - (SELECT COUNT(*) FROM `west_superstore` s WHERE s.`Customer ID` IS NOT NULL AND s.`Region` IS NOT NULL AND EXISTS (SELECT 1 FROM `people` t WHERE t.`Customer ID` = s.`Customer ID` AND t.`Region` = s.`Region`))\n   AS orphanRowCount,\n (SELECT COUNT(*) FROM `people`) AS targetRowCount,\n (SELECT COUNT(*) FROM (SELECT DISTINCT `Customer ID`, `Region` FROM `people` WHERE `Customer ID` IS NOT NULL AND `Region` IS NOT NULL) AS kord_derived) AS targetDistinctKeyCount,\n (SELECT COUNT(*) FROM `people` WHERE `Customer ID` IS NULL OR `Region` IS NULL) AS targetNullKeyRowCount"
  sourceRowCount: 6406
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 686
  matchedSourceRowCount: 6406
  matchedDistinctKeyCount: 686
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
  '@id': mappings/west-superstore-customer-id-region-to-people#predicate
  '@type': ObjectProperty
  label: people
  namingBasis: column-name
  inverseOf:
    '@id': mappings/west-superstore-customer-id-region-to-people#inverse
    '@type': ObjectProperty
    label: west superstore
    namingBasis: column-name
  subjectConcept: concepts/order-line
  objectConcept: concepts/customer
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/west-superstore-customer-id-region-to-people
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/west-superstore-customer-id-region-to-people#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/west-superstore-customer-id-region-to-people
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/west-superstore-customer-id-region-to-people#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/west-superstore-customer-id-region-to-people#membership
  '@type': Claim
  statement: west_superstore rows refer to people rows through west_superstore.Customer ID = people.Customer ID, west_superstore.Region = people.Region.
  about: mappings/west-superstore-customer-id-region-to-people
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#west-superstore]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship west_superstore (Customer ID, Region) → people (Customer ID, Region)

west_superstore rows refer to people rows through west_superstore.Customer ID = people.Customer ID, west_superstore.Region = people.Region.

Predicate *people* (`west_superstore` → `people`), inverse *west superstore* (`people` → `west_superstore`); named from the column, not by a concept. Measured: each `west_superstore` row has exactly one people; 686 of 2501 `people` keys have west superstore, 9.3 on average.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `west_superstore` row refers to 0 or 1 `people` row; each `people` row is referred to by any number of `west_superstore` rows.

## What the data shows

- `west_superstore` has 6406 rows; all have a value in the combination (`Customer ID`, `Region`).
- 6406 of the 6406 rows with a value match a row in `people`; none is unmatched.
- The combination (`Customer ID`, `Region`) is unique in `people` (2501 rows, 2501 distinct values): the join returns at most one `people` row for each `west_superstore` row.
- The rows of `west_superstore` use 686 of these 2501 values.

Measured with this query; the counts are in the page header under `profile`.

```sql
SELECT
 (SELECT COUNT(*) FROM `west_superstore` s) AS sourceRowCount,
 (SELECT COUNT(*) FROM `west_superstore` s WHERE s.`Customer ID` IS NULL OR s.`Region` IS NULL) AS nullKeyRowCount,
 (SELECT COUNT(*) FROM (SELECT DISTINCT `Customer ID`, `Region` FROM `west_superstore` s WHERE s.`Customer ID` IS NOT NULL AND s.`Region` IS NOT NULL) AS kord_derived) AS sourceDistinctKeyCount,
 (SELECT COUNT(*) FROM `west_superstore` s WHERE s.`Customer ID` IS NOT NULL AND s.`Region` IS NOT NULL AND EXISTS (SELECT 1 FROM `people` t WHERE t.`Customer ID` = s.`Customer ID` AND t.`Region` = s.`Region`)) AS matchedSourceRowCount,
 (SELECT COUNT(*) FROM (SELECT DISTINCT `Customer ID`, `Region` FROM `west_superstore` s WHERE s.`Customer ID` IS NOT NULL AND s.`Region` IS NOT NULL AND EXISTS (SELECT 1 FROM `people` t WHERE t.`Customer ID` = s.`Customer ID` AND t.`Region` = s.`Region`)) AS kord_derived) AS matchedDistinctKeyCount,
 (SELECT COUNT(*) FROM `west_superstore` s WHERE s.`Customer ID` IS NOT NULL AND s.`Region` IS NOT NULL) - (SELECT COUNT(*) FROM `west_superstore` s WHERE s.`Customer ID` IS NOT NULL AND s.`Region` IS NOT NULL AND EXISTS (SELECT 1 FROM `people` t WHERE t.`Customer ID` = s.`Customer ID` AND t.`Region` = s.`Region`))
   AS orphanRowCount,
 (SELECT COUNT(*) FROM `people`) AS targetRowCount,
 (SELECT COUNT(*) FROM (SELECT DISTINCT `Customer ID`, `Region` FROM `people` WHERE `Customer ID` IS NOT NULL AND `Region` IS NOT NULL) AS kord_derived) AS targetDistinctKeyCount,
 (SELECT COUNT(*) FROM `people` WHERE `Customer ID` IS NULL OR `Region` IS NULL) AS targetNullKeyRowCount
```

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
