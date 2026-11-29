---
type: relationship
title: violation.point_id → inspection_point.point_id
description: Rows of violation refer to rows of inspection_point, the inspection point that was violated; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/food-inspection-2/
'@id': mappings/violation-point-id-to-inspection-point
'@type': Relationship
isPartOf: ./
page: mappings/violation-point-id-to-inspection-point.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/violation
referencedTable: tables/inspection-point
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/violation#col-point-id
  rightColumn: tables/inspection-point#col-point-id
profile:
  '@id': mappings/violation-point-id-to-inspection-point#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 525709
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 46
  matchedSourceRowCount: 525709
  matchedDistinctKeyCount: 46
  orphanRowCount: 0
  targetRowCount: 46
  targetDistinctKeyCount: 46
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 1
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/violation-point-id-to-inspection-point#predicate
  '@type': ObjectProperty
  label: violated inspection point
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/violation-point-id-to-inspection-point#inverse
    '@type': ObjectProperty
    label: violations
    namingBasis: concept-binding
  subjectConcept: concepts/violation
  objectConcept: concepts/inspection-point
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/violation-point-id-to-inspection-point
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/violation-point-id-to-inspection-point#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/violation-point-id-to-inspection-point
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/violation-point-id-to-inspection-point#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/violation-point-id-to-inspection-point#membership
  '@type': Claim
  statement: violation rows refer to inspection_point rows through violation.point_id = inspection_point.point_id.
  about: mappings/violation-point-id-to-inspection-point
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#violation]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship violation.point_id → inspection_point.point_id

violation rows refer to inspection_point rows through violation.point_id = inspection_point.point_id.

Predicate *violated inspection point* (`violation` → `inspection_point`), inverse *violations* (`inspection_point` → `violation`); named in the concept [inspection point](../concepts/inspection-point.md). Measured: each `violation` row has exactly one violated inspection point; 46 of 46 `inspection_point` keys have violations, 11428.5 on average.

Meaning: for a `violation` row, the referenced `inspection_point` row is the inspection point that was violated, as the concept [inspection point](../concepts/inspection-point.md) (candidate) states for `violation.point_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `violation` row refers to exactly 1 `inspection_point` row; each `inspection_point` row is referred to by any number of `violation` rows.

## What the data shows

- `violation` has 525709 rows; all have a value in `point_id`.
- 525709 of the 525709 rows with a value match a row in `inspection_point`; none is unmatched.
- `point_id` is unique in `inspection_point` (46 rows, 46 distinct values): the join returns at most one `inspection_point` row for each `violation` row.
- The rows of `violation` use 46 of these 46 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
