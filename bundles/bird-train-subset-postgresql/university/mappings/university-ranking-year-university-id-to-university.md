---
type: relationship
title: university_ranking_year.university_id → university.id
description: Rows of university_ranking_year refer to rows of university, the university that received a ranking score in a given year; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/university/
'@id': mappings/university-ranking-year-university-id-to-university
'@type': Relationship
isPartOf: ./
page: mappings/university-ranking-year-university-id-to-university.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/university-ranking-year
referencedTable: tables/university
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/university-ranking-year#col-university-id
  rightColumn: tables/university#col-id
profile:
  '@id': mappings/university-ranking-year-university-id-to-university#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 29612
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 1065
  matchedSourceRowCount: 29612
  matchedDistinctKeyCount: 1065
  orphanRowCount: 0
  targetRowCount: 1247
  targetDistinctKeyCount: 1247
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/university-ranking-year-university-id-to-university#predicate
  '@type': ObjectProperty
  label: university
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/university-ranking-year-university-id-to-university#inverse
    '@type': ObjectProperty
    label: ranking scores
    namingBasis: concept-binding
  subjectConcept: concepts/university-ranking-score
  objectConcept: concepts/university
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/university-ranking-year-university-id-to-university
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/university-ranking-year-university-id-to-university#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/university-ranking-year-university-id-to-university
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/university-ranking-year-university-id-to-university#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/university-ranking-year-university-id-to-university#membership
  '@type': Claim
  statement: university_ranking_year rows refer to university rows through university_ranking_year.university_id = university.id.
  about: mappings/university-ranking-year-university-id-to-university
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#university-ranking-year]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship university_ranking_year.university_id → university.id

university_ranking_year rows refer to university rows through university_ranking_year.university_id = university.id.

Predicate *university* (`university_ranking_year` → `university`), inverse *ranking scores* (`university` → `university_ranking_year`); named in the concept [university](../concepts/university.md). Measured: each `university_ranking_year` row has exactly one university; 1065 of 1247 `university` keys have ranking scores, 27.8 on average.

Meaning: for a `university_ranking_year` row, the referenced `university` row is the university that received a ranking score in a given year, as the concept [university](../concepts/university.md) (candidate) states for `university_ranking_year.university_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `university_ranking_year` row refers to 0 or 1 `university` row; each `university` row is referred to by any number of `university_ranking_year` rows.

## What the data shows

- `university_ranking_year` has 29612 rows; all have a value in `university_id`.
- 29612 of the 29612 rows with a value match a row in `university`; none is unmatched.
- `id` is unique in `university` (1247 rows, 1247 distinct values): the join returns at most one `university` row for each `university_ranking_year` row.
- The rows of `university_ranking_year` use 1065 of these 1247 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
