---
type: rule
title: anti-scl70 normal range
description: 'Normal range: N= -, +-'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': rules/anti-scl70-normal-range
'@type': Rule
isPartOf: ./
page: rules/anti-scl70-normal-range.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: documented-only
usesColumn: [tables/laboratory#col-sc170]
executionState: not-supported
lifecycle: candidate
scope: scopes/snapshot-v1
executionLimit: Documented text only; no structured computation
claim:
- '@id': rules/anti-scl70-normal-range#documented
  '@type': Claim
  statement: 'Documented rule: Normal range: N= -, +-'
  about: rules/anti-scl70-normal-range
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#laboratory-sc170]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Normal range: N= -, +-'
  assessment: {'@type': Assessment, supportState: supported}
---

# anti-scl70 normal range

Documented rule: Normal range: N= -, +-

Operator: `documented-only`. Columns: [`laboratory.sc170`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: not-supported. Documented text only; no structured computation.

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `laboratory` row.

Documented in [`references/database-description#laboratory-sc170`](../references/database-description.md#laboratory-sc170): “Normal range: N= -, +-”
