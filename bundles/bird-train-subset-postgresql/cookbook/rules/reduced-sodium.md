---
type: rule
title: Reduced Sodium
description: At least 25% less sodium than the regular product
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cookbook/
'@id': rules/reduced-sodium
'@type': Rule
isPartOf: ./
page: rules/reduced-sodium.md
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
- '@id': rules/reduced-sodium#unresolved-condition-1
  '@type': KnowledgeGap
  label: Unresolved applicability condition
  description: the regular product
  scope: scopes/snapshot-v1
claim:
- '@id': rules/reduced-sodium#documented
  '@type': Claim
  statement: 'Documented rule: At least 25% less sodium than the regular product'
  about: rules/reduced-sodium
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#nutrition-sodium]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: Reduced Sodium - At least 25% less sodium than the regular product
  assessment: {'@type': Assessment, supportState: supported}
---

# Reduced Sodium

Documented rule: At least 25% less sodium than the regular product

Operator: `documented-only`. Columns: [`nutrition.sodium`](../tables/nutrition.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: not-supported. Documented text only; no structured computation.

Computed per instance of [nutrition facts](../concepts/nutrition-facts.md): one value per `nutrition` row.

Unresolved applicability conditions (no column identified): the regular product

Documented in [`references/database-description#nutrition-sodium`](../references/database-description.md#nutrition-sodium): “Reduced Sodium - At least 25% less sodium than the regular product”
