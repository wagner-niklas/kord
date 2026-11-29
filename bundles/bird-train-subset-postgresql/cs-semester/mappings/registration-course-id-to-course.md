---
type: relationship
title: registration.course_id → course.course_id
description: Rows of registration refer to rows of course, the course in which the student is enrolled; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cs-semester/
'@id': mappings/registration-course-id-to-course
'@type': Relationship
isPartOf: ./
page: mappings/registration-course-id-to-course.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/registration
referencedTable: tables/course
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/registration#col-course-id
  rightColumn: tables/course#col-course-id
profile:
  '@id': mappings/registration-course-id-to-course#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 101
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 13
  matchedSourceRowCount: 101
  matchedDistinctKeyCount: 13
  orphanRowCount: 0
  targetRowCount: 13
  targetDistinctKeyCount: 13
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 1
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/registration-course-id-to-course#predicate
  '@type': ObjectProperty
  label: enrolled course
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/registration-course-id-to-course#inverse
    '@type': ObjectProperty
    label: registrations
    namingBasis: concept-binding
  subjectConcept: concepts/course-enrollment
  objectConcept: concepts/course
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/registration-course-id-to-course
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/registration-course-id-to-course#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/registration-course-id-to-course
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/registration-course-id-to-course#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/registration-course-id-to-course#membership
  '@type': Claim
  statement: registration rows refer to course rows through registration.course_id = course.course_id.
  about: mappings/registration-course-id-to-course
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#registration]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship registration.course_id → course.course_id

registration rows refer to course rows through registration.course_id = course.course_id.

Predicate *enrolled course* (`registration` → `course`), inverse *registrations* (`course` → `registration`); named in the concept [course](../concepts/course.md). Measured: each `registration` row has exactly one enrolled course; 13 of 13 `course` keys have registrations, 7.8 on average.

Meaning: for a `registration` row, the referenced `course` row is the course in which the student is enrolled, as the concept [course](../concepts/course.md) (candidate) states for `registration.course_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `registration` row refers to exactly 1 `course` row; each `course` row is referred to by any number of `registration` rows.

## What the data shows

- `registration` has 101 rows; all have a value in `course_id`.
- 101 of the 101 rows with a value match a row in `course`; none is unmatched.
- `course_id` is unique in `course` (13 rows, 13 distinct values): the join returns at most one `course` row for each `registration` row.
- The rows of `registration` use 13 of these 13 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
