---
type: relationship
title: comments.userid → users.id
description: Rows of comments refer to rows of users, the user who posted the comment; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/codebase-community/
'@id': mappings/comments-userid-to-users
'@type': Relationship
isPartOf: ./
page: mappings/comments-userid-to-users.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/comments
referencedTable: tables/users
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/comments#col-userid
  rightColumn: tables/users#col-id
profile:
  '@id': mappings/comments-userid-to-users#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 174285
  nullKeyRowCount: 2835
  sourceDistinctKeyCount: 13647
  matchedSourceRowCount: 171450
  matchedDistinctKeyCount: 13647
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
  '@id': mappings/comments-userid-to-users#predicate
  '@type': ObjectProperty
  label: comment author
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/comments-userid-to-users#inverse
    '@type': ObjectProperty
    label: comments
    namingBasis: concept-binding
  subjectConcept: concepts/comment
  objectConcept: concepts/user
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/comments-userid-to-users
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/comments-userid-to-users#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
  violation: [required-source-key-is-null]
- '@type': LookupAssessment
  binding: mappings/comments-userid-to-users
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/comments-userid-to-users#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
claim:
- '@id': mappings/comments-userid-to-users#membership
  '@type': Claim
  statement: comments rows refer to users rows through comments.userid = users.id.
  about: mappings/comments-userid-to-users
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#comments]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship comments.userid → users.id

comments rows refer to users rows through comments.userid = users.id.

Predicate *comment author* (`comments` → `users`), inverse *comments* (`users` → `comments`); named in the concept [user](../concepts/user.md). Measured: each `comments` row has at most one comment author; 13647 of 40325 `users` keys have comments, 12.6 on average.

Meaning: for a `comments` row, the referenced `users` row is the user who posted the comment, as the concept [user](../concepts/user.md) (candidate) states for `comments.userid`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `comments` row refers to 0 or 1 `users` row; each `users` row is referred to by any number of `comments` rows.

## What the data shows

- `comments` has 174285 rows; 2835 with NULL in `userid` match nothing.
- 171450 of the 171450 rows with a value match a row in `users`; none is unmatched.
- `id` is unique in `users` (40325 rows, 40325 distinct values): the join returns at most one `users` row for each `comments` row.
- The rows of `comments` use 13647 of these 40325 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): some referring rows have no key (NULL) (`required-source-key-is-null`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
