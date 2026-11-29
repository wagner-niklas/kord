---
type: concept
title: publisher
description: A publisher of superheroes, identified by a unique integer id and a publisher name.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/superhero/
'@id': concepts/publisher
'@type': Concept
isPartOf: ./
page: concepts/publisher.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/publisher]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/publisher#col-publisher-name
  scopeTable: tables/publisher
  role: label
  description: the name of the publisher
  label: publisher.publisher_name
- '@type': Mapping
  mapsColumn: tables/superhero#col-publisher-id
  scopeTable: tables/superhero
  role: reference
  description: publisher of the superhero
  label: superhero.publisher_id
claim:
- '@id': concepts/publisher#definition
  '@type': Claim
  statement: A publisher of superheroes, identified by a unique integer id and a publisher name.
  about: concepts/publisher
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#publisher-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the unique identifier of the publisher
  assessment: {'@type': Assessment, supportState: supported}
---

# publisher

A publisher of superheroes, identified by a unique integer id and a publisher name.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#publisher-id`](../references/database-description.md#publisher-id): “the unique identifier of the publisher”

Instances: rows of [`publisher`](../tables/publisher.md), named by `publisher_name`; its other columns are on the table page.

## Columns

- [`publisher.publisher_name`](../tables/publisher.md) (label): the name of the publisher. Reached from `superhero` via `publisher_id` ([mappings/superhero-publisher-id-to-publisher](../mappings/superhero-publisher-id-to-publisher.md), accepted).
- [`superhero.publisher_id`](../tables/superhero.md) (reference): publisher of the superhero. Refers to `publisher` through [mappings/superhero-publisher-id-to-publisher](../mappings/superhero-publisher-id-to-publisher.md) (accepted).

## Relationships of its table

- [superhero.publisher_id → publisher.id](../mappings/superhero-publisher-id-to-publisher.md) (accepted)
