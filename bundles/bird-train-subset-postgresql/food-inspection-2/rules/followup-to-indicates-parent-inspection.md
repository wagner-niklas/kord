---
type: rule
title: followup_to indicates parent inspection
description: 'if followup_to has value: it''s the parent inspection id, and this value represents child inspection id'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/food-inspection-2/
'@id': rules/followup-to-indicates-parent-inspection
'@type': Rule
isPartOf: ./
page: rules/followup-to-indicates-parent-inspection.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/inspection
inputGrain: concepts/inspection
operator: documented-only
usesColumn: [tables/inspection#col-followup-to]
executionState: not-supported
lifecycle: candidate
scope: scopes/snapshot-v1
executionLimit: Documented text only; no structured computation
nullPolicy: '''No data'' means the inspection has no followup.'
claim:
- '@id': rules/followup-to-indicates-parent-inspection#documented
  '@type': Claim
  statement: 'Documented rule: if followup_to has value: it''s the parent inspection id, and this value represents child inspection id'
  about: rules/followup-to-indicates-parent-inspection
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#inspection-followup-to]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'if followup_to has value: • it''s the parent inspection id, and this value represents child inspection id'
  assessment: {'@type': Assessment, supportState: supported}
---

# followup_to indicates parent inspection

Documented rule: if followup_to has value: it's the parent inspection id, and this value represents child inspection id

Operator: `documented-only`. Columns: [`inspection.followup_to`](../tables/inspection.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: not-supported. Documented text only; no structured computation.

Computed per instance of [inspection](../concepts/inspection.md): one value per `inspection` row.

Missing values: 'No data' means the inspection has no followup.

Documented in [`references/database-description#inspection-followup-to`](../references/database-description.md#inspection-followup-to): “if followup_to has value: • it's the parent inspection id, and this value represents child inspection id”
