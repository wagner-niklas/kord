---
type: concept
title: ingredient quantity
description: An ingredient quantity is the amount of a specific ingredient used in a specific recipe, including the quantity range, unit, preparation, and whether the ingredient is optional.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cookbook/
'@id': concepts/ingredient-quantity
'@type': Concept
isPartOf: ./
page: concepts/ingredient-quantity.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/quantity]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/ingredient-quantity#definition
  '@type': Claim
  statement: An ingredient quantity is the amount of a specific ingredient used in a specific recipe, including the quantity range, unit, preparation, and whether the ingredient is optional.
  about: concepts/ingredient-quantity
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# ingredient quantity

An ingredient quantity is the amount of a specific ingredient used in a specific recipe, including the quantity range, unit, preparation, and whether the ingredient is optional.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`quantity`](../tables/quantity.md); its other columns are on the table page.

## Relationships of its table

- [quantity.ingredient_id → ingredient.ingredient_id](../mappings/quantity-ingredient-id-to-ingredient.md) (accepted)
- [quantity.recipe_id → nutrition.recipe_id](../mappings/quantity-recipe-id-to-nutrition.md) (accepted)
- [quantity.recipe_id → recipe.recipe_id](../mappings/quantity-recipe-id-to-recipe.md) (accepted)

## Open questions about its table

- Which unit do the quantity columns of `quantity` use? ([table page](../tables/quantity.md))
- What do the values of `quantity.optional` mean? ([table page](../tables/quantity.md))
