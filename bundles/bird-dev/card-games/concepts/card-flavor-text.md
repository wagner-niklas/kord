---
type: concept
title: card flavor text
description: The italicized flavor text of a card, as recorded in the card's own table and in its foreign-language translations.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/card-games/
'@id': concepts/card-flavor-text
'@type': Concept
isPartOf: ./
page: concepts/card-flavor-text.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/cards#col-flavortext
  scopeTable: tables/cards
  role: label
  description: The card's flavor text in its original language
  label: cards.flavorText
- '@type': Mapping
  mapsColumn: tables/foreign-data#col-flavortext
  scopeTable: tables/foreign-data
  role: label
  description: The card's flavor text in the foreign language
  label: foreign_data.flavorText
claim:
- '@id': concepts/card-flavor-text#definition
  '@type': Claim
  statement: The italicized flavor text of a card, as recorded in the card's own table and in its foreign-language translations.
  about: concepts/card-flavor-text
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#cards-flavortext]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: The italicized text found below the rules text that has no game function.
  assessment: {'@type': Assessment, supportState: supported}
---

# card flavor text

The italicized flavor text of a card, as recorded in the card's own table and in its foreign-language translations.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#cards-flavortext`](../references/database-description.md#cards-flavortext): “The italicized text found below the rules text that has no game function.”

## Columns

- [`cards.flavorText`](../tables/cards.md) (label): The card's flavor text in its original language. Reached from `foreign_data` via `uuid` ([mappings/foreign-data-uuid-to-cards](../mappings/foreign-data-uuid-to-cards.md), accepted); `legalities` via `uuid` ([mappings/legalities-uuid-to-cards](../mappings/legalities-uuid-to-cards.md), accepted); `rulings` via `uuid` ([mappings/rulings-uuid-to-cards](../mappings/rulings-uuid-to-cards.md), accepted).
- [`foreign_data.flavorText`](../tables/foreign-data.md) (label): The card's flavor text in the foreign language.

The label, measurement and time columns of different tables are not interchangeable: each gives the value of its own table, reached through its own relationship path. The shared concept is no join condition.
