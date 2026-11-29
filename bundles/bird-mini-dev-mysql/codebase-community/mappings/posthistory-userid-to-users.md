---
type: relationship
title: postHistory.UserId → users.Id
description: Rows of postHistory refer to rows of users, the user who performed the post history action; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/codebase-community/
'@id': mappings/posthistory-userid-to-users
'@type': Relationship
isPartOf: ./
page: mappings/posthistory-userid-to-users.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/posthistory
referencedTable: tables/users
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/posthistory#col-userid
  rightColumn: tables/users#col-id
profile:
  '@id': mappings/posthistory-userid-to-users#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-mysql
  sourceRowCount: 303100
  nullKeyRowCount: 21318
  sourceDistinctKeyCount: 22103
  matchedSourceRowCount: 281782
  matchedDistinctKeyCount: 22103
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
  '@id': mappings/posthistory-userid-to-users#predicate
  '@type': ObjectProperty
  label: history actor
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/posthistory-userid-to-users#inverse
    '@type': ObjectProperty
    label: post history entries
    namingBasis: concept-binding
  subjectConcept: concepts/post-history-event
  objectConcept: concepts/user
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/posthistory-userid-to-users
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/posthistory-userid-to-users#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
  violation: [required-source-key-is-null]
- '@type': LookupAssessment
  binding: mappings/posthistory-userid-to-users
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/posthistory-userid-to-users#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
claim:
- '@id': mappings/posthistory-userid-to-users#membership
  '@type': Claim
  statement: postHistory rows refer to users rows through postHistory.UserId = users.Id.
  about: mappings/posthistory-userid-to-users
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#posthistory]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship postHistory.UserId → users.Id

postHistory rows refer to users rows through postHistory.UserId = users.Id.

Predicate *history actor* (`postHistory` → `users`), inverse *post history entries* (`users` → `postHistory`); named in the concept [user](../concepts/user.md). Measured: each `postHistory` row has at most one history actor; 22103 of 40325 `users` keys have post history entries, 12.7 on average.

Meaning: for a `postHistory` row, the referenced `users` row is the user who performed the post history action, as the concept [user](../concepts/user.md) (candidate) states for `postHistory.UserId`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `postHistory` row refers to 0 or 1 `users` row; each `users` row is referred to by any number of `postHistory` rows.

## What the data shows

- `postHistory` has 303100 rows; 21318 with NULL in `UserId` match nothing.
- 281782 of the 281782 rows with a value match a row in `users`; none is unmatched.
- `Id` is unique in `users` (40325 rows, 40325 distinct values): the join returns at most one `users` row for each `postHistory` row.
- The rows of `postHistory` use 22103 of these 40325 values.

Measured on the full tables with the query template `kordp:join-coverage-mysql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): some referring rows have no key (NULL) (`required-source-key-is-null`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
