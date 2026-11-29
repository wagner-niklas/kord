---
type: rule
title: pct_female_students formula
description: pct_female_students = number of female students / number of students
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/university/
'@id': rules/pct-female-students-formula
'@type': Rule
isPartOf: ./
page: rules/pct-female-students-formula.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/university-annual-statistics
inputGrain: concepts/university-annual-statistics
operator: documented-only
usesColumn: [tables/university-year#col-pct-female-students]
executionState: not-supported
lifecycle: candidate
scope: scopes/snapshot-v1
executionLimit: Documented text only; no structured computation
missingPrerequisite:
- '@id': rules/pct-female-students-formula#unresolved-condition-1
  '@type': KnowledgeGap
  label: Unresolved applicability condition
  description: number of female students
  scope: scopes/snapshot-v1
claim:
- '@id': rules/pct-female-students-formula#documented
  '@type': Claim
  statement: 'Documented rule: pct_female_students = number of female students / number of students'
  about: rules/pct-female-students-formula
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#university-year-pct-female-students]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: pct_female_students = number of female students / number of students
  assessment: {'@type': Assessment, supportState: supported}
---

# pct_female_students formula

Documented rule: pct_female_students = number of female students / number of students

Operator: `documented-only`. Columns: [`university_year.pct_female_students`](../tables/university-year.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: not-supported. Documented text only; no structured computation.

Computed per instance of [university annual statistics](../concepts/university-annual-statistics.md): one value per `university_year` row.

Unresolved applicability conditions (no column identified): number of female students

Documented in [`references/database-description#university-year-pct-female-students`](../references/database-description.md#university-year-pct-female-students): “pct_female_students = number of female students / number of students”
