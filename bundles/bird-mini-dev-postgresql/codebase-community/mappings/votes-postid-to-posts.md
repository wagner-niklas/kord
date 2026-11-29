---
type: relationship
title: votes.postid → posts.id
description: Rows of votes refer to rows of posts, the post that received the vote; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/codebase-community/
'@id': mappings/votes-postid-to-posts
'@type': Relationship
isPartOf: ./
page: mappings/votes-postid-to-posts.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/votes
referencedTable: tables/posts
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/votes#col-postid
  rightColumn: tables/posts#col-id
profile:
  '@id': mappings/votes-postid-to-posts#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 38930
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 8584
  matchedSourceRowCount: 38930
  matchedDistinctKeyCount: 8584
  orphanRowCount: 0
  targetRowCount: 91966
  targetDistinctKeyCount: 91966
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/votes-postid-to-posts#predicate
  '@type': ObjectProperty
  label: voted post
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/votes-postid-to-posts#inverse
    '@type': ObjectProperty
    label: votes
    namingBasis: concept-binding
  subjectConcept: concepts/vote
  objectConcept: concepts/post
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/votes-postid-to-posts
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/votes-postid-to-posts#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/votes-postid-to-posts
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/votes-postid-to-posts#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/votes-postid-to-posts#membership
  '@type': Claim
  statement: votes rows refer to posts rows through votes.postid = posts.id.
  about: mappings/votes-postid-to-posts
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#votes]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship votes.postid → posts.id

votes rows refer to posts rows through votes.postid = posts.id.

Predicate *voted post* (`votes` → `posts`), inverse *votes* (`posts` → `votes`); named in the concept [post](../concepts/post.md). Measured: each `votes` row has exactly one voted post; 8584 of 91966 `posts` keys have votes, 4.5 on average.

Meaning: for a `votes` row, the referenced `posts` row is the post that received the vote, as the concept [post](../concepts/post.md) (candidate) states for `votes.postid`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `votes` row refers to 0 or 1 `posts` row; each `posts` row is referred to by any number of `votes` rows.

## What the data shows

- `votes` has 38930 rows; all have a value in `postid`.
- 38930 of the 38930 rows with a value match a row in `posts`; none is unmatched.
- `id` is unique in `posts` (91966 rows, 91966 distinct values): the join returns at most one `posts` row for each `votes` row.
- The rows of `votes` use 8584 of these 91966 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
