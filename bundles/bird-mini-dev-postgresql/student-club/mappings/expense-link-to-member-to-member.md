---
type: relationship
title: expense.link_to_member → member.member_id
description: Rows of expense refer to rows of member, the member who incurred the expense; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/student-club/
'@id': mappings/expense-link-to-member-to-member
'@type': Relationship
isPartOf: ./
page: mappings/expense-link-to-member-to-member.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/expense
referencedTable: tables/member
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/expense#col-link-to-member
  rightColumn: tables/member#col-member-id
profile:
  '@id': mappings/expense-link-to-member-to-member#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 32
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 3
  matchedSourceRowCount: 32
  matchedDistinctKeyCount: 3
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
  '@id': mappings/expense-link-to-member-to-member#predicate
  '@type': ObjectProperty
  label: expense incurrer
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/expense-link-to-member-to-member#inverse
    '@type': ObjectProperty
    label: expenses
    namingBasis: concept-binding
  subjectConcept: concepts/expense
  objectConcept: concepts/member
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/expense-link-to-member-to-member
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/expense-link-to-member-to-member#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/expense-link-to-member-to-member
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/expense-link-to-member-to-member#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/expense-link-to-member-to-member#membership
  '@type': Claim
  statement: expense rows refer to member rows through expense.link_to_member = member.member_id.
  about: mappings/expense-link-to-member-to-member
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#expense]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship expense.link_to_member → member.member_id

expense rows refer to member rows through expense.link_to_member = member.member_id.

Predicate *expense incurrer* (`expense` → `member`), inverse *expenses* (`member` → `expense`); named in the concept [member](../concepts/member.md). Measured: each `expense` row has exactly one expense incurrer; 3 of 33 `member` keys have expenses, 10.7 on average.

Meaning: for a `expense` row, the referenced `member` row is the member who incurred the expense, as the concept [member](../concepts/member.md) (candidate) states for `expense.link_to_member`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `expense` row refers to 0 or 1 `member` row; each `member` row is referred to by any number of `expense` rows.

## What the data shows

- `expense` has 32 rows; all have a value in `link_to_member`.
- 32 of the 32 rows with a value match a row in `member`; none is unmatched.
- `member_id` is unique in `member` (33 rows, 33 distinct values): the join returns at most one `member` row for each `expense` row.
- The rows of `expense` use 3 of these 33 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
