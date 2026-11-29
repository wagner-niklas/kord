---
type: table
title: superhero
description: PostgreSQL table superhero with 12 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/superhero/
'@id': tables/superhero
'@type': Table
isPartOf: ./
page: tables/superhero.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://superhero/superhero
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/superhero#col-id
    '@type': Column
    name: id
    belongsToTable: tables/superhero
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: superhero.id
    evidence: [references/database-schema#superhero]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 750
      nullCount: 0
      distinctCount: 750
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 756
    claim:
    - '@id': tables/superhero#col-id-description
      '@type': Claim
      statement: the unique identifier of the superhero
      about: tables/superhero#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#superhero-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/superhero#col-superhero-name
    '@type': Column
    name: superhero_name
    belongsToTable: tables/superhero
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: superhero.superhero_name
    evidence: [references/database-schema#superhero]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 750
      nullCount: 0
      distinctCount: 743
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 3-D Man
      maxValue: Zoom
    claim:
    - '@id': tables/superhero#col-superhero-name-description
      '@type': Claim
      statement: the name of the superhero
      about: tables/superhero#col-superhero-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#superhero-superhero-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/superhero#col-full-name
    '@type': Column
    name: full_name
    belongsToTable: tables/superhero
    sqlType: text
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: superhero.full_name
    evidence: [references/database-schema#superhero]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 750
      nullCount: 122
      distinctCount: 483
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '-'
      maxValue: Zebediah Killgrave
      frequentValue:
      - {'@type': ValueCount, storedValue: '-', valueRowCount: 125}
      - {'@type': ValueCount, storedValue: Bartholomew Allen II, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: Richard John Grayson, valueRowCount: 3}
      frequentValuesComplete: false
    claim:
    - '@id': tables/superhero#col-full-name-description
      '@type': Claim
      statement: the full name of the superhero
      about: tables/superhero#col-full-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#superhero-full-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/superhero#col-gender-id
    '@type': Column
    name: gender_id
    belongsToTable: tables/superhero
    sqlType: bigint
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: superhero.gender_id
    evidence: [references/database-schema#superhero]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 750
      nullCount: 0
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 3
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 519}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 203}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 28}
      frequentValuesComplete: true
    claim:
    - '@id': tables/superhero#col-gender-id-description
      '@type': Claim
      statement: the id of the superhero's gender
      about: tables/superhero#col-gender-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#superhero-gender-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/superhero#col-eye-colour-id
    '@type': Column
    name: eye_colour_id
    belongsToTable: tables/superhero
    sqlType: bigint
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: superhero.eye_colour_id
    evidence: [references/database-schema#superhero]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 750
      nullCount: 0
      distinctCount: 21
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 35
    claim:
    - '@id': tables/superhero#col-eye-colour-id-description
      '@type': Claim
      statement: the id of the superhero's eye color
      about: tables/superhero#col-eye-colour-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#superhero-eye-colour-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/superhero#col-hair-colour-id
    '@type': Column
    name: hair_colour_id
    belongsToTable: tables/superhero
    sqlType: bigint
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: superhero.hair_colour_id
    evidence: [references/database-schema#superhero]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 750
      nullCount: 0
      distinctCount: 26
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 33
    claim:
    - '@id': tables/superhero#col-hair-colour-id-description
      '@type': Claim
      statement: the id of the superhero's hair color
      about: tables/superhero#col-hair-colour-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#superhero-hair-colour-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/superhero#col-skin-colour-id
    '@type': Column
    name: skin_colour_id
    belongsToTable: tables/superhero
    sqlType: bigint
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: superhero.skin_colour_id
    evidence: [references/database-schema#superhero]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 750
      nullCount: 0
      distinctCount: 16
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 33
    claim:
    - '@id': tables/superhero#col-skin-colour-id-description
      '@type': Claim
      statement: the id of the superhero's skin color
      about: tables/superhero#col-skin-colour-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#superhero-skin-colour-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/superhero#col-race-id
    '@type': Column
    name: race_id
    belongsToTable: tables/superhero
    sqlType: bigint
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: superhero.race_id
    evidence: [references/database-schema#superhero]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 750
      nullCount: 4
      distinctCount: 61
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 61
    claim:
    - '@id': tables/superhero#col-race-id-description
      '@type': Claim
      statement: the id of the superhero's race
      about: tables/superhero#col-race-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#superhero-race-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/superhero#col-publisher-id
    '@type': Column
    name: publisher_id
    belongsToTable: tables/superhero
    sqlType: bigint
    position: 9
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: superhero.publisher_id
    evidence: [references/database-schema#superhero]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 750
      nullCount: 3
      distinctCount: 25
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 25
    claim:
    - '@id': tables/superhero#col-publisher-id-description
      '@type': Claim
      statement: the id of the publisher
      about: tables/superhero#col-publisher-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#superhero-publisher-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/superhero#col-alignment-id
    '@type': Column
    name: alignment_id
    belongsToTable: tables/superhero
    sqlType: bigint
    position: 10
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: superhero.alignment_id
    evidence: [references/database-schema#superhero]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 750
      nullCount: 6
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 3
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 504}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 212}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 28}
      frequentValuesComplete: true
    claim:
    - '@id': tables/superhero#col-alignment-id-description
      '@type': Claim
      statement: the id of the superhero's alignment
      about: tables/superhero#col-alignment-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#superhero-alignment-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/superhero#col-height-cm
    '@type': Column
    name: height_cm
    belongsToTable: tables/superhero
    sqlType: bigint
    position: 11
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: superhero.height_cm
    evidence: [references/database-schema#superhero]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 750
      nullCount: 58
      distinctCount: 55
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 30480
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 155}
      - {'@type': ValueCount, storedValue: 183, valueRowCount: 61}
      - {'@type': ValueCount, storedValue: 188, valueRowCount: 55}
      - {'@type': ValueCount, storedValue: 178, valueRowCount: 40}
      - {'@type': ValueCount, storedValue: 180, valueRowCount: 39}
      - {'@type': ValueCount, storedValue: 185, valueRowCount: 36}
      - {'@type': ValueCount, storedValue: 175, valueRowCount: 34}
      - {'@type': ValueCount, storedValue: 170, valueRowCount: 30}
      - {'@type': ValueCount, storedValue: 168, valueRowCount: 28}
      - {'@type': ValueCount, storedValue: 165, valueRowCount: 25}
      frequentValuesComplete: false
    claim:
    - '@id': tables/superhero#col-height-cm-description
      '@type': Claim
      statement: the height of the superhero
      about: tables/superhero#col-height-cm
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#superhero-height-cm]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/superhero#col-height-cm-missing-values
      '@type': Claim
      statement: 'Missing values (null or empty string): the height of the superhero is missing. Stored: 58 SQL NULL, 0 empty strings.'
      about: tables/superhero#col-height-cm
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#superhero-height-cm]
      lifecycle: accepted
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: passed
      quote: If the height_cm is NULL or 0, it means the height of the superhero is missing.
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/superhero#col-height-cm-unit
      '@type': Claim
      statement: 'Unit: centimeter'
      about: tables/superhero#col-height-cm
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#superhero-height-cm]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: The unit of height is centimeter.
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/superhero#col-height-cm-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Height is a physical attribute of each superhero; summing heights across different characters is not meaningful because each row is a distinct entity.'
      about: tables/superhero#col-height-cm
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#superhero, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/superhero#col-weight-kg
    '@type': Column
    name: weight_kg
    belongsToTable: tables/superhero
    sqlType: bigint
    position: 12
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: superhero.weight_kg
    evidence: [references/database-schema#superhero]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 750
      nullCount: 64
      distinctCount: 140
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 90000000
    claim:
    - '@id': tables/superhero#col-weight-kg-description
      '@type': Claim
      statement: the weight of the superhero
      about: tables/superhero#col-weight-kg
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#superhero-weight-kg]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/superhero#col-weight-kg-missing-values
      '@type': Claim
      statement: 'Missing values (null or empty string): the weight of the superhero is missing. Stored: 64 SQL NULL, 0 empty strings.'
      about: tables/superhero#col-weight-kg
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#superhero-weight-kg]
      lifecycle: accepted
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: passed
      quote: If the weight_kg is NULL or 0, it means the weight of the superhero is missing.
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/superhero#col-weight-kg-unit
      '@type': Claim
      statement: 'Unit: kilogram'
      about: tables/superhero#col-weight-kg
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#superhero-weight-kg]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: The unit of weight is kilogram.
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/superhero#col-weight-kg-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Weight is a physical attribute of each superhero; summing weights across different characters is not meaningful because each row is a distinct entity.'
      about: tables/superhero#col-weight-kg
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#superhero, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [id]
foreignKey: [mappings/superhero-alignment-id-to-alignment, mappings/superhero-eye-colour-id-to-colour, mappings/superhero-gender-id-to-gender, mappings/superhero-hair-colour-id-to-colour, mappings/superhero-publisher-id-to-publisher, mappings/superhero-race-id-to-race, mappings/superhero-skin-colour-id-to-colour]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 750
claim:
- '@id': tables/superhero#row-meaning
  '@type': Claim
  statement: A single row represents one superhero character with their name, physical attributes, and identifiers linking to related lookup tables.
  about: tables/superhero
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#superhero, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/superhero#table-description
  '@type': Claim
  statement: The table stores information about superhero characters, including their superhero name, full name, gender, eye/hair/skin colour, race, publisher, alignment, height, and weight. Many attributes are stored as foreign keys to separate lookup tables (gender, colour, race, publisher, alignment). The table appears to be a central entity in a superhero database.
  about: tables/superhero
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#superhero, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `superhero`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one superhero character with their name, physical attributes, and identifiers linking to related lookup tables.
- **table description** (candidate, hypothesized, model-proposal): The table stores information about superhero characters, including their superhero name, full name, gender, eye/hair/skin colour, race, publisher, alignment, height, and weight. Many attributes are stored as foreign keys to separate lookup tables (gender, colour, race, publisher, alignment). The table appears to be a central entity in a superhero database.

Each row is one [superhero](../concepts/superhero.md) (candidate): A superhero character with a name, physical attributes, and references to lookup tables. Named by `superhero_name`, `full_name`.

Rows: 750.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | bigint | PK | 0 | 750 | 1 | 756 |  | the unique identifier of the superhero (accepted, documented, verbatim) |
| `superhero_name` | text |  | 0 | 743 | 3-D Man | Zoom |  | the name of the superhero (accepted, documented, verbatim) <br> names concept [superhero](../concepts/superhero.md): the name of the superhero (candidate) |
| `full_name` | text |  | 122 | 483 | - | Zebediah Killgrave | 3 most frequent of 483 values, 20% of the non-NULL rows: `-` (125), `Bartholomew Allen II` (3), `Richard John Grayson` (3) | the full name of the superhero (accepted, documented, verbatim) <br> names concept [superhero](../concepts/superhero.md): the full name of the superhero (candidate) |
| `gender_id` | bigint | FK | 0 | 3 | 1 | 3 | all 3 values: `1` (519), `2` (203), `3` (28) | the id of the superhero's gender (accepted, documented, verbatim) <br> refers to concept [gender](../concepts/gender.md): gender of the superhero (candidate); a gender is named by `gender.gender` |
| `eye_colour_id` | bigint | FK | 0 | 21 | 1 | 35 |  | the id of the superhero's eye color (accepted, documented, verbatim) <br> refers to concept [colour](../concepts/colour.md): eye colour of the superhero (candidate); a colour is named by `colour.colour` |
| `hair_colour_id` | bigint | FK | 0 | 26 | 1 | 33 |  | the id of the superhero's hair color (accepted, documented, verbatim) <br> refers to concept [colour](../concepts/colour.md): hair colour of the superhero (candidate); a colour is named by `colour.colour` |
| `skin_colour_id` | bigint | FK | 0 | 16 | 1 | 33 |  | the id of the superhero's skin color (accepted, documented, verbatim) <br> refers to concept [colour](../concepts/colour.md): skin colour of the superhero (candidate); a colour is named by `colour.colour` |
| `race_id` | bigint | FK | 4 | 61 | 1 | 61 |  | the id of the superhero's race (accepted, documented, verbatim) <br> refers to concept [race](../concepts/race.md): race of the superhero (candidate); a race is named by `race.race` |
| `publisher_id` | bigint | FK | 3 | 25 | 1 | 25 |  | the id of the publisher (accepted, documented, verbatim) <br> refers to concept [publisher](../concepts/publisher.md): publisher of the superhero (candidate); a publisher is named by `publisher.publisher_name` |
| `alignment_id` | bigint | FK | 6 | 3 | 1 | 3 | all 3 values: `1` (504), `2` (212), `3` (28) | the id of the superhero's alignment (accepted, documented, verbatim) <br> refers to concept [alignment](../concepts/alignment.md): alignment of the superhero (candidate); a alignment is named by `alignment.alignment` |
| `height_cm` | bigint |  | 58 | 55 | 0 | 30480 | 10 most frequent of 55 values, 72% of the non-NULL rows: `0` (155), `183` (61), `188` (55), `178` (40), `180` (39), `185` (36), `175` (34), `170` (30), `168` (28), `165` (25) | the height of the superhero (accepted, documented, verbatim) <br> missing-values: Missing values (null or empty string): the height of the superhero is missing. Stored: 58 SQL NULL, 0 empty strings. (accepted, documented, model-extraction, data check passed) Quote: “If the height_cm is NULL or 0, it means the height of the superhero is missing.” <br> Unit: centimeter (candidate, documented, model-extraction, data check not-possible) Quote: “The unit of height is centimeter.” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Height is a physical attribute of each superhero; summing heights across different characters is not meaningful because each row is a distinct entity. (candidate, hypothesized, model-proposal, data check not-possible) |
| `weight_kg` | bigint |  | 64 | 140 | 0 | 90000000 |  | the weight of the superhero (accepted, documented, verbatim) <br> missing-values: Missing values (null or empty string): the weight of the superhero is missing. Stored: 64 SQL NULL, 0 empty strings. (accepted, documented, model-extraction, data check passed) Quote: “If the weight_kg is NULL or 0, it means the weight of the superhero is missing.” <br> Unit: kilogram (candidate, documented, model-extraction, data check not-possible) Quote: “The unit of weight is kilogram.” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Weight is a physical attribute of each superhero; summing weights across different characters is not meaningful because each row is a distinct entity. (candidate, hypothesized, model-proposal, data check not-possible) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [hero_attribute.hero_id → superhero.id](../mappings/hero-attribute-hero-id-to-superhero.md) (accepted, declared): *hero* (inverse *attribute values*), the `superhero` row is the hero whose attribute value is recorded ([superhero](../concepts/superhero.md))
- [hero_power.hero_id → superhero.id](../mappings/hero-power-hero-id-to-superhero.md) (accepted, declared): *hero* (inverse *powers*), the `superhero` row is the hero who has the power ([superhero](../concepts/superhero.md))
- [superhero.alignment_id → alignment.id](../mappings/superhero-alignment-id-to-alignment.md) (accepted, declared): *alignment* (inverse *superheroes*), the `alignment` row is the alignment of the superhero ([alignment](../concepts/alignment.md))
- [superhero.eye_colour_id → colour.id](../mappings/superhero-eye-colour-id-to-colour.md) (accepted, declared): *eye colour* (inverse *superheroes with this eye colour*), the `colour` row is the eye colour of the superhero ([colour](../concepts/colour.md))
- [superhero.gender_id → gender.id](../mappings/superhero-gender-id-to-gender.md) (accepted, declared): *gender* (inverse *superheroes*), the `gender` row is the gender of the superhero ([gender](../concepts/gender.md))
- [superhero.hair_colour_id → colour.id](../mappings/superhero-hair-colour-id-to-colour.md) (accepted, declared): *hair colour* (inverse *superheroes with this hair colour*), the `colour` row is the hair colour of the superhero ([colour](../concepts/colour.md))
- [superhero.publisher_id → publisher.id](../mappings/superhero-publisher-id-to-publisher.md) (accepted, declared): *publisher* (inverse *superheroes*), the `publisher` row is the publisher of the superhero ([publisher](../concepts/publisher.md))
- [superhero.race_id → race.id](../mappings/superhero-race-id-to-race.md) (accepted, declared): *race* (inverse *superheroes*), the `race` row is the race of the superhero ([race](../concepts/race.md))
- [superhero.skin_colour_id → colour.id](../mappings/superhero-skin-colour-id-to-colour.md) (accepted, declared): *skin colour* (inverse *superheroes with this skin colour*), the `colour` row is the skin colour of the superhero ([colour](../concepts/colour.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`hero_attribute`](../tables/hero-attribute.md) to [`attribute`](../tables/attribute.md); `hero_attribute` rows per `superhero` row that has any (`hero_attribute.hero_id`: 6.0 on average).
- through [`hero_power`](../tables/hero-power.md) to [`superpower`](../tables/superpower.md); `hero_power` rows per `superhero` row that has any (`hero_power.hero_id`: 8.9 on average).
