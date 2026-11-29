---
type: relationship
title: region_sales.region_id → region.id
description: Rows of region_sales refer to rows of region, the region in which sales are recorded; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/video-games/
'@id': mappings/region-sales-region-id-to-region
'@type': Relationship
isPartOf: ./
page: mappings/region-sales-region-id-to-region.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/region-sales
referencedTable: tables/region
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/region-sales#col-region-id
  rightColumn: tables/region#col-id
profile:
  '@id': mappings/region-sales-region-id-to-region#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 65320
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 4
  matchedSourceRowCount: 65320
  matchedDistinctKeyCount: 4
  orphanRowCount: 0
  targetRowCount: 4
  targetDistinctKeyCount: 4
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/region-sales-region-id-to-region#predicate
  '@type': ObjectProperty
  label: region
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/region-sales-region-id-to-region#inverse
    '@type': ObjectProperty
    label: region sales
    namingBasis: concept-binding
  subjectConcept: concepts/regional-game-platform-sales
  objectConcept: concepts/region
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/region-sales-region-id-to-region
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/region-sales-region-id-to-region#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/region-sales-region-id-to-region
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/region-sales-region-id-to-region#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/region-sales-region-id-to-region#membership
  '@type': Claim
  statement: region_sales rows refer to region rows through region_sales.region_id = region.id.
  about: mappings/region-sales-region-id-to-region
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#region-sales]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship region_sales.region_id → region.id

region_sales rows refer to region rows through region_sales.region_id = region.id.

Predicate *region* (`region_sales` → `region`), inverse *region sales* (`region` → `region_sales`); named in the concept [region](../concepts/region.md). Measured: each `region_sales` row has exactly one region; 4 of 4 `region` keys have region sales, 16330.0 on average.

Meaning: for a `region_sales` row, the referenced `region` row is the region in which sales are recorded, as the concept [region](../concepts/region.md) (candidate) states for `region_sales.region_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `region_sales` row refers to 0 or 1 `region` row; each `region` row is referred to by any number of `region_sales` rows.

## What the data shows

- `region_sales` has 65320 rows; all have a value in `region_id`.
- 65320 of the 65320 rows with a value match a row in `region`; none is unmatched.
- `id` is unique in `region` (4 rows, 4 distinct values): the join returns at most one `region` row for each `region_sales` row.
- The rows of `region_sales` use 4 of these 4 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
