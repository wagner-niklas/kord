---
type: concept
title: superpower
description: A superpower identified by a unique id and named by power_name.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/superhero/
'@id': concepts/superpower
'@type': Concept
isPartOf: ./
page: concepts/superpower.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/superpower]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/superpower#col-power-name
  scopeTable: tables/superpower
  role: label
  description: the superpower name
  label: superpower.power_name
- '@type': Mapping
  mapsColumn: tables/hero-power#col-power-id
  scopeTable: tables/hero-power
  role: reference
  description: power assigned to the hero
  label: hero_power.power_id
claim:
- '@id': concepts/superpower#definition
  '@type': Claim
  statement: A superpower identified by a unique id and named by power_name.
  about: concepts/superpower
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#superpower-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the unique identifier of the superpower
  assessment: {'@type': Assessment, supportState: supported}
---

# superpower

A superpower identified by a unique id and named by power_name.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#superpower-id`](../references/database-description.md#superpower-id): “the unique identifier of the superpower”

Instances: rows of [`superpower`](../tables/superpower.md), named by `power_name`; its other columns are on the table page.

## Columns

- [`superpower.power_name`](../tables/superpower.md) (label): the superpower name. Reached from `hero_power` via `power_id` ([mappings/hero-power-power-id-to-superpower](../mappings/hero-power-power-id-to-superpower.md), accepted).
- [`hero_power.power_id`](../tables/hero-power.md) (reference): power assigned to the hero. Refers to `superpower` through [mappings/hero-power-power-id-to-superpower](../mappings/hero-power-power-id-to-superpower.md) (accepted).

## Relationships of its table

- [hero_power.power_id → superpower.id](../mappings/hero-power-power-id-to-superpower.md) (accepted)
