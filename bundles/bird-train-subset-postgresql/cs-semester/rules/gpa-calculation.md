---
type: rule
title: GPA calculation
description: gpa of students for this semester = sum (credits x grade) / sum (credits)
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cs-semester/
'@id': rules/gpa-calculation
'@type': Rule
isPartOf: ./
page: rules/gpa-calculation.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/student
operator: weighted-average
usesColumn: [tables/course#col-credit, tables/registration#col-grade, tables/registration#col-student-id]
executionState: not-supported
lifecycle: candidate
scope: scopes/snapshot-v1
executionLimit: 'An applicability condition names no column: this semester'
operand:
- '@id': rules/gpa-calculation#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/registration#col-grade
  conversionRule: values/registration-col-grade
- '@id': rules/gpa-calculation#operand-2
  '@type': Operand
  position: 2
  role: weight
  usesColumn: tables/course#col-credit
groupingKey: [tables/registration#col-student-id]
missingPrerequisite:
- '@id': rules/gpa-calculation#unresolved-condition-1
  '@type': KnowledgeGap
  label: Unresolved applicability condition
  description: this semester
  scope: scopes/snapshot-v1
claim:
- '@id': rules/gpa-calculation#documented
  '@type': Claim
  statement: 'Documented rule: gpa of students for this semester = sum (credits x grade) / sum (credits)'
  about: rules/gpa-calculation
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#registration-grade]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: gpa of students for this semester = sum (credits x grade) / sum (credits)
  assessment: {'@type': Assessment, supportState: supported}
---

# GPA calculation

Documented rule: gpa of students for this semester = sum (credits x grade) / sum (credits)

Operator: `weighted-average`. Columns: [`course.credit`](../tables/course.md), [`registration.grade`](../tables/registration.md), [`registration.student_id`](../tables/registration.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: not-supported. An applicability condition names no column: this semester.

Operands: 1. value = [`registration.grade`](../tables/registration.md) (stored codes converted with [the documented codes](../values/registration-col-grade.md)); 2. weight = [`course.credit`](../tables/course.md).

Computed per group of: [`registration.student_id`](../tables/registration.md).

Computed per instance of [student](../concepts/student.md): grouped by `registration.student_id`, which refers to `student`.

Unresolved applicability conditions (no column identified): this semester

Documented in [`references/database-description#registration-grade`](../references/database-description.md#registration-grade): “gpa of students for this semester = sum (credits x grade) / sum (credits)”
