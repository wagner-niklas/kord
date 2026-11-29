---
type: concept
title: attribute
description: A superhero attribute such as Intelligence or Strength, identified by a unique id and a name.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/superhero/
'@id': concepts/attribute
'@type': Concept
isPartOf: ./
page: concepts/attribute.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/attribute]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/attribute#col-attribute-name
  scopeTable: tables/attribute
  role: label
  description: the attribute name
  label: attribute.attribute_name
- '@type': Mapping
  mapsColumn: tables/hero-attribute#col-attribute-id
  scopeTable: tables/hero-attribute
  role: reference
  description: attribute whose value is recorded for a hero
  label: hero_attribute.attribute_id
claim:
- '@id': concepts/attribute#definition
  '@type': Claim
  statement: A superhero attribute such as Intelligence or Strength, identified by a unique id and a name.
  about: concepts/attribute
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#attribute-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the unique identifier of the attribute
  assessment: {'@type': Assessment, supportState: supported}
---

# attribute

A superhero attribute such as Intelligence or Strength, identified by a unique id and a name.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#attribute-id`](../references/database-description.md#attribute-id): “the unique identifier of the attribute”

Instances: rows of [`attribute`](../tables/attribute.md), named by `attribute_name`; its other columns are on the table page.

## Columns

- [`attribute.attribute_name`](../tables/attribute.md) (label): the attribute name. Reached from `hero_attribute` via `attribute_id` ([mappings/hero-attribute-attribute-id-to-attribute](../mappings/hero-attribute-attribute-id-to-attribute.md), accepted).
- [`hero_attribute.attribute_id`](../tables/hero-attribute.md) (reference): attribute whose value is recorded for a hero. Refers to `attribute` through [mappings/hero-attribute-attribute-id-to-attribute](../mappings/hero-attribute-attribute-id-to-attribute.md) (accepted).

## Relationships of its table

- [hero_attribute.attribute_id → attribute.id](../mappings/hero-attribute-attribute-id-to-attribute.md) (accepted)
