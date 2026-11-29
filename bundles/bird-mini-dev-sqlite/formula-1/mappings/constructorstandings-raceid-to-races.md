---
type: relationship
title: constructorStandings.raceId → races.raceId
description: Rows of constructorStandings refer to rows of races, the race for which the constructor standing is recorded; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-sqlite/formula-1/
'@id': mappings/constructorstandings-raceid-to-races
'@type': Relationship
isPartOf: ./
page: mappings/constructorstandings-raceid-to-races.md
generated: {'@id': activities/build-bird-mini-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/constructorstandings
referencedTable: tables/races
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/constructorstandings#col-raceid
  rightColumn: tables/races#col-raceid
profile:
  '@id': mappings/constructorstandings-raceid-to-races#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-sqlite
  sourceRowCount: 11836
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 906
  matchedSourceRowCount: 11638
  matchedDistinctKeyCount: 884
  orphanRowCount: 198
  targetRowCount: 954
  targetDistinctKeyCount: 954
  targetNullKeyRowCount: 0
  counterexample: ['Example of a value without a match: 1.']
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 1
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/constructorstandings-raceid-to-races#predicate
  '@type': ObjectProperty
  label: race
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/constructorstandings-raceid-to-races#inverse
    '@type': ObjectProperty
    label: constructor standings
    namingBasis: concept-binding
  subjectConcept: concepts/constructor-standing
  objectConcept: concepts/race
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/constructorstandings-raceid-to-races
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/constructorstandings-raceid-to-races#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '0.983271'
  distinctKeyCoverage: '0.975717'
  observation: [unmatched-nonnull-source-keys]
  violation: [row-coverage-below-policy, distinct-key-coverage-below-policy]
- '@type': LookupAssessment
  binding: mappings/constructorstandings-raceid-to-races
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/constructorstandings-raceid-to-races#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '0.983271'
  distinctKeyCoverage: '0.975717'
  observation: [unmatched-nonnull-source-keys]
claim:
- '@id': mappings/constructorstandings-raceid-to-races#membership
  '@type': Claim
  statement: constructorStandings rows refer to races rows through constructorStandings.raceId = races.raceId.
  about: mappings/constructorstandings-raceid-to-races
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#constructorstandings]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship constructorStandings.raceId → races.raceId

constructorStandings rows refer to races rows through constructorStandings.raceId = races.raceId.

Predicate *race* (`constructorStandings` → `races`), inverse *constructor standings* (`races` → `constructorStandings`); named in the concept [race](../concepts/race.md). Measured: each `constructorStandings` row has at most one race; 884 of 954 `races` keys have constructor standings, 13.1 on average.

Meaning: for a `constructorStandings` row, the referenced `races` row is the race for which the constructor standing is recorded, as the concept [race](../concepts/race.md) (candidate) states for `constructorStandings.raceId`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `constructorStandings` row refers to exactly 1 `races` row; each `races` row is referred to by any number of `constructorStandings` rows.

## What the data shows

- `constructorStandings` has 11836 rows; all have a value in `raceId`.
- 11638 of the 11836 rows with a value match a row in `races`; 198 do not, so an inner join drops them.
- `raceId` is unique in `races` (954 rows, 954 distinct values): the join returns at most one `races` row for each `constructorStandings` row.
- The rows of `constructorStandings` use 884 of these 954 values; 22 further values of `raceId` have no match.

Example of a value without a match: `1`.

Measured on the full tables with the query template `kordp:join-coverage-sqlite` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): too few referring rows find a match (`row-coverage-below-policy`); too few distinct keys find a match (`distinct-key-coverage-below-policy`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
