---
type: concept
title: course
description: A course offered in the semester, identified by a unique course ID, with name, credit, and difficulty.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cs-semester/
'@id': concepts/course
'@type': Concept
isPartOf: ./
page: concepts/course.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/course]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/registration#col-course-id
  scopeTable: tables/registration
  role: reference
  description: course in which the student is enrolled
  label: registration.course_id
- '@type': Mapping
  mapsColumn: tables/course#col-name
  scopeTable: tables/course
  role: label
  description: name of the course
  label: course.name
claim:
- '@id': concepts/course#definition
  '@type': Claim
  statement: A course offered in the semester, identified by a unique course ID, with name, credit, and difficulty.
  about: concepts/course
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#course-course-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: unique id representing the course
  assessment: {'@type': Assessment, supportState: supported}
---

# course

A course offered in the semester, identified by a unique course ID, with name, credit, and difficulty.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#course-course-id`](../references/database-description.md#course-course-id): “unique id representing the course”

Instances: rows of [`course`](../tables/course.md), named by `name`; its other columns are on the table page.

## Columns

- [`registration.course_id`](../tables/registration.md) (reference): course in which the student is enrolled. Refers to `course` through [mappings/registration-course-id-to-course](../mappings/registration-course-id-to-course.md) (accepted).
- [`course.name`](../tables/course.md) (label): name of the course. Reached from `registration` via `course_id` ([mappings/registration-course-id-to-course](../mappings/registration-course-id-to-course.md), accepted).

## Relationships of its table

- [registration.course_id → course.course_id](../mappings/registration-course-id-to-course.md) (accepted)
