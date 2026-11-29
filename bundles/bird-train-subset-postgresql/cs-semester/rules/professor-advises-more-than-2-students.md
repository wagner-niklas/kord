---
type: rule
title: professor advises more than 2 students
description: if a professor advise > 2 students in this semester
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cs-semester/
'@id': rules/professor-advises-more-than-2-students
'@type': Rule
isPartOf: ./
page: rules/professor-advises-more-than-2-students.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
operator: count
usesColumn: [tables/ra#col-prof-id, tables/ra#col-student-id]
executionState: not-supported
lifecycle: candidate
scope: scopes/snapshot-v1
executionLimit: 'An applicability condition names no column: this semester'
operand:
- '@id': rules/professor-advises-more-than-2-students#operand-1
  '@type': Operand
  position: 1
  role: counted column
  usesColumn: tables/ra#col-student-id
groupingKey: [tables/ra#col-prof-id]
bound:
- '@id': rules/professor-advises-more-than-2-students#bound-1
  comparison: '>'
  threshold: '2.0'
  inclusive: false
missingPrerequisite:
- '@id': rules/professor-advises-more-than-2-students#unresolved-condition-1
  '@type': KnowledgeGap
  label: Unresolved applicability condition
  description: this semester
  scope: scopes/snapshot-v1
claim:
- '@id': rules/professor-advises-more-than-2-students#documented
  '@type': Claim
  statement: 'Documented rule: if a professor advise > 2 students in this semester'
  about: rules/professor-advises-more-than-2-students
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#ra-prof-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: if a professor advise > 2 students in this semester, it means this professor's research work is heavy
  assessment: {'@type': Assessment, supportState: supported}
---

# professor advises more than 2 students

Documented rule: if a professor advise > 2 students in this semester

Operator: `count`. Columns: [`ra.prof_id`](../tables/ra.md), [`ra.student_id`](../tables/ra.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: not-supported. An applicability condition names no column: this semester.

Operands: 1. counted column = [`ra.student_id`](../tables/ra.md).

Computed per group of: [`ra.prof_id`](../tables/ra.md).

Bounds: value > 2 (exclusive).

Unresolved applicability conditions (no column identified): this semester

Documented in [`references/database-description#ra-prof-id`](../references/database-description.md#ra-prof-id): “if a professor advise > 2 students in this semester, it means this professor's research work is heavy”
