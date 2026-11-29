---
type: table
title: ingredient
description: PostgreSQL table ingredient with 4 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cookbook/
'@id': tables/ingredient
'@type': Table
isPartOf: ./
page: tables/ingredient.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://cookbook/ingredient
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/ingredient#col-ingredient-id
    '@type': Column
    name: ingredient_id
    belongsToTable: tables/ingredient
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: ingredient.ingredient_id
    evidence: [references/database-schema#ingredient]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 3346
      nullCount: 0
      distinctCount: 3346
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 4644
    claim:
    - '@id': tables/ingredient#col-ingredient-id-description
      '@type': Claim
      statement: the unique identifier for the ingredient
      about: tables/ingredient#col-ingredient-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#ingredient-ingredient-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/ingredient#col-category
    '@type': Column
    name: category
    belongsToTable: tables/ingredient
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: ingredient.category
    evidence: [references/database-schema#ingredient]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 3346
      nullCount: 0
      distinctCount: 69
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: alcoholic beverages
      maxValue: vinegars
      frequentValue:
      - {'@type': ValueCount, storedValue: fresh vegetables, valueRowCount: 402}
      - {'@type': ValueCount, storedValue: meat/poultry, valueRowCount: 287}
      - {'@type': ValueCount, storedValue: spices and seasonings, valueRowCount: 230}
      - {'@type': ValueCount, storedValue: fresh fruit, valueRowCount: 204}
      - {'@type': ValueCount, storedValue: fresh seafood, valueRowCount: 153}
      - {'@type': ValueCount, storedValue: condiments/sauces, valueRowCount: 94}
      - {'@type': ValueCount, storedValue: alcoholic beverages, valueRowCount: 87}
      - {'@type': ValueCount, storedValue: pasta/noodles, valueRowCount: 87}
      - {'@type': ValueCount, storedValue: baking products, valueRowCount: 86}
      - {'@type': ValueCount, storedValue: dairy, valueRowCount: 84}
      frequentValuesComplete: false
    claim:
    - '@id': tables/ingredient#col-category-description
      '@type': Claim
      statement: the category of the ingredient
      about: tables/ingredient#col-category
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#ingredient-category]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/ingredient#col-name
    '@type': Column
    name: name
    belongsToTable: tables/ingredient
    sqlType: text
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: ingredient.name
    evidence: [references/database-schema#ingredient]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 3346
      nullCount: 0
      distinctCount: 3346
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 100% bran cereal
      maxValue: zucchini squash
    claim:
    - '@id': tables/ingredient#col-name-description
      '@type': Claim
      statement: the name of the ingredient
      about: tables/ingredient#col-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#ingredient-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/ingredient#col-plural
    '@type': Column
    name: plural
    belongsToTable: tables/ingredient
    sqlType: text
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: ingredient.plural
    evidence: [references/database-schema#ingredient]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 3346
      nullCount: 2617
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: es
      maxValue: s
      frequentValue:
      - {'@type': ValueCount, storedValue: s, valueRowCount: 628}
      - {'@type': ValueCount, storedValue: es, valueRowCount: 56}
      - {'@type': ValueCount, storedValue: '#NAME?', valueRowCount: 45}
      frequentValuesComplete: true
    claim:
    - '@id': tables/ingredient#col-plural-description
      '@type': Claim
      statement: the plural suffix of the ingredient
      about: tables/ingredient#col-plural
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#ingredient-plural]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [ingredient_id]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 3346
claim:
- '@id': tables/ingredient#row-meaning
  '@type': Claim
  statement: A single row represents one ingredient used in the cookbook database, identified by a unique ingredient_id and described by its category, name, and optional plural suffix.
  about: tables/ingredient
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#ingredient, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/ingredient#table-description
  '@type': Claim
  statement: The Ingredient table lists distinct food items and related products, each assigned a unique identifier and grouped into a category. It provides the singular name of each ingredient and, for some, a plural suffix used to form the plural form.
  about: tables/ingredient
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#ingredient, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/ingredient#gap-4
  '@type': KnowledgeGap
  label: Meaning of plural suffix
  description: What does the value of `ingredient.plural` represent?
  scope: scopes/snapshot-v1
  about: [tables/ingredient#col-plural]
---

# Table `ingredient`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one ingredient used in the cookbook database, identified by a unique ingredient_id and described by its category, name, and optional plural suffix.
- **table description** (candidate, hypothesized, model-proposal): The Ingredient table lists distinct food items and related products, each assigned a unique identifier and grouped into a category. It provides the singular name of each ingredient and, for some, a plural suffix used to form the plural form.

Each row is one [ingredient](../concepts/ingredient.md) (candidate): An ingredient is a food item used in recipes, identified by ingredient_id, and referenced by quantity records. Named by `name`.

Rows: 3346.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `ingredient_id` | bigint | PK | 0 | 3346 | 1 | 4644 |  | the unique identifier for the ingredient (accepted, documented, verbatim) |
| `category` | text |  | 0 | 69 | alcoholic beverages | vinegars | 10 most frequent of 69 values, 51% of the non-NULL rows: `fresh vegetables` (402), `meat/poultry` (287), `spices and seasonings` (230), `fresh fruit` (204), `fresh seafood` (153), `condiments/sauces` (94), `alcoholic beverages` (87), `pasta/noodles` (87), `baking products` (86), `dairy` (84) | the category of the ingredient (accepted, documented, verbatim) |
| `name` | text |  | 0 | 3346 | 100% bran cereal | zucchini squash |  | the name of the ingredient (accepted, documented, verbatim) <br> names concept [ingredient](../concepts/ingredient.md): name of the ingredient, derived from the column name and its distinct values, not stated by a document or the model (candidate) |
| `plural` | text |  | 2617 | 3 | es | s | all 3 values: `s` (628), `es` (56), `#NAME?` (45) | the plural suffix of the ingredient (accepted, documented, verbatim) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [quantity.ingredient_id → ingredient.ingredient_id](../mappings/quantity-ingredient-id-to-ingredient.md) (accepted, declared): *ingredient* (inverse *quantity records*), the `ingredient` row is the ingredient used in the recipe quantity ([ingredient](../concepts/ingredient.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`quantity`](../tables/quantity.md) to [`nutrition`](../tables/nutrition.md), [`recipe`](../tables/recipe.md); `quantity` rows per `ingredient` row that has any (`quantity.ingredient_id`: 4.6 on average).

## Open questions

Raised by the builder model; the documentation does not answer them.

- What does the value of `ingredient.plural` represent? Affects: ingredient.plural.
