---
type: relationship
title: superhero.race_id → race.id
description: Rows of superhero refer to rows of race, the race of the superhero; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/superhero/
'@id': mappings/superhero-race-id-to-race
'@type': Relationship
isPartOf: ./
page: mappings/superhero-race-id-to-race.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/superhero
referencedTable: tables/race
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/superhero#col-race-id
  rightColumn: tables/race#col-id
profile:
  '@id': mappings/superhero-race-id-to-race#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 750
  nullKeyRowCount: 4
  sourceDistinctKeyCount: 61
  matchedSourceRowCount: 746
  matchedDistinctKeyCount: 61
  orphanRowCount: 0
  targetRowCount: 61
  targetDistinctKeyCount: 61
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/superhero-race-id-to-race#predicate
  '@type': ObjectProperty
  label: race
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/superhero-race-id-to-race#inverse
    '@type': ObjectProperty
    label: superheroes
    namingBasis: concept-binding
  subjectConcept: concepts/superhero
  objectConcept: concepts/race
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/superhero-race-id-to-race
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/superhero-race-id-to-race#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
  violation: [required-source-key-is-null]
- '@type': LookupAssessment
  binding: mappings/superhero-race-id-to-race
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/superhero-race-id-to-race#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
claim:
- '@id': mappings/superhero-race-id-to-race#membership
  '@type': Claim
  statement: superhero rows refer to race rows through superhero.race_id = race.id.
  about: mappings/superhero-race-id-to-race
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#superhero]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship superhero.race_id → race.id

superhero rows refer to race rows through superhero.race_id = race.id.

Predicate *race* (`superhero` → `race`), inverse *superheroes* (`race` → `superhero`); named in the concept [race](../concepts/race.md). Measured: each `superhero` row has at most one race; 61 of 61 `race` keys have superheroes, 12.2 on average.

Meaning: for a `superhero` row, the referenced `race` row is the race of the superhero, as the concept [race](../concepts/race.md) (candidate) states for `superhero.race_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `superhero` row refers to 0 or 1 `race` row; each `race` row is referred to by any number of `superhero` rows.

## What the data shows

- `superhero` has 750 rows; 4 with NULL in `race_id` match nothing.
- 746 of the 746 rows with a value match a row in `race`; none is unmatched.
- `id` is unique in `race` (61 rows, 61 distinct values): the join returns at most one `race` row for each `superhero` row.
- The rows of `superhero` use 61 of these 61 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): some referring rows have no key (NULL) (`required-source-key-is-null`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
