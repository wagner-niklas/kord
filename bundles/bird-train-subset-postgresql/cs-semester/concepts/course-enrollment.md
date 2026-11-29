---
type: concept
title: course enrollment
description: A course enrollment is a student's registration in a course with a grade and satisfaction.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cs-semester/
'@id': concepts/course-enrollment
'@type': Concept
isPartOf: ./
page: concepts/course-enrollment.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/registration]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/course-enrollment#definition
  '@type': Claim
  statement: A course enrollment is a student's registration in a course with a grade and satisfaction.
  about: concepts/course-enrollment
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# course enrollment

A course enrollment is a student's registration in a course with a grade and satisfaction.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`registration`](../tables/registration.md); its other columns are on the table page.

## Relationships of its table

- [registration.course_id → course.course_id](../mappings/registration-course-id-to-course.md) (accepted)
- [registration.student_id → student.student_id](../mappings/registration-student-id-to-student.md) (accepted)

## Code lists of its columns

- [`registration.grade`](../values/registration-col-grade.md)

## Open questions about its table

- What do the integer values of `registration.sat` mean? Specifically, what is the direction and range of the satisfaction scale (e.g., 1 = low, 5 = high)? ([table page](../tables/registration.md))
