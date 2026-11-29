---
type: concept
title: set name
description: The name of a card set, as recorded in the set's own table and in its translations.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/card-games/
'@id': concepts/set-name
'@type': Concept
isPartOf: ./
page: concepts/set-name.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/sets#col-name
  scopeTable: tables/sets
  role: label
  description: The set's name in its original language
  label: sets.name
- '@type': Mapping
  mapsColumn: tables/set-translations#col-translation
  scopeTable: tables/set-translations
  role: label
  description: The set's name in the translated language
  label: set_translations.translation
claim:
- '@id': concepts/set-name#definition
  '@type': Claim
  statement: The name of a card set, as recorded in the set's own table and in its translations.
  about: concepts/set-name
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#sets-name]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: The name of the set.
  assessment: {'@type': Assessment, supportState: supported}
---

# set name

The name of a card set, as recorded in the set's own table and in its translations.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#sets-name`](../references/database-description.md#sets-name): “The name of the set.”

## Columns

- [`sets.name`](../tables/sets.md) (label): The set's name in its original language. Reached from `cards` via `setCode` ([mappings/cards-setcode-to-sets](../mappings/cards-setcode-to-sets.md), candidate); `set_translations` via `setCode` ([mappings/set-translations-setcode-to-sets](../mappings/set-translations-setcode-to-sets.md), accepted).
- [`set_translations.translation`](../tables/set-translations.md) (label): The set's name in the translated language.

The label, measurement and time columns of different tables are not interchangeable: each gives the value of its own table, reached through its own relationship path. The shared concept is no join condition.
