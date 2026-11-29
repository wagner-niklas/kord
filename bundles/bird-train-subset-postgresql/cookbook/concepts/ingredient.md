---
type: concept
title: ingredient
description: An ingredient is a food item used in recipes, identified by ingredient_id, and referenced by quantity records.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cookbook/
'@id': concepts/ingredient
'@type': Concept
isPartOf: ./
page: concepts/ingredient.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/ingredient]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/quantity#col-ingredient-id
  scopeTable: tables/quantity
  role: reference
  description: ingredient used in the recipe quantity
  label: quantity.ingredient_id
- '@type': Mapping
  mapsColumn: tables/ingredient#col-name
  scopeTable: tables/ingredient
  role: label
  description: name of the ingredient, derived from the column name and its distinct values, not stated by a document or the model
  label: ingredient.name
claim:
- '@id': concepts/ingredient#definition
  '@type': Claim
  statement: An ingredient is a food item used in recipes, identified by ingredient_id, and referenced by quantity records.
  about: concepts/ingredient
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#ingredient-ingredient-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the unique identifier for the ingredient
  assessment: {'@type': Assessment, supportState: supported}
---

# ingredient

An ingredient is a food item used in recipes, identified by ingredient_id, and referenced by quantity records.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#ingredient-ingredient-id`](../references/database-description.md#ingredient-ingredient-id): “the unique identifier for the ingredient”

Instances: rows of [`ingredient`](../tables/ingredient.md), named by `name`; its other columns are on the table page.

## Columns

- [`quantity.ingredient_id`](../tables/quantity.md) (reference): ingredient used in the recipe quantity. Refers to `ingredient` through [mappings/quantity-ingredient-id-to-ingredient](../mappings/quantity-ingredient-id-to-ingredient.md) (accepted).
- [`ingredient.name`](../tables/ingredient.md) (label): name of the ingredient, derived from the column name and its distinct values, not stated by a document or the model. Reached from `quantity` via `ingredient_id` ([mappings/quantity-ingredient-id-to-ingredient](../mappings/quantity-ingredient-id-to-ingredient.md), accepted).

## Relationships of its table

- [quantity.ingredient_id → ingredient.ingredient_id](../mappings/quantity-ingredient-id-to-ingredient.md) (accepted)

## Open questions about its table

- What does the value of `ingredient.plural` represent? ([table page](../tables/ingredient.md))
