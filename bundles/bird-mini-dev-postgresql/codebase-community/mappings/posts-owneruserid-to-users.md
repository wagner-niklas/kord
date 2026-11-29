---
type: relationship
title: posts.owneruserid → users.id
description: Rows of posts refer to rows of users, the user who owns the post; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/codebase-community/
'@id': mappings/posts-owneruserid-to-users
'@type': Relationship
isPartOf: ./
page: mappings/posts-owneruserid-to-users.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/posts
referencedTable: tables/users
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/posts#col-owneruserid
  rightColumn: tables/users#col-id
profile:
  '@id': mappings/posts-owneruserid-to-users#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 91966
  nullKeyRowCount: 1392
  sourceDistinctKeyCount: 21979
  matchedSourceRowCount: 90574
  matchedDistinctKeyCount: 21979
  orphanRowCount: 0
  targetRowCount: 40325
  targetDistinctKeyCount: 40325
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/posts-owneruserid-to-users#predicate
  '@type': ObjectProperty
  label: post owner
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/posts-owneruserid-to-users#inverse
    '@type': ObjectProperty
    label: owned posts
    namingBasis: concept-binding
  subjectConcept: concepts/post
  objectConcept: concepts/user
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/posts-owneruserid-to-users
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/posts-owneruserid-to-users#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
  violation: [required-source-key-is-null]
- '@type': LookupAssessment
  binding: mappings/posts-owneruserid-to-users
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/posts-owneruserid-to-users#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
claim:
- '@id': mappings/posts-owneruserid-to-users#membership
  '@type': Claim
  statement: posts rows refer to users rows through posts.owneruserid = users.id.
  about: mappings/posts-owneruserid-to-users
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#posts]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship posts.owneruserid → users.id

posts rows refer to users rows through posts.owneruserid = users.id.

Predicate *post owner* (`posts` → `users`), inverse *owned posts* (`users` → `posts`); named in the concept [user](../concepts/user.md). Measured: each `posts` row has at most one post owner; 21979 of 40325 `users` keys have owned posts, 4.1 on average.

Meaning: for a `posts` row, the referenced `users` row is the user who owns the post, as the concept [user](../concepts/user.md) (candidate) states for `posts.owneruserid`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `posts` row refers to 0 or 1 `users` row; each `users` row is referred to by any number of `posts` rows.

## What the data shows

- `posts` has 91966 rows; 1392 with NULL in `owneruserid` match nothing.
- 90574 of the 90574 rows with a value match a row in `users`; none is unmatched.
- `id` is unique in `users` (40325 rows, 40325 distinct values): the join returns at most one `users` row for each `posts` row.
- The rows of `posts` use 21979 of these 40325 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): some referring rows have no key (NULL) (`required-source-key-is-null`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
