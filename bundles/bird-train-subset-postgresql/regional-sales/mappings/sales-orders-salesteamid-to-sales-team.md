---
type: relationship
title: sales orders._salesteamid → sales team.salesteamid
description: Rows of sales orders refer to rows of sales team, the sales team associated with the order; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/regional-sales/
'@id': mappings/sales-orders-salesteamid-to-sales-team
'@type': Relationship
isPartOf: ./
page: mappings/sales-orders-salesteamid-to-sales-team.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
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
  profileTemplate: kordp:join-coverage-postgresql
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
  statement: sales orders rows refer to sales team rows through sales orders._salesteamid = sales team.salesteamid.
  about: mappings/sales-orders-salesteamid-to-sales-team
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#sales-orders]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship sales orders._salesteamid → sales team.salesteamid

sales orders rows refer to sales team rows through sales orders._salesteamid = sales team.salesteamid.

Predicate *sales team* (`sales orders` → `sales team`), inverse *orders* (`sales team` → `sales orders`); named in the concept [sales team](../concepts/sales-team.md). Measured: each `sales orders` row has exactly one sales team; 28 of 28 `sales team` keys have orders, 285.4 on average.

Meaning: for a `sales orders` row, the referenced `sales team` row is the sales team associated with the order, as the concept [sales team](../concepts/sales-team.md) (candidate) states for `sales orders._salesteamid`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `sales orders` row refers to 0 or 1 `sales team` row; each `sales team` row is referred to by any number of `sales orders` rows.

## What the data shows

- `sales orders` has 7991 rows; all have a value in `_salesteamid`.
- 7991 of the 7991 rows with a value match a row in `sales team`; none is unmatched.
- `salesteamid` is unique in `sales team` (28 rows, 28 distinct values): the join returns at most one `sales team` row for each `sales orders` row.
- The rows of `sales orders` use 28 of these 28 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
