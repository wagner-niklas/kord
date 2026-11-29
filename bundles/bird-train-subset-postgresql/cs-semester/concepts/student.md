---
type: concept
title: student
description: A student enrolled in the academic program, identified by a unique student_id, with personal details, contact information, and academic attributes.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cs-semester/
'@id': concepts/student
'@type': Concept
isPartOf: ./
page: concepts/student.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/student]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/ra#col-student-id
  scopeTable: tables/ra
  role: reference
  description: student who works as a research assistant
  label: ra.student_id
- '@type': Mapping
  mapsColumn: tables/registration#col-student-id
  scopeTable: tables/registration
  role: reference
  description: student who is enrolled in the course
  label: registration.student_id
- '@type': Mapping
  mapsColumn: tables/student#col-f-name
  scopeTable: tables/student
  role: label
  description: first name of the student
  label: student.f_name
- '@type': Mapping
  mapsColumn: tables/student#col-l-name
  scopeTable: tables/student
  role: label
  description: last name of the student
  label: student.l_name
claim:
- '@id': concepts/student#definition
  '@type': Claim
  statement: A student enrolled in the academic program, identified by a unique student_id, with personal details, contact information, and academic attributes.
  about: concepts/student
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#student-student-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the unique id to identify students
  assessment: {'@type': Assessment, supportState: supported}
---

# student

A student enrolled in the academic program, identified by a unique student_id, with personal details, contact information, and academic attributes.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#student-student-id`](../references/database-description.md#student-student-id): “the unique id to identify students”

Instances: rows of [`student`](../tables/student.md), named by `f_name`, `l_name`; its other columns are on the table page.

## Columns

- [`ra.student_id`](../tables/ra.md) (reference): student who works as a research assistant. Refers to `student` through [mappings/ra-student-id-to-student](../mappings/ra-student-id-to-student.md) (accepted).
- [`registration.student_id`](../tables/registration.md) (reference): student who is enrolled in the course. Refers to `student` through [mappings/registration-student-id-to-student](../mappings/registration-student-id-to-student.md) (accepted).
- [`student.f_name`](../tables/student.md) (label): first name of the student. Reached from `ra` via `student_id` ([mappings/ra-student-id-to-student](../mappings/ra-student-id-to-student.md), accepted); `registration` via `student_id` ([mappings/registration-student-id-to-student](../mappings/registration-student-id-to-student.md), accepted).
- [`student.l_name`](../tables/student.md) (label): last name of the student. Reached from `ra` via `student_id` ([mappings/ra-student-id-to-student](../mappings/ra-student-id-to-student.md), accepted); `registration` via `student_id` ([mappings/registration-student-id-to-student](../mappings/registration-student-id-to-student.md), accepted).

## Rules computed per student

- [GPA calculation](../rules/gpa-calculation.md) (candidate): gpa of students for this semester = sum (credits x grade) / sum (credits)

## Relationships of its table

- [ra.student_id → student.student_id](../mappings/ra-student-id-to-student.md) (accepted)
- [registration.student_id → student.student_id](../mappings/registration-student-id-to-student.md) (accepted)

## Code lists of its columns

- [`student.type`](../values/student-col-type.md)

## Open questions about its table

- What unit or scale does `student.gpa` use? Is it on a 0-4 scale, 0-5 scale, or some other scale? ([table page](../tables/student.md))
