---
type: concept
title: localized card version
description: A localized card version is the translated name, type, rules text, flavor text, and multiverse identifier of a card in a specific language.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/card-games/
'@id': concepts/localized-card-version
'@type': Concept
isPartOf: ./
page: concepts/localized-card-version.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/foreign-data]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/foreign-data#col-name
  scopeTable: tables/foreign-data
  role: label
  description: name of the localized card version, derived from the column name and its distinct values, not stated by a document or the model
  label: foreign_data.name
claim:
- '@id': concepts/localized-card-version#definition
  '@type': Claim
  statement: A localized card version is the translated name, type, rules text, flavor text, and multiverse identifier of a card in a specific language.
  about: concepts/localized-card-version
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# localized card version

A localized card version is the translated name, type, rules text, flavor text, and multiverse identifier of a card in a specific language.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`foreign_data`](../tables/foreign-data.md), named by `name`; its other columns are on the table page.

## Columns

- [`foreign_data.name`](../tables/foreign-data.md) (label): name of the localized card version, derived from the column name and its distinct values, not stated by a document or the model.

## Relationships of its table

- [foreign_data.uuid → cards.uuid](../mappings/foreign-data-uuid-to-cards.md) (accepted)
