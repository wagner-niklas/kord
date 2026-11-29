---
type: relationship
title: member.link_to_major → major.major_id
description: Rows of member refer to rows of major, the major of the member; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/student-club/
'@id': mappings/member-link-to-major-to-major
'@type': Relationship
isPartOf: ./
page: mappings/member-link-to-major-to-major.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/member
referencedTable: tables/major
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/member#col-link-to-major
  rightColumn: tables/major#col-major-id
profile:
  '@id': mappings/member-link-to-major-to-major#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 33
  nullKeyRowCount: 1
  sourceDistinctKeyCount: 26
  matchedSourceRowCount: 32
  matchedDistinctKeyCount: 26
  orphanRowCount: 0
  targetRowCount: 113
  targetDistinctKeyCount: 113
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/member-link-to-major-to-major#predicate
  '@type': ObjectProperty
  label: major
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/member-link-to-major-to-major#inverse
    '@type': ObjectProperty
    label: members
    namingBasis: concept-binding
  subjectConcept: concepts/member
  objectConcept: concepts/major
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/member-link-to-major-to-major
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/member-link-to-major-to-major#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
  violation: [required-source-key-is-null]
- '@type': LookupAssessment
  binding: mappings/member-link-to-major-to-major
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/member-link-to-major-to-major#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
claim:
- '@id': mappings/member-link-to-major-to-major#membership
  '@type': Claim
  statement: member rows refer to major rows through member.link_to_major = major.major_id.
  about: mappings/member-link-to-major-to-major
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#member]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship member.link_to_major → major.major_id

member rows refer to major rows through member.link_to_major = major.major_id.

Predicate *major* (`member` → `major`), inverse *members* (`major` → `member`); named in the concept [major](../concepts/major.md). Measured: each `member` row has at most one major; 26 of 113 `major` keys have members, 1.2 on average.

Meaning: for a `member` row, the referenced `major` row is the major of the member, as the concept [major](../concepts/major.md) (candidate) states for `member.link_to_major`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `member` row refers to 0 or 1 `major` row; each `major` row is referred to by any number of `member` rows.

## What the data shows

- `member` has 33 rows; 1 with NULL in `link_to_major` matches nothing.
- 32 of the 32 rows with a value match a row in `major`; none is unmatched.
- `major_id` is unique in `major` (113 rows, 113 distinct values): the join returns at most one `major` row for each `member` row.
- The rows of `member` use 26 of these 113 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): some referring rows have no key (NULL) (`required-source-key-is-null`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
