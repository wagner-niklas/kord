---
type: table
title: hero_attribute
description: PostgreSQL table hero_attribute with 3 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/superhero/
'@id': tables/hero-attribute
'@type': Table
isPartOf: ./
page: tables/hero-attribute.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://superhero/hero_attribute
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/hero-attribute#col-hero-id
    '@type': Column
    name: hero_id
    belongsToTable: tables/hero-attribute
    sqlType: bigint
    position: 1
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: hero_attribute.hero_id
    evidence: [references/database-schema#hero-attribute]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 3738
      nullCount: 0
      distinctCount: 623
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 756
    claim:
    - '@id': tables/hero-attribute#col-hero-id-description
      '@type': Claim
      statement: 'the id of the hero

        Maps to superhero(id)'
      about: tables/hero-attribute#col-hero-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#hero-attribute-hero-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/hero-attribute#col-attribute-id
    '@type': Column
    name: attribute_id
    belongsToTable: tables/hero-attribute
    sqlType: bigint
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: hero_attribute.attribute_id
    evidence: [references/database-schema#hero-attribute]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 3738
      nullCount: 0
      distinctCount: 6
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 6
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 623}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 623}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 623}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 623}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 623}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 623}
      frequentValuesComplete: true
    claim:
    - '@id': tables/hero-attribute#col-attribute-id-description
      '@type': Claim
      statement: 'the id of the attribute

        Maps to attribute(id)'
      about: tables/hero-attribute#col-attribute-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#hero-attribute-attribute-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/hero-attribute#col-attribute-value
    '@type': Column
    name: attribute_value
    belongsToTable: tables/hero-attribute
    sqlType: bigint
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: hero_attribute.attribute_value
    evidence: [references/database-schema#hero-attribute]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 3738
      nullCount: 0
      distinctCount: 20
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 5
      maxValue: 100
      frequentValue:
      - {'@type': ValueCount, storedValue: 35, valueRowCount: 406}
      - {'@type': ValueCount, storedValue: 25, valueRowCount: 400}
      - {'@type': ValueCount, storedValue: 85, valueRowCount: 280}
      - {'@type': ValueCount, storedValue: 100, valueRowCount: 279}
      - {'@type': ValueCount, storedValue: 50, valueRowCount: 243}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 222}
      - {'@type': ValueCount, storedValue: 15, valueRowCount: 222}
      - {'@type': ValueCount, storedValue: 80, valueRowCount: 216}
      - {'@type': ValueCount, storedValue: 30, valueRowCount: 172}
      - {'@type': ValueCount, storedValue: 45, valueRowCount: 160}
      frequentValuesComplete: false
    claim:
    - '@id': tables/hero-attribute#col-attribute-value-description
      '@type': Claim
      statement: the attribute value
      about: tables/hero-attribute#col-attribute-value
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#hero-attribute-attribute-value]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/hero-attribute#col-attribute-value-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The attribute value is a score or rating for a hero on a specific attribute, and summing such scores across different attributes or heroes is not meaningful.'
      about: tables/hero-attribute#col-attribute-value
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#hero-attribute, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
foreignKey: [mappings/hero-attribute-attribute-id-to-attribute, mappings/hero-attribute-hero-id-to-superhero]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 3738
claim:
- '@id': tables/hero-attribute#row-meaning
  '@type': Claim
  statement: A row represents the value of a specific attribute for a specific hero.
  about: tables/hero-attribute
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#hero-attribute, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/hero-attribute#table-description
  '@type': Claim
  statement: This table links heroes to their attributes by storing an attribute value for each hero-attribute pair. It uses foreign keys to reference the superhero and attribute tables, and the attribute_value column holds the numeric score for that attribute.
  about: tables/hero-attribute
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#hero-attribute, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/hero-attribute#gap-1
  '@type': KnowledgeGap
  label: Scale of attribute_value
  description: What is the scale and direction of `hero_attribute.attribute_value`?
  scope: scopes/snapshot-v1
  about: [tables/hero-attribute#col-attribute-value]
---

# Table `hero_attribute`

- **row meaning** (candidate, hypothesized, model-proposal): A row represents the value of a specific attribute for a specific hero.
- **table description** (candidate, hypothesized, model-proposal): This table links heroes to their attributes by storing an attribute value for each hero-attribute pair. It uses foreign keys to reference the superhero and attribute tables, and the attribute_value column holds the numeric score for that attribute.

Each row is one [hero attribute value](../concepts/hero-attribute-value.md) (candidate): A hero attribute value is the value of a specific attribute for a specific hero.

Rows: 3738.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `hero_id` | bigint | FK | 0 | 623 | 1 | 756 |  | the id of the hero Maps to superhero(id) (accepted, documented, verbatim) <br> refers to concept [superhero](../concepts/superhero.md): hero whose attribute value is recorded (candidate); a superhero is named by `superhero.superhero_name`, `superhero.full_name` |
| `attribute_id` | bigint | FK | 0 | 6 | 1 | 6 | all 6 values: `1` (623), `2` (623), `3` (623), `4` (623), `5` (623), `6` (623) | the id of the attribute Maps to attribute(id) (accepted, documented, verbatim) <br> refers to concept [attribute](../concepts/attribute.md): attribute whose value is recorded for the hero (candidate); a attribute is named by `attribute.attribute_name` |
| `attribute_value` | bigint |  | 0 | 20 | 5 | 100 | 10 most frequent of 20 values, 69% of the non-NULL rows: `35` (406), `25` (400), `85` (280), `100` (279), `50` (243), `10` (222), `15` (222), `80` (216), `30` (172), `45` (160) | the attribute value (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The attribute value is a score or rating for a hero on a specific attribute, and summing such scores across different attributes or heroes is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [hero_attribute.attribute_id → attribute.id](../mappings/hero-attribute-attribute-id-to-attribute.md) (accepted, declared): *attribute* (inverse *hero attribute values*), the `attribute` row is the attribute whose value is recorded for the hero ([attribute](../concepts/attribute.md))
- [hero_attribute.hero_id → superhero.id](../mappings/hero-attribute-hero-id-to-superhero.md) (accepted, declared): *hero* (inverse *attribute values*), the `superhero` row is the hero whose attribute value is recorded ([superhero](../concepts/superhero.md))

## Open questions

Raised by the builder model; the documentation does not answer them.

- What is the scale and direction of `hero_attribute.attribute_value`? Affects: hero_attribute.attribute_value.
