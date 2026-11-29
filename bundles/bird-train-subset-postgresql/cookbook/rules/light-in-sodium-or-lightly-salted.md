---
type: rule
title: Light in Sodium or Lightly Salted
description: At least 50% less sodium than the regular product
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cookbook/
'@id': rules/light-in-sodium-or-lightly-salted
'@type': Rule
isPartOf: ./
page: rules/light-in-sodium-or-lightly-salted.md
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
- '@id': rules/light-in-sodium-or-lightly-salted#unresolved-condition-1
  '@type': KnowledgeGap
  label: Unresolved applicability condition
  description: the regular product
  scope: scopes/snapshot-v1
claim:
- '@id': rules/light-in-sodium-or-lightly-salted#documented
  '@type': Claim
  statement: 'Documented rule: At least 50% less sodium than the regular product'
  about: rules/light-in-sodium-or-lightly-salted
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#nutrition-sodium]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: Light in Sodium or Lightly Salted - At least 50% less sodium than the regular product
  assessment: {'@type': Assessment, supportState: supported}
---

# Light in Sodium or Lightly Salted

Documented rule: At least 50% less sodium than the regular product

Operator: `documented-only`. Columns: [`nutrition.sodium`](../tables/nutrition.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: not-supported. Documented text only; no structured computation.

Computed per instance of [nutrition facts](../concepts/nutrition-facts.md): one value per `nutrition` row.

Unresolved applicability conditions (no column identified): the regular product

Documented in [`references/database-description#nutrition-sodium`](../references/database-description.md#nutrition-sodium): “Light in Sodium or Lightly Salted - At least 50% less sodium than the regular product”
