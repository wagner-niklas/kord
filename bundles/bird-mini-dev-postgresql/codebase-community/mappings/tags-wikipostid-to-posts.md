---
type: relationship
title: tags.wikipostid → posts.id
description: Rows of tags refer to rows of posts, the post that serves as the tag's wiki; proposed from the data.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/codebase-community/
'@id': mappings/tags-wikipostid-to-posts
'@type': Relationship
isPartOf: ./
page: mappings/tags-wikipostid-to-posts.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/tags
referencedTable: tables/posts
candidateSource: data-proposal
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/tags#col-wikipostid
  rightColumn: tables/posts#col-id
profile:
  '@id': mappings/tags-wikipostid-to-posts#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 1032
  nullKeyRowCount: 436
  sourceDistinctKeyCount: 596
  matchedSourceRowCount: 596
  matchedDistinctKeyCount: 596
  orphanRowCount: 0
  targetRowCount: 91966
  targetDistinctKeyCount: 91966
  targetNullKeyRowCount: 0
lifecycle: candidate
predicate:
  '@id': mappings/tags-wikipostid-to-posts#predicate
  '@type': ObjectProperty
  label: wiki post
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/tags-wikipostid-to-posts#inverse
    '@type': ObjectProperty
    label: tag wiki for
    namingBasis: concept-binding
  subjectConcept: concepts/tag
  objectConcept: concepts/post
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/tags-wikipostid-to-posts
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/tags-wikipostid-to-posts#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
  violation: [required-source-key-is-null]
- '@type': LookupAssessment
  binding: mappings/tags-wikipostid-to-posts
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/tags-wikipostid-to-posts#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
assessment:
  '@id': mappings/tags-wikipostid-to-posts#judgement
  '@type': Assessment
  judgement: plausible
  rationale: The source column description states it is 'the wiki post id of the tag', and the target column is the post id, indicating a semantic reference. The measured overlap shows all 596 non-null distinct source values match posts.Id, with no orphan values, and posts.Id is unique. Although the source has many nulls, the optional lookup policy is compatible, and the declared foreign key for ExcerptPostId to posts.Id supports that WikiPostId similarly references posts.
claim:
- '@id': mappings/tags-wikipostid-to-posts#membership
  '@type': Claim
  statement: tags rows refer to posts rows through tags.wikipostid = posts.id.
  about: mappings/tags-wikipostid-to-posts
  scope: scopes/snapshot-v1
  evidenceBasis: observed
  evidence: [references/database-schema#tags, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  assessment: {'@type': Assessment, supportState: unknown}
---

# Relationship tags.wikipostid → posts.id

tags rows refer to posts rows through tags.wikipostid = posts.id.

Predicate *wiki post* (`tags` → `posts`), inverse *tag wiki for* (`posts` → `tags`); named in the concept [post](../concepts/post.md). Measured: each `tags` row has at most one wiki post; 596 of 91966 `posts` keys have tag wiki for, 1.0 on average.

Meaning: for a `tags` row, the referenced `posts` row is the post that serves as the tag's wiki, as the concept [post](../concepts/post.md) (candidate) states for `tags.wikipostid`.

Status: candidate, observed, model-proposal; proposed from the data (`data-proposal`).

## What the data shows

- `tags` has 1032 rows; 436 with NULL in `wikipostid` match nothing.
- 596 of the 596 rows with a value match a row in `posts`; none is unmatched.
- `id` is unique in `posts` (91966 rows, 91966 distinct values): the join returns at most one `posts` row for each `tags` row.
- The rows of `tags` use 596 of these 91966 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Model judgement

plausible: The source column description states it is 'the wiki post id of the tag', and the target column is the post id, indicating a semantic reference. The measured overlap shows all 596 non-null distinct source values match posts.Id, with no orphan values, and posts.Id is unique. Although the source has many nulls, the optional lookup policy is compatible, and the declared foreign key for ExcerptPostId to posts.Id supports that WikiPostId similarly references posts.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): some referring rows have no key (NULL) (`required-source-key-is-null`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
