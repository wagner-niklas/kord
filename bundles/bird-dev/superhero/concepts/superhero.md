---
type: concept
title: superhero
description: A superhero character with a name, physical attributes, and references to gender, colours, race, publisher, and alignment.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/superhero/
'@id': concepts/superhero
'@type': Concept
isPartOf: ./
page: concepts/superhero.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/superhero]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/superhero#col-superhero-name
  scopeTable: tables/superhero
  role: label
  description: the name of the superhero
  label: superhero.superhero_name
- '@type': Mapping
  mapsColumn: tables/superhero#col-full-name
  scopeTable: tables/superhero
  role: label
  description: the full name of the superhero
  label: superhero.full_name
- '@type': Mapping
  mapsColumn: tables/hero-attribute#col-hero-id
  scopeTable: tables/hero-attribute
  role: reference
  description: hero whose attribute value is recorded
  label: hero_attribute.hero_id
- '@type': Mapping
  mapsColumn: tables/hero-power#col-hero-id
  scopeTable: tables/hero-power
  role: reference
  description: hero who possesses the power
  label: hero_power.hero_id
claim:
- '@id': concepts/superhero#definition
  '@type': Claim
  statement: A superhero character with a name, physical attributes, and references to gender, colours, race, publisher, and alignment.
  about: concepts/superhero
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#superhero-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the unique identifier of the superhero
  assessment: {'@type': Assessment, supportState: supported}
---

# superhero

A superhero character with a name, physical attributes, and references to gender, colours, race, publisher, and alignment.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#superhero-id`](../references/database-description.md#superhero-id): “the unique identifier of the superhero”

Instances: rows of [`superhero`](../tables/superhero.md), named by `superhero_name`, `full_name`; its other columns are on the table page.

## Columns

- [`superhero.superhero_name`](../tables/superhero.md) (label): the name of the superhero. Reached from `hero_attribute` via `hero_id` ([mappings/hero-attribute-hero-id-to-superhero](../mappings/hero-attribute-hero-id-to-superhero.md), accepted); `hero_power` via `hero_id` ([mappings/hero-power-hero-id-to-superhero](../mappings/hero-power-hero-id-to-superhero.md), accepted).
- [`superhero.full_name`](../tables/superhero.md) (label): the full name of the superhero. Reached from `hero_attribute` via `hero_id` ([mappings/hero-attribute-hero-id-to-superhero](../mappings/hero-attribute-hero-id-to-superhero.md), accepted); `hero_power` via `hero_id` ([mappings/hero-power-hero-id-to-superhero](../mappings/hero-power-hero-id-to-superhero.md), accepted).
- [`hero_attribute.hero_id`](../tables/hero-attribute.md) (reference): hero whose attribute value is recorded. Refers to `superhero` through [mappings/hero-attribute-hero-id-to-superhero](../mappings/hero-attribute-hero-id-to-superhero.md) (accepted).
- [`hero_power.hero_id`](../tables/hero-power.md) (reference): hero who possesses the power. Refers to `superhero` through [mappings/hero-power-hero-id-to-superhero](../mappings/hero-power-hero-id-to-superhero.md) (accepted).

## Relationships of its table

- [hero_attribute.hero_id → superhero.id](../mappings/hero-attribute-hero-id-to-superhero.md) (accepted)
- [hero_power.hero_id → superhero.id](../mappings/hero-power-hero-id-to-superhero.md) (accepted)
- [superhero.alignment_id → alignment.id](../mappings/superhero-alignment-id-to-alignment.md) (accepted)
- [superhero.eye_colour_id → colour.id](../mappings/superhero-eye-colour-id-to-colour.md) (accepted)
- [superhero.gender_id → gender.id](../mappings/superhero-gender-id-to-gender.md) (accepted)
- [superhero.hair_colour_id → colour.id](../mappings/superhero-hair-colour-id-to-colour.md) (accepted)
- [superhero.publisher_id → publisher.id](../mappings/superhero-publisher-id-to-publisher.md) (accepted)
- [superhero.race_id → race.id](../mappings/superhero-race-id-to-race.md) (accepted)
- [superhero.skin_colour_id → colour.id](../mappings/superhero-skin-colour-id-to-colour.md) (accepted)
