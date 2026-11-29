---
type: relationship
title: violation.inspection_id → inspection.inspection_id
description: Rows of violation refer to rows of inspection, the inspection in which the violation was found; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/food-inspection-2/
'@id': mappings/violation-inspection-id-to-inspection
'@type': Relationship
isPartOf: ./
page: mappings/violation-inspection-id-to-inspection.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/violation
referencedTable: tables/inspection
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/violation#col-inspection-id
  rightColumn: tables/inspection#col-inspection-id
profile:
  '@id': mappings/violation-inspection-id-to-inspection#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 525709
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 114982
  matchedSourceRowCount: 525709
  matchedDistinctKeyCount: 114982
  orphanRowCount: 0
  targetRowCount: 143870
  targetDistinctKeyCount: 143870
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 1
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/violation-inspection-id-to-inspection#predicate
  '@type': ObjectProperty
  label: inspection with violation
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/violation-inspection-id-to-inspection#inverse
    '@type': ObjectProperty
    label: violations
    namingBasis: concept-binding
  subjectConcept: concepts/violation
  objectConcept: concepts/inspection
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/violation-inspection-id-to-inspection
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/violation-inspection-id-to-inspection#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/violation-inspection-id-to-inspection
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/violation-inspection-id-to-inspection#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/violation-inspection-id-to-inspection#membership
  '@type': Claim
  statement: violation rows refer to inspection rows through violation.inspection_id = inspection.inspection_id.
  about: mappings/violation-inspection-id-to-inspection
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#violation]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship violation.inspection_id → inspection.inspection_id

violation rows refer to inspection rows through violation.inspection_id = inspection.inspection_id.

Predicate *inspection with violation* (`violation` → `inspection`), inverse *violations* (`inspection` → `violation`); named in the concept [inspection](../concepts/inspection.md). Measured: each `violation` row has exactly one inspection with violation; 114982 of 143870 `inspection` keys have violations, 4.6 on average.

Meaning: for a `violation` row, the referenced `inspection` row is the inspection in which the violation was found, as the concept [inspection](../concepts/inspection.md) (candidate) states for `violation.inspection_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `violation` row refers to exactly 1 `inspection` row; each `inspection` row is referred to by any number of `violation` rows.

## What the data shows

- `violation` has 525709 rows; all have a value in `inspection_id`.
- 525709 of the 525709 rows with a value match a row in `inspection`; none is unmatched.
- `inspection_id` is unique in `inspection` (143870 rows, 143870 distinct values): the join returns at most one `inspection` row for each `violation` row.
- The rows of `violation` use 114982 of these 143870 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
