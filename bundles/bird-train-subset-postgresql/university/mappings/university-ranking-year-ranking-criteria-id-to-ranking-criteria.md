---
type: relationship
title: university_ranking_year.ranking_criteria_id → ranking_criteria.id
description: Rows of university_ranking_year refer to rows of ranking_criteria, the ranking criterion for which the university received a score in a given year; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/university/
'@id': mappings/university-ranking-year-ranking-criteria-id-to-ranking-criteria
'@type': Relationship
isPartOf: ./
page: mappings/university-ranking-year-ranking-criteria-id-to-ranking-criteria.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/university-ranking-year
referencedTable: tables/ranking-criteria
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/university-ranking-year#col-ranking-criteria-id
  rightColumn: tables/ranking-criteria#col-id
profile:
  '@id': mappings/university-ranking-year-ranking-criteria-id-to-ranking-criteria#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 29612
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 21
  matchedSourceRowCount: 29612
  matchedDistinctKeyCount: 21
  orphanRowCount: 0
  targetRowCount: 21
  targetDistinctKeyCount: 21
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/university-ranking-year-ranking-criteria-id-to-ranking-criteria#predicate
  '@type': ObjectProperty
  label: ranking criterion
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/university-ranking-year-ranking-criteria-id-to-ranking-criteria#inverse
    '@type': ObjectProperty
    label: university ranking scores
    namingBasis: concept-binding
  subjectConcept: concepts/university-ranking-score
  objectConcept: concepts/ranking-criterion
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/university-ranking-year-ranking-criteria-id-to-ranking-criteria
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/university-ranking-year-ranking-criteria-id-to-ranking-criteria#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/university-ranking-year-ranking-criteria-id-to-ranking-criteria
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/university-ranking-year-ranking-criteria-id-to-ranking-criteria#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/university-ranking-year-ranking-criteria-id-to-ranking-criteria#membership
  '@type': Claim
  statement: university_ranking_year rows refer to ranking_criteria rows through university_ranking_year.ranking_criteria_id = ranking_criteria.id.
  about: mappings/university-ranking-year-ranking-criteria-id-to-ranking-criteria
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#university-ranking-year]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship university_ranking_year.ranking_criteria_id → ranking_criteria.id

university_ranking_year rows refer to ranking_criteria rows through university_ranking_year.ranking_criteria_id = ranking_criteria.id.

Predicate *ranking criterion* (`university_ranking_year` → `ranking_criteria`), inverse *university ranking scores* (`ranking_criteria` → `university_ranking_year`); named in the concept [ranking criterion](../concepts/ranking-criterion.md). Measured: each `university_ranking_year` row has exactly one ranking criterion; 21 of 21 `ranking_criteria` keys have university ranking scores, 1410.1 on average.

Meaning: for a `university_ranking_year` row, the referenced `ranking_criteria` row is the ranking criterion for which the university received a score in a given year, as the concept [ranking criterion](../concepts/ranking-criterion.md) (candidate) states for `university_ranking_year.ranking_criteria_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `university_ranking_year` row refers to 0 or 1 `ranking_criteria` row; each `ranking_criteria` row is referred to by any number of `university_ranking_year` rows.

## What the data shows

- `university_ranking_year` has 29612 rows; all have a value in `ranking_criteria_id`.
- 29612 of the 29612 rows with a value match a row in `ranking_criteria`; none is unmatched.
- `id` is unique in `ranking_criteria` (21 rows, 21 distinct values): the join returns at most one `ranking_criteria` row for each `university_ranking_year` row.
- The rows of `university_ranking_year` use 21 of these 21 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
