---
type: relationship
title: account.district_id → district.district_id
description: Rows of account refer to rows of district, the district of the branch associated with the account; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/financial/
'@id': mappings/account-district-id-to-district
'@type': Relationship
isPartOf: ./
page: mappings/account-district-id-to-district.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/account
referencedTable: tables/district
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/account#col-district-id
  rightColumn: tables/district#col-district-id
profile:
  '@id': mappings/account-district-id-to-district#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 4500
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 77
  matchedSourceRowCount: 4500
  matchedDistinctKeyCount: 77
  orphanRowCount: 0
  targetRowCount: 77
  targetDistinctKeyCount: 77
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/account-district-id-to-district#predicate
  '@type': ObjectProperty
  label: district
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/account-district-id-to-district#inverse
    '@type': ObjectProperty
    label: accounts
    namingBasis: concept-binding
  subjectConcept: concepts/account
  objectConcept: concepts/district
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/account-district-id-to-district
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/account-district-id-to-district#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/account-district-id-to-district
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/account-district-id-to-district#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/account-district-id-to-district#membership
  '@type': Claim
  statement: account rows refer to district rows through account.district_id = district.district_id.
  about: mappings/account-district-id-to-district
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#account]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship account.district_id → district.district_id

account rows refer to district rows through account.district_id = district.district_id.

Predicate *district* (`account` → `district`), inverse *accounts* (`district` → `account`); named in the concept [district](../concepts/district.md). Measured: each `account` row has exactly one district; 77 of 77 `district` keys have accounts, 58.4 on average.

Meaning: for a `account` row, the referenced `district` row is the district of the branch associated with the account, as the concept [district](../concepts/district.md) (candidate) states for `account.district_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `account` row refers to 0 or 1 `district` row; each `district` row is referred to by any number of `account` rows.

## What the data shows

- `account` has 4500 rows; all have a value in `district_id`.
- 4500 of the 4500 rows with a value match a row in `district`; none is unmatched.
- `district_id` is unique in `district` (77 rows, 77 distinct values): the join returns at most one `district` row for each `account` row.
- The rows of `account` use 77 of these 77 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
