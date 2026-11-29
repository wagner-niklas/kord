---
type: table
title: nutrition
description: PostgreSQL table nutrition with 16 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cookbook/
'@id': tables/nutrition
'@type': Table
isPartOf: ./
page: tables/nutrition.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://cookbook/nutrition
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/nutrition#col-recipe-id
    '@type': Column
    name: recipe_id
    belongsToTable: tables/nutrition
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: nutrition.recipe_id
    evidence: [references/database-schema#nutrition]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 878
      nullCount: 0
      distinctCount: 878
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 214
      maxValue: 1436
    claim:
    - '@id': tables/nutrition#col-recipe-id-description
      '@type': Claim
      statement: the id of the recipe
      about: tables/nutrition#col-recipe-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#nutrition-recipe-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/nutrition#col-protein
    '@type': Column
    name: protein
    belongsToTable: tables/nutrition
    sqlType: real
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: nutrition.protein
    evidence: [references/database-schema#nutrition]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 878
      nullCount: 0
      distinctCount: 708
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '105.65', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/nutrition#col-protein-description
      '@type': Claim
      statement: the protein content in the recipe
      about: tables/nutrition#col-protein
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#nutrition-protein]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/nutrition#col-protein-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Protein content per recipe is an amount that can be summed across recipes.'
      about: tables/nutrition#col-protein
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#nutrition, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/nutrition#col-carbo
    '@type': Column
    name: carbo
    belongsToTable: tables/nutrition
    sqlType: real
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: nutrition.carbo
    evidence: [references/database-schema#nutrition]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 878
      nullCount: 0
      distinctCount: 815
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '116.78', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/nutrition#col-carbo-description
      '@type': Claim
      statement: the carbo content in the recipe
      about: tables/nutrition#col-carbo
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#nutrition-carbo]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/nutrition#col-carbo-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Carbohydrate content per recipe is an amount that can be summed across recipes.'
      about: tables/nutrition#col-carbo
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#nutrition, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/nutrition#col-alcohol
    '@type': Column
    name: alcohol
    belongsToTable: tables/nutrition
    sqlType: real
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: nutrition.alcohol
    evidence: [references/database-schema#nutrition]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 878
      nullCount: 0
      distinctCount: 51
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '14.63', '@type': 'xsd:decimal'}
      frequentValue:
      - {'@type': ValueCount, storedValue: {'@value': '0.0', '@type': 'xsd:decimal'}, valueRowCount: 791}
      - {'@type': ValueCount, storedValue: {'@value': '2.7', '@type': 'xsd:decimal'}, valueRowCount: 8}
      - {'@type': ValueCount, storedValue: {'@value': '0.67', '@type': 'xsd:decimal'}, valueRowCount: 4}
      - {'@type': ValueCount, storedValue: {'@value': '1.2', '@type': 'xsd:decimal'}, valueRowCount: 4}
      - {'@type': ValueCount, storedValue: {'@value': '2.74', '@type': 'xsd:decimal'}, valueRowCount: 4}
      - {'@type': ValueCount, storedValue: {'@value': '0.45', '@type': 'xsd:decimal'}, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: {'@value': '1.15', '@type': 'xsd:decimal'}, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: {'@value': '1.8', '@type': 'xsd:decimal'}, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: {'@value': '1.83', '@type': 'xsd:decimal'}, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: {'@value': '5.39', '@type': 'xsd:decimal'}, valueRowCount: 3}
      frequentValuesComplete: false
    claim:
    - '@id': tables/nutrition#col-alcohol-description
      '@type': Claim
      statement: the alcohol content in the recipe
      about: tables/nutrition#col-alcohol
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#nutrition-alcohol]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/nutrition#col-alcohol-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Alcohol content per recipe is an amount that can be summed across recipes.'
      about: tables/nutrition#col-alcohol
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#nutrition, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/nutrition#col-total-fat
    '@type': Column
    name: total_fat
    belongsToTable: tables/nutrition
    sqlType: real
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: nutrition.total_fat
    evidence: [references/database-schema#nutrition]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 878
      nullCount: 0
      distinctCount: 614
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '53.23', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/nutrition#col-total-fat-description
      '@type': Claim
      statement: the total fat content in the recipe
      about: tables/nutrition#col-total-fat
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#nutrition-total-fat]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/nutrition#col-total-fat-scale
      '@type': Claim
      statement: 'Scale: higher --> higher possibility to gain weight'
      about: tables/nutrition#col-total-fat
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#nutrition-total-fat]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: 'commonsense evidence: higher --> higher possibility to gain weight'
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/nutrition#col-total-fat-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Total fat content per recipe is an amount that can be summed across recipes.'
      about: tables/nutrition#col-total-fat
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#nutrition, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/nutrition#col-sat-fat
    '@type': Column
    name: sat_fat
    belongsToTable: tables/nutrition
    sqlType: real
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: nutrition.sat_fat
    evidence: [references/database-schema#nutrition]
    altLabel: saturated fat
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 878
      nullCount: 0
      distinctCount: 395
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '24.49', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/nutrition#col-sat-fat-description
      '@type': Claim
      statement: the saturated fat content in the recipe
      about: tables/nutrition#col-sat-fat
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#nutrition-sat-fat]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/nutrition#col-sat-fat-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Saturated fat content per recipe is an amount that can be summed across recipes.'
      about: tables/nutrition#col-sat-fat
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#nutrition, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/nutrition#col-cholestrl
    '@type': Column
    name: cholestrl
    belongsToTable: tables/nutrition
    sqlType: real
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: nutrition.cholestrl
    evidence: [references/database-schema#nutrition]
    altLabel: cholesterol
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 878
      nullCount: 0
      distinctCount: 444
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '443.04', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/nutrition#col-cholestrl-description
      '@type': Claim
      statement: the cholesterol content in the recipe
      about: tables/nutrition#col-cholestrl
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#nutrition-cholestrl]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/nutrition#col-cholestrl-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Cholesterol content per recipe is an amount that can be summed across recipes.'
      about: tables/nutrition#col-cholestrl
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#nutrition, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/nutrition#col-sodium
    '@type': Column
    name: sodium
    belongsToTable: tables/nutrition
    sqlType: real
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: nutrition.sodium
    evidence: [references/database-schema#nutrition]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 878
      nullCount: 0
      distinctCount: 827
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '12092.6', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/nutrition#col-sodium-description
      '@type': Claim
      statement: the sodium content in the recipe
      about: tables/nutrition#col-sodium
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#nutrition-sodium]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/nutrition#col-sodium-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Sodium content per recipe is an amount that can be summed across recipes.'
      about: tables/nutrition#col-sodium
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#nutrition, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/nutrition#col-iron
    '@type': Column
    name: iron
    belongsToTable: tables/nutrition
    sqlType: real
    position: 9
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: nutrition.iron
    evidence: [references/database-schema#nutrition]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 878
      nullCount: 0
      distinctCount: 405
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '30.96', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/nutrition#col-iron-description
      '@type': Claim
      statement: the iron content in the recipe
      about: tables/nutrition#col-iron
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#nutrition-iron]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/nutrition#col-iron-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Iron content per recipe is an amount that can be summed across recipes.'
      about: tables/nutrition#col-iron
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#nutrition, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/nutrition#col-vitamin-c
    '@type': Column
    name: vitamin_c
    belongsToTable: tables/nutrition
    sqlType: real
    position: 10
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: nutrition.vitamin_c
    evidence: [references/database-schema#nutrition]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 878
      nullCount: 0
      distinctCount: 716
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '204.48', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/nutrition#col-vitamin-c-description
      '@type': Claim
      statement: the vitamin c content in the recipe
      about: tables/nutrition#col-vitamin-c
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#nutrition-vitamin-c]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/nutrition#col-vitamin-c-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Vitamin C content per recipe is an amount that can be summed across recipes.'
      about: tables/nutrition#col-vitamin-c
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#nutrition, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/nutrition#col-vitamin-a
    '@type': Column
    name: vitamin_a
    belongsToTable: tables/nutrition
    sqlType: real
    position: 11
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: nutrition.vitamin_a
    evidence: [references/database-schema#nutrition]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 878
      nullCount: 0
      distinctCount: 785
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '34745.57', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/nutrition#col-vitamin-a-description
      '@type': Claim
      statement: the vitamin a content in the recipe
      about: tables/nutrition#col-vitamin-a
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#nutrition-vitamin-a]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/nutrition#col-vitamin-a-scale
      '@type': Claim
      statement: 'Scale: higher --> beneficial to'
      about: tables/nutrition#col-vitamin-a
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#nutrition-vitamin-a]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: 'commonsense evidence:

        higher --> beneficial to'
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/nutrition#col-vitamin-a-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Vitamin A content per recipe is an amount that can be summed across recipes.'
      about: tables/nutrition#col-vitamin-a
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#nutrition, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/nutrition#col-fiber
    '@type': Column
    name: fiber
    belongsToTable: tables/nutrition
    sqlType: real
    position: 12
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: nutrition.fiber
    evidence: [references/database-schema#nutrition]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 878
      nullCount: 0
      distinctCount: 299
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '8.7', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/nutrition#col-fiber-description
      '@type': Claim
      statement: the fiber a content in the recipe
      about: tables/nutrition#col-fiber
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#nutrition-fiber]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The description ''the fiber a content in the recipe'' contains an extra ''a'' not present in the passage, which says ''the fiber content in the recipe''.'}
    - '@id': tables/nutrition#col-fiber-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Fiber content per recipe is an amount that can be summed across recipes.'
      about: tables/nutrition#col-fiber
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#nutrition, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/nutrition#col-pcnt-cal-carb
    '@type': Column
    name: pcnt_cal_carb
    belongsToTable: tables/nutrition
    sqlType: real
    position: 13
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: nutrition.pcnt_cal_carb
    evidence: [references/database-schema#nutrition]
    altLabel: percentage calculation carbo
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 878
      nullCount: 0
      distinctCount: 830
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '100.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/nutrition#col-pcnt-cal-carb-description
      '@type': Claim
      statement: percentage of carbo in total nutrient composition
      about: tables/nutrition#col-pcnt-cal-carb
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#nutrition-pcnt-cal-carb]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/nutrition#col-pcnt-cal-carb-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. A percentage of calories from carbohydrates is a ratio, so summing it across recipes is not meaningful.'
      about: tables/nutrition#col-pcnt-cal-carb
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#nutrition, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/nutrition#col-pcnt-cal-fat
    '@type': Column
    name: pcnt_cal_fat
    belongsToTable: tables/nutrition
    sqlType: real
    position: 14
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: nutrition.pcnt_cal_fat
    evidence: [references/database-schema#nutrition]
    altLabel: percentage calculation fat
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 878
      nullCount: 0
      distinctCount: 800
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '100.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/nutrition#col-pcnt-cal-fat-description
      '@type': Claim
      statement: percentage of fat in total nutrient composition
      about: tables/nutrition#col-pcnt-cal-fat
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#nutrition-pcnt-cal-fat]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/nutrition#col-pcnt-cal-fat-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. It is a percentage of fat in total nutrient composition, so summing percentages across recipes is not meaningful.'
      about: tables/nutrition#col-pcnt-cal-fat
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#nutrition, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/nutrition#col-pcnt-cal-prot
    '@type': Column
    name: pcnt_cal_prot
    belongsToTable: tables/nutrition
    sqlType: real
    position: 15
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: nutrition.pcnt_cal_prot
    evidence: [references/database-schema#nutrition]
    altLabel: percentage calculation protein
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 878
      nullCount: 0
      distinctCount: 775
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '90.24', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/nutrition#col-pcnt-cal-prot-description
      '@type': Claim
      statement: percentage of protein in total nutrient composition
      about: tables/nutrition#col-pcnt-cal-prot
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#nutrition-pcnt-cal-prot]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/nutrition#col-pcnt-cal-prot-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. It is a percentage of protein in total nutrient composition, so summing percentages across recipes is not meaningful.'
      about: tables/nutrition#col-pcnt-cal-prot
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#nutrition, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/nutrition#col-calories
    '@type': Column
    name: calories
    belongsToTable: tables/nutrition
    sqlType: real
    position: 16
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: nutrition.calories
    evidence: [references/database-schema#nutrition]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 878
      nullCount: 0
      distinctCount: 864
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '892.04', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/nutrition#col-calories-description
      '@type': Claim
      statement: the calories of the recipe
      about: tables/nutrition#col-calories
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#nutrition-calories]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/nutrition#col-calories-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. It is the calorie content of a recipe, and summing calories across recipes is meaningful.'
      about: tables/nutrition#col-calories
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#nutrition, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [recipe_id]
foreignKey: [mappings/nutrition-recipe-id-to-recipe]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 878
claim:
- '@id': tables/nutrition#row-meaning
  '@type': Claim
  statement: One row represents the nutritional content of a single recipe, identified by recipe_id.
  about: tables/nutrition
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#nutrition, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/nutrition#table-description
  '@type': Claim
  statement: The Nutrition table stores per-recipe nutrient amounts and derived calorie percentages. It contains one row per recipe, with columns for macronutrients, micronutrients, and calorie distribution. The table is linked to the Recipe table via recipe_id.
  about: tables/nutrition
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#nutrition, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/nutrition#conceptual-role
  '@type': Claim
  statement: 'Its key is a key of `recipe`, so it is a facet: each row describes one row of `recipe`. Each Nutrition row describes the nutritional content of exactly one Recipe row, not a more specific kind of recipe.'
  about: tables/nutrition
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#nutrition, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/nutrition#gap-1
  '@type': KnowledgeGap
  label: Unit of nutrition measurements
  description: Which unit do the nutrition measurement columns of `nutrition` use?
  scope: scopes/snapshot-v1
  about: [tables/nutrition#col-protein, tables/nutrition#col-carbo, tables/nutrition#col-alcohol, tables/nutrition#col-total-fat, tables/nutrition#col-sat-fat, tables/nutrition#col-cholestrl, tables/nutrition#col-sodium, tables/nutrition#col-iron, tables/nutrition#col-vitamin-c, tables/nutrition#col-vitamin-a, tables/nutrition#col-fiber, tables/nutrition#col-calories]
- '@id': tables/nutrition#gap-2
  '@type': KnowledgeGap
  label: Unit of percentage columns
  description: Which unit do the percentage columns of `nutrition` use?
  scope: scopes/snapshot-v1
  about: [tables/nutrition#col-pcnt-cal-carb, tables/nutrition#col-pcnt-cal-fat, tables/nutrition#col-pcnt-cal-prot]
---

# Table `nutrition`

- **row meaning** (candidate, hypothesized, model-proposal): One row represents the nutritional content of a single recipe, identified by recipe_id.
- **table description** (candidate, hypothesized, model-proposal): The Nutrition table stores per-recipe nutrient amounts and derived calorie percentages. It contains one row per recipe, with columns for macronutrients, micronutrients, and calorie distribution. The table is linked to the Recipe table via recipe_id.
- **conceptual role** (candidate, hypothesized, model-proposal): Its key is a key of `recipe`, so it is a facet: each row describes one row of `recipe`. Each Nutrition row describes the nutritional content of exactly one Recipe row, not a more specific kind of recipe.

Each row is one [nutrition facts](../concepts/nutrition-facts.md) (candidate): Nutrition facts are the measured nutritional values of a single recipe.

Rows: 878.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `recipe_id` | bigint | PK, FK | 0 | 878 | 214 | 1436 |  | the id of the recipe (accepted, documented, verbatim) <br> refers to concept [recipe](../concepts/recipe.md): recipe whose nutritional content is recorded (candidate); a recipe is named by `recipe.title` |
| `protein` | real |  | 0 | 708 | 0.0 | 105.65 |  | the protein content in the recipe (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Protein content per recipe is an amount that can be summed across recipes. (candidate, hypothesized, model-proposal, data check not-possible) |
| `carbo` | real |  | 0 | 815 | 0.0 | 116.78 |  | the carbo content in the recipe (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Carbohydrate content per recipe is an amount that can be summed across recipes. (candidate, hypothesized, model-proposal, data check not-possible) |
| `alcohol` | real |  | 0 | 51 | 0.0 | 14.63 | 10 most frequent of 51 values, 94% of the non-NULL rows: `0.0` (791), `2.7` (8), `0.67` (4), `1.2` (4), `2.74` (4), `0.45` (3), `1.15` (3), `1.8` (3), `1.83` (3), `5.39` (3) | the alcohol content in the recipe (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Alcohol content per recipe is an amount that can be summed across recipes. (candidate, hypothesized, model-proposal, data check not-possible) |
| `total_fat` | real |  | 0 | 614 | 0.0 | 53.23 |  | the total fat content in the recipe (accepted, documented, verbatim) <br> Scale: higher --> higher possibility to gain weight (candidate, documented, model-extraction, data check not-possible) Quote: “commonsense evidence: higher --> higher possibility to gain weight” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Total fat content per recipe is an amount that can be summed across recipes. (candidate, hypothesized, model-proposal, data check not-possible) |
| `sat_fat` | real |  | 0 | 395 | 0.0 | 24.49 |  | the saturated fat content in the recipe (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Saturated fat content per recipe is an amount that can be summed across recipes. (candidate, hypothesized, model-proposal, data check not-possible) |
| `cholestrl` | real |  | 0 | 444 | 0.0 | 443.04 |  | the cholesterol content in the recipe (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Cholesterol content per recipe is an amount that can be summed across recipes. (candidate, hypothesized, model-proposal, data check not-possible) |
| `sodium` | real |  | 0 | 827 | 0.0 | 12092.6 |  | the sodium content in the recipe (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Sodium content per recipe is an amount that can be summed across recipes. (candidate, hypothesized, model-proposal, data check not-possible) |
| `iron` | real |  | 0 | 405 | 0.0 | 30.96 |  | the iron content in the recipe (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Iron content per recipe is an amount that can be summed across recipes. (candidate, hypothesized, model-proposal, data check not-possible) |
| `vitamin_c` | real |  | 0 | 716 | 0.0 | 204.48 |  | the vitamin c content in the recipe (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Vitamin C content per recipe is an amount that can be summed across recipes. (candidate, hypothesized, model-proposal, data check not-possible) |
| `vitamin_a` | real |  | 0 | 785 | 0.0 | 34745.57 |  | the vitamin a content in the recipe (accepted, documented, verbatim) <br> Scale: higher --> beneficial to (candidate, documented, model-extraction, data check not-possible) Quote: “commonsense evidence: higher --> beneficial to” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Vitamin A content per recipe is an amount that can be summed across recipes. (candidate, hypothesized, model-proposal, data check not-possible) |
| `fiber` | real |  | 0 | 299 | 0.0 | 8.7 |  | the fiber a content in the recipe (accepted, documented, verbatim) Note: Critic: The description 'the fiber a content in the recipe' contains an extra 'a' not present in the passage, which says 'the fiber content in the recipe'. <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Fiber content per recipe is an amount that can be summed across recipes. (candidate, hypothesized, model-proposal, data check not-possible) |
| `pcnt_cal_carb` | real |  | 0 | 830 | 0.0 | 100.0 |  | percentage of carbo in total nutrient composition (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. A percentage of calories from carbohydrates is a ratio, so summing it across recipes is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `pcnt_cal_fat` | real |  | 0 | 800 | 0.0 | 100.0 |  | percentage of fat in total nutrient composition (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. It is a percentage of fat in total nutrient composition, so summing percentages across recipes is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `pcnt_cal_prot` | real |  | 0 | 775 | 0.0 | 90.24 |  | percentage of protein in total nutrient composition (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. It is a percentage of protein in total nutrient composition, so summing percentages across recipes is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `calories` | real |  | 0 | 864 | 0.0 | 892.04 |  | the calories of the recipe (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. It is the calorie content of a recipe, and summing calories across recipes is meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Documented alternative names: `sat_fat`: saturated fat; `cholestrl`: cholesterol; `pcnt_cal_carb`: percentage calculation carbo; `pcnt_cal_fat`: percentage calculation fat; `pcnt_cal_prot`: percentage calculation protein

## Relationships

- [nutrition.recipe_id → recipe.recipe_id](../mappings/nutrition-recipe-id-to-recipe.md) (accepted, declared): *recipe* (inverse *nutrition records*), the `recipe` row is the recipe whose nutritional content is recorded ([recipe](../concepts/recipe.md))
- [quantity.recipe_id → nutrition.recipe_id](../mappings/quantity-recipe-id-to-nutrition.md) (accepted, declared)

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`quantity`](../tables/quantity.md) to [`ingredient`](../tables/ingredient.md), [`recipe`](../tables/recipe.md); `quantity` rows per `nutrition` row that has any (`quantity.recipe_id`: 6.0 on average).

## Open questions

Raised by the builder model; the documentation does not answer them.

- Which unit do the nutrition measurement columns of `nutrition` use? Affects: nutrition.protein, nutrition.carbo, nutrition.alcohol, nutrition.total_fat, nutrition.sat_fat, nutrition.cholestrl, nutrition.sodium, nutrition.iron, nutrition.vitamin_c, nutrition.vitamin_a, nutrition.fiber, nutrition.calories.
- Which unit do the percentage columns of `nutrition` use? Affects: nutrition.pcnt_cal_carb, nutrition.pcnt_cal_fat, nutrition.pcnt_cal_prot.

## Values and rules

- Rule: [iron threshold for adverse effects](../rules/iron-threshold-for-adverse-effects.md)
- Rule: [Light in Sodium or Lightly Salted](../rules/light-in-sodium-or-lightly-salted.md)
- Rule: [Low Sodium](../rules/low-sodium.md)
- Rule: [No-Salt-Added or Unsalted](../rules/no-salt-added-or-unsalted.md)
- Rule: [Reduced Sodium](../rules/reduced-sodium.md)
- Rule: [Salt/Sodium-Free](../rules/salt-sodium-free.md)
- Rule: [unsaturated fat = total_fat - saturated fat](../rules/unsaturated-fat-total-fat-saturated-fat.md)
- Rule: [Very Low Sodium](../rules/very-low-sodium.md)
