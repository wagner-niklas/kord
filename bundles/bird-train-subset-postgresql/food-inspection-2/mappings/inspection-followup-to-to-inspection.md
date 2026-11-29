---
type: relationship
title: inspection.followup_to → inspection.inspection_id
description: Rows of inspection refer to rows of inspection; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/food-inspection-2/
'@id': mappings/inspection-followup-to-to-inspection
'@type': Relationship
isPartOf: ./
page: mappings/inspection-followup-to-to-inspection.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/inspection
referencedTable: tables/inspection
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/inspection#col-followup-to
  rightColumn: tables/inspection#col-inspection-id
profile:
  '@id': mappings/inspection-followup-to-to-inspection#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 143870
  nullKeyRowCount: 117207
  sourceDistinctKeyCount: 26594
  matchedSourceRowCount: 26663
  matchedDistinctKeyCount: 26594
  orphanRowCount: 0
  targetRowCount: 143870
  targetDistinctKeyCount: 143870
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/inspection-followup-to-to-inspection#predicate
  '@type': ObjectProperty
  label: followup to
  namingBasis: column-name
  inverseOf:
    '@id': mappings/inspection-followup-to-to-inspection#inverse
    '@type': ObjectProperty
    label: inspection
    namingBasis: column-name
  subjectConcept: concepts/inspection
  objectConcept: concepts/inspection
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/inspection-followup-to-to-inspection
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/inspection-followup-to-to-inspection#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
  violation: [required-source-key-is-null]
- '@type': LookupAssessment
  binding: mappings/inspection-followup-to-to-inspection
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/inspection-followup-to-to-inspection#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
claim:
- '@id': mappings/inspection-followup-to-to-inspection#membership
  '@type': Claim
  statement: inspection rows refer to inspection rows through inspection.followup_to = inspection.inspection_id.
  about: mappings/inspection-followup-to-to-inspection
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#inspection]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship inspection.followup_to → inspection.inspection_id

inspection rows refer to inspection rows through inspection.followup_to = inspection.inspection_id.

Predicate *followup to* (`inspection` → `inspection`), inverse *inspection* (`inspection` → `inspection`); named from the column, not by a concept. Measured: each `inspection` row has at most one followup to; 26594 of 143870 `inspection` keys have inspection, 1.0 on average.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `inspection` row refers to 0 or 1 row of the same table; each row is referred to by any number of rows.

## What the data shows

- `inspection` has 143870 rows; 117207 with NULL in `followup_to` match nothing.
- 26663 of the 26663 rows with a value match a row in `inspection`; none is unmatched.
- `inspection_id` is unique in `inspection` (143870 rows, 143870 distinct values): the join returns at most one referenced row for each `inspection` row.
- The rows of `inspection` use 26594 of these 143870 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): some referring rows have no key (NULL) (`required-source-key-is-null`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
