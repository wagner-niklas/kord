---
type: relationship
title: ranking_criteria.ranking_system_id → ranking_system.id
description: Rows of ranking_criteria refer to rows of ranking_system, the ranking system that the criterion belongs to; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/university/
'@id': mappings/ranking-criteria-ranking-system-id-to-ranking-system
'@type': Relationship
isPartOf: ./
page: mappings/ranking-criteria-ranking-system-id-to-ranking-system.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/ranking-criteria
referencedTable: tables/ranking-system
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/ranking-criteria#col-ranking-system-id
  rightColumn: tables/ranking-system#col-id
profile:
  '@id': mappings/ranking-criteria-ranking-system-id-to-ranking-system#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 21
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 3
  matchedSourceRowCount: 21
  matchedDistinctKeyCount: 3
  orphanRowCount: 0
  targetRowCount: 3
  targetDistinctKeyCount: 3
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/ranking-criteria-ranking-system-id-to-ranking-system#predicate
  '@type': ObjectProperty
  label: ranking system
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/ranking-criteria-ranking-system-id-to-ranking-system#inverse
    '@type': ObjectProperty
    label: ranking criteria
    namingBasis: concept-binding
  subjectConcept: concepts/ranking-criterion
  objectConcept: concepts/ranking-system
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/ranking-criteria-ranking-system-id-to-ranking-system
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/ranking-criteria-ranking-system-id-to-ranking-system#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/ranking-criteria-ranking-system-id-to-ranking-system
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/ranking-criteria-ranking-system-id-to-ranking-system#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/ranking-criteria-ranking-system-id-to-ranking-system#membership
  '@type': Claim
  statement: ranking_criteria rows refer to ranking_system rows through ranking_criteria.ranking_system_id = ranking_system.id.
  about: mappings/ranking-criteria-ranking-system-id-to-ranking-system
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#ranking-criteria]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship ranking_criteria.ranking_system_id → ranking_system.id

ranking_criteria rows refer to ranking_system rows through ranking_criteria.ranking_system_id = ranking_system.id.

Predicate *ranking system* (`ranking_criteria` → `ranking_system`), inverse *ranking criteria* (`ranking_system` → `ranking_criteria`); named in the concept [ranking system](../concepts/ranking-system.md). Measured: each `ranking_criteria` row has exactly one ranking system; 3 of 3 `ranking_system` keys have ranking criteria, 7.0 on average.

Meaning: for a `ranking_criteria` row, the referenced `ranking_system` row is the ranking system that the criterion belongs to, as the concept [ranking system](../concepts/ranking-system.md) (candidate) states for `ranking_criteria.ranking_system_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `ranking_criteria` row refers to 0 or 1 `ranking_system` row; each `ranking_system` row is referred to by any number of `ranking_criteria` rows.

## What the data shows

- `ranking_criteria` has 21 rows; all have a value in `ranking_system_id`.
- 21 of the 21 rows with a value match a row in `ranking_system`; none is unmatched.
- `id` is unique in `ranking_system` (3 rows, 3 distinct values): the join returns at most one `ranking_system` row for each `ranking_criteria` row.
- The rows of `ranking_criteria` use 3 of these 3 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
