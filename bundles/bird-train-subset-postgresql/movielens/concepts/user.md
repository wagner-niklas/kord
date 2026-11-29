---
type: concept
title: user
description: A user of the movie recommendation system, identified by a unique user ID and characterized by age, gender, and occupation.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/movielens/
'@id': concepts/user
'@type': Concept
isPartOf: ./
page: concepts/user.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/users]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/u2base#col-userid
  scopeTable: tables/u2base
  role: reference
  description: user who gave the rating
  label: u2base.userid
claim:
- '@id': concepts/user#definition
  '@type': Claim
  statement: A user of the movie recommendation system, identified by a unique user ID and characterized by age, gender, and occupation.
  about: concepts/user
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#users-userid]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: unique identifier number of users
  assessment: {'@type': Assessment, supportState: supported}
---

# user

A user of the movie recommendation system, identified by a unique user ID and characterized by age, gender, and occupation.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#users-userid`](../references/database-description.md#users-userid): “unique identifier number of users”

Instances: rows of [`users`](../tables/users.md); its other columns are on the table page.

## Columns

- [`u2base.userid`](../tables/u2base.md) (reference): user who gave the rating. Refers to `users` through [mappings/u2base-userid-to-users](../mappings/u2base-userid-to-users.md) (accepted).

## Relationships of its table

- [u2base.userid → users.userid](../mappings/u2base-userid-to-users.md) (accepted)

## Code lists of its columns

- [`users.age`](../values/users-col-age.md)
- [`users.u_gender`](../values/users-col-u-gender.md)

## Open questions about its table

- What occupations do the numeric codes in `users.occupation` represent? ([table page](../tables/users.md))
