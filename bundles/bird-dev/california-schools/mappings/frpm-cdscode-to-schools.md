---
type: relationship
title: frpm.CDSCode → schools.CDSCode
description: Rows of frpm refer to rows of schools, the The school or district office to which the meal eligibility data applies; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/california-schools/
'@id': mappings/frpm-cdscode-to-schools
'@type': Relationship
isPartOf: ./
page: mappings/frpm-cdscode-to-schools.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/frpm
referencedTable: tables/schools
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/frpm#col-cdscode
  rightColumn: tables/schools#col-cdscode
profile:
  '@id': mappings/frpm-cdscode-to-schools#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-sqlite
  sourceRowCount: 9986
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 9986
  matchedSourceRowCount: 9986
  matchedDistinctKeyCount: 9986
  orphanRowCount: 0
  targetRowCount: 17686
  targetDistinctKeyCount: 17686
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 1
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/frpm-cdscode-to-schools#predicate
  '@type': ObjectProperty
  label: school
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/frpm-cdscode-to-schools#inverse
    '@type': ObjectProperty
    label: meal eligibility records
    namingBasis: concept-binding
  subjectConcept: concepts/meal-eligibility-record
  objectConcept: concepts/school
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/frpm-cdscode-to-schools
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/frpm-cdscode-to-schools#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/frpm-cdscode-to-schools
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/frpm-cdscode-to-schools#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/frpm-cdscode-to-schools#membership
  '@type': Claim
  statement: frpm rows refer to schools rows through frpm.CDSCode = schools.CDSCode.
  about: mappings/frpm-cdscode-to-schools
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#frpm]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship frpm.CDSCode → schools.CDSCode

frpm rows refer to schools rows through frpm.CDSCode = schools.CDSCode.

Predicate *school* (`frpm` → `schools`), inverse *meal eligibility records* (`schools` → `frpm`); named in the concept [school](../concepts/school.md). Measured: each `frpm` row has exactly one school; 9986 of 17686 `schools` keys have meal eligibility records, 1.0 on average.

Meaning: for a `frpm` row, the referenced `schools` row is the The school or district office to which the meal eligibility data applies, as the concept [school](../concepts/school.md) (candidate) states for `frpm.CDSCode`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `frpm` row refers to exactly 1 `schools` row; each `schools` row is referred to by any number of `frpm` rows.

## What the data shows

- `frpm` has 9986 rows; all have a value in `CDSCode`.
- 9986 of the 9986 rows with a value match a row in `schools`; none is unmatched.
- `CDSCode` is unique in `schools` (17686 rows, 17686 distinct values): the join returns at most one `schools` row for each `frpm` row.
- The rows of `frpm` use 9986 of these 17686 values.

Measured on the full tables with the query template `kordp:join-coverage-sqlite` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
