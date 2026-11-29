---
type: concept
title: foreign card version
description: 'A foreign card version is a translated version of a Magic: The Gathering card in a specific foreign language, identified by a unique id and linked to the original card via uuid.'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/card-games/
'@id': concepts/foreign-card-version
'@type': Concept
isPartOf: ./
page: concepts/foreign-card-version.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/foreign-data]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/foreign-data#col-name
  scopeTable: tables/foreign-data
  role: label
  description: name of the foreign card version, derived from the column name and its distinct values, not stated by a document or the model
  label: foreign_data.name
claim:
- '@id': concepts/foreign-card-version#definition
  '@type': Claim
  statement: 'A foreign card version is a translated version of a Magic: The Gathering card in a specific foreign language, identified by a unique id and linked to the original card via uuid.'
  about: concepts/foreign-card-version
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# foreign card version

A foreign card version is a translated version of a Magic: The Gathering card in a specific foreign language, identified by a unique id and linked to the original card via uuid.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`foreign_data`](../tables/foreign-data.md), named by `name`; its other columns are on the table page.

## Columns

- [`foreign_data.name`](../tables/foreign-data.md) (label): name of the foreign card version, derived from the column name and its distinct values, not stated by a document or the model.

## Relationships of its table

- [foreign_data.uuid → cards.uuid](../mappings/foreign-data-uuid-to-cards.md) (accepted)
