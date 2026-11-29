---
type: relationship
title: badges.userid → users.id
description: Rows of badges refer to rows of users, the user who received the badge; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/codebase-community/
'@id': mappings/badges-userid-to-users
'@type': Relationship
isPartOf: ./
page: mappings/badges-userid-to-users.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/badges
referencedTable: tables/users
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/badges#col-userid
  rightColumn: tables/users#col-id
profile:
  '@id': mappings/badges-userid-to-users#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 79851
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 25078
  matchedSourceRowCount: 79851
  matchedDistinctKeyCount: 25078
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
  '@id': mappings/badges-userid-to-users#predicate
  '@type': ObjectProperty
  label: badge recipient
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/badges-userid-to-users#inverse
    '@type': ObjectProperty
    label: badges
    namingBasis: concept-binding
  subjectConcept: concepts/badge
  objectConcept: concepts/user
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/badges-userid-to-users
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/badges-userid-to-users#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/badges-userid-to-users
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/badges-userid-to-users#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/badges-userid-to-users#membership
  '@type': Claim
  statement: badges rows refer to users rows through badges.userid = users.id.
  about: mappings/badges-userid-to-users
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#badges]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship badges.userid → users.id

badges rows refer to users rows through badges.userid = users.id.

Predicate *badge recipient* (`badges` → `users`), inverse *badges* (`users` → `badges`); named in the concept [user](../concepts/user.md). Measured: each `badges` row has exactly one badge recipient; 25078 of 40325 `users` keys have badges, 3.2 on average.

Meaning: for a `badges` row, the referenced `users` row is the user who received the badge, as the concept [user](../concepts/user.md) (candidate) states for `badges.userid`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `badges` row refers to 0 or 1 `users` row; each `users` row is referred to by any number of `badges` rows.

## What the data shows

- `badges` has 79851 rows; all have a value in `userid`.
- 79851 of the 79851 rows with a value match a row in `users`; none is unmatched.
- `id` is unique in `users` (40325 rows, 40325 distinct values): the join returns at most one `users` row for each `badges` row.
- The rows of `badges` use 25078 of these 40325 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
