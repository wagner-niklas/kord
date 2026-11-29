---
type: rule
title: normal range for uric acid
description: 'Normal range: N > 8.0 (Male)N > 6.5 (Female)'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': rules/normal-range-for-uric-acid
'@type': Rule
isPartOf: ./
page: rules/normal-range-for-uric-acid.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
operator: comparison
usesColumn: [tables/laboratory#col-ua, tables/patient#col-sex]
executionState: not-supported
lifecycle: candidate
scope: scopes/snapshot-v1
executionLimit: Its operands lie in several tables, so it needs a join that the rule does not state
operand:
- '@id': rules/normal-range-for-uric-acid#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/laboratory#col-ua
bound:
- '@id': rules/normal-range-for-uric-acid#bound-1
  comparison: '>'
  threshold: '8.0'
  inclusive: false
  label: Male
- '@id': rules/normal-range-for-uric-acid#bound-2
  comparison: '>'
  threshold: '6.5'
  inclusive: false
  label: Female
condition:
- '@id': rules/normal-range-for-uric-acid#condition-1
  conditionColumn: tables/patient#col-sex
  comparison: '='
  conditionValue: M
- '@id': rules/normal-range-for-uric-acid#condition-2
  conditionColumn: tables/patient#col-sex
  comparison: '='
  conditionValue: F
claim:
- '@id': rules/normal-range-for-uric-acid#documented
  '@type': Claim
  statement: 'Documented rule: Normal range: N > 8.0 (Male)N > 6.5 (Female)'
  about: rules/normal-range-for-uric-acid
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#laboratory-ua]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Normal range: N > 8.0 (Male)N > 6.5 (Female)'
  assessment: {'@type': Assessment, supportState: supported}
---

# normal range for uric acid

Documented rule: Normal range: N > 8.0 (Male)N > 6.5 (Female)

Operator: `comparison`. Columns: [`laboratory.ua`](../tables/laboratory.md), [`patient.sex`](../tables/patient.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: not-supported. Its operands lie in several tables, so it needs a join that the rule does not state.

Operands: 1. value = [`laboratory.ua`](../tables/laboratory.md).

Bounds: Male > 8.0 (exclusive); Female > 6.5 (exclusive).

Applies only where: [`patient.sex`](../tables/patient.md) = M; [`patient.sex`](../tables/patient.md) = F.

Documented in [`references/database-description#laboratory-ua`](../references/database-description.md#laboratory-ua): “Normal range: N > 8.0 (Male)N > 6.5 (Female)”
