---
type: relationship
title: comments.PostId → posts.Id
description: Rows of comments refer to rows of posts, the post on which the comment was made; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/codebase-community/
'@id': mappings/comments-postid-to-posts
'@type': Relationship
isPartOf: ./
page: mappings/comments-postid-to-posts.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/comments
referencedTable: tables/posts
candidateSource: declared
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
  profileTemplate: kordp:join-coverage-mysql
  sourceRowCount: 174218
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 53407
  matchedSourceRowCount: 174218
  matchedDistinctKeyCount: 53407
  orphanRowCount: 0
  targetRowCount: 91960
  targetDistinctKeyCount: 91960
  targetNullKeyRowCount: 0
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
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/comments-postid-to-posts
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/comments-postid-to-posts#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/comments-postid-to-posts#membership
  '@type': Claim
  statement: comments rows refer to posts rows through comments.PostId = posts.Id.
  about: mappings/comments-postid-to-posts
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#comments]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship comments.PostId → posts.Id

comments rows refer to posts rows through comments.PostId = posts.Id.

Predicate *commented post* (`comments` → `posts`), inverse *comments* (`posts` → `comments`); named in the concept [post](../concepts/post.md). Measured: each `comments` row has exactly one commented post; 53407 of 91960 `posts` keys have comments, 3.3 on average.

Meaning: for a `comments` row, the referenced `posts` row is the post on which the comment was made, as the concept [post](../concepts/post.md) (candidate) states for `comments.PostId`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `comments` row refers to 0 or 1 `posts` row; each `posts` row is referred to by any number of `comments` rows.

## What the data shows

- `comments` has 174218 rows; all have a value in `PostId`.
- 174218 of the 174218 rows with a value match a row in `posts`; none is unmatched.
- `Id` is unique in `posts` (91960 rows, 91960 distinct values): the join returns at most one `posts` row for each `comments` row.
- The rows of `comments` use 53407 of these 91960 values.

Measured on the full tables with the query template `kordp:join-coverage-mysql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
