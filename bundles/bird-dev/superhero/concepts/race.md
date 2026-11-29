---
type: concept
title: race
description: A race entry identified by a unique id and a race name.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/superhero/
'@id': concepts/race
'@type': Concept
isPartOf: ./
page: concepts/race.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/race]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/race#col-race
  scopeTable: tables/race
  role: label
  description: the race of the superhero
  label: race.race
- '@type': Mapping
  mapsColumn: tables/superhero#col-race-id
  scopeTable: tables/superhero
  role: reference
  description: race of the superhero
  label: superhero.race_id
claim:
- '@id': concepts/race#definition
  '@type': Claim
  statement: A race entry identified by a unique id and a race name.
  about: concepts/race
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#race-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the unique identifier of the race
  assessment: {'@type': Assessment, supportState: supported}
---

# race

A race entry identified by a unique id and a race name.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#race-id`](../references/database-description.md#race-id): “the unique identifier of the race”

Instances: rows of [`race`](../tables/race.md), named by `race`; its other columns are on the table page.

## Columns

- [`race.race`](../tables/race.md) (label): the race of the superhero. Reached from `superhero` via `race_id` ([mappings/superhero-race-id-to-race](../mappings/superhero-race-id-to-race.md), accepted).
- [`superhero.race_id`](../tables/superhero.md) (reference): race of the superhero. Refers to `race` through [mappings/superhero-race-id-to-race](../mappings/superhero-race-id-to-race.md) (accepted).

## Relationships of its table

- [superhero.race_id → race.id](../mappings/superhero-race-id-to-race.md) (accepted)
