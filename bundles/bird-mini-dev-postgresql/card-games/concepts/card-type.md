---
type: concept
title: card type
description: The type line of a card, including supertypes and subtypes, as recorded in the cards table and in foreign-language versions.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/card-games/
'@id': concepts/card-type
'@type': Concept
isPartOf: ./
page: concepts/card-type.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/cards#col-type
  scopeTable: tables/cards
  role: label
  description: The type of the card as visible
  label: cards.type
- '@type': Mapping
  mapsColumn: tables/foreign-data#col-type
  scopeTable: tables/foreign-data
  role: label
  description: The foreign type of the card
  label: foreign_data.type
claim:
- '@id': concepts/card-type#definition
  '@type': Claim
  statement: The type line of a card, including supertypes and subtypes, as recorded in the cards table and in foreign-language versions.
  about: concepts/card-type
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#cards-type]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: The type of the card as visible, including any supertypes and subtypes.
  assessment: {'@type': Assessment, supportState: supported}
---

# card type

The type line of a card, including supertypes and subtypes, as recorded in the cards table and in foreign-language versions.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#cards-type`](../references/database-description.md#cards-type): “The type of the card as visible, including any supertypes and subtypes.”

## Columns

- [`cards.type`](../tables/cards.md) (label): The type of the card as visible. Reached from `foreign_data` via `uuid` ([mappings/foreign-data-uuid-to-cards](../mappings/foreign-data-uuid-to-cards.md), accepted); `legalities` via `uuid` ([mappings/legalities-uuid-to-cards](../mappings/legalities-uuid-to-cards.md), accepted); `rulings` via `uuid` ([mappings/rulings-uuid-to-cards](../mappings/rulings-uuid-to-cards.md), accepted).
- [`foreign_data.type`](../tables/foreign-data.md) (label): The foreign type of the card.

The label, measurement and time columns of different tables are not interchangeable: each gives the value of its own table, reached through its own relationship path. The shared concept is no join condition.
