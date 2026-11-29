---
type: relationship
title: Match.away_team_api_id → Team.team_api_id
description: Rows of Match refer to rows of Team, the away team of the match; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-sqlite/european-football-2/
'@id': mappings/match-away-team-api-id-to-team
'@type': Relationship
isPartOf: ./
page: mappings/match-away-team-api-id-to-team.md
generated: {'@id': activities/build-bird-mini-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/match
referencedTable: tables/team
candidateSource: declared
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
  profileTemplate: kordp:join-coverage-sqlite
  sourceRowCount: 25979
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 299
  matchedSourceRowCount: 25979
  matchedDistinctKeyCount: 299
  orphanRowCount: 0
  targetRowCount: 299
  targetDistinctKeyCount: 299
  targetNullKeyRowCount: 0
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
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/match-away-team-api-id-to-team
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/match-away-team-api-id-to-team#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/match-away-team-api-id-to-team#membership
  '@type': Claim
  statement: Match rows refer to Team rows through Match.away_team_api_id = Team.team_api_id.
  about: mappings/match-away-team-api-id-to-team
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#match]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship Match.away_team_api_id → Team.team_api_id

Match rows refer to Team rows through Match.away_team_api_id = Team.team_api_id.

Predicate *away team* (`Match` → `Team`), inverse *away matches* (`Team` → `Match`); named in the concept [team](../concepts/team.md). Measured: each `Match` row has exactly one away team; 299 of 299 `Team` keys have away matches, 86.9 on average.

Meaning: for a `Match` row, the referenced `Team` row is the away team of the match, as the concept [team](../concepts/team.md) (candidate) states for `Match.away_team_api_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `Match` row refers to 0 or 1 `Team` row; each `Team` row is referred to by any number of `Match` rows.

## What the data shows

- `Match` has 25979 rows; all have a value in `away_team_api_id`.
- 25979 of the 25979 rows with a value match a row in `Team`; none is unmatched.
- `team_api_id` is unique in `Team` (299 rows, 299 distinct values): the join returns at most one `Team` row for each `Match` row.
- The rows of `Match` use 299 of these 299 values.

Measured on the full tables with the query template `kordp:join-coverage-sqlite` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
