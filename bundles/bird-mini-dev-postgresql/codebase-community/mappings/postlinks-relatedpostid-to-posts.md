---
type: relationship
title: postlinks.relatedpostid → posts.id
description: Rows of postlinks refer to rows of posts, the post to which the link points; declared in the original SQLite schema of the database, not in this server's.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/codebase-community/
'@id': mappings/postlinks-relatedpostid-to-posts
'@type': Relationship
isPartOf: ./
page: mappings/postlinks-relatedpostid-to-posts.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/postlinks
referencedTable: tables/posts
candidateSource: original-schema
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
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 11102
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 5177
  matchedSourceRowCount: 11099
  matchedDistinctKeyCount: 5175
  orphanRowCount: 3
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
  checkResult: incompatible
  rowCoverage: '0.99973'
  distinctKeyCoverage: '0.999614'
  observation: [unmatched-nonnull-source-keys]
  violation: [row-coverage-below-policy, distinct-key-coverage-below-policy]
- '@type': LookupAssessment
  binding: mappings/postlinks-relatedpostid-to-posts
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/postlinks-relatedpostid-to-posts#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '0.99973'
  distinctKeyCoverage: '0.999614'
  observation: [unmatched-nonnull-source-keys]
claim:
- '@id': mappings/postlinks-relatedpostid-to-posts#membership
  '@type': Claim
  statement: postlinks rows refer to posts rows through postlinks.relatedpostid = posts.id.
  about: mappings/postlinks-relatedpostid-to-posts
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/original-schema#postlinks]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship postlinks.relatedpostid → posts.id

postlinks rows refer to posts rows through postlinks.relatedpostid = posts.id.

Predicate *related post* (`postlinks` → `posts`), inverse *incoming links* (`posts` → `postlinks`); named in the concept [post](../concepts/post.md). Measured: each `postlinks` row has at most one related post; 5175 of 91966 `posts` keys have incoming links, 2.1 on average.

Meaning: for a `postlinks` row, the referenced `posts` row is the post to which the link points, as the concept [post](../concepts/post.md) (candidate) states for `postlinks.relatedpostid`.

Status: accepted, documented, verbatim; declared in the original SQLite schema of the database, not in this server's (`original-schema`).

Declared cardinality: each `postlinks` row refers to 0 or 1 `posts` row; each `posts` row is referred to by any number of `postlinks` rows.

## What the data shows

- `postlinks` has 11102 rows; all have a value in `relatedpostid`.
- 11099 of the 11102 rows with a value match a row in `posts`; 3 do not, so an inner join drops them.
- `id` is unique in `posts` (91966 rows, 91966 distinct values): the join returns at most one `posts` row for each `postlinks` row.
- The rows of `postlinks` use 5175 of these 91966 values; 2 further values of `relatedpostid` have no match.

Example of a value without a match: `33616`.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): too few referring rows find a match (`row-coverage-below-policy`); too few distinct keys find a match (`distinct-key-coverage-below-policy`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
