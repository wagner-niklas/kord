---
type: rule
title: student staff ratio
description: student_staff_ratio = number of students / number of staff
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/university/
'@id': rules/student-staff-ratio
'@type': Rule
isPartOf: ./
page: rules/student-staff-ratio.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/university-annual-statistics
inputGrain: concepts/university-annual-statistics
operator: documented-only
usesColumn: [tables/university-year#col-student-staff-ratio]
executionState: not-supported
lifecycle: candidate
scope: scopes/snapshot-v1
executionLimit: Documented text only; no structured computation
missingPrerequisite:
- '@id': rules/student-staff-ratio#unresolved-condition-1
  '@type': KnowledgeGap
  label: Unresolved applicability condition
  description: number of students
  scope: scopes/snapshot-v1
- '@id': rules/student-staff-ratio#unresolved-condition-2
  '@type': KnowledgeGap
  label: Unresolved applicability condition
  description: number of staff
  scope: scopes/snapshot-v1
claim:
- '@id': rules/student-staff-ratio#documented
  '@type': Claim
  statement: 'Documented rule: student_staff_ratio = number of students / number of staff'
  about: rules/student-staff-ratio
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#university-year-student-staff-ratio]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'commonsense evidence: student_staff_ratio = number of students / number of staff'
  assessment: {'@type': Assessment, supportState: supported}
---

# student staff ratio

Documented rule: student_staff_ratio = number of students / number of staff

Operator: `documented-only`. Columns: [`university_year.student_staff_ratio`](../tables/university-year.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: not-supported. Documented text only; no structured computation.

Computed per instance of [university annual statistics](../concepts/university-annual-statistics.md): one value per `university_year` row.

Unresolved applicability conditions (no column identified): number of students; number of staff

Documented in [`references/database-description#university-year-student-staff-ratio`](../references/database-description.md#university-year-student-staff-ratio): “commonsense evidence: student_staff_ratio = number of students / number of staff”
