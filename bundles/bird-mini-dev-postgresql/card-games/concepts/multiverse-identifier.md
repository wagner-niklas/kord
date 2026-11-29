---
type: concept
title: multiverse identifier
description: An identifier for a card in the Gatherer database, as recorded in the cards table and in foreign-language versions.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/card-games/
'@id': concepts/multiverse-identifier
'@type': Concept
isPartOf: ./
page: concepts/multiverse-identifier.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/cards#col-multiverseid
  scopeTable: tables/cards
  role: label
  description: Identifier for the card in the Gatherer database
  label: cards.multiverseid
- '@type': Mapping
  mapsColumn: tables/foreign-data#col-multiverseid
  scopeTable: tables/foreign-data
  role: label
  description: The foreign multiverse identifier of the card
  label: foreign_data.multiverseid
claim:
- '@id': concepts/multiverse-identifier#definition
  '@type': Claim
  statement: An identifier for a card in the Gatherer database, as recorded in the cards table and in foreign-language versions.
  about: concepts/multiverse-identifier
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# multiverse identifier

An identifier for a card in the Gatherer database, as recorded in the cards table and in foreign-language versions.

Status: candidate, hypothesized, model-proposal.

## Columns

- [`cards.multiverseid`](../tables/cards.md) (label): Identifier for the card in the Gatherer database. Reached from `foreign_data` via `uuid` ([mappings/foreign-data-uuid-to-cards](../mappings/foreign-data-uuid-to-cards.md), accepted); `legalities` via `uuid` ([mappings/legalities-uuid-to-cards](../mappings/legalities-uuid-to-cards.md), accepted); `rulings` via `uuid` ([mappings/rulings-uuid-to-cards](../mappings/rulings-uuid-to-cards.md), accepted).
- [`foreign_data.multiverseid`](../tables/foreign-data.md) (label): The foreign multiverse identifier of the card.

The label, measurement and time columns of different tables are not interchangeable: each gives the value of its own table, reached through its own relationship path. The shared concept is no join condition.
