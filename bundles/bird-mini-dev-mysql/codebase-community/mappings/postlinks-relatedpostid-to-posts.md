---
type: relationship
title: postLinks.RelatedPostId → posts.Id
description: Rows of postLinks refer to rows of posts, the post to which the link points; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/codebase-community/
'@id': mappings/postlinks-relatedpostid-to-posts
'@type': Relationship
isPartOf: ./
page: mappings/postlinks-relatedpostid-to-posts.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/postlinks
referencedTable: tables/posts
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/postlinks#col-relatedpostid
  rightColumn: tables/posts#col-id
profile:
  '@id': mappings/postlinks-relatedpostid-to-posts#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-mysql
  sourceRowCount: 11098
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 5175
  matchedSourceRowCount: 11098
  matchedDistinctKeyCount: 5175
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
  '@id': mappings/postlinks-relatedpostid-to-posts#predicate
  '@type': ObjectProperty
  label: related post
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/postlinks-relatedpostid-to-posts#inverse
    '@type': ObjectProperty
    label: incoming links
    namingBasis: concept-binding
  subjectConcept: concepts/post-link
  objectConcept: concepts/post
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/postlinks-relatedpostid-to-posts
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/postlinks-relatedpostid-to-posts#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/postlinks-relatedpostid-to-posts
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/postlinks-relatedpostid-to-posts#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/postlinks-relatedpostid-to-posts#membership
  '@type': Claim
  statement: postLinks rows refer to posts rows through postLinks.RelatedPostId = posts.Id.
  about: mappings/postlinks-relatedpostid-to-posts
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#postlinks]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship postLinks.RelatedPostId → posts.Id

postLinks rows refer to posts rows through postLinks.RelatedPostId = posts.Id.

Predicate *related post* (`postLinks` → `posts`), inverse *incoming links* (`posts` → `postLinks`); named in the concept [post](../concepts/post.md). Measured: each `postLinks` row has exactly one related post; 5175 of 91960 `posts` keys have incoming links, 2.1 on average.

Meaning: for a `postLinks` row, the referenced `posts` row is the post to which the link points, as the concept [post](../concepts/post.md) (candidate) states for `postLinks.RelatedPostId`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `postLinks` row refers to 0 or 1 `posts` row; each `posts` row is referred to by any number of `postLinks` rows.

## What the data shows

- `postLinks` has 11098 rows; all have a value in `RelatedPostId`.
- 11098 of the 11098 rows with a value match a row in `posts`; none is unmatched.
- `Id` is unique in `posts` (91960 rows, 91960 distinct values): the join returns at most one `posts` row for each `postLinks` row.
- The rows of `postLinks` use 5175 of these 91960 values.

Measured on the full tables with the query template `kordp:join-coverage-mysql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
