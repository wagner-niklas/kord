---
type: relationship
title: examination.id → patient.id
description: Rows of examination refer to rows of patient, the patient who underwent the examination; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': mappings/examination-id-to-patient
'@type': Relationship
isPartOf: ./
page: mappings/examination-id-to-patient.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/examination
referencedTable: tables/patient
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/examination#col-id
  rightColumn: tables/patient#col-id
profile:
  '@id': mappings/examination-id-to-patient#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 106
  nullKeyRowCount: 36
  sourceDistinctKeyCount: 69
  matchedSourceRowCount: 70
  matchedDistinctKeyCount: 69
  orphanRowCount: 0
  targetRowCount: 1238
  targetDistinctKeyCount: 1238
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/examination-id-to-patient#predicate
  '@type': ObjectProperty
  label: patient
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/examination-id-to-patient#inverse
    '@type': ObjectProperty
    label: examinations
    namingBasis: concept-binding
  subjectConcept: concepts/examination
  objectConcept: concepts/patient
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/examination-id-to-patient
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/examination-id-to-patient#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
  violation: [required-source-key-is-null]
- '@type': LookupAssessment
  binding: mappings/examination-id-to-patient
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/examination-id-to-patient#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
claim:
- '@id': mappings/examination-id-to-patient#membership
  '@type': Claim
  statement: examination rows refer to patient rows through examination.id = patient.id.
  about: mappings/examination-id-to-patient
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#examination]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship examination.id → patient.id

examination rows refer to patient rows through examination.id = patient.id.

Predicate *patient* (`examination` → `patient`), inverse *examinations* (`patient` → `examination`); named in the concept [patient](../concepts/patient.md). Measured: each `examination` row has at most one patient; 69 of 1238 `patient` keys have examinations, 1.0 on average.

Meaning: for a `examination` row, the referenced `patient` row is the patient who underwent the examination, as the concept [patient](../concepts/patient.md) (candidate) states for `examination.id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `examination` row refers to 0 or 1 `patient` row; each `patient` row is referred to by any number of `examination` rows.

## What the data shows

- `examination` has 106 rows; 36 with NULL in `id` match nothing.
- 70 of the 70 rows with a value match a row in `patient`; none is unmatched.
- `id` is unique in `patient` (1238 rows, 1238 distinct values): the join returns at most one `patient` row for each `examination` row.
- The rows of `examination` use 69 of these 1238 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): some referring rows have no key (NULL) (`required-source-key-is-null`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
