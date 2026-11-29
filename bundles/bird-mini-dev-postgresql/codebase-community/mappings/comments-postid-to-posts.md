---
type: relationship
title: comments.postid → posts.id
description: Rows of comments refer to rows of posts, the post on which the comment was made; declared in the original SQLite schema of the database, not in this server's.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/codebase-community/
'@id': mappings/comments-postid-to-posts
'@type': Relationship
isPartOf: ./
page: mappings/comments-postid-to-posts.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/comments
referencedTable: tables/posts
candidateSource: original-schema
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/comments#col-postid
  rightColumn: tables/posts#col-id
profile:
  '@id': mappings/comments-postid-to-posts#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 174285
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 53416
  matchedSourceRowCount: 174249
  matchedDistinctKeyCount: 53411
  orphanRowCount: 36
  targetRowCount: 91966
  targetDistinctKeyCount: 91966
  targetNullKeyRowCount: 0
  counterexample: ['Example of a value without a match: 33616.']
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/comments-postid-to-posts#predicate
  '@type': ObjectProperty
  label: commented post
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/comments-postid-to-posts#inverse
    '@type': ObjectProperty
    label: comments
    namingBasis: concept-binding
  subjectConcept: concepts/comment
  objectConcept: concepts/post
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/comments-postid-to-posts
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/comments-postid-to-posts#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '0.999793'
  distinctKeyCoverage: '0.999906'
  observation: [unmatched-nonnull-source-keys]
  violation: [row-coverage-below-policy, distinct-key-coverage-below-policy]
- '@type': LookupAssessment
  binding: mappings/comments-postid-to-posts
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/comments-postid-to-posts#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '0.999793'
  distinctKeyCoverage: '0.999906'
  observation: [unmatched-nonnull-source-keys]
claim:
- '@id': mappings/comments-postid-to-posts#membership
  '@type': Claim
  statement: comments rows refer to posts rows through comments.postid = posts.id.
  about: mappings/comments-postid-to-posts
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/original-schema#comments]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship comments.postid → posts.id

comments rows refer to posts rows through comments.postid = posts.id.

Predicate *commented post* (`comments` → `posts`), inverse *comments* (`posts` → `comments`); named in the concept [post](../concepts/post.md). Measured: each `comments` row has at most one commented post; 53411 of 91966 `posts` keys have comments, 3.3 on average.

Meaning: for a `comments` row, the referenced `posts` row is the post on which the comment was made, as the concept [post](../concepts/post.md) (candidate) states for `comments.postid`.

Status: accepted, documented, verbatim; declared in the original SQLite schema of the database, not in this server's (`original-schema`).

Declared cardinality: each `comments` row refers to 0 or 1 `posts` row; each `posts` row is referred to by any number of `comments` rows.

## What the data shows

- `comments` has 174285 rows; all have a value in `postid`.
- 174249 of the 174285 rows with a value match a row in `posts`; 36 do not, so an inner join drops them.
- `id` is unique in `posts` (91966 rows, 91966 distinct values): the join returns at most one `posts` row for each `comments` row.
- The rows of `comments` use 53411 of these 91966 values; 5 further values of `postid` have no match.

Example of a value without a match: `33616`.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): too few referring rows find a match (`row-coverage-below-policy`); too few distinct keys find a match (`distinct-key-coverage-below-policy`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
