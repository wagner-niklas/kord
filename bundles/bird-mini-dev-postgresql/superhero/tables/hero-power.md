---
type: table
title: hero_power
description: PostgreSQL table hero_power with 2 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/superhero/
'@id': tables/hero-power
'@type': Table
isPartOf: ./
page: tables/hero-power.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://superhero/hero_power
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/hero-power#col-hero-id
    '@type': Column
    name: hero_id
    belongsToTable: tables/hero-power
    sqlType: bigint
    position: 1
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: hero_power.hero_id
    evidence: [references/database-schema#hero-power]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5825
      nullCount: 0
      distinctCount: 652
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 756
    claim:
    - '@id': tables/hero-power#col-hero-id-description
      '@type': Claim
      statement: 'the id of the hero

        Maps to superhero(id)'
      about: tables/hero-power#col-hero-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#hero-power-hero-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/hero-power#col-power-id
    '@type': Column
    name: power_id
    belongsToTable: tables/hero-power
    sqlType: bigint
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: hero_power.power_id
    evidence: [references/database-schema#hero-power]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5825
      nullCount: 0
      distinctCount: 167
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 167
    claim:
    - '@id': tables/hero-power#col-power-id-description
      '@type': Claim
      statement: 'the id of the power

        Maps to superpower(id)'
      about: tables/hero-power#col-power-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#hero-power-power-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
foreignKey: [mappings/hero-power-hero-id-to-superhero, mappings/hero-power-power-id-to-superpower]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 5825
claim:
- '@id': tables/hero-power#row-meaning
  '@type': Claim
  statement: A row represents the assignment of a power to a hero, linking a hero to a specific power.
  about: tables/hero-power
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#hero-power, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/hero-power#table-description
  '@type': Claim
  statement: This table is a junction table that connects heroes to their powers. Each row pairs a hero with a power, and the foreign keys reference the superhero and superpower tables. It appears to be a many-to-many relationship table, as multiple rows can share the same hero_id or power_id.
  about: tables/hero-power
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#hero-power, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `hero_power`

- **row meaning** (candidate, hypothesized, model-proposal): A row represents the assignment of a power to a hero, linking a hero to a specific power.
- **table description** (candidate, hypothesized, model-proposal): This table is a junction table that connects heroes to their powers. Each row pairs a hero with a power, and the foreign keys reference the superhero and superpower tables. It appears to be a many-to-many relationship table, as multiple rows can share the same hero_id or power_id.

Each row is one [hero power assignment](../concepts/hero-power-assignment.md) (candidate): A hero power assignment is the assignment of a power to a hero.

Rows: 5825.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `hero_id` | bigint | FK | 0 | 652 | 1 | 756 |  | the id of the hero Maps to superhero(id) (accepted, documented, verbatim) <br> refers to concept [superhero](../concepts/superhero.md): hero who has the power (candidate); a superhero is named by `superhero.superhero_name`, `superhero.full_name` |
| `power_id` | bigint | FK | 0 | 167 | 1 | 167 |  | the id of the power Maps to superpower(id) (accepted, documented, verbatim) <br> refers to concept [superpower](../concepts/superpower.md): power assigned to the hero (candidate); a superpower is named by `superpower.power_name` |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [hero_power.hero_id → superhero.id](../mappings/hero-power-hero-id-to-superhero.md) (accepted, declared): *hero* (inverse *powers*), the `superhero` row is the hero who has the power ([superhero](../concepts/superhero.md))
- [hero_power.power_id → superpower.id](../mappings/hero-power-power-id-to-superpower.md) (accepted, declared): *power* (inverse *heroes with this power*), the `superpower` row is the power assigned to the hero ([superpower](../concepts/superpower.md))
