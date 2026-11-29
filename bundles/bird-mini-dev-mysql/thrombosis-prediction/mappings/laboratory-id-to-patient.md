---
type: relationship
title: Laboratory.ID → Patient.ID
description: Rows of Laboratory refer to rows of Patient, the patient whose laboratory tests were performed; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/thrombosis-prediction/
'@id': mappings/laboratory-id-to-patient
'@type': Relationship
isPartOf: ./
page: mappings/laboratory-id-to-patient.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/laboratory
referencedTable: tables/patient
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/laboratory#col-id
  rightColumn: tables/patient#col-id
profile:
  '@id': mappings/laboratory-id-to-patient#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-mysql
  sourceRowCount: 13908
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 302
  matchedSourceRowCount: 13908
  matchedDistinctKeyCount: 302
  orphanRowCount: 0
  targetRowCount: 1238
  targetDistinctKeyCount: 1238
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 1
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/laboratory-id-to-patient#predicate
  '@type': ObjectProperty
  label: patient
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/laboratory-id-to-patient#inverse
    '@type': ObjectProperty
    label: laboratory tests
    namingBasis: concept-binding
  subjectConcept: concepts/laboratory-test-result-set
  objectConcept: concepts/patient
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/laboratory-id-to-patient
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/laboratory-id-to-patient#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/laboratory-id-to-patient
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/laboratory-id-to-patient#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/laboratory-id-to-patient#membership
  '@type': Claim
  statement: Laboratory rows refer to Patient rows through Laboratory.ID = Patient.ID.
  about: mappings/laboratory-id-to-patient
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#laboratory]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship Laboratory.ID → Patient.ID

Laboratory rows refer to Patient rows through Laboratory.ID = Patient.ID.

Predicate *patient* (`Laboratory` → `Patient`), inverse *laboratory tests* (`Patient` → `Laboratory`); named in the concept [patient](../concepts/patient.md). Measured: each `Laboratory` row has exactly one patient; 302 of 1238 `Patient` keys have laboratory tests, 46.1 on average.

Meaning: for a `Laboratory` row, the referenced `Patient` row is the patient whose laboratory tests were performed, as the concept [patient](../concepts/patient.md) (candidate) states for `Laboratory.ID`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `Laboratory` row refers to exactly 1 `Patient` row; each `Patient` row is referred to by any number of `Laboratory` rows.

## What the data shows

- `Laboratory` has 13908 rows; all have a value in `ID`.
- 13908 of the 13908 rows with a value match a row in `Patient`; none is unmatched.
- `ID` is unique in `Patient` (1238 rows, 1238 distinct values): the join returns at most one `Patient` row for each `Laboratory` row.
- The rows of `Laboratory` use 302 of these 1238 values.

Measured on the full tables with the query template `kordp:join-coverage-mysql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
