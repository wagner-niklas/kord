---
type: relationship
title: Sales Orders._SalesTeamID → Sales Team.SalesTeamID
description: Rows of Sales Orders refer to rows of Sales Team, the sales team associated with the order; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-mysql/regional-sales/
'@id': mappings/sales-orders-salesteamid-to-sales-team
'@type': Relationship
isPartOf: ./
page: mappings/sales-orders-salesteamid-to-sales-team.md
generated: {'@id': activities/build-bird-train-subset-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/sales-orders
referencedTable: tables/sales-team
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/sales-orders#col-salesteamid
  rightColumn: tables/sales-team#col-salesteamid
profile:
  '@id': mappings/sales-orders-salesteamid-to-sales-team#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-mysql
  sourceRowCount: 7991
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 28
  matchedSourceRowCount: 7991
  matchedDistinctKeyCount: 28
  orphanRowCount: 0
  targetRowCount: 28
  targetDistinctKeyCount: 28
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/sales-orders-salesteamid-to-sales-team#predicate
  '@type': ObjectProperty
  label: sales team
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/sales-orders-salesteamid-to-sales-team#inverse
    '@type': ObjectProperty
    label: orders
    namingBasis: concept-binding
  subjectConcept: concepts/sales-order
  objectConcept: concepts/sales-team
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/sales-orders-salesteamid-to-sales-team
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/sales-orders-salesteamid-to-sales-team#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/sales-orders-salesteamid-to-sales-team
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/sales-orders-salesteamid-to-sales-team#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/sales-orders-salesteamid-to-sales-team#membership
  '@type': Claim
  statement: Sales Orders rows refer to Sales Team rows through Sales Orders._SalesTeamID = Sales Team.SalesTeamID.
  about: mappings/sales-orders-salesteamid-to-sales-team
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#sales-orders]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship Sales Orders._SalesTeamID → Sales Team.SalesTeamID

Sales Orders rows refer to Sales Team rows through Sales Orders._SalesTeamID = Sales Team.SalesTeamID.

Predicate *sales team* (`Sales Orders` → `Sales Team`), inverse *orders* (`Sales Team` → `Sales Orders`); named in the concept [sales team](../concepts/sales-team.md). Measured: each `Sales Orders` row has exactly one sales team; 28 of 28 `Sales Team` keys have orders, 285.4 on average.

Meaning: for a `Sales Orders` row, the referenced `Sales Team` row is the sales team associated with the order, as the concept [sales team](../concepts/sales-team.md) (candidate) states for `Sales Orders._SalesTeamID`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `Sales Orders` row refers to 0 or 1 `Sales Team` row; each `Sales Team` row is referred to by any number of `Sales Orders` rows.

## What the data shows

- `Sales Orders` has 7991 rows; all have a value in `_SalesTeamID`.
- 7991 of the 7991 rows with a value match a row in `Sales Team`; none is unmatched.
- `SalesTeamID` is unique in `Sales Team` (28 rows, 28 distinct values): the join returns at most one `Sales Team` row for each `Sales Orders` row.
- The rows of `Sales Orders` use 28 of these 28 values.

Measured on the full tables with the query template `kordp:join-coverage-mysql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
