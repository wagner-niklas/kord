---
type: relationship
title: u2base.userid → users.userid
description: Rows of u2base refer to rows of users, the user who gave the rating; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/movielens/
'@id': mappings/u2base-userid-to-users
'@type': Relationship
isPartOf: ./
page: mappings/u2base-userid-to-users.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/u2base
referencedTable: tables/users
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/u2base#col-userid
  rightColumn: tables/users#col-userid
profile:
  '@id': mappings/u2base-userid-to-users#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 996159
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 6039
  matchedSourceRowCount: 996159
  matchedDistinctKeyCount: 6039
  orphanRowCount: 0
  targetRowCount: 6039
  targetDistinctKeyCount: 6039
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 1
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/u2base-userid-to-users#predicate
  '@type': ObjectProperty
  label: user
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/u2base-userid-to-users#inverse
    '@type': ObjectProperty
    label: ratings
    namingBasis: concept-binding
  objectConcept: concepts/user
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/u2base-userid-to-users
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/u2base-userid-to-users#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/u2base-userid-to-users
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/u2base-userid-to-users#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/u2base-userid-to-users#membership
  '@type': Claim
  statement: u2base rows refer to users rows through u2base.userid = users.userid.
  about: mappings/u2base-userid-to-users
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#u2base]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship u2base.userid → users.userid

u2base rows refer to users rows through u2base.userid = users.userid.

Predicate *user* (`u2base` → `users`), inverse *ratings* (`users` → `u2base`); named in the concept [user](../concepts/user.md). Measured: each `u2base` row has exactly one user; 6039 of 6039 `users` keys have ratings, 165.0 on average.

Meaning: for a `u2base` row, the referenced `users` row is the user who gave the rating, as the concept [user](../concepts/user.md) (candidate) states for `u2base.userid`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `u2base` row refers to exactly 1 `users` row; each `users` row is referred to by any number of `u2base` rows.

## What the data shows

- `u2base` has 996159 rows; all have a value in `userid`.
- 996159 of the 996159 rows with a value match a row in `users`; none is unmatched.
- `userid` is unique in `users` (6039 rows, 6039 distinct values): the join returns at most one `users` row for each `u2base` row.
- The rows of `u2base` use 6039 of these 6039 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
