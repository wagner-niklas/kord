---
okf_version: '0.3'
title: bird-train-subset-postgresql cookbook
description: Knowledge bundle for writing SQL against the PostgreSQL database cookbook (bird-train-subset-postgresql), built automatically from its schema, data and documentation.
license: CC-BY-SA-4.0
---

# cookbook

Automatically built bundle for `cookbook` (bird-train-subset-postgresql). SQL dialect: PostgreSQL. Model proposals are published as candidates with their status; there was no independent human review. The same records are an RDF graph (`graph/context.ttl`, written once the bundle is validated) and, as a conceptual model in RDF/OWL terms, with a class per table and a property per relationship and column ([graph/conceptual-model.ttl](graph/conceptual-model.ttl)).

## Tables

| Table | Rows | One row is |
|---|---|---|
| [`ingredient`](tables/ingredient.md) | 3346 | A single row represents one ingredient used in the cookbook database, identified by a unique ingredient_id and described by its category, name, and optional plural suffix. (candidate) |
| [`nutrition`](tables/nutrition.md) | 878 | One row represents the nutritional content of a single recipe, identified by recipe_id. (candidate) |
| [`quantity`](tables/quantity.md) | 5116 | A row represents the amount of a specific ingredient used in a specific recipe, including the quantity range, unit, preparation, and whether the ingredient is optional. (candidate) |
| [`recipe`](tables/recipe.md) | 1031 | Each row represents a single recipe with its title, serving size, preparation and cooking times, source, and instructions. (candidate) |

## Mappings

Relationships between tables: which column refers to which.

- [nutrition.recipe_id → recipe.recipe_id](mappings/nutrition-recipe-id-to-recipe.md) (accepted, declared)
- [quantity.ingredient_id → ingredient.ingredient_id](mappings/quantity-ingredient-id-to-ingredient.md) (accepted, declared)
- [quantity.recipe_id → nutrition.recipe_id](mappings/quantity-recipe-id-to-nutrition.md) (accepted, declared)
- [quantity.recipe_id → recipe.recipe_id](mappings/quantity-recipe-id-to-recipe.md) (accepted, declared)

## Concepts

- [ingredient](concepts/ingredient.md) (candidate): An ingredient is a food item used in recipes, identified by ingredient_id, and referenced by quantity records.
- [ingredient quantity](concepts/ingredient-quantity.md) (candidate): An ingredient quantity is the amount of a specific ingredient used in a specific recipe, including the quantity range, unit, preparation, and whether the ingredient is optional.
- [nutrition facts](concepts/nutrition-facts.md) (candidate): Nutrition facts are the measured nutritional values of a single recipe.
- [recipe](concepts/recipe.md) (candidate): A recipe is a set of instructions and metadata for preparing a dish, identified by recipe_id, and referenced by nutrition and quantity records.

## Rules

Documented calculations, categories and thresholds.

- [iron threshold for adverse effects](rules/iron-threshold-for-adverse-effects.md) (candidate): if iron > 20mg
- [Light in Sodium or Lightly Salted](rules/light-in-sodium-or-lightly-salted.md) (candidate): At least 50% less sodium than the regular product
- [Low Sodium](rules/low-sodium.md) (candidate): 140 mg of sodium or less per serving
- [No-Salt-Added or Unsalted](rules/no-salt-added-or-unsalted.md) (candidate): No salt is added during processing - but these products may not be salt/sodium-free unless stated
- [Reduced Sodium](rules/reduced-sodium.md) (candidate): At least 25% less sodium than the regular product
- [Salt/Sodium-Free](rules/salt-sodium-free.md) (candidate): Less than 5 mg of sodium per serving
- [total time of the recipe](rules/total-time-of-the-recipe.md) (candidate): the total time of the recipe = prep_min + cook_min + stnd_min
- [unsaturated fat = total_fat - saturated fat](rules/unsaturated-fat-total-fat-saturated-fat.md) (candidate): unsaturated fat = total_fat - saturated fat
- [Very Low Sodium](rules/very-low-sodium.md) (candidate): 35 mg of sodium or less per serving

## References

- [Database description files](references/database-description.md): The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
- [Declared PostgreSQL schema](references/database-schema.md): The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
- [Database snapshot](references/database-snapshot.md): Read-only PostgreSQL database cookbook as inspected by this build.
- [Original SQLite schema](references/original-schema.md): The CREATE TABLE statements of the database's original SQLite file cookbook.sqlite, from which the PostgreSQL database was made, one passage per table; it declares foreign keys that the PostgreSQL catalog leaves out.

## Policies

A lookup policy is a measurable test of whether a column pair works as a lookup: each referring row finds exactly one row of the referenced table. A relationship page states for each policy whether its measured counts pass it. Passing means the counts fit; it does not show that the relationship is meant.

- [Pipeline optional lookup policy](policies/pipeline-optional-lookup-v1.md): passing means that a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
- [Pipeline required lookup policy](policies/pipeline-required-lookup-v1.md): passing means that every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.

