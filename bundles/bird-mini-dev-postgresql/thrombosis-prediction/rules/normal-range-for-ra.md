---
type: rule
title: Normal range for RA
description: 'Normal range: N= -, +-'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': rules/normal-range-for-ra
'@type': Rule
isPartOf: ./
page: rules/normal-range-for-ra.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: documented-only
usesColumn: [tables/laboratory#col-ra]
executionState: not-supported
lifecycle: candidate
scope: scopes/snapshot-v1
executionLimit: Documented text only; no structured computation
claim:
- '@id': rules/normal-range-for-ra#documented
  '@type': Claim
  statement: 'Documented rule: Normal range: N= -, +-'
  about: rules/normal-range-for-ra
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#laboratory-ra]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Normal range: N= -, +-'
  assessment: {'@type': Assessment, supportState: supported}
---

# Normal range for RA

Documented rule: Normal range: N= -, +-

Operator: `documented-only`. Columns: [`laboratory.ra`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: not-supported. Documented text only; no structured computation.

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `laboratory` row.

Documented in [`references/database-description#laboratory-ra`](../references/database-description.md#laboratory-ra): “Normal range: N= -, +-”
