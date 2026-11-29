---
type: relationship
title: Examination.ID → Patient.ID
description: Rows of Examination refer to rows of Patient, the patient who underwent the examination; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/thrombosis-prediction/
'@id': mappings/examination-id-to-patient
'@type': Relationship
isPartOf: ./
page: mappings/examination-id-to-patient.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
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
  profileTemplate: kordp:join-coverage-sqlite
  sourceRowCount: 806
  nullKeyRowCount: 36
  sourceDistinctKeyCount: 763
  matchedSourceRowCount: 70
  matchedDistinctKeyCount: 69
  orphanRowCount: 700
  targetRowCount: 1238
  targetDistinctKeyCount: 1238
  targetNullKeyRowCount: 0
  counterexample: ['Example of a value without a match: 191207.']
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
  rowCoverage: '0.090909'
  distinctKeyCoverage: '0.090433'
  observation: [source-null-keys, unmatched-nonnull-source-keys]
  violation: [required-source-key-is-null, row-coverage-below-policy, distinct-key-coverage-below-policy]
- '@type': LookupAssessment
  binding: mappings/examination-id-to-patient
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/examination-id-to-patient#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '0.090909'
  distinctKeyCoverage: '0.090433'
  observation: [source-null-keys, unmatched-nonnull-source-keys]
  violation: [row-coverage-below-policy, distinct-key-coverage-below-policy]
claim:
- '@id': mappings/examination-id-to-patient#membership
  '@type': Claim
  statement: Examination rows refer to Patient rows through Examination.ID = Patient.ID.
  about: mappings/examination-id-to-patient
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#examination]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship Examination.ID → Patient.ID

Examination rows refer to Patient rows through Examination.ID = Patient.ID.

Predicate *patient* (`Examination` → `Patient`), inverse *examinations* (`Patient` → `Examination`); named in the concept [patient](../concepts/patient.md). Measured: each `Examination` row has at most one patient; 69 of 1238 `Patient` keys have examinations, 1.0 on average.

Meaning: for a `Examination` row, the referenced `Patient` row is the patient who underwent the examination, as the concept [patient](../concepts/patient.md) (candidate) states for `Examination.ID`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `Examination` row refers to 0 or 1 `Patient` row; each `Patient` row is referred to by any number of `Examination` rows.

## What the data shows

- `Examination` has 806 rows; 36 with NULL in `ID` match nothing.
- 70 of the 770 rows with a value match a row in `Patient`; 700 do not, so an inner join drops them.
- `ID` is unique in `Patient` (1238 rows, 1238 distinct values): the join returns at most one `Patient` row for each `Examination` row.
- The rows of `Examination` use 69 of these 1238 values; 694 further values of `ID` have no match.

Example of a value without a match: `191207`.

Measured on the full tables with the query template `kordp:join-coverage-sqlite` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): some referring rows have no key (NULL) (`required-source-key-is-null`); too few referring rows find a match (`row-coverage-below-policy`); too few distinct keys find a match (`distinct-key-coverage-below-policy`).
- Fails the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (incompatible): too few referring rows find a match (`row-coverage-below-policy`); too few distinct keys find a match (`distinct-key-coverage-below-policy`).
