---
type: concept
title: gender
description: A gender category for superheroes.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/superhero/
'@id': concepts/gender
'@type': Concept
isPartOf: ./
page: concepts/gender.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/gender]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/gender#col-gender
  scopeTable: tables/gender
  role: label
  description: the gender of the superhero
  label: gender.gender
- '@type': Mapping
  mapsColumn: tables/superhero#col-gender-id
  scopeTable: tables/superhero
  role: reference
  description: gender of the superhero
  label: superhero.gender_id
claim:
- '@id': concepts/gender#definition
  '@type': Claim
  statement: A gender category for superheroes.
  about: concepts/gender
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#gender-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the unique identifier of the gender
  assessment: {'@type': Assessment, supportState: supported}
---

# gender

A gender category for superheroes.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#gender-id`](../references/database-description.md#gender-id): “the unique identifier of the gender”

Instances: rows of [`gender`](../tables/gender.md), named by `gender`; its other columns are on the table page.

## Columns

- [`gender.gender`](../tables/gender.md) (label): the gender of the superhero. Reached from `superhero` via `gender_id` ([mappings/superhero-gender-id-to-gender](../mappings/superhero-gender-id-to-gender.md), accepted).
- [`superhero.gender_id`](../tables/superhero.md) (reference): gender of the superhero. Refers to `gender` through [mappings/superhero-gender-id-to-gender](../mappings/superhero-gender-id-to-gender.md) (accepted).

## Relationships of its table

- [superhero.gender_id → gender.id](../mappings/superhero-gender-id-to-gender.md) (accepted)
