---
type: relationship
title: votes.userid → users.id
description: Rows of votes refer to rows of users, the user who cast the vote; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/codebase-community/
'@id': mappings/votes-userid-to-users
'@type': Relationship
isPartOf: ./
page: mappings/votes-userid-to-users.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/votes
referencedTable: tables/users
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/votes#col-userid
  rightColumn: tables/users#col-id
profile:
  '@id': mappings/votes-userid-to-users#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 38930
  nullKeyRowCount: 35505
  sourceDistinctKeyCount: 509
  matchedSourceRowCount: 3425
  matchedDistinctKeyCount: 509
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
  '@id': mappings/votes-userid-to-users#predicate
  '@type': ObjectProperty
  label: voter
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/votes-userid-to-users#inverse
    '@type': ObjectProperty
    label: votes
    namingBasis: concept-binding
  subjectConcept: concepts/vote
  objectConcept: concepts/user
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/votes-userid-to-users
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/votes-userid-to-users#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
  violation: [required-source-key-is-null]
- '@type': LookupAssessment
  binding: mappings/votes-userid-to-users
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/votes-userid-to-users#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
claim:
- '@id': mappings/votes-userid-to-users#membership
  '@type': Claim
  statement: votes rows refer to users rows through votes.userid = users.id.
  about: mappings/votes-userid-to-users
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#votes]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship votes.userid → users.id

votes rows refer to users rows through votes.userid = users.id.

Predicate *voter* (`votes` → `users`), inverse *votes* (`users` → `votes`); named in the concept [user](../concepts/user.md). Measured: each `votes` row has at most one voter; 509 of 40325 `users` keys have votes, 6.7 on average.

Meaning: for a `votes` row, the referenced `users` row is the user who cast the vote, as the concept [user](../concepts/user.md) (candidate) states for `votes.userid`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `votes` row refers to 0 or 1 `users` row; each `users` row is referred to by any number of `votes` rows.

## What the data shows

- `votes` has 38930 rows; 35505 with NULL in `userid` match nothing.
- 3425 of the 3425 rows with a value match a row in `users`; none is unmatched.
- `id` is unique in `users` (40325 rows, 40325 distinct values): the join returns at most one `users` row for each `votes` row.
- The rows of `votes` use 509 of these 40325 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): some referring rows have no key (NULL) (`required-source-key-is-null`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
