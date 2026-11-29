---
type: concept
title: recipe
description: A recipe is a set of instructions and metadata for preparing a dish, identified by recipe_id, and referenced by nutrition and quantity records.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cookbook/
'@id': concepts/recipe
'@type': Concept
isPartOf: ./
page: concepts/recipe.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/recipe]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/nutrition#col-recipe-id
  scopeTable: tables/nutrition
  role: reference
  description: recipe whose nutritional content is recorded
  label: nutrition.recipe_id
- '@type': Mapping
  mapsColumn: tables/quantity#col-recipe-id
  scopeTable: tables/quantity
  role: reference
  description: recipe in which the ingredient quantity is used
  label: quantity.recipe_id
- '@type': Mapping
  mapsColumn: tables/recipe#col-title
  scopeTable: tables/recipe
  role: label
  description: name of the recipe, derived from the column name and its distinct values, not stated by a document or the model
  label: recipe.title
claim:
- '@id': concepts/recipe#definition
  '@type': Claim
  statement: A recipe is a set of instructions and metadata for preparing a dish, identified by recipe_id, and referenced by nutrition and quantity records.
  about: concepts/recipe
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#recipe-recipe-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the unique identifier for the recipe
  assessment: {'@type': Assessment, supportState: supported}
---

# recipe

A recipe is a set of instructions and metadata for preparing a dish, identified by recipe_id, and referenced by nutrition and quantity records.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#recipe-recipe-id`](../references/database-description.md#recipe-recipe-id): “the unique identifier for the recipe”

Instances: rows of [`recipe`](../tables/recipe.md), named by `title`; its other columns are on the table page.

## Columns

- [`nutrition.recipe_id`](../tables/nutrition.md) (reference): recipe whose nutritional content is recorded. Refers to `recipe` through [mappings/nutrition-recipe-id-to-recipe](../mappings/nutrition-recipe-id-to-recipe.md) (accepted).
- [`quantity.recipe_id`](../tables/quantity.md) (reference): recipe in which the ingredient quantity is used. Refers to `nutrition` through [mappings/quantity-recipe-id-to-nutrition](../mappings/quantity-recipe-id-to-nutrition.md) (accepted). Refers to `recipe` through [mappings/quantity-recipe-id-to-recipe](../mappings/quantity-recipe-id-to-recipe.md) (accepted).
- [`recipe.title`](../tables/recipe.md) (label): name of the recipe, derived from the column name and its distinct values, not stated by a document or the model. Reached from `nutrition` via `recipe_id` ([mappings/nutrition-recipe-id-to-recipe](../mappings/nutrition-recipe-id-to-recipe.md), accepted); `quantity` via `recipe_id` ([mappings/quantity-recipe-id-to-recipe](../mappings/quantity-recipe-id-to-recipe.md), accepted).

## Rules computed per recipe

- [total time of the recipe](../rules/total-time-of-the-recipe.md) (candidate): the total time of the recipe = prep_min + cook_min + stnd_min

## Relationships of its table

- [nutrition.recipe_id → recipe.recipe_id](../mappings/nutrition-recipe-id-to-recipe.md) (accepted)
- [quantity.recipe_id → recipe.recipe_id](../mappings/quantity-recipe-id-to-recipe.md) (accepted)
