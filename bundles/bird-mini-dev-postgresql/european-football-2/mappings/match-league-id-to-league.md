---
type: relationship
title: match.league_id → league.id
description: Rows of match refer to rows of league, the league in which the match was played; declared in the original SQLite schema of the database, not in this server's.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/european-football-2/
'@id': mappings/match-league-id-to-league
'@type': Relationship
isPartOf: ./
page: mappings/match-league-id-to-league.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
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
  profileTemplate: kordp:join-coverage-postgresql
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
  statement: match rows refer to league rows through match.league_id = league.id.
  about: mappings/match-league-id-to-league
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/original-schema#match]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship match.league_id → league.id

match rows refer to league rows through match.league_id = league.id.

Predicate *league* (`match` → `league`), inverse *matches* (`league` → `match`); named in the concept [league](../concepts/league.md). Measured: each `match` row has exactly one league; 11 of 11 `league` keys have matches, 2361.7 on average.

Meaning: for a `match` row, the referenced `league` row is the league in which the match was played, as the concept [league](../concepts/league.md) (candidate) states for `match.league_id`.

Status: accepted, documented, verbatim; declared in the original SQLite schema of the database, not in this server's (`original-schema`).

Declared cardinality: each `match` row refers to 0 or 1 `league` row; each `league` row is referred to by any number of `match` rows.

## What the data shows

- `match` has 25979 rows; all have a value in `league_id`.
- 25979 of the 25979 rows with a value match a row in `league`; none is unmatched.
- `id` is unique in `league` (11 rows, 11 distinct values): the join returns at most one `league` row for each `match` row.
- The rows of `match` use 11 of these 11 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
