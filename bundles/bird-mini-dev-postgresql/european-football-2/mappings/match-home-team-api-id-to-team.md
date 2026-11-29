---
type: relationship
title: match.home_team_api_id → team.team_api_id
description: Rows of match refer to rows of team, the home team of the match; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/european-football-2/
'@id': mappings/match-home-team-api-id-to-team
'@type': Relationship
isPartOf: ./
page: mappings/match-home-team-api-id-to-team.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/match
referencedTable: tables/team
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/match#col-home-team-api-id
  rightColumn: tables/team#col-team-api-id
profile:
  '@id': mappings/match-home-team-api-id-to-team#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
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
  '@id': mappings/match-home-team-api-id-to-team#predicate
  '@type': ObjectProperty
  label: home team
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/match-home-team-api-id-to-team#inverse
    '@type': ObjectProperty
    label: home matches
    namingBasis: concept-binding
  subjectConcept: concepts/football-match
  objectConcept: concepts/team
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/match-home-team-api-id-to-team
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/match-home-team-api-id-to-team#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/match-home-team-api-id-to-team
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/match-home-team-api-id-to-team#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/match-home-team-api-id-to-team#membership
  '@type': Claim
  statement: match rows refer to team rows through match.home_team_api_id = team.team_api_id.
  about: mappings/match-home-team-api-id-to-team
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#match]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship match.home_team_api_id → team.team_api_id

match rows refer to team rows through match.home_team_api_id = team.team_api_id.

Predicate *home team* (`match` → `team`), inverse *home matches* (`team` → `match`); named in the concept [team](../concepts/team.md). Measured: each `match` row has exactly one home team; 299 of 299 `team` keys have home matches, 86.9 on average.

Meaning: for a `match` row, the referenced `team` row is the home team of the match, as the concept [team](../concepts/team.md) (candidate) states for `match.home_team_api_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `match` row refers to 0 or 1 `team` row; each `team` row is referred to by any number of `match` rows.

## What the data shows

- `match` has 25979 rows; all have a value in `home_team_api_id`.
- 25979 of the 25979 rows with a value match a row in `team`; none is unmatched.
- `team_api_id` is unique in `team` (299 rows, 299 distinct values): the join returns at most one `team` row for each `match` row.
- The rows of `match` use 299 of these 299 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
