---
type: relationship
title: Match.away_team_api_id → Team.team_api_id
description: Rows of Match refer to rows of Team, the away team of the match; declared in the original SQLite schema of the database, not in this server's.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/european-football-2/
'@id': mappings/match-away-team-api-id-to-team
'@type': Relationship
isPartOf: ./
page: mappings/match-away-team-api-id-to-team.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/match
referencedTable: tables/team
candidateSource: original-schema
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/match#col-away-team-api-id
  rightColumn: tables/team#col-team-api-id
profile:
  '@id': mappings/match-away-team-api-id-to-team#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-mysql
  sourceRowCount: 25979
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 299
  matchedSourceRowCount: 25784
  matchedDistinctKeyCount: 296
  orphanRowCount: 195
  targetRowCount: 296
  targetDistinctKeyCount: 296
  targetNullKeyRowCount: 0
  counterexample: ['Example of a value without a match: 8020.']
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/match-away-team-api-id-to-team#predicate
  '@type': ObjectProperty
  label: away team
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/match-away-team-api-id-to-team#inverse
    '@type': ObjectProperty
    label: away matches
    namingBasis: concept-binding
  subjectConcept: concepts/football-match
  objectConcept: concepts/team
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/match-away-team-api-id-to-team
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/match-away-team-api-id-to-team#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '0.992494'
  distinctKeyCoverage: '0.989967'
  observation: [unmatched-nonnull-source-keys]
  violation: [row-coverage-below-policy, distinct-key-coverage-below-policy]
- '@type': LookupAssessment
  binding: mappings/match-away-team-api-id-to-team
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/match-away-team-api-id-to-team#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '0.992494'
  distinctKeyCoverage: '0.989967'
  observation: [unmatched-nonnull-source-keys]
claim:
- '@id': mappings/match-away-team-api-id-to-team#membership
  '@type': Claim
  statement: Match rows refer to Team rows through Match.away_team_api_id = Team.team_api_id.
  about: mappings/match-away-team-api-id-to-team
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/original-schema#match]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship Match.away_team_api_id → Team.team_api_id

Match rows refer to Team rows through Match.away_team_api_id = Team.team_api_id.

Predicate *away team* (`Match` → `Team`), inverse *away matches* (`Team` → `Match`); named in the concept [team](../concepts/team.md). Measured: each `Match` row has at most one away team; 296 of 296 `Team` keys have away matches, 86.9 on average.

Meaning: for a `Match` row, the referenced `Team` row is the away team of the match, as the concept [team](../concepts/team.md) (candidate) states for `Match.away_team_api_id`.

Status: accepted, documented, verbatim; declared in the original SQLite schema of the database, not in this server's (`original-schema`).

Declared cardinality: each `Match` row refers to 0 or 1 `Team` row; each `Team` row is referred to by any number of `Match` rows.

## What the data shows

- `Match` has 25979 rows; all have a value in `away_team_api_id`.
- 25784 of the 25979 rows with a value match a row in `Team`; 195 do not, so an inner join drops them.
- `team_api_id` is unique in `Team` (296 rows, 296 distinct values): the join returns at most one `Team` row for each `Match` row.
- The rows of `Match` use 296 of these 296 values; 3 further values of `away_team_api_id` have no match.

Example of a value without a match: `8020`.

Measured on the full tables with the query template `kordp:join-coverage-mysql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): too few referring rows find a match (`row-coverage-below-policy`); too few distinct keys find a match (`distinct-key-coverage-below-policy`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
