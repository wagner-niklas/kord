---
type: relationship
title: posts.lasteditoruserid → users.id
description: Rows of posts refer to rows of users, the user who last edited the post; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/codebase-community/
'@id': mappings/posts-lasteditoruserid-to-users
'@type': Relationship
isPartOf: ./
page: mappings/posts-lasteditoruserid-to-users.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/posts
referencedTable: tables/users
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/posts#col-lasteditoruserid
  rightColumn: tables/users#col-id
profile:
  '@id': mappings/posts-lasteditoruserid-to-users#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 91966
  nullKeyRowCount: 47361
  sourceDistinctKeyCount: 6578
  matchedSourceRowCount: 44605
  matchedDistinctKeyCount: 6578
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
  '@id': mappings/posts-lasteditoruserid-to-users#predicate
  '@type': ObjectProperty
  label: last editor
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/posts-lasteditoruserid-to-users#inverse
    '@type': ObjectProperty
    label: last edited posts
    namingBasis: concept-binding
  subjectConcept: concepts/post
  objectConcept: concepts/user
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/posts-lasteditoruserid-to-users
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/posts-lasteditoruserid-to-users#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
  violation: [required-source-key-is-null]
- '@type': LookupAssessment
  binding: mappings/posts-lasteditoruserid-to-users
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/posts-lasteditoruserid-to-users#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
claim:
- '@id': mappings/posts-lasteditoruserid-to-users#membership
  '@type': Claim
  statement: posts rows refer to users rows through posts.lasteditoruserid = users.id.
  about: mappings/posts-lasteditoruserid-to-users
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#posts]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship posts.lasteditoruserid → users.id

posts rows refer to users rows through posts.lasteditoruserid = users.id.

Predicate *last editor* (`posts` → `users`), inverse *last edited posts* (`users` → `posts`); named in the concept [user](../concepts/user.md). Measured: each `posts` row has at most one last editor; 6578 of 40325 `users` keys have last edited posts, 6.8 on average.

Meaning: for a `posts` row, the referenced `users` row is the user who last edited the post, as the concept [user](../concepts/user.md) (candidate) states for `posts.lasteditoruserid`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `posts` row refers to 0 or 1 `users` row; each `users` row is referred to by any number of `posts` rows.

## What the data shows

- `posts` has 91966 rows; 47361 with NULL in `lasteditoruserid` match nothing.
- 44605 of the 44605 rows with a value match a row in `users`; none is unmatched.
- `id` is unique in `users` (40325 rows, 40325 distinct values): the join returns at most one `users` row for each `posts` row.
- The rows of `posts` use 6578 of these 40325 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): some referring rows have no key (NULL) (`required-source-key-is-null`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
