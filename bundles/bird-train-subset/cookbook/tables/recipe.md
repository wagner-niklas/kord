---
type: table
title: Recipe
description: SQLite table Recipe with 11 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset/cookbook/
'@id': tables/recipe
'@type': Table
isPartOf: ./
page: tables/recipe.md
generated: {'@id': activities/build-bird-train-subset-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://cookbook/Recipe
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/recipe#col-recipe-id
    '@type': Column
    name: recipe_id
    belongsToTable: tables/recipe
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: false
    datatype: xsd:integer
    label: Recipe.recipe_id
    evidence: [references/database-schema#recipe]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1031
      nullCount: 0
      distinctCount: 1031
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 214
      maxValue: 1589
    claim:
    - '@id': tables/recipe#col-recipe-id-description
      '@type': Claim
      statement: the unique identifier for the recipe
      about: tables/recipe#col-recipe-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#recipe-recipe-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/recipe#col-title
    '@type': Column
    name: title
    belongsToTable: tables/recipe
    sqlType: TEXT
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: Recipe.title
    evidence: [references/database-schema#recipe]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1031
      nullCount: 153
      distinctCount: 878
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: ' -Dried, Unsalted Pecan Halves- '
      maxValue: Zucchini
    claim:
    - '@id': tables/recipe#col-title-description
      '@type': Claim
      statement: the title of the recipe
      about: tables/recipe#col-title
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#recipe-title]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/recipe#col-subtitle
    '@type': Column
    name: subtitle
    belongsToTable: tables/recipe
    sqlType: TEXT
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: Recipe.subtitle
    evidence: [references/database-schema#recipe]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1031
      nullCount: 996
      distinctCount: 35
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: (Dinner Party Bake or Barbecue)
      maxValue: with Zinfandel Sauce
    claim:
    - '@id': tables/recipe#col-subtitle-description
      '@type': Claim
      statement: the subtitle of the recipe
      about: tables/recipe#col-subtitle
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#recipe-subtitle]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/recipe#col-servings
    '@type': Column
    name: servings
    belongsToTable: tables/recipe
    sqlType: INTEGER
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Recipe.servings
    evidence: [references/database-schema#recipe]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1031
      nullCount: 153
      distinctCount: 22
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 102
      frequentValue:
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 460}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 185}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 103}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 27}
      - {'@type': ValueCount, storedValue: 12, valueRowCount: 23}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 14}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 13}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 9}
      - {'@type': ValueCount, storedValue: 16, valueRowCount: 8}
      - {'@type': ValueCount, storedValue: 14, valueRowCount: 5}
      frequentValuesComplete: false
    claim:
    - '@id': tables/recipe#col-servings-description
      '@type': Claim
      statement: the number of people the recipe can serve
      about: tables/recipe#col-servings
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#recipe-servings]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/recipe#col-servings-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Servings is a count of people a recipe serves, and summing servings across recipes gives a total number of servings.'
      about: tables/recipe#col-servings
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#recipe, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown, rationale: 'Not resolved: the table stores a unit per row in `yield_unit` (57 distinct values); whether it applies to `servings`, and so whether its rows share a unit, is not stated.'}
  - '@id': tables/recipe#col-yield-unit
    '@type': Column
    name: yield_unit
    belongsToTable: tables/recipe
    sqlType: TEXT
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: Recipe.yield_unit
    evidence: [references/database-schema#recipe]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1031
      nullCount: 912
      distinctCount: 57
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '0'
      maxValue: ounce
      frequentValue:
      - {'@type': ValueCount, storedValue: 1 cake, valueRowCount: 12}
      - {'@type': ValueCount, storedValue: 2 cups, valueRowCount: 12}
      - {'@type': ValueCount, storedValue: 1 pie, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: 4 cups, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: '1', valueRowCount: 6}
      - {'@type': ValueCount, storedValue: 1 cup, valueRowCount: 5}
      - {'@type': ValueCount, storedValue: '0', valueRowCount: 4}
      - {'@type': ValueCount, storedValue: 1 1/4 cups, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: 1 quart, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: 3 dozen, valueRowCount: 3}
      frequentValuesComplete: false
    claim:
    - '@id': tables/recipe#col-yield-unit-description
      '@type': Claim
      statement: the unit of the yield for the recipe
      about: tables/recipe#col-yield-unit
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#recipe-yield-unit]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/recipe#col-prep-min
    '@type': Column
    name: prep_min
    belongsToTable: tables/recipe
    sqlType: INTEGER
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Recipe.prep_min
    evidence: [references/database-schema#recipe]
    altLabel: preparation minute
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1031
      nullCount: 153
      distinctCount: 42
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 1455
      frequentValue:
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 201}
      - {'@type': ValueCount, storedValue: 15, valueRowCount: 194}
      - {'@type': ValueCount, storedValue: 20, valueRowCount: 132}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 87}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 82}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 38}
      - {'@type': ValueCount, storedValue: 30, valueRowCount: 31}
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 20}
      - {'@type': ValueCount, storedValue: 25, valueRowCount: 19}
      - {'@type': ValueCount, storedValue: 240, valueRowCount: 15}
      frequentValuesComplete: false
    claim:
    - '@id': tables/recipe#col-prep-min-description
      '@type': Claim
      statement: the preparation minute of the recipe
      about: tables/recipe#col-prep-min
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#recipe-prep-min]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/recipe#col-prep-min-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Preparation minutes are durations that can be summed across recipes to get total preparation time.'
      about: tables/recipe#col-prep-min
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#recipe, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown, rationale: 'Not resolved: the table stores a unit per row in `yield_unit` (57 distinct values); whether it applies to `prep_min`, and so whether its rows share a unit, is not stated.'}
  - '@id': tables/recipe#col-cook-min
    '@type': Column
    name: cook_min
    belongsToTable: tables/recipe
    sqlType: INTEGER
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Recipe.cook_min
    evidence: [references/database-schema#recipe]
    altLabel: cooked minute
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1031
      nullCount: 153
      distinctCount: 62
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 900
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 277}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 81}
      - {'@type': ValueCount, storedValue: 15, valueRowCount: 66}
      - {'@type': ValueCount, storedValue: 20, valueRowCount: 51}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 49}
      - {'@type': ValueCount, storedValue: 30, valueRowCount: 39}
      - {'@type': ValueCount, storedValue: 25, valueRowCount: 35}
      - {'@type': ValueCount, storedValue: 60, valueRowCount: 30}
      - {'@type': ValueCount, storedValue: 40, valueRowCount: 24}
      - {'@type': ValueCount, storedValue: 45, valueRowCount: 21}
      frequentValuesComplete: false
    claim:
    - '@id': tables/recipe#col-cook-min-description
      '@type': Claim
      statement: the cooked minute of the recipe
      about: tables/recipe#col-cook-min
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#recipe-cook-min]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/recipe#col-cook-min-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Cooking minutes are durations that can be summed across recipes to get total cooking time.'
      about: tables/recipe#col-cook-min
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#recipe, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown, rationale: 'Not resolved: the table stores a unit per row in `yield_unit` (57 distinct values); whether it applies to `cook_min`, and so whether its rows share a unit, is not stated.'}
  - '@id': tables/recipe#col-stnd-min
    '@type': Column
    name: stnd_min
    belongsToTable: tables/recipe
    sqlType: INTEGER
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Recipe.stnd_min
    evidence: [references/database-schema#recipe]
    altLabel: stand minute
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1031
      nullCount: 153
      distinctCount: 38
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 2880
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 692}
      - {'@type': ValueCount, storedValue: 60, valueRowCount: 39}
      - {'@type': ValueCount, storedValue: 120, valueRowCount: 25}
      - {'@type': ValueCount, storedValue: 30, valueRowCount: 19}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 14}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 12}
      - {'@type': ValueCount, storedValue: 180, valueRowCount: 11}
      - {'@type': ValueCount, storedValue: 240, valueRowCount: 11}
      - {'@type': ValueCount, storedValue: 15, valueRowCount: 6}
      - {'@type': ValueCount, storedValue: 20, valueRowCount: 6}
      frequentValuesComplete: false
    claim:
    - '@id': tables/recipe#col-stnd-min-description
      '@type': Claim
      statement: the stand minute of the price
      about: tables/recipe#col-stnd-min
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#recipe-stnd-min]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The description ''the stand minute of the price'' is nonsensical and contradicts the passage''s own value description that stnd_min is the time to take the dish away from the heat source.'}
    - '@id': tables/recipe#col-stnd-min-unit
      '@type': Claim
      statement: 'Unit: minute'
      about: tables/recipe#col-stnd-min
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#recipe-stnd-min]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: the stand minute of the price
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/recipe#col-stnd-min-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Stand minutes are durations that can be summed across recipes to get total standing time.'
      about: tables/recipe#col-stnd-min
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#recipe, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown, rationale: 'Not resolved: the table stores a unit per row in `yield_unit` (57 distinct values); whether it applies to `stnd_min`, and so whether its rows share a unit, is not stated.'}
  - '@id': tables/recipe#col-source
    '@type': Column
    name: source
    belongsToTable: tables/recipe
    sqlType: TEXT
    position: 9
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: Recipe.source
    evidence: [references/database-schema#recipe]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1031
      nullCount: 392
      distinctCount: 109
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: ' General Mills, Inc. '
      maxValue: Wisconsin Milk Marketing Board
      frequentValue:
      - {'@type': ValueCount, storedValue: The California Tree Fruit Agreement, valueRowCount: 59}
      - {'@type': ValueCount, storedValue: USA Rice Council, valueRowCount: 56}
      - {'@type': ValueCount, storedValue: Produce for Better Health Foundation and 5 a Day, valueRowCount: 33}
      frequentValuesComplete: false
    claim:
    - '@id': tables/recipe#col-source-description
      '@type': Claim
      statement: the source of the recipe
      about: tables/recipe#col-source
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#recipe-source]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/recipe#col-intro
    '@type': Column
    name: intro
    belongsToTable: tables/recipe
    sqlType: TEXT
    position: 10
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: Recipe.intro
    evidence: [references/database-schema#recipe]
    altLabel: introduction
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1031
      nullCount: 703
      distinctCount: 328
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: A Southern side dish that's always delicious.
      maxValue: Your microwave turns a can of cherry pie filling into a quick hot dessert.
    claim:
    - '@id': tables/recipe#col-intro-description
      '@type': Claim
      statement: the introduction of the recipe
      about: tables/recipe#col-intro
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#recipe-intro]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/recipe#col-directions
    '@type': Column
    name: directions
    belongsToTable: tables/recipe
    sqlType: TEXT
    position: 11
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: Recipe.directions
    evidence: [references/database-schema#recipe]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1031
      nullCount: 217
      distinctCount: 776
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: Alternate fish and pear cubes on skewers. In small saucepan, mix water and cornstarch. Heat to boiling, stirring constantly. Cook until thickened. Remove from heat. Stir in remaining ingredients to create Pepper Baste. Let cool. Brush fish and pears generously with Pepper Baste. Broil 4 inches from heat source, turning once, 6 to 8 minutes or until fish is no longer translucent and flakes with fork. Serve with lime wedges.
      maxValue: You may use any variety of cooked or canned (one 16 ounce can) beans. Melt together chocolate and butter. Mix in thoroughly drained and mashed beans, vanilla and sugar. Place in large, buttered, shallow cookie pan and refrigerate. Cut into 48 pieces. Makes 2 1/2 to 3 pounds of fudge.
    claim:
    - '@id': tables/recipe#col-directions-description
      '@type': Claim
      statement: the directions of the recipe
      about: tables/recipe#col-directions
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#recipe-directions]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [recipe_id]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 1031
claim:
- '@id': tables/recipe#row-meaning
  '@type': Claim
  statement: Each row represents a single recipe with its title, serving size, preparation and cooking times, source, and instructions.
  about: tables/recipe
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#recipe, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/recipe#table-description
  '@type': Claim
  statement: The Recipe table contains information about individual recipes, including their titles, subtitles, serving sizes, yield units, preparation, cooking, and standing times, sources, introductions, and directions. It appears to be a collection of recipes from various food organizations and marketing boards.
  about: tables/recipe
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#recipe, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `Recipe`

- **row meaning** (candidate, hypothesized, model-proposal): Each row represents a single recipe with its title, serving size, preparation and cooking times, source, and instructions.
- **table description** (candidate, hypothesized, model-proposal): The Recipe table contains information about individual recipes, including their titles, subtitles, serving sizes, yield units, preparation, cooking, and standing times, sources, introductions, and directions. It appears to be a collection of recipes from various food organizations and marketing boards.

Each row is one [recipe](../concepts/recipe.md) (candidate): A recipe is a set of instructions and metadata for preparing a dish, identified by recipe_id, and referenced by nutrition and quantity records. Named by `title`.

Rows: 1031.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `recipe_id` | INTEGER | PK | 0 | 1031 | 214 | 1589 |  | the unique identifier for the recipe (accepted, documented, verbatim) |
| `title` | TEXT |  | 153 | 878 |  -Dried, Unsalted Pecan Halves-  | Zucchini |  | the title of the recipe (accepted, documented, verbatim) <br> names concept [recipe](../concepts/recipe.md): name of the recipe, derived from the column name and its distinct values, not stated by a document or the model (candidate) |
| `subtitle` | TEXT |  | 996 | 35 | (Dinner Party Bake or Barbecue) | with Zinfandel Sauce |  | the subtitle of the recipe (accepted, documented, verbatim) |
| `servings` | INTEGER |  | 153 | 22 | 1 | 102 | 10 most frequent of 22 values, 96% of the non-NULL rows: `4` (460), `6` (185), `8` (103), `2` (27), `12` (23), `10` (14), `1` (13), `3` (9), `16` (8), `14` (5) | the number of people the recipe can serve (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Servings is a count of people a recipe serves, and summing servings across recipes gives a total number of servings. (candidate, hypothesized, model-proposal, data check not-possible) Note: Not resolved: the table stores a unit per row in `yield_unit` (57 distinct values); whether it applies to `servings`, and so whether its rows share a unit, is not stated. |
| `yield_unit` | TEXT |  | 912 | 57 | 0 | ounce | 10 most frequent of 57 values, 52% of the non-NULL rows: `1 cake` (12), `2 cups` (12), `1 pie` (7), `4 cups` (7), `1` (6), `1 cup` (5), `0` (4), `1 1/4 cups` (3), `1 quart` (3), `3 dozen` (3) | the unit of the yield for the recipe (accepted, documented, verbatim) |
| `prep_min` | INTEGER |  | 153 | 42 | 0 | 1455 | 10 most frequent of 42 values, 93% of the non-NULL rows: `10` (201), `15` (194), `20` (132), `5` (87), `3` (82), `2` (38), `30` (31), `0` (20), `25` (19), `240` (15) | the preparation minute of the recipe (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Preparation minutes are durations that can be summed across recipes to get total preparation time. (candidate, hypothesized, model-proposal, data check not-possible) Note: Not resolved: the table stores a unit per row in `yield_unit` (57 distinct values); whether it applies to `prep_min`, and so whether its rows share a unit, is not stated. |
| `cook_min` | INTEGER |  | 153 | 62 | 0 | 900 | 10 most frequent of 62 values, 76% of the non-NULL rows: `0` (277), `10` (81), `15` (66), `20` (51), `5` (49), `30` (39), `25` (35), `60` (30), `40` (24), `45` (21) | the cooked minute of the recipe (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Cooking minutes are durations that can be summed across recipes to get total cooking time. (candidate, hypothesized, model-proposal, data check not-possible) Note: Not resolved: the table stores a unit per row in `yield_unit` (57 distinct values); whether it applies to `cook_min`, and so whether its rows share a unit, is not stated. |
| `stnd_min` | INTEGER |  | 153 | 38 | 0 | 2880 | 10 most frequent of 38 values, 95% of the non-NULL rows: `0` (692), `60` (39), `120` (25), `30` (19), `5` (14), `10` (12), `180` (11), `240` (11), `15` (6), `20` (6) | the stand minute of the price (accepted, documented, verbatim) Note: Critic: The description 'the stand minute of the price' is nonsensical and contradicts the passage's own value description that stnd_min is the time to take the dish away from the heat source. <br> Unit: minute (candidate, documented, model-extraction, data check not-possible) Quote: “the stand minute of the price” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Stand minutes are durations that can be summed across recipes to get total standing time. (candidate, hypothesized, model-proposal, data check not-possible) Note: Not resolved: the table stores a unit per row in `yield_unit` (57 distinct values); whether it applies to `stnd_min`, and so whether its rows share a unit, is not stated. |
| `source` | TEXT |  | 392 | 109 |  General Mills, Inc.  | Wisconsin Milk Marketing Board | 3 most frequent of 109 values, 23% of the non-NULL rows: `The California Tree Fruit Agreement` (59), `USA Rice Council` (56), `Produce for Better Health Foundation and 5 a Day` (33) | the source of the recipe (accepted, documented, verbatim) |
| `intro` | TEXT |  | 703 | 328 | A Southern side dish that's always delic… | Your microwave turns a can of cherry pie… |  | the introduction of the recipe (accepted, documented, verbatim) |
| `directions` | TEXT |  | 217 | 776 | Alternate fish and pear cubes on skewers… | You may use any variety of cooked or can… |  | the directions of the recipe (accepted, documented, verbatim) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Documented alternative names: `prep_min`: preparation minute; `cook_min`: cooked minute; `stnd_min`: stand minute; `intro`: introduction

## Relationships

- [Nutrition.recipe_id → Recipe.recipe_id](../mappings/nutrition-recipe-id-to-recipe.md) (accepted, declared): *recipe* (inverse *nutrition records*), the `Recipe` row is the recipe whose nutritional content is recorded ([recipe](../concepts/recipe.md))
- [Quantity.recipe_id → Recipe.recipe_id](../mappings/quantity-recipe-id-to-recipe.md) (accepted, declared): *recipe* (inverse *quantity records*), the `Recipe` row is the recipe in which the ingredient quantity is used ([recipe](../concepts/recipe.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`Quantity`](../tables/quantity.md) to [`Ingredient`](../tables/ingredient.md), [`Nutrition`](../tables/nutrition.md); `Quantity` rows per `Recipe` row that has any (`Quantity.recipe_id`: 6.0 on average).

## Values and rules

- Rule: [total time of the recipe](../rules/total-time-of-the-recipe.md)
