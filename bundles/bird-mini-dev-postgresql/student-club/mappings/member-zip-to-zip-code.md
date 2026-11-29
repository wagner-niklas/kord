---
type: relationship
title: member.zip → zip_code.zip_code
description: Rows of member refer to rows of zip_code, the ZIP code of the member's hometown; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/student-club/
'@id': mappings/member-zip-to-zip-code
'@type': Relationship
isPartOf: ./
page: mappings/member-zip-to-zip-code.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/member
referencedTable: tables/zip-code
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/member#col-zip
  rightColumn: tables/zip-code#col-zip-code
profile:
  '@id': mappings/member-zip-to-zip-code#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 33
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 33
  matchedSourceRowCount: 33
  matchedDistinctKeyCount: 33
  orphanRowCount: 0
  targetRowCount: 41877
  targetDistinctKeyCount: 41877
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/member-zip-to-zip-code#predicate
  '@type': ObjectProperty
  label: hometown ZIP code
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/member-zip-to-zip-code#inverse
    '@type': ObjectProperty
    label: members
    namingBasis: concept-binding
  subjectConcept: concepts/member
  objectConcept: concepts/zip-code
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/member-zip-to-zip-code
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/member-zip-to-zip-code#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/member-zip-to-zip-code
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/member-zip-to-zip-code#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/member-zip-to-zip-code#membership
  '@type': Claim
  statement: member rows refer to zip_code rows through member.zip = zip_code.zip_code.
  about: mappings/member-zip-to-zip-code
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#member]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship member.zip → zip_code.zip_code

member rows refer to zip_code rows through member.zip = zip_code.zip_code.

Predicate *hometown ZIP code* (`member` → `zip_code`), inverse *members* (`zip_code` → `member`); named in the concept [ZIP code](../concepts/zip-code.md). Measured: each `member` row has exactly one hometown ZIP code; 33 of 41877 `zip_code` keys have members, 1.0 on average.

Meaning: for a `member` row, the referenced `zip_code` row is the ZIP code of the member's hometown, as the concept [ZIP code](../concepts/zip-code.md) (candidate) states for `member.zip`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `member` row refers to 0 or 1 `zip_code` row; each `zip_code` row is referred to by any number of `member` rows.

## What the data shows

- `member` has 33 rows; all have a value in `zip`.
- 33 of the 33 rows with a value match a row in `zip_code`; none is unmatched.
- `zip_code` is unique in `zip_code` (41877 rows, 41877 distinct values): the join returns at most one `zip_code` row for each `member` row.
- The rows of `member` use 33 of these 41877 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
