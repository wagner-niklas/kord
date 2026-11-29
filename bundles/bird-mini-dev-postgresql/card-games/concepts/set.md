---
type: concept
title: set
description: A card set (such as an expansion, core set, or promo) in the card game database, identified by a unique code and described by its size, release date, and various flags.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/card-games/
'@id': concepts/set
'@type': Concept
isPartOf: ./
page: concepts/set.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/sets]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/sets#col-name
  scopeTable: tables/sets
  role: label
  description: Name of the set
  label: sets.name
- '@type': Mapping
  mapsColumn: tables/cards#col-setcode
  scopeTable: tables/cards
  role: reference
  description: Set that the card is from
  label: cards.setcode
- '@type': Mapping
  mapsColumn: tables/set-translations#col-setcode
  scopeTable: tables/set-translations
  role: reference
  description: Set to which this translation applies
  label: set_translations.setcode
claim:
- '@id': concepts/set#definition
  '@type': Claim
  statement: A card set (such as an expansion, core set, or promo) in the card game database, identified by a unique code and described by its size, release date, and various flags.
  about: concepts/set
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

# set

A card set (such as an expansion, core set, or promo) in the card game database, identified by a unique code and described by its size, release date, and various flags.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#sets-code`](../references/database-description.md#sets-code): “The set code for the set.”

Instances: rows of [`sets`](../tables/sets.md), named by `name`; its other columns are on the table page.

## Columns

- [`sets.name`](../tables/sets.md) (label): Name of the set. Reached from `cards` via `setcode` ([mappings/cards-setcode-to-sets](../mappings/cards-setcode-to-sets.md), candidate); `set_translations` via `setcode` ([mappings/set-translations-setcode-to-sets](../mappings/set-translations-setcode-to-sets.md), accepted).
- [`cards.setcode`](../tables/cards.md) (reference): Set that the card is from. Refers to `sets` through [mappings/cards-setcode-to-sets](../mappings/cards-setcode-to-sets.md) (candidate).
- [`set_translations.setcode`](../tables/set-translations.md) (reference): Set to which this translation applies. Refers to `sets` through [mappings/set-translations-setcode-to-sets](../mappings/set-translations-setcode-to-sets.md) (accepted).

## Relationships of its table

- [cards.setcode → sets.code](../mappings/cards-setcode-to-sets.md) (candidate)
- [set_translations.setcode → sets.code](../mappings/set-translations-setcode-to-sets.md) (accepted)

## Code lists of its columns

- [`sets.type`](../values/sets-col-type.md)

## Open questions about its table

- What do the integer values 0 and 1 in `sets.isfoilonly` mean? ([table page](../tables/sets.md))
- What do the integer values 0 and 1 in `sets.isforeignonly` mean? ([table page](../tables/sets.md))
- What do the integer values 0 and 1 in `sets.isnonfoilonly` mean? ([table page](../tables/sets.md))
- What do the integer values 0 and 1 in `sets.isonlineonly` mean? ([table page](../tables/sets.md))
- What do the integer values 0 and 1 in `sets.ispartialpreview` mean? ([table page](../tables/sets.md))
