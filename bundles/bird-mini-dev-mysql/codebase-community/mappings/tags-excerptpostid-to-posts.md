---
type: relationship
title: tags.ExcerptPostId → posts.Id
description: Rows of tags refer to rows of posts, the post that serves as the tag's excerpt; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/codebase-community/
'@id': mappings/tags-excerptpostid-to-posts
'@type': Relationship
isPartOf: ./
page: mappings/tags-excerptpostid-to-posts.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/tags
referencedTable: tables/posts
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/tags#col-excerptpostid
  rightColumn: tables/posts#col-id
profile:
  '@id': mappings/tags-excerptpostid-to-posts#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-mysql
  sourceRowCount: 1031
  nullKeyRowCount: 436
  sourceDistinctKeyCount: 595
  matchedSourceRowCount: 595
  matchedDistinctKeyCount: 595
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
  '@id': mappings/tags-excerptpostid-to-posts#predicate
  '@type': ObjectProperty
  label: excerpt post
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/tags-excerptpostid-to-posts#inverse
    '@type': ObjectProperty
    label: tag excerpt for
    namingBasis: concept-binding
  subjectConcept: concepts/tag
  objectConcept: concepts/post
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/tags-excerptpostid-to-posts
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/tags-excerptpostid-to-posts#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
  violation: [required-source-key-is-null]
- '@type': LookupAssessment
  binding: mappings/tags-excerptpostid-to-posts
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/tags-excerptpostid-to-posts#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
claim:
- '@id': mappings/tags-excerptpostid-to-posts#membership
  '@type': Claim
  statement: tags rows refer to posts rows through tags.ExcerptPostId = posts.Id.
  about: mappings/tags-excerptpostid-to-posts
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#tags]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship tags.ExcerptPostId → posts.Id

tags rows refer to posts rows through tags.ExcerptPostId = posts.Id.

Predicate *excerpt post* (`tags` → `posts`), inverse *tag excerpt for* (`posts` → `tags`); named in the concept [post](../concepts/post.md). Measured: each `tags` row has at most one excerpt post; 595 of 91960 `posts` keys have tag excerpt for, 1.0 on average.

Meaning: for a `tags` row, the referenced `posts` row is the post that serves as the tag's excerpt, as the concept [post](../concepts/post.md) (candidate) states for `tags.ExcerptPostId`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `tags` row refers to 0 or 1 `posts` row; each `posts` row is referred to by any number of `tags` rows.

## What the data shows

- `tags` has 1031 rows; 436 with NULL in `ExcerptPostId` match nothing.
- 595 of the 595 rows with a value match a row in `posts`; none is unmatched.
- `Id` is unique in `posts` (91960 rows, 91960 distinct values): the join returns at most one `posts` row for each `tags` row.
- The rows of `tags` use 595 of these 91960 values.

Measured on the full tables with the query template `kordp:join-coverage-mysql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): some referring rows have no key (NULL) (`required-source-key-is-null`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
