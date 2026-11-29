---
type: relationship
title: posthistory.postid → posts.id
description: Rows of posthistory refer to rows of posts, the post whose history event is recorded; declared in the original SQLite schema of the database, not in this server's.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/codebase-community/
'@id': mappings/posthistory-postid-to-posts
'@type': Relationship
isPartOf: ./
page: mappings/posthistory-postid-to-posts.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/posthistory
referencedTable: tables/posts
candidateSource: original-schema
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/posthistory#col-postid
  rightColumn: tables/posts#col-id
profile:
  '@id': mappings/posthistory-postid-to-posts#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 303155
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 91976
  matchedSourceRowCount: 303114
  matchedDistinctKeyCount: 91966
  orphanRowCount: 41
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
  '@id': mappings/posthistory-postid-to-posts#predicate
  '@type': ObjectProperty
  label: history subject
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/posthistory-postid-to-posts#inverse
    '@type': ObjectProperty
    label: history entries
    namingBasis: concept-binding
  subjectConcept: concepts/post-history-event
  objectConcept: concepts/post
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/posthistory-postid-to-posts
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/posthistory-postid-to-posts#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '0.999865'
  distinctKeyCoverage: '0.999891'
  observation: [unmatched-nonnull-source-keys]
  violation: [row-coverage-below-policy, distinct-key-coverage-below-policy]
- '@type': LookupAssessment
  binding: mappings/posthistory-postid-to-posts
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/posthistory-postid-to-posts#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '0.999865'
  distinctKeyCoverage: '0.999891'
  observation: [unmatched-nonnull-source-keys]
claim:
- '@id': mappings/posthistory-postid-to-posts#membership
  '@type': Claim
  statement: posthistory rows refer to posts rows through posthistory.postid = posts.id.
  about: mappings/posthistory-postid-to-posts
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/original-schema#posthistory]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship posthistory.postid → posts.id

posthistory rows refer to posts rows through posthistory.postid = posts.id.

Predicate *history subject* (`posthistory` → `posts`), inverse *history entries* (`posts` → `posthistory`); named in the concept [post](../concepts/post.md). Measured: each `posthistory` row has at most one history subject; 91966 of 91966 `posts` keys have history entries, 3.3 on average.

Meaning: for a `posthistory` row, the referenced `posts` row is the post whose history event is recorded, as the concept [post](../concepts/post.md) (candidate) states for `posthistory.postid`.

Status: accepted, documented, verbatim; declared in the original SQLite schema of the database, not in this server's (`original-schema`).

Declared cardinality: each `posthistory` row refers to 0 or 1 `posts` row; each `posts` row is referred to by any number of `posthistory` rows.

## What the data shows

- `posthistory` has 303155 rows; all have a value in `postid`.
- 303114 of the 303155 rows with a value match a row in `posts`; 41 do not, so an inner join drops them.
- `id` is unique in `posts` (91966 rows, 91966 distinct values): the join returns at most one `posts` row for each `posthistory` row.
- The rows of `posthistory` use 91966 of these 91966 values; 10 further values of `postid` have no match.

Example of a value without a match: `33616`.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): too few referring rows find a match (`row-coverage-below-policy`); too few distinct keys find a match (`distinct-key-coverage-below-policy`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
