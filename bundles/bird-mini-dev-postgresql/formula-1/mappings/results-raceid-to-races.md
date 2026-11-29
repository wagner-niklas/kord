---
type: relationship
title: results.raceid → races.raceid
description: Rows of results refer to rows of races, the race for which the result is recorded; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/formula-1/
'@id': mappings/results-raceid-to-races
'@type': Relationship
isPartOf: ./
page: mappings/results-raceid-to-races.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/results
referencedTable: tables/races
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/results#col-raceid
  rightColumn: tables/races#col-raceid
profile:
  '@id': mappings/results-raceid-to-races#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 23179
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 948
  matchedSourceRowCount: 23179
  matchedDistinctKeyCount: 948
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
  '@id': mappings/results-raceid-to-races#predicate
  '@type': ObjectProperty
  label: race
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/results-raceid-to-races#inverse
    '@type': ObjectProperty
    label: results
    namingBasis: concept-binding
  subjectConcept: concepts/race-result
  objectConcept: concepts/race
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/results-raceid-to-races
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/results-raceid-to-races#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/results-raceid-to-races
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/results-raceid-to-races#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/results-raceid-to-races#membership
  '@type': Claim
  statement: results rows refer to races rows through results.raceid = races.raceid.
  about: mappings/results-raceid-to-races
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#results]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship results.raceid → races.raceid

results rows refer to races rows through results.raceid = races.raceid.

Predicate *race* (`results` → `races`), inverse *results* (`races` → `results`); named in the concept [race](../concepts/race.md). Measured: each `results` row has exactly one race; 948 of 954 `races` keys have results, 24.5 on average.

Meaning: for a `results` row, the referenced `races` row is the race for which the result is recorded, as the concept [race](../concepts/race.md) (candidate) states for `results.raceid`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `results` row refers to 0 or 1 `races` row; each `races` row is referred to by any number of `results` rows.

## What the data shows

- `results` has 23179 rows; all have a value in `raceid`.
- 23179 of the 23179 rows with a value match a row in `races`; none is unmatched.
- `raceid` is unique in `races` (954 rows, 954 distinct values): the join returns at most one `races` row for each `results` row.
- The rows of `results` use 948 of these 954 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
