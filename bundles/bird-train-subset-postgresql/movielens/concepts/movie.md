---
type: concept
title: movie
description: A movie identified by a unique movie ID, with attributes for release year category, English-language flag, country, and running time category.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/movielens/
'@id': concepts/movie
'@type': Concept
isPartOf: ./
page: concepts/movie.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/movies]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/movies2actors#col-movieid
  scopeTable: tables/movies2actors
  role: reference
  description: movie in which the actor is assigned
  label: movies2actors.movieid
- '@type': Mapping
  mapsColumn: tables/movies2directors#col-movieid
  scopeTable: tables/movies2directors
  role: reference
  description: movie to which the director is assigned
  label: movies2directors.movieid
- '@type': Mapping
  mapsColumn: tables/u2base#col-movieid
  scopeTable: tables/u2base
  role: reference
  description: movie that the user rated
  label: u2base.movieid
claim:
- '@id': concepts/movie#definition
  '@type': Claim
  statement: A movie identified by a unique movie ID, with attributes for release year category, English-language flag, country, and running time category.
  about: concepts/movie
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#movies-movieid]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: unique identifier number of movies
  assessment: {'@type': Assessment, supportState: supported}
---

# movie

A movie identified by a unique movie ID, with attributes for release year category, English-language flag, country, and running time category.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#movies-movieid`](../references/database-description.md#movies-movieid): “unique identifier number of movies”

Instances: rows of [`movies`](../tables/movies.md); its other columns are on the table page.

## Columns

- [`movies2actors.movieid`](../tables/movies2actors.md) (reference): movie in which the actor is assigned. Refers to `movies` through [mappings/movies2actors-movieid-to-movies](../mappings/movies2actors-movieid-to-movies.md) (accepted).
- [`movies2directors.movieid`](../tables/movies2directors.md) (reference): movie to which the director is assigned. Refers to `movies` through [mappings/movies2directors-movieid-to-movies](../mappings/movies2directors-movieid-to-movies.md) (accepted).
- [`u2base.movieid`](../tables/u2base.md) (reference): movie that the user rated. Refers to `movies` through [mappings/u2base-movieid-to-movies](../mappings/u2base-movieid-to-movies.md) (accepted).

## Relationships of its table

- [movies2actors.movieid → movies.movieid](../mappings/movies2actors-movieid-to-movies.md) (accepted)
- [movies2directors.movieid → movies.movieid](../mappings/movies2directors-movieid-to-movies.md) (accepted)
- [u2base.movieid → movies.movieid](../mappings/u2base-movieid-to-movies.md) (accepted)

## Code lists of its columns

- [`movies.year`](../values/movies-col-year.md)

## Open questions about its table

- What do the integer values of `movies.runningtime` represent? ([table page](../tables/movies.md))
- What do the values 'T' and 'F' in `movies.isenglish` mean? ([table page](../tables/movies.md))
- What do the values in `movies.country` mean, especially 'other'? ([table page](../tables/movies.md))
