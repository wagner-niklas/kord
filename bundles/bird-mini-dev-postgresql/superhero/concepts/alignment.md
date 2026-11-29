---
type: concept
title: alignment
description: An alignment category for a superhero, identified by a unique id and a text label.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/superhero/
'@id': concepts/alignment
'@type': Concept
isPartOf: ./
page: concepts/alignment.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/alignment]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/alignment#col-alignment
  scopeTable: tables/alignment
  role: label
  description: the alignment of the superhero
  label: alignment.alignment
- '@type': Mapping
  mapsColumn: tables/superhero#col-alignment-id
  scopeTable: tables/superhero
  role: reference
  description: alignment of the superhero
  label: superhero.alignment_id
claim:
- '@id': concepts/alignment#definition
  '@type': Claim
  statement: An alignment category for a superhero, identified by a unique id and a text label.
  about: concepts/alignment
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#alignment-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the unique identifier of the alignment
  assessment: {'@type': Assessment, supportState: supported}
---

# alignment

An alignment category for a superhero, identified by a unique id and a text label.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#alignment-id`](../references/database-description.md#alignment-id): “the unique identifier of the alignment”

Instances: rows of [`alignment`](../tables/alignment.md), named by `alignment`; its other columns are on the table page.

## Columns

- [`alignment.alignment`](../tables/alignment.md) (label): the alignment of the superhero. Reached from `superhero` via `alignment_id` ([mappings/superhero-alignment-id-to-alignment](../mappings/superhero-alignment-id-to-alignment.md), accepted).
- [`superhero.alignment_id`](../tables/superhero.md) (reference): alignment of the superhero. Refers to `alignment` through [mappings/superhero-alignment-id-to-alignment](../mappings/superhero-alignment-id-to-alignment.md) (accepted).

## Relationships of its table

- [superhero.alignment_id → alignment.id](../mappings/superhero-alignment-id-to-alignment.md) (accepted)

## Code lists of its columns

- [`alignment.alignment`](../values/alignment-col-alignment.md)
