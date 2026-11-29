---
type: relationship
title: income.link_to_member → member.member_id
description: Rows of income refer to rows of member, the member associated with the income record; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/student-club/
'@id': mappings/income-link-to-member-to-member
'@type': Relationship
isPartOf: ./
page: mappings/income-link-to-member-to-member.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/income
referencedTable: tables/member
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/income#col-link-to-member
  rightColumn: tables/member#col-member-id
profile:
  '@id': mappings/income-link-to-member-to-member#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 36
  nullKeyRowCount: 3
  sourceDistinctKeyCount: 31
  matchedSourceRowCount: 33
  matchedDistinctKeyCount: 31
  orphanRowCount: 0
  targetRowCount: 33
  targetDistinctKeyCount: 33
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/income-link-to-member-to-member#predicate
  '@type': ObjectProperty
  label: associated member
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/income-link-to-member-to-member#inverse
    '@type': ObjectProperty
    label: income records
    namingBasis: concept-binding
  subjectConcept: concepts/income-receipt
  objectConcept: concepts/member
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/income-link-to-member-to-member
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/income-link-to-member-to-member#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
  violation: [required-source-key-is-null]
- '@type': LookupAssessment
  binding: mappings/income-link-to-member-to-member
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/income-link-to-member-to-member#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
claim:
- '@id': mappings/income-link-to-member-to-member#membership
  '@type': Claim
  statement: income rows refer to member rows through income.link_to_member = member.member_id.
  about: mappings/income-link-to-member-to-member
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#income]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship income.link_to_member → member.member_id

income rows refer to member rows through income.link_to_member = member.member_id.

Predicate *associated member* (`income` → `member`), inverse *income records* (`member` → `income`); named in the concept [member](../concepts/member.md). Measured: each `income` row has at most one associated member; 31 of 33 `member` keys have income records, 1.1 on average.

Meaning: for a `income` row, the referenced `member` row is the member associated with the income record, as the concept [member](../concepts/member.md) (candidate) states for `income.link_to_member`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `income` row refers to 0 or 1 `member` row; each `member` row is referred to by any number of `income` rows.

## What the data shows

- `income` has 36 rows; 3 with NULL in `link_to_member` match nothing.
- 33 of the 33 rows with a value match a row in `member`; none is unmatched.
- `member_id` is unique in `member` (33 rows, 33 distinct values): the join returns at most one `member` row for each `income` row.
- The rows of `income` use 31 of these 33 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): some referring rows have no key (NULL) (`required-source-key-is-null`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
