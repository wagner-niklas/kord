---
type: relationship
title: attendance.link_to_member → member.member_id
description: Rows of attendance refer to rows of member, the member who attended the event; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/student-club/
'@id': mappings/attendance-link-to-member-to-member
'@type': Relationship
isPartOf: ./
page: mappings/attendance-link-to-member-to-member.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/attendance
referencedTable: tables/member
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/attendance#col-link-to-member
  rightColumn: tables/member#col-member-id
profile:
  '@id': mappings/attendance-link-to-member-to-member#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 326
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 30
  matchedSourceRowCount: 326
  matchedDistinctKeyCount: 30
  orphanRowCount: 0
  targetRowCount: 33
  targetDistinctKeyCount: 33
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 1
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/attendance-link-to-member-to-member#predicate
  '@type': ObjectProperty
  label: attendee
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/attendance-link-to-member-to-member#inverse
    '@type': ObjectProperty
    label: attendance records
    namingBasis: concept-binding
  objectConcept: concepts/member
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/attendance-link-to-member-to-member
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/attendance-link-to-member-to-member#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/attendance-link-to-member-to-member
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/attendance-link-to-member-to-member#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/attendance-link-to-member-to-member#membership
  '@type': Claim
  statement: attendance rows refer to member rows through attendance.link_to_member = member.member_id.
  about: mappings/attendance-link-to-member-to-member
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#attendance]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship attendance.link_to_member → member.member_id

attendance rows refer to member rows through attendance.link_to_member = member.member_id.

Predicate *attendee* (`attendance` → `member`), inverse *attendance records* (`member` → `attendance`); named in the concept [member](../concepts/member.md). Measured: each `attendance` row has exactly one attendee; 30 of 33 `member` keys have attendance records, 10.9 on average.

Meaning: for a `attendance` row, the referenced `member` row is the member who attended the event, as the concept [member](../concepts/member.md) (candidate) states for `attendance.link_to_member`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `attendance` row refers to exactly 1 `member` row; each `member` row is referred to by any number of `attendance` rows.

## What the data shows

- `attendance` has 326 rows; all have a value in `link_to_member`.
- 326 of the 326 rows with a value match a row in `member`; none is unmatched.
- `member_id` is unique in `member` (33 rows, 33 distinct values): the join returns at most one `member` row for each `attendance` row.
- The rows of `attendance` use 30 of these 33 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
