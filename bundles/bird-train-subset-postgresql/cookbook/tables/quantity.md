---
type: table
title: quantity
description: PostgreSQL table quantity with 8 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cookbook/
'@id': tables/quantity
'@type': Table
isPartOf: ./
page: tables/quantity.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://cookbook/quantity
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/quantity#col-quantity-id
    '@type': Column
    name: quantity_id
    belongsToTable: tables/quantity
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: quantity.quantity_id
    evidence: [references/database-schema#quantity]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5116
      nullCount: 0
      distinctCount: 5116
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 6380
    claim:
    - '@id': tables/quantity#col-quantity-id-description
      '@type': Claim
      statement: the unique identifier for the quantity
      about: tables/quantity#col-quantity-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#quantity-quantity-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/quantity#col-recipe-id
    '@type': Column
    name: recipe_id
    belongsToTable: tables/quantity
    sqlType: bigint
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: quantity.recipe_id
    evidence: [references/database-schema#quantity]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5116
      nullCount: 24
      distinctCount: 843
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 214
      maxValue: 1436
    claim:
    - '@id': tables/quantity#col-recipe-id-description
      '@type': Claim
      statement: the id of the recipe
      about: tables/quantity#col-recipe-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#quantity-recipe-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/quantity#col-ingredient-id
    '@type': Column
    name: ingredient_id
    belongsToTable: tables/quantity
    sqlType: bigint
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: quantity.ingredient_id
    evidence: [references/database-schema#quantity]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5116
      nullCount: 24
      distinctCount: 1103
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 4502
    claim:
    - '@id': tables/quantity#col-ingredient-id-description
      '@type': Claim
      statement: the id of the ingredient
      about: tables/quantity#col-ingredient-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#quantity-ingredient-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/quantity#col-max-qty
    '@type': Column
    name: max_qty
    belongsToTable: tables/quantity
    sqlType: real
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: quantity.max_qty
    evidence: [references/database-schema#quantity]
    altLabel: maximum quantity
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5116
      nullCount: 24
      distinctCount: 62
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '750.0', '@type': 'xsd:decimal'}
      frequentValue:
      - {'@type': ValueCount, storedValue: {'@value': '1.0', '@type': 'xsd:decimal'}, valueRowCount: 1464}
      - {'@type': ValueCount, storedValue: {'@value': '0.5', '@type': 'xsd:decimal'}, valueRowCount: 832}
      - {'@type': ValueCount, storedValue: {'@value': '2.0', '@type': 'xsd:decimal'}, valueRowCount: 737}
      - {'@type': ValueCount, storedValue: {'@value': '0.25', '@type': 'xsd:decimal'}, valueRowCount: 619}
      - {'@type': ValueCount, storedValue: {'@value': '3.0', '@type': 'xsd:decimal'}, valueRowCount: 233}
      - {'@type': ValueCount, storedValue: {'@value': '1.5', '@type': 'xsd:decimal'}, valueRowCount: 178}
      - {'@type': ValueCount, storedValue: {'@value': '4.0', '@type': 'xsd:decimal'}, valueRowCount: 166}
      - {'@type': ValueCount, storedValue: {'@value': '0.75', '@type': 'xsd:decimal'}, valueRowCount: 154}
      - {'@type': ValueCount, storedValue: {'@value': '0.33', '@type': 'xsd:decimal'}, valueRowCount: 127}
      - {'@type': ValueCount, storedValue: {'@value': '0.13', '@type': 'xsd:decimal'}, valueRowCount: 96}
      frequentValuesComplete: false
    claim:
    - '@id': tables/quantity#col-max-qty-description
      '@type': Claim
      statement: the max quantity of the ingredient
      about: tables/quantity#col-max-qty
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#quantity-max-qty]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/quantity#col-max-qty-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit; its unit is given per row in `unit`, so numbers stored in different units are not summed as they are, but can be after a documented conversion to one unit. The max quantity of an ingredient is an amount that can be summed over rows that share the same unit and ingredient.'
      about: tables/quantity#col-max-qty
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#quantity, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      unitSelector: tables/quantity#col-unit
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/quantity#col-min-qty
    '@type': Column
    name: min_qty
    belongsToTable: tables/quantity
    sqlType: real
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: quantity.min_qty
    evidence: [references/database-schema#quantity]
    altLabel: minimum quantity
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5116
      nullCount: 24
      distinctCount: 62
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '750.0', '@type': 'xsd:decimal'}
      frequentValue:
      - {'@type': ValueCount, storedValue: {'@value': '1.0', '@type': 'xsd:decimal'}, valueRowCount: 1468}
      - {'@type': ValueCount, storedValue: {'@value': '0.5', '@type': 'xsd:decimal'}, valueRowCount: 834}
      - {'@type': ValueCount, storedValue: {'@value': '2.0', '@type': 'xsd:decimal'}, valueRowCount: 736}
      - {'@type': ValueCount, storedValue: {'@value': '0.25', '@type': 'xsd:decimal'}, valueRowCount: 621}
      - {'@type': ValueCount, storedValue: {'@value': '3.0', '@type': 'xsd:decimal'}, valueRowCount: 233}
      - {'@type': ValueCount, storedValue: {'@value': '1.5', '@type': 'xsd:decimal'}, valueRowCount: 174}
      - {'@type': ValueCount, storedValue: {'@value': '4.0', '@type': 'xsd:decimal'}, valueRowCount: 163}
      - {'@type': ValueCount, storedValue: {'@value': '0.75', '@type': 'xsd:decimal'}, valueRowCount: 153}
      - {'@type': ValueCount, storedValue: {'@value': '0.33', '@type': 'xsd:decimal'}, valueRowCount: 128}
      - {'@type': ValueCount, storedValue: {'@value': '0.13', '@type': 'xsd:decimal'}, valueRowCount: 97}
      frequentValuesComplete: false
    claim:
    - '@id': tables/quantity#col-min-qty-description
      '@type': Claim
      statement: the min quantity of the ingredient
      about: tables/quantity#col-min-qty
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#quantity-min-qty]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/quantity#col-min-qty-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit; its unit is given per row in `unit`, so numbers stored in different units are not summed as they are, but can be after a documented conversion to one unit. The min quantity of an ingredient is an amount that can be summed over rows that share the same unit and ingredient.'
      about: tables/quantity#col-min-qty
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#quantity, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      unitSelector: tables/quantity#col-unit
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/quantity#col-unit
    '@type': Column
    name: unit
    belongsToTable: tables/quantity
    sqlType: text
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: quantity.unit
    evidence: [references/database-schema#quantity]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5116
      nullCount: 24
      distinctCount: 46
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 10 oz. can(s)
      maxValue: whole
      frequentValue:
      - {'@type': ValueCount, storedValue: cup(s), valueRowCount: 1943}
      - {'@type': ValueCount, storedValue: teaspoon(s), valueRowCount: 1227}
      - {'@type': ValueCount, storedValue: tablespoon(s), valueRowCount: 930}
      - {'@type': ValueCount, storedValue: pound(s), valueRowCount: 349}
      - {'@type': ValueCount, storedValue: ounce(s), valueRowCount: 286}
      - {'@type': ValueCount, storedValue: dash(es), valueRowCount: 48}
      - {'@type': ValueCount, storedValue: clove(s), valueRowCount: 42}
      - {'@type': ValueCount, storedValue: fl. ounce(s), valueRowCount: 37}
      - {'@type': ValueCount, storedValue: 10 oz. package(s), valueRowCount: 25}
      - {'@type': ValueCount, storedValue: envelope(s), valueRowCount: 18}
      frequentValuesComplete: false
    claim:
    - '@id': tables/quantity#col-unit-description
      '@type': Claim
      statement: the unit of the ingredient
      about: tables/quantity#col-unit
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#quantity-unit]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/quantity#col-preparation
    '@type': Column
    name: preparation
    belongsToTable: tables/quantity
    sqlType: text
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: quantity.preparation
    evidence: [references/database-schema#quantity]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5116
      nullCount: 3214
      distinctCount: 567
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1/2-inch thick
      maxValue: yam-type, peeled, sliced 1/4-inch thick
      frequentValue:
      - {'@type': ValueCount, storedValue: chopped, valueRowCount: 294}
      - {'@type': ValueCount, storedValue: sliced, valueRowCount: 133}
      - {'@type': ValueCount, storedValue: grated, valueRowCount: 94}
      frequentValuesComplete: false
    claim:
    - '@id': tables/quantity#col-preparation-description
      '@type': Claim
      statement: The preparation describes how the ingredient should be preprocessed before use, and 'No data' means the ingredient doesn't need preprocessing.
      about: tables/quantity#col-preparation
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#quantity-preparation]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: '''No data'' means the ingredient doesn''t need preprocessing.'
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/quantity#col-preparation-missing-values
      '@type': Claim
      statement: 'Missing values (placeholder text ''No data''): the ingredient doesn''t need preprocessing. Stored: 3214 SQL NULL, 0 empty strings, 0 rows ''No data''.'
      about: tables/quantity#col-preparation
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#quantity-preparation]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: '''No data'' means the ingredient doesn''t need preprocessing.'
      assessment: {'@type': Assessment, supportState: supported, rationale: 'The documented placeholder ''No data'' does not occur in the column. Critic: The record claims missing values are placeholder text ''No data'', but measuredInDatabase shows 3214 SQL NULLs and 0 rows with ''No data'', so the claim is contradicted by the data.'}
  - '@id': tables/quantity#col-optional
    '@type': Column
    name: optional
    belongsToTable: tables/quantity
    sqlType: text
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: quantity.optional
    evidence: [references/database-schema#quantity]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5116
      nullCount: 24
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 'FALSE'
      maxValue: 'TRUE'
      frequentValue:
      - {'@type': ValueCount, storedValue: 'FALSE', valueRowCount: 5046}
      - {'@type': ValueCount, storedValue: 'TRUE', valueRowCount: 46}
      frequentValuesComplete: true
    claim:
    - '@id': tables/quantity#col-optional-description
      '@type': Claim
      statement: whether the ingredient is optional
      about: tables/quantity#col-optional
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#quantity-optional]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [quantity_id]
foreignKey: [mappings/quantity-ingredient-id-to-ingredient, mappings/quantity-recipe-id-to-nutrition, mappings/quantity-recipe-id-to-recipe]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 5116
claim:
- '@id': tables/quantity#row-meaning
  '@type': Claim
  statement: A row represents the amount of a specific ingredient used in a specific recipe, including the quantity range, unit, preparation, and whether the ingredient is optional.
  about: tables/quantity
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#quantity, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/quantity#table-description
  '@type': Claim
  statement: The Quantity table links recipes to their ingredients and specifies how much of each ingredient is needed. It includes the minimum and maximum quantity, the unit of measure, any preparation instructions, and whether the ingredient is optional. This table appears to be the core of recipe ingredient specifications.
  about: tables/quantity
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#quantity, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/quantity#gap-3
  '@type': KnowledgeGap
  label: Unit of quantity columns
  description: Which unit do the quantity columns of `quantity` use?
  scope: scopes/snapshot-v1
  about: [tables/quantity#col-max-qty, tables/quantity#col-min-qty]
- '@id': tables/quantity#gap-5
  '@type': KnowledgeGap
  label: Meaning of optional flag
  description: What do the values of `quantity.optional` mean?
  scope: scopes/snapshot-v1
  about: [tables/quantity#col-optional]
---

# Table `quantity`

- **row meaning** (candidate, hypothesized, model-proposal): A row represents the amount of a specific ingredient used in a specific recipe, including the quantity range, unit, preparation, and whether the ingredient is optional.
- **table description** (candidate, hypothesized, model-proposal): The Quantity table links recipes to their ingredients and specifies how much of each ingredient is needed. It includes the minimum and maximum quantity, the unit of measure, any preparation instructions, and whether the ingredient is optional. This table appears to be the core of recipe ingredient specifications.

Each row is one [ingredient quantity](../concepts/ingredient-quantity.md) (candidate): An ingredient quantity is the amount of a specific ingredient used in a specific recipe, including the quantity range, unit, preparation, and whether the ingredient is optional.

Rows: 5116.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `quantity_id` | bigint | PK | 0 | 5116 | 1 | 6380 |  | the unique identifier for the quantity (accepted, documented, verbatim) |
| `recipe_id` | bigint | FK | 24 | 843 | 214 | 1436 |  | the id of the recipe (accepted, documented, verbatim) <br> refers to concept [recipe](../concepts/recipe.md): recipe in which the ingredient quantity is used (candidate); a recipe is named by `recipe.title` |
| `ingredient_id` | bigint | FK | 24 | 1103 | 1 | 4502 |  | the id of the ingredient (accepted, documented, verbatim) <br> refers to concept [ingredient](../concepts/ingredient.md): ingredient used in the recipe quantity (candidate); a ingredient is named by `ingredient.name` |
| `max_qty` | real |  | 24 | 62 | 0.0 | 750.0 | 10 most frequent of 62 values, 90% of the non-NULL rows: `1.0` (1464), `0.5` (832), `2.0` (737), `0.25` (619), `3.0` (233), `1.5` (178), `4.0` (166), `0.75` (154), `0.33` (127), `0.13` (96) | the max quantity of the ingredient (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit; its unit is given per row in `unit`, so numbers stored in different units are not summed as they are, but can be after a documented conversion to one unit. The max quantity of an ingredient is an amount that can be summed over rows that share the same unit and ingredient. (candidate, hypothesized, model-proposal, data check not-possible) |
| `min_qty` | real |  | 24 | 62 | 0.0 | 750.0 | 10 most frequent of 62 values, 90% of the non-NULL rows: `1.0` (1468), `0.5` (834), `2.0` (736), `0.25` (621), `3.0` (233), `1.5` (174), `4.0` (163), `0.75` (153), `0.33` (128), `0.13` (97) | the min quantity of the ingredient (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit; its unit is given per row in `unit`, so numbers stored in different units are not summed as they are, but can be after a documented conversion to one unit. The min quantity of an ingredient is an amount that can be summed over rows that share the same unit and ingredient. (candidate, hypothesized, model-proposal, data check not-possible) |
| `unit` | text |  | 24 | 46 | 10 oz. can(s) | whole | 10 most frequent of 46 values, 96% of the non-NULL rows: `cup(s)` (1943), `teaspoon(s)` (1227), `tablespoon(s)` (930), `pound(s)` (349), `ounce(s)` (286), `dash(es)` (48), `clove(s)` (42), `fl. ounce(s)` (37), `10 oz. package(s)` (25), `envelope(s)` (18) | the unit of the ingredient (accepted, documented, verbatim) |
| `preparation` | text |  | 3214 | 567 | 1/2-inch thick | yam-type, peeled, sliced 1/4-inch thick | 3 most frequent of 567 values, 27% of the non-NULL rows: `chopped` (294), `sliced` (133), `grated` (94) | The preparation describes how the ingredient should be preprocessed before use, and 'No data' means the ingredient doesn't need preprocessing. (candidate, documented, model-extraction, data check not-possible) Quote: “'No data' means the ingredient doesn't need preprocessing.” <br> missing-values: Missing values (placeholder text 'No data'): the ingredient doesn't need preprocessing. Stored: 3214 SQL NULL, 0 empty strings, 0 rows 'No data'. (candidate, documented, model-extraction, data check not-possible) Quote: “'No data' means the ingredient doesn't need preprocessing.” Note: The documented placeholder 'No data' does not occur in the column. Critic: The record claims missing values are placeholder text 'No data', but measuredInDatabase shows 3214 SQL NULLs and 0 rows with 'No data', so the claim is contradicted by the data. |
| `optional` | text |  | 24 | 2 | FALSE | TRUE | all 2 values: `FALSE` (5046), `TRUE` (46) | whether the ingredient is optional (accepted, documented, verbatim) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Documented alternative names: `max_qty`: maximum quantity; `min_qty`: minimum quantity

## Relationships

- [quantity.ingredient_id → ingredient.ingredient_id](../mappings/quantity-ingredient-id-to-ingredient.md) (accepted, declared): *ingredient* (inverse *quantity records*), the `ingredient` row is the ingredient used in the recipe quantity ([ingredient](../concepts/ingredient.md))
- [quantity.recipe_id → nutrition.recipe_id](../mappings/quantity-recipe-id-to-nutrition.md) (accepted, declared)
- [quantity.recipe_id → recipe.recipe_id](../mappings/quantity-recipe-id-to-recipe.md) (accepted, declared): *recipe* (inverse *quantity records*), the `recipe` row is the recipe in which the ingredient quantity is used ([recipe](../concepts/recipe.md))

## Open questions

Raised by the builder model; the documentation does not answer them.

- Which unit do the quantity columns of `quantity` use? Affects: quantity.max_qty, quantity.min_qty.
- What do the values of `quantity.optional` mean? Affects: quantity.optional.
