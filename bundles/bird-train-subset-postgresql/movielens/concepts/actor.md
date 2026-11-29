---
type: concept
title: actor
description: An actor identified by a unique actor ID, with gender and quality rating.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/movielens/
'@id': concepts/actor
'@type': Concept
isPartOf: ./
page: concepts/actor.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/actors]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/movies2actors#col-actorid
  scopeTable: tables/movies2actors
  role: reference
  description: actor assigned to the movie
  label: movies2actors.actorid
claim:
- '@id': concepts/actor#definition
  '@type': Claim
  statement: An actor identified by a unique actor ID, with gender and quality rating.
  about: concepts/actor
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#actors-actorid]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: unique identificator number of actors
  assessment: {'@type': Assessment, supportState: supported}
---

# actor

An actor identified by a unique actor ID, with gender and quality rating.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#actors-actorid`](../references/database-description.md#actors-actorid): “unique identificator number of actors”

Instances: rows of [`actors`](../tables/actors.md); its other columns are on the table page.

## Columns

- [`movies2actors.actorid`](../tables/movies2actors.md) (reference): actor assigned to the movie. Refers to `actors` through [mappings/movies2actors-actorid-to-actors](../mappings/movies2actors-actorid-to-actors.md) (accepted).

## Relationships of its table

- [movies2actors.actorid → actors.actorid](../mappings/movies2actors-actorid-to-actors.md) (accepted)

## Code lists of its columns

- [`actors.a_gender`](../values/actors-col-a-gender.md)
