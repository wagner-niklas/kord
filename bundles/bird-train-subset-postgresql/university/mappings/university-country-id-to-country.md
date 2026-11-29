---
type: relationship
title: university.country_id → country.id
description: Rows of university refer to rows of country, the country where the university is located; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/university/
'@id': mappings/university-country-id-to-country
'@type': Relationship
isPartOf: ./
page: mappings/university-country-id-to-country.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/university
referencedTable: tables/country
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/university#col-country-id
  rightColumn: tables/country#col-id
profile:
  '@id': mappings/university-country-id-to-country#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 1247
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 74
  matchedSourceRowCount: 1247
  matchedDistinctKeyCount: 74
  orphanRowCount: 0
  targetRowCount: 74
  targetDistinctKeyCount: 74
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/university-country-id-to-country#predicate
  '@type': ObjectProperty
  label: country
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/university-country-id-to-country#inverse
    '@type': ObjectProperty
    label: universities
    namingBasis: concept-binding
  subjectConcept: concepts/university
  objectConcept: concepts/country
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/university-country-id-to-country
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/university-country-id-to-country#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/university-country-id-to-country
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/university-country-id-to-country#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/university-country-id-to-country#membership
  '@type': Claim
  statement: university rows refer to country rows through university.country_id = country.id.
  about: mappings/university-country-id-to-country
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#university]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship university.country_id → country.id

university rows refer to country rows through university.country_id = country.id.

Predicate *country* (`university` → `country`), inverse *universities* (`country` → `university`); named in the concept [country](../concepts/country.md). Measured: each `university` row has exactly one country; 74 of 74 `country` keys have universities, 16.9 on average.

Meaning: for a `university` row, the referenced `country` row is the country where the university is located, as the concept [country](../concepts/country.md) (candidate) states for `university.country_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `university` row refers to 0 or 1 `country` row; each `country` row is referred to by any number of `university` rows.

## What the data shows

- `university` has 1247 rows; all have a value in `country_id`.
- 1247 of the 1247 rows with a value match a row in `country`; none is unmatched.
- `id` is unique in `country` (74 rows, 74 distinct values): the join returns at most one `country` row for each `university` row.
- The rows of `university` use 74 of these 74 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
