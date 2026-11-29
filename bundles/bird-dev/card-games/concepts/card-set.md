---
type: concept
title: card set
description: 'A Magic: The Gathering card set, identified by its code, with cards and set translations referring to it.'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/card-games/
'@id': concepts/card-set
'@type': Concept
isPartOf: ./
page: concepts/card-set.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/sets]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/sets#col-name
  scopeTable: tables/sets
  role: label
  description: The set's name
  label: sets.name
- '@type': Mapping
  mapsColumn: tables/cards#col-setcode
  scopeTable: tables/cards
  role: reference
  description: The set in which this card printing appears
  label: cards.setCode
- '@type': Mapping
  mapsColumn: tables/set-translations#col-setcode
  scopeTable: tables/set-translations
  role: reference
  description: The set whose name is translated
  label: set_translations.setCode
claim:
- '@id': concepts/card-set#definition
  '@type': Claim
  statement: 'A Magic: The Gathering card set, identified by its code, with cards and set translations referring to it.'
  about: concepts/card-set
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#sets-code]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: The set code for the set.
  assessment: {'@type': Assessment, supportState: supported}
---

# card set

A Magic: The Gathering card set, identified by its code, with cards and set translations referring to it.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#sets-code`](../references/database-description.md#sets-code): “The set code for the set.”

Instances: rows of [`sets`](../tables/sets.md), named by `name`; its other columns are on the table page.

## Columns

- [`sets.name`](../tables/sets.md) (label): The set's name. Reached from `cards` via `setCode` ([mappings/cards-setcode-to-sets](../mappings/cards-setcode-to-sets.md), candidate); `set_translations` via `setCode` ([mappings/set-translations-setcode-to-sets](../mappings/set-translations-setcode-to-sets.md), accepted).
- [`cards.setCode`](../tables/cards.md) (reference): The set in which this card printing appears. Refers to `sets` through [mappings/cards-setcode-to-sets](../mappings/cards-setcode-to-sets.md) (candidate).
- [`set_translations.setCode`](../tables/set-translations.md) (reference): The set whose name is translated. Refers to `sets` through [mappings/set-translations-setcode-to-sets](../mappings/set-translations-setcode-to-sets.md) (accepted).

## Relationships of its table

- [cards.setCode → sets.code](../mappings/cards-setcode-to-sets.md) (candidate)
- [set_translations.setCode → sets.code](../mappings/set-translations-setcode-to-sets.md) (accepted)

## Code lists of its columns

- [`sets.type`](../values/sets-col-type.md)

## Open questions about its table

- What do the integer values 0 and 1 in `sets.isFoilOnly` mean? ([table page](../tables/sets.md))
- What do the integer values 0 and 1 in `sets.isForeignOnly` mean? ([table page](../tables/sets.md))
- What do the integer values 0 and 1 in `sets.isNonFoilOnly` mean? ([table page](../tables/sets.md))
- What do the integer values 0 and 1 in `sets.isOnlineOnly` mean? ([table page](../tables/sets.md))
- What do the integer values 0 and 1 in `sets.isPartialPreview` mean? ([table page](../tables/sets.md))
