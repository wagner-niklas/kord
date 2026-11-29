---
type: concept
title: nutrition facts
description: Nutrition facts are the measured nutritional values of a single recipe.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cookbook/
'@id': concepts/nutrition-facts
'@type': Concept
isPartOf: ./
page: concepts/nutrition-facts.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/nutrition]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/nutrition-facts#definition
  '@type': Claim
  statement: Nutrition facts are the measured nutritional values of a single recipe.
  about: concepts/nutrition-facts
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# nutrition facts

Nutrition facts are the measured nutritional values of a single recipe.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`nutrition`](../tables/nutrition.md); its other columns are on the table page.

## Rules computed per nutrition facts

- [unsaturated fat = total_fat - saturated fat](../rules/unsaturated-fat-total-fat-saturated-fat.md) (candidate): unsaturated fat = total_fat - saturated fat
- [Salt/Sodium-Free](../rules/salt-sodium-free.md) (candidate): Less than 5 mg of sodium per serving
- [Very Low Sodium](../rules/very-low-sodium.md) (candidate): 35 mg of sodium or less per serving
- [Low Sodium](../rules/low-sodium.md) (candidate): 140 mg of sodium or less per serving
- [Reduced Sodium](../rules/reduced-sodium.md) (candidate): At least 25% less sodium than the regular product
- [Light in Sodium or Lightly Salted](../rules/light-in-sodium-or-lightly-salted.md) (candidate): At least 50% less sodium than the regular product
- [No-Salt-Added or Unsalted](../rules/no-salt-added-or-unsalted.md) (candidate): No salt is added during processing - but these products may not be salt/sodium-free unless stated
- [iron threshold for adverse effects](../rules/iron-threshold-for-adverse-effects.md) (candidate): if iron > 20mg

## Relationships of its table

- [nutrition.recipe_id → recipe.recipe_id](../mappings/nutrition-recipe-id-to-recipe.md) (accepted)
- [quantity.recipe_id → nutrition.recipe_id](../mappings/quantity-recipe-id-to-nutrition.md) (accepted)

## Open questions about its table

- Which unit do the nutrition measurement columns of `nutrition` use? ([table page](../tables/nutrition.md))
- Which unit do the percentage columns of `nutrition` use? ([table page](../tables/nutrition.md))
