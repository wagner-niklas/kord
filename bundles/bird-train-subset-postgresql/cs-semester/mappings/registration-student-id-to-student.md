---
type: relationship
title: registration.student_id → student.student_id
description: Rows of registration refer to rows of student, the student who is enrolled in the course; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cs-semester/
'@id': mappings/registration-student-id-to-student
'@type': Relationship
isPartOf: ./
page: mappings/registration-student-id-to-student.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/registration
referencedTable: tables/student
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/registration#col-student-id
  rightColumn: tables/student#col-student-id
profile:
  '@id': mappings/registration-student-id-to-student#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 101
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 36
  matchedSourceRowCount: 101
  matchedDistinctKeyCount: 36
  orphanRowCount: 0
  targetRowCount: 38
  targetDistinctKeyCount: 38
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 1
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/registration-student-id-to-student#predicate
  '@type': ObjectProperty
  label: enrolled student
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/registration-student-id-to-student#inverse
    '@type': ObjectProperty
    label: registrations
    namingBasis: concept-binding
  subjectConcept: concepts/course-enrollment
  objectConcept: concepts/student
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/registration-student-id-to-student
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/registration-student-id-to-student#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/registration-student-id-to-student
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/registration-student-id-to-student#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/registration-student-id-to-student#membership
  '@type': Claim
  statement: registration rows refer to student rows through registration.student_id = student.student_id.
  about: mappings/registration-student-id-to-student
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#registration]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship registration.student_id → student.student_id

registration rows refer to student rows through registration.student_id = student.student_id.

Predicate *enrolled student* (`registration` → `student`), inverse *registrations* (`student` → `registration`); named in the concept [student](../concepts/student.md). Measured: each `registration` row has exactly one enrolled student; 36 of 38 `student` keys have registrations, 2.8 on average.

Meaning: for a `registration` row, the referenced `student` row is the student who is enrolled in the course, as the concept [student](../concepts/student.md) (candidate) states for `registration.student_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `registration` row refers to exactly 1 `student` row; each `student` row is referred to by any number of `registration` rows.

## What the data shows

- `registration` has 101 rows; all have a value in `student_id`.
- 101 of the 101 rows with a value match a row in `student`; none is unmatched.
- `student_id` is unique in `student` (38 rows, 38 distinct values): the join returns at most one `student` row for each `registration` row.
- The rows of `registration` use 36 of these 38 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
