---
type: relationship
title: League.country_id → Country.id
description: Rows of League refer to rows of Country, the country in which the league is held; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/european-football-2/
'@id': mappings/league-country-id-to-country
'@type': Relationship
isPartOf: ./
page: mappings/league-country-id-to-country.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/league
referencedTable: tables/country
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/league#col-country-id
  rightColumn: tables/country#col-id
profile:
  '@id': mappings/league-country-id-to-country#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-sqlite
  sourceRowCount: 11
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 11
  matchedSourceRowCount: 11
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
  '@id': mappings/league-country-id-to-country#predicate
  '@type': ObjectProperty
  label: country
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/league-country-id-to-country#inverse
    '@type': ObjectProperty
    label: leagues
    namingBasis: concept-binding
  subjectConcept: concepts/league
  objectConcept: concepts/country
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/league-country-id-to-country
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/league-country-id-to-country#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/league-country-id-to-country
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/league-country-id-to-country#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/league-country-id-to-country#membership
  '@type': Claim
  statement: League rows refer to Country rows through League.country_id = Country.id.
  about: mappings/league-country-id-to-country
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#league]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship League.country_id → Country.id

League rows refer to Country rows through League.country_id = Country.id.

Predicate *country* (`League` → `Country`), inverse *leagues* (`Country` → `League`); named in the concept [country](../concepts/country.md). Measured: each `League` row has exactly one country; 11 of 11 `Country` keys have leagues, 1.0 on average.

Meaning: for a `League` row, the referenced `Country` row is the country in which the league is held, as the concept [country](../concepts/country.md) (candidate) states for `League.country_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `League` row refers to 0 or 1 `Country` row; each `Country` row is referred to by any number of `League` rows.

## What the data shows

- `League` has 11 rows; all have a value in `country_id`.
- 11 of the 11 rows with a value match a row in `Country`; none is unmatched.
- `id` is unique in `Country` (11 rows, 11 distinct values): the join returns at most one `Country` row for each `League` row.
- The rows of `League` use 11 of these 11 values.

Measured on the full tables with the query template `kordp:join-coverage-sqlite` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
