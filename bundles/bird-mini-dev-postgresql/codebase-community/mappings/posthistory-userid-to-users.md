---
type: relationship
title: posthistory.userid → users.id
description: Rows of posthistory refer to rows of users, the user who performed the post history action; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/codebase-community/
'@id': mappings/posthistory-userid-to-users
'@type': Relationship
isPartOf: ./
page: mappings/posthistory-userid-to-users.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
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
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 303155
  nullKeyRowCount: 21326
  sourceDistinctKeyCount: 22107
  matchedSourceRowCount: 281829
  matchedDistinctKeyCount: 22107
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
  statement: posthistory rows refer to users rows through posthistory.userid = users.id.
  about: mappings/posthistory-userid-to-users
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#posthistory]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship posthistory.userid → users.id

posthistory rows refer to users rows through posthistory.userid = users.id.

Predicate *history actor* (`posthistory` → `users`), inverse *post history entries* (`users` → `posthistory`); named in the concept [user](../concepts/user.md). Measured: each `posthistory` row has at most one history actor; 22107 of 40325 `users` keys have post history entries, 12.7 on average.

Meaning: for a `posthistory` row, the referenced `users` row is the user who performed the post history action, as the concept [user](../concepts/user.md) (candidate) states for `posthistory.userid`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `posthistory` row refers to 0 or 1 `users` row; each `users` row is referred to by any number of `posthistory` rows.

## What the data shows

- `posthistory` has 303155 rows; 21326 with NULL in `userid` match nothing.
- 281829 of the 281829 rows with a value match a row in `users`; none is unmatched.
- `id` is unique in `users` (40325 rows, 40325 distinct values): the join returns at most one `users` row for each `posthistory` row.
- The rows of `posthistory` use 22107 of these 40325 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): some referring rows have no key (NULL) (`required-source-key-is-null`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
