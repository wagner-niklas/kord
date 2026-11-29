---
type: rule
title: Passing inspection results
description: Pass + Pass w/ Conditions
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/food-inspection-2/
'@id': rules/passing-inspection-results
'@type': Rule
isPartOf: ./
page: rules/passing-inspection-results.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/inspection
inputGrain: concepts/inspection
operator: documented-only
usesColumn: [tables/inspection#col-results]
executionState: not-supported
lifecycle: candidate
scope: scopes/snapshot-v1
executionLimit: Documented text only; no structured computation
claim:
- '@id': rules/passing-inspection-results#documented
  '@type': Claim
  statement: 'Documented rule: Pass + Pass w/ Conditions'
  about: rules/passing-inspection-results
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#inspection-results]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'the quality is verified: Pass + Pass w/ Conditions'
  assessment: {'@type': Assessment, supportState: supported}
---

# Passing inspection results

Documented rule: Pass + Pass w/ Conditions

Operator: `documented-only`. Columns: [`inspection.results`](../tables/inspection.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: not-supported. Documented text only; no structured computation.

Computed per instance of [inspection](../concepts/inspection.md): one value per `inspection` row.

Documented in [`references/database-description#inspection-results`](../references/database-description.md#inspection-results): “the quality is verified: Pass + Pass w/ Conditions”
