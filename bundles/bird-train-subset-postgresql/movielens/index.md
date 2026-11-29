---
okf_version: '0.3'
title: bird-train-subset-postgresql movielens
description: Knowledge bundle for writing SQL against the PostgreSQL database movielens (bird-train-subset-postgresql), built automatically from its schema, data and documentation.
license: CC-BY-SA-4.0
---

# movielens

Automatically built bundle for `movielens` (bird-train-subset-postgresql). SQL dialect: PostgreSQL. Model proposals are published as candidates with their status; there was no independent human review. The same records are an RDF graph (`graph/context.ttl`, written once the bundle is validated) and, as a conceptual model in RDF/OWL terms, with a class per table and a property per relationship and column ([graph/conceptual-model.ttl](graph/conceptual-model.ttl)).

## Tables

| Table | Rows | One row is |
|---|---|---|
| [`actors`](tables/actors.md) | 98690 | A row represents one actor, identified by a unique actor ID, with their gender and a quality rating. (candidate) |
| [`directors`](tables/directors.md) | 2201 | A row represents a director identified by a unique director ID, with a quality rating and an average revenue rating. (candidate) |
| [`movies`](tables/movies.md) | 3832 | Each row represents a movie identified by a unique movieid, with attributes for its release year category, English-language flag, country, and running time category. (candidate) |
| [`movies2actors`](tables/movies2actors.md) | 138349 | A row represents the assignment of an actor to a movie, with a cast number indicating the actor's position or rank in the cast. (candidate) |
| [`movies2directors`](tables/movies2directors.md) | 4141 | A row represents an assignment of a director to a movie, along with the genre of that movie. (candidate) |
| [`u2base`](tables/u2base.md) | 996159 | A row represents a rating given by a user to a movie. (candidate) |
| [`users`](tables/users.md) | 6039 | Each row represents a single user of the movie recommendation system, identified by a unique user ID and characterized by age, gender, and occupation. (candidate) |

## Mappings

Relationships between tables: which column refers to which.

- [movies2actors.actorid → actors.actorid](mappings/movies2actors-actorid-to-actors.md) (accepted, declared)
- [movies2actors.movieid → movies.movieid](mappings/movies2actors-movieid-to-movies.md) (accepted, declared)
- [movies2directors.directorid → directors.directorid](mappings/movies2directors-directorid-to-directors.md) (accepted, declared)
- [movies2directors.movieid → movies.movieid](mappings/movies2directors-movieid-to-movies.md) (accepted, declared)
- [u2base.movieid → movies.movieid](mappings/u2base-movieid-to-movies.md) (accepted, declared)
- [u2base.userid → users.userid](mappings/u2base-userid-to-users.md) (accepted, declared)

## Concepts

- [actor](concepts/actor.md) (candidate): An actor identified by a unique actor ID, with gender and quality rating.
- [director](concepts/director.md) (candidate): A director identified by a unique director ID, with quality rating and average revenue.
- [movie](concepts/movie.md) (candidate): A movie identified by a unique movie ID, with attributes for release year category, English-language flag, country, and running time category.
- [user](concepts/user.md) (candidate): A user of the movie recommendation system, identified by a unique user ID and characterized by age, gender, and occupation.

## Values

Documented codes of a column and their meaning.

- [`actors.a_gender`](values/actors-col-a-gender.md): `M`, `F`
- [`movies.year`](values/movies-col-year.md): `4`, `1`
- [`users.age`](values/users-col-age.md): `1`, `18`, `25`, `35`, `45`, `50`, `56`
- [`users.u_gender`](values/users-col-u-gender.md): `M`, `F`

## References

- [Database description files](references/database-description.md): The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
- [Declared PostgreSQL schema](references/database-schema.md): The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
- [Database snapshot](references/database-snapshot.md): Read-only PostgreSQL database movielens as inspected by this build.
- [Original SQLite schema](references/original-schema.md): The CREATE TABLE statements of the database's original SQLite file movielens.sqlite, from which the PostgreSQL database was made, one passage per table; it declares foreign keys that the PostgreSQL catalog leaves out.

## Policies

A lookup policy is a measurable test of whether a column pair works as a lookup: each referring row finds exactly one row of the referenced table. A relationship page states for each policy whether its measured counts pass it. Passing means the counts fit; it does not show that the relationship is meant.

- [Pipeline optional lookup policy](policies/pipeline-optional-lookup-v1.md): passing means that a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
- [Pipeline required lookup policy](policies/pipeline-required-lookup-v1.md): passing means that every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.

