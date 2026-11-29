---
okf_version: '0.3'
title: bird-mini-dev-postgresql superhero
description: Knowledge bundle for writing SQL against the PostgreSQL database superhero (bird-mini-dev-postgresql), built automatically from its schema, data and documentation.
license: CC-BY-SA-4.0
---

# superhero

Automatically built bundle for `superhero` (bird-mini-dev-postgresql). SQL dialect: PostgreSQL. Model proposals are published as candidates with their status; there was no independent human review. The same records are an RDF graph (`graph/context.ttl`, written once the bundle is validated) and, as a conceptual model in RDF/OWL terms, with a class per table and a property per relationship and column ([graph/conceptual-model.ttl](graph/conceptual-model.ttl)).

## Tables

| Table | Rows | One row is |
|---|---|---|
| [`alignment`](tables/alignment.md) | 4 | A single row represents one alignment category for a superhero, identified by a unique id and a text label. (candidate) |
| [`attribute`](tables/attribute.md) | 6 | A row represents one superhero attribute, such as Intelligence or Strength. (candidate) |
| [`colour`](tables/colour.md) | 35 | A single row represents one distinct colour value used in the superhero database. (candidate) |
| [`gender`](tables/gender.md) | 3 | A single row represents one gender category for superheroes. (candidate) |
| [`hero_attribute`](tables/hero-attribute.md) | 3738 | A row represents the value of a specific attribute for a specific hero. (candidate) |
| [`hero_power`](tables/hero-power.md) | 5825 | A row represents the assignment of a power to a hero, linking a hero to a specific power. (candidate) |
| [`publisher`](tables/publisher.md) | 25 | A row represents a publisher entity identified by a unique id and a publisher name. (candidate) |
| [`race`](tables/race.md) | 61 | A single row represents one race category identified by a unique id. (candidate) |
| [`superhero`](tables/superhero.md) | 750 | A single row represents one superhero character with their name, physical attributes, and identifiers linking to related lookup tables. (candidate) |
| [`superpower`](tables/superpower.md) | 167 | A single row represents one superpower, identified by a unique id and named by power_name. (candidate) |

## Mappings

Relationships between tables: which column refers to which.

- [hero_attribute.attribute_id → attribute.id](mappings/hero-attribute-attribute-id-to-attribute.md) (accepted, declared)
- [hero_attribute.hero_id → superhero.id](mappings/hero-attribute-hero-id-to-superhero.md) (accepted, declared)
- [hero_power.hero_id → superhero.id](mappings/hero-power-hero-id-to-superhero.md) (accepted, declared)
- [hero_power.power_id → superpower.id](mappings/hero-power-power-id-to-superpower.md) (accepted, declared)
- [superhero.alignment_id → alignment.id](mappings/superhero-alignment-id-to-alignment.md) (accepted, declared)
- [superhero.eye_colour_id → colour.id](mappings/superhero-eye-colour-id-to-colour.md) (accepted, declared)
- [superhero.gender_id → gender.id](mappings/superhero-gender-id-to-gender.md) (accepted, declared)
- [superhero.hair_colour_id → colour.id](mappings/superhero-hair-colour-id-to-colour.md) (accepted, declared)
- [superhero.publisher_id → publisher.id](mappings/superhero-publisher-id-to-publisher.md) (accepted, declared)
- [superhero.race_id → race.id](mappings/superhero-race-id-to-race.md) (accepted, declared)
- [superhero.skin_colour_id → colour.id](mappings/superhero-skin-colour-id-to-colour.md) (accepted, declared)

## Concepts

- [alignment](concepts/alignment.md) (candidate): An alignment category for a superhero, identified by a unique id and a text label.
- [attribute](concepts/attribute.md) (candidate): A superhero attribute such as Intelligence or Strength.
- [colour](concepts/colour.md) (candidate): A distinct colour value used in the superhero database.
- [gender](concepts/gender.md) (candidate): A gender category for superheroes.
- [hero attribute value](concepts/hero-attribute-value.md) (candidate): A hero attribute value is the value of a specific attribute for a specific hero.
- [hero power assignment](concepts/hero-power-assignment.md) (candidate): A hero power assignment is the assignment of a power to a hero.
- [publisher](concepts/publisher.md) (candidate): A publisher entity identified by a unique id and a publisher name.
- [race](concepts/race.md) (candidate): A race category identified by a unique id.
- [superhero](concepts/superhero.md) (candidate): A superhero character with a name, physical attributes, and references to lookup tables.
- [superpower](concepts/superpower.md) (candidate): A superpower identified by a unique id and named by power_name.

## Values

Documented codes of a column and their meaning.

- [`alignment.alignment`](values/alignment-col-alignment.md): `Good`, `Neutral`, `Bad`

## References

- [Database description files](references/database-description.md): The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
- [Declared PostgreSQL schema](references/database-schema.md): The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
- [Database snapshot](references/database-snapshot.md): Read-only PostgreSQL database public as inspected by this build.
- [Original SQLite schema](references/original-schema.md): The CREATE TABLE statements of the database's original SQLite file superhero.sqlite, from which the PostgreSQL database was made, one passage per table; it declares foreign keys that the PostgreSQL catalog leaves out.

## Policies

A lookup policy is a measurable test of whether a column pair works as a lookup: each referring row finds exactly one row of the referenced table. A relationship page states for each policy whether its measured counts pass it. Passing means the counts fit; it does not show that the relationship is meant.

- [Pipeline optional lookup policy](policies/pipeline-optional-lookup-v1.md): passing means that a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
- [Pipeline required lookup policy](policies/pipeline-required-lookup-v1.md): passing means that every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.

