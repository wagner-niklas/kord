---
type: relationship
title: posts.ParentId → posts.Id
description: Rows of posts refer to rows of posts; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/codebase-community/
'@id': mappings/posts-parentid-to-posts
'@type': Relationship
isPartOf: ./
page: mappings/posts-parentid-to-posts.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/posts
referencedTable: tables/posts
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/posts#col-parentid
  rightColumn: tables/posts#col-id
profile:
  '@id': mappings/posts-parentid-to-posts#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-mysql
  sourceRowCount: 91960
  nullKeyRowCount: 44211
  sourceDistinctKeyCount: 29001
  matchedSourceRowCount: 47749
  matchedDistinctKeyCount: 29001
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
  '@id': mappings/posts-parentid-to-posts#predicate
  '@type': ObjectProperty
  label: parent
  namingBasis: column-name
  inverseOf:
    '@id': mappings/posts-parentid-to-posts#inverse
    '@type': ObjectProperty
    label: posts
    namingBasis: column-name
  subjectConcept: concepts/post
  objectConcept: concepts/post
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/posts-parentid-to-posts
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/posts-parentid-to-posts#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
  violation: [required-source-key-is-null]
- '@type': LookupAssessment
  binding: mappings/posts-parentid-to-posts
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/posts-parentid-to-posts#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
claim:
- '@id': mappings/posts-parentid-to-posts#membership
  '@type': Claim
  statement: posts rows refer to posts rows through posts.ParentId = posts.Id.
  about: mappings/posts-parentid-to-posts
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#posts]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship posts.ParentId → posts.Id

posts rows refer to posts rows through posts.ParentId = posts.Id.

Predicate *parent* (`posts` → `posts`), inverse *posts* (`posts` → `posts`); named from the column, not by a concept. Measured: each `posts` row has at most one parent; 29001 of 91960 `posts` keys have posts, 1.6 on average.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `posts` row refers to 0 or 1 row of the same table; each row is referred to by any number of rows.

## What the data shows

- `posts` has 91960 rows; 44211 with NULL in `ParentId` match nothing.
- 47749 of the 47749 rows with a value match a row in `posts`; none is unmatched.
- `Id` is unique in `posts` (91960 rows, 91960 distinct values): the join returns at most one referenced row for each `posts` row.
- The rows of `posts` use 29001 of these 91960 values.

Measured on the full tables with the query template `kordp:join-coverage-mysql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): some referring rows have no key (NULL) (`required-source-key-is-null`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
