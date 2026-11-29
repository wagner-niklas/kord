---
type: relationship
title: Match.league_id → League.id
description: Rows of Match refer to rows of League, the league in which the match was played; declared in the original SQLite schema of the database, not in this server's.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/european-football-2/
'@id': mappings/match-league-id-to-league
'@type': Relationship
isPartOf: ./
page: mappings/match-league-id-to-league.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/match
referencedTable: tables/league
candidateSource: original-schema
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/match#col-league-id
  rightColumn: tables/league#col-id
profile:
  '@id': mappings/match-league-id-to-league#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-mysql
  sourceRowCount: 25979
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 11
  matchedSourceRowCount: 25979
  matchedDistinctKeyCount: 11
  orphanRowCount: 0
  targetRowCount: 11
  targetDistinctKeyCount: 11
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/match-league-id-to-league#predicate
  '@type': ObjectProperty
  label: league
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/match-league-id-to-league#inverse
    '@type': ObjectProperty
    label: matches
    namingBasis: concept-binding
  subjectConcept: concepts/football-match
  objectConcept: concepts/league
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/match-league-id-to-league
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/match-league-id-to-league#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/match-league-id-to-league
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/match-league-id-to-league#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/match-league-id-to-league#membership
  '@type': Claim
  statement: Match rows refer to League rows through Match.league_id = League.id.
  about: mappings/match-league-id-to-league
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/original-schema#match]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship Match.league_id → League.id

Match rows refer to League rows through Match.league_id = League.id.

Predicate *league* (`Match` → `League`), inverse *matches* (`League` → `Match`); named in the concept [league](../concepts/league.md). Measured: each `Match` row has exactly one league; 11 of 11 `League` keys have matches, 2361.7 on average.

Meaning: for a `Match` row, the referenced `League` row is the league in which the match was played, as the concept [league](../concepts/league.md) (candidate) states for `Match.league_id`.

Status: accepted, documented, verbatim; declared in the original SQLite schema of the database, not in this server's (`original-schema`).

Declared cardinality: each `Match` row refers to 0 or 1 `League` row; each `League` row is referred to by any number of `Match` rows.

## What the data shows

- `Match` has 25979 rows; all have a value in `league_id`.
- 25979 of the 25979 rows with a value match a row in `League`; none is unmatched.
- `id` is unique in `League` (11 rows, 11 distinct values): the join returns at most one `League` row for each `Match` row.
- The rows of `Match` use 11 of these 11 values.

Measured on the full tables with the query template `kordp:join-coverage-mysql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
