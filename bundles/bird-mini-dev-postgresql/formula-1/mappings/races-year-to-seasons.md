---
type: relationship
title: races.year → seasons.year
description: Rows of races refer to rows of seasons, the season in which the race took place; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/formula-1/
'@id': mappings/races-year-to-seasons
'@type': Relationship
isPartOf: ./
page: mappings/races-year-to-seasons.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/races
referencedTable: tables/seasons
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/races#col-year
  rightColumn: tables/seasons#col-year
profile:
  '@id': mappings/races-year-to-seasons#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 954
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 68
  matchedSourceRowCount: 954
  matchedDistinctKeyCount: 68
  orphanRowCount: 0
  targetRowCount: 68
  targetDistinctKeyCount: 68
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/races-year-to-seasons#predicate
  '@type': ObjectProperty
  label: season
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/races-year-to-seasons#inverse
    '@type': ObjectProperty
    label: races
    namingBasis: concept-binding
  subjectConcept: concepts/race
  objectConcept: concepts/season
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/races-year-to-seasons
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/races-year-to-seasons#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/races-year-to-seasons
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/races-year-to-seasons#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/races-year-to-seasons#membership
  '@type': Claim
  statement: races rows refer to seasons rows through races.year = seasons.year.
  about: mappings/races-year-to-seasons
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#races]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship races.year → seasons.year

races rows refer to seasons rows through races.year = seasons.year.

Predicate *season* (`races` → `seasons`), inverse *races* (`seasons` → `races`); named in the concept [season](../concepts/season.md). Measured: each `races` row has exactly one season; 68 of 68 `seasons` keys have races, 14.0 on average.

Meaning: for a `races` row, the referenced `seasons` row is the season in which the race took place, as the concept [season](../concepts/season.md) (candidate) states for `races.year`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `races` row refers to 0 or 1 `seasons` row; each `seasons` row is referred to by any number of `races` rows.

## What the data shows

- `races` has 954 rows; all have a value in `year`.
- 954 of the 954 rows with a value match a row in `seasons`; none is unmatched.
- `year` is unique in `seasons` (68 rows, 68 distinct values): the join returns at most one `seasons` row for each `races` row.
- The rows of `races` use 68 of these 68 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
