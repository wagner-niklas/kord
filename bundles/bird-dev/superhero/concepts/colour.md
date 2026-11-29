---
type: concept
title: colour
description: A distinct colour value used to describe a superhero's appearance.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/superhero/
'@id': concepts/colour
'@type': Concept
isPartOf: ./
page: concepts/colour.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/colour]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/colour#col-colour
  scopeTable: tables/colour
  role: label
  description: the colour value
  label: colour.colour
- '@type': Mapping
  mapsColumn: tables/superhero#col-eye-colour-id
  scopeTable: tables/superhero
  role: reference
  description: eye colour of the superhero
  label: superhero.eye_colour_id
- '@type': Mapping
  mapsColumn: tables/superhero#col-hair-colour-id
  scopeTable: tables/superhero
  role: reference
  description: hair colour of the superhero
  label: superhero.hair_colour_id
- '@type': Mapping
  mapsColumn: tables/superhero#col-skin-colour-id
  scopeTable: tables/superhero
  role: reference
  description: skin colour of the superhero
  label: superhero.skin_colour_id
claim:
- '@id': concepts/colour#definition
  '@type': Claim
  statement: A distinct colour value used to describe a superhero's appearance.
  about: concepts/colour
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#colour-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the unique identifier of the color
  assessment: {'@type': Assessment, supportState: supported}
---

# colour

A distinct colour value used to describe a superhero's appearance.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#colour-id`](../references/database-description.md#colour-id): “the unique identifier of the color”

Instances: rows of [`colour`](../tables/colour.md), named by `colour`; its other columns are on the table page.

## Columns

- [`colour.colour`](../tables/colour.md) (label): the colour value. Reached from `superhero` via `eye_colour_id` ([mappings/superhero-eye-colour-id-to-colour](../mappings/superhero-eye-colour-id-to-colour.md), accepted); `superhero` via `hair_colour_id` ([mappings/superhero-hair-colour-id-to-colour](../mappings/superhero-hair-colour-id-to-colour.md), accepted); `superhero` via `skin_colour_id` ([mappings/superhero-skin-colour-id-to-colour](../mappings/superhero-skin-colour-id-to-colour.md), accepted).
- [`superhero.eye_colour_id`](../tables/superhero.md) (reference): eye colour of the superhero. Refers to `colour` through [mappings/superhero-eye-colour-id-to-colour](../mappings/superhero-eye-colour-id-to-colour.md) (accepted).
- [`superhero.hair_colour_id`](../tables/superhero.md) (reference): hair colour of the superhero. Refers to `colour` through [mappings/superhero-hair-colour-id-to-colour](../mappings/superhero-hair-colour-id-to-colour.md) (accepted).
- [`superhero.skin_colour_id`](../tables/superhero.md) (reference): skin colour of the superhero. Refers to `colour` through [mappings/superhero-skin-colour-id-to-colour](../mappings/superhero-skin-colour-id-to-colour.md) (accepted).

## Relationships of its table

- [superhero.eye_colour_id → colour.id](../mappings/superhero-eye-colour-id-to-colour.md) (accepted)
- [superhero.hair_colour_id → colour.id](../mappings/superhero-hair-colour-id-to-colour.md) (accepted)
- [superhero.skin_colour_id → colour.id](../mappings/superhero-skin-colour-id-to-colour.md) (accepted)
