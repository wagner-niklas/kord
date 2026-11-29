---
type: concept
title: card name
description: The name of a card, as recorded in the card's own table and in its foreign-language translations.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/card-games/
'@id': concepts/card-name
'@type': Concept
isPartOf: ./
page: concepts/card-name.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/cards#col-name
  scopeTable: tables/cards
  role: label
  description: The card's name in its original language
  label: cards.name
- '@type': Mapping
  mapsColumn: tables/foreign-data#col-name
  scopeTable: tables/foreign-data
  role: label
  description: The card's name in the foreign language
  label: foreign_data.name
claim:
- '@id': concepts/card-name#definition
  '@type': Claim
  statement: The name of a card, as recorded in the card's own table and in its foreign-language translations.
  about: concepts/card-name
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#cards-name]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: The name of the card.
  assessment: {'@type': Assessment, supportState: supported}
---

# card name

The name of a card, as recorded in the card's own table and in its foreign-language translations.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#cards-name`](../references/database-description.md#cards-name): “The name of the card.”

## Columns

- [`cards.name`](../tables/cards.md) (label): The card's name in its original language. Reached from `foreign_data` via `uuid` ([mappings/foreign-data-uuid-to-cards](../mappings/foreign-data-uuid-to-cards.md), accepted); `legalities` via `uuid` ([mappings/legalities-uuid-to-cards](../mappings/legalities-uuid-to-cards.md), accepted); `rulings` via `uuid` ([mappings/rulings-uuid-to-cards](../mappings/rulings-uuid-to-cards.md), accepted).
- [`foreign_data.name`](../tables/foreign-data.md) (label): The card's name in the foreign language.

The label, measurement and time columns of different tables are not interchangeable: each gives the value of its own table, reached through its own relationship path. The shared concept is no join condition.
