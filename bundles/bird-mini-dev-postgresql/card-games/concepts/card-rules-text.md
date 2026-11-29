---
type: concept
title: card rules text
description: The rules text of a card, as recorded in the cards table and in foreign-language versions.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/card-games/
'@id': concepts/card-rules-text
'@type': Concept
isPartOf: ./
page: concepts/card-rules-text.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/cards#col-text
  scopeTable: tables/cards
  role: label
  description: The rules text of the card
  label: cards.text
- '@type': Mapping
  mapsColumn: tables/foreign-data#col-text
  scopeTable: tables/foreign-data
  role: label
  description: The foreign text ruling of the card
  label: foreign_data.text
claim:
- '@id': concepts/card-rules-text#definition
  '@type': Claim
  statement: The rules text of a card, as recorded in the cards table and in foreign-language versions.
  about: concepts/card-rules-text
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#cards-text]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: The rules text of the card.
  assessment: {'@type': Assessment, supportState: supported}
---

# card rules text

The rules text of a card, as recorded in the cards table and in foreign-language versions.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#cards-text`](../references/database-description.md#cards-text): “The rules text of the card.”

## Columns

- [`cards.text`](../tables/cards.md) (label): The rules text of the card. Reached from `foreign_data` via `uuid` ([mappings/foreign-data-uuid-to-cards](../mappings/foreign-data-uuid-to-cards.md), accepted); `legalities` via `uuid` ([mappings/legalities-uuid-to-cards](../mappings/legalities-uuid-to-cards.md), accepted); `rulings` via `uuid` ([mappings/rulings-uuid-to-cards](../mappings/rulings-uuid-to-cards.md), accepted).
- [`foreign_data.text`](../tables/foreign-data.md) (label): The foreign text ruling of the card.

The label, measurement and time columns of different tables are not interchangeable: each gives the value of its own table, reached through its own relationship path. The shared concept is no join condition.
