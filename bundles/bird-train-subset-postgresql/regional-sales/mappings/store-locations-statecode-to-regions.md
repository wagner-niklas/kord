---
type: relationship
title: store locations.statecode → regions.statecode
description: Rows of store locations refer to rows of regions, the state where the store is located; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/regional-sales/
'@id': mappings/store-locations-statecode-to-regions
'@type': Relationship
isPartOf: ./
page: mappings/store-locations-statecode-to-regions.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/store-locations
referencedTable: tables/regions
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/store-locations#col-statecode
  rightColumn: tables/regions#col-statecode
profile:
  '@id': mappings/store-locations-statecode-to-regions#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 367
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 45
  matchedSourceRowCount: 367
  matchedDistinctKeyCount: 45
  orphanRowCount: 0
  targetRowCount: 48
  targetDistinctKeyCount: 48
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/store-locations-statecode-to-regions#predicate
  '@type': ObjectProperty
  label: state
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/store-locations-statecode-to-regions#inverse
    '@type': ObjectProperty
    label: store locations
    namingBasis: concept-binding
  subjectConcept: concepts/store-location
  objectConcept: concepts/state
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/store-locations-statecode-to-regions
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/store-locations-statecode-to-regions#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/store-locations-statecode-to-regions
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/store-locations-statecode-to-regions#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/store-locations-statecode-to-regions#membership
  '@type': Claim
  statement: store locations rows refer to regions rows through store locations.statecode = regions.statecode.
  about: mappings/store-locations-statecode-to-regions
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#store-locations]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship store locations.statecode → regions.statecode

store locations rows refer to regions rows through store locations.statecode = regions.statecode.

Predicate *state* (`store locations` → `regions`), inverse *store locations* (`regions` → `store locations`); named in the concept [state](../concepts/state.md). Measured: each `store locations` row has exactly one state; 45 of 48 `regions` keys have store locations, 8.2 on average.

Meaning: for a `store locations` row, the referenced `regions` row is the state where the store is located, as the concept [state](../concepts/state.md) (candidate) states for `store locations.statecode`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `store locations` row refers to 0 or 1 `regions` row; each `regions` row is referred to by any number of `store locations` rows.

## What the data shows

- `store locations` has 367 rows; all have a value in `statecode`.
- 367 of the 367 rows with a value match a row in `regions`; none is unmatched.
- `statecode` is unique in `regions` (48 rows, 48 distinct values): the join returns at most one `regions` row for each `store locations` row.
- The rows of `store locations` use 45 of these 48 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
