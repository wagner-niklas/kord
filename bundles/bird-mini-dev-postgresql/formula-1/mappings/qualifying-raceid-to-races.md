---
type: relationship
title: qualifying.raceid → races.raceid
description: Rows of qualifying refer to rows of races, the race for which the qualifying result is recorded; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/formula-1/
'@id': mappings/qualifying-raceid-to-races
'@type': Relationship
isPartOf: ./
page: mappings/qualifying-raceid-to-races.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/qualifying
referencedTable: tables/races
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/qualifying#col-raceid
  rightColumn: tables/races#col-raceid
profile:
  '@id': mappings/qualifying-raceid-to-races#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 6967
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 319
  matchedSourceRowCount: 6967
  matchedDistinctKeyCount: 319
  orphanRowCount: 0
  targetRowCount: 954
  targetDistinctKeyCount: 954
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/qualifying-raceid-to-races#predicate
  '@type': ObjectProperty
  label: race
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/qualifying-raceid-to-races#inverse
    '@type': ObjectProperty
    label: qualifying entries
    namingBasis: concept-binding
  subjectConcept: concepts/qualifying-result
  objectConcept: concepts/race
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/qualifying-raceid-to-races
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/qualifying-raceid-to-races#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/qualifying-raceid-to-races
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/qualifying-raceid-to-races#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/qualifying-raceid-to-races#membership
  '@type': Claim
  statement: qualifying rows refer to races rows through qualifying.raceid = races.raceid.
  about: mappings/qualifying-raceid-to-races
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#qualifying]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship qualifying.raceid → races.raceid

qualifying rows refer to races rows through qualifying.raceid = races.raceid.

Predicate *race* (`qualifying` → `races`), inverse *qualifying entries* (`races` → `qualifying`); named in the concept [race](../concepts/race.md). Measured: each `qualifying` row has exactly one race; 319 of 954 `races` keys have qualifying entries, 21.8 on average.

Meaning: for a `qualifying` row, the referenced `races` row is the race for which the qualifying result is recorded, as the concept [race](../concepts/race.md) (candidate) states for `qualifying.raceid`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `qualifying` row refers to 0 or 1 `races` row; each `races` row is referred to by any number of `qualifying` rows.

## What the data shows

- `qualifying` has 6967 rows; all have a value in `raceid`.
- 6967 of the 6967 rows with a value match a row in `races`; none is unmatched.
- `raceid` is unique in `races` (954 rows, 954 distinct values): the join returns at most one `races` row for each `qualifying` row.
- The rows of `qualifying` use 319 of these 954 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
