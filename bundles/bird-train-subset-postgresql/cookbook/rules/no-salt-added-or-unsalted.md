---
type: rule
title: No-Salt-Added or Unsalted
description: No salt is added during processing - but these products may not be salt/sodium-free unless stated
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cookbook/
'@id': rules/no-salt-added-or-unsalted
'@type': Rule
isPartOf: ./
page: rules/no-salt-added-or-unsalted.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/nutrition-facts
inputGrain: concepts/nutrition-facts
operator: documented-only
usesColumn: [tables/nutrition#col-sodium]
executionState: not-supported
lifecycle: candidate
scope: scopes/snapshot-v1
executionLimit: Documented text only; no structured computation
missingPrerequisite:
- '@id': rules/no-salt-added-or-unsalted#unresolved-condition-1
  '@type': KnowledgeGap
  label: Unresolved applicability condition
  description: during processing
  scope: scopes/snapshot-v1
claim:
- '@id': rules/no-salt-added-or-unsalted#documented
  '@type': Claim
  statement: 'Documented rule: No salt is added during processing - but these products may not be salt/sodium-free unless stated'
  about: rules/no-salt-added-or-unsalted
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#nutrition-sodium]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: No-Salt-Added or Unsalted - No salt is added during processing - but these products may not be salt/sodium-free unless stated
  assessment: {'@type': Assessment, supportState: supported}
---

# No-Salt-Added or Unsalted

Documented rule: No salt is added during processing - but these products may not be salt/sodium-free unless stated

Operator: `documented-only`. Columns: [`nutrition.sodium`](../tables/nutrition.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: not-supported. Documented text only; no structured computation.

Computed per instance of [nutrition facts](../concepts/nutrition-facts.md): one value per `nutrition` row.

Unresolved applicability conditions (no column identified): during processing

Documented in [`references/database-description#nutrition-sodium`](../references/database-description.md#nutrition-sodium): “No-Salt-Added or Unsalted - No salt is added during processing - but these products may not be salt/sodium-free unless stated”
