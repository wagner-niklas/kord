---
type: relationship
title: satscores.cds → schools.CDSCode
description: Rows of satscores refer to rows of schools, the The school or district to which the SAT score results apply; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/california-schools/
'@id': mappings/satscores-cds-to-schools
'@type': Relationship
isPartOf: ./
page: mappings/satscores-cds-to-schools.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/satscores
referencedTable: tables/schools
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/satscores#col-cds
  rightColumn: tables/schools#col-cdscode
profile:
  '@id': mappings/satscores-cds-to-schools#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-sqlite
  sourceRowCount: 2269
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 2269
  matchedSourceRowCount: 2058
  matchedDistinctKeyCount: 2058
  orphanRowCount: 211
  targetRowCount: 17686
  targetDistinctKeyCount: 17686
  targetNullKeyRowCount: 0
  counterexample: ['Example of a value without a match: 1100170000000.']
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 1
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/satscores-cds-to-schools#predicate
  '@type': ObjectProperty
  label: school
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/satscores-cds-to-schools#inverse
    '@type': ObjectProperty
    label: SAT score records
    namingBasis: concept-binding
  subjectConcept: concepts/sat-score-report
  objectConcept: concepts/school
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/satscores-cds-to-schools
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/satscores-cds-to-schools#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '0.907007'
  distinctKeyCoverage: '0.907007'
  observation: [unmatched-nonnull-source-keys]
  violation: [row-coverage-below-policy, distinct-key-coverage-below-policy]
- '@type': LookupAssessment
  binding: mappings/satscores-cds-to-schools
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/satscores-cds-to-schools#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '0.907007'
  distinctKeyCoverage: '0.907007'
  observation: [unmatched-nonnull-source-keys]
  violation: [row-coverage-below-policy, distinct-key-coverage-below-policy]
claim:
- '@id': mappings/satscores-cds-to-schools#membership
  '@type': Claim
  statement: satscores rows refer to schools rows through satscores.cds = schools.CDSCode.
  about: mappings/satscores-cds-to-schools
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#satscores]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship satscores.cds → schools.CDSCode

satscores rows refer to schools rows through satscores.cds = schools.CDSCode.

Predicate *school* (`satscores` → `schools`), inverse *SAT score records* (`schools` → `satscores`); named in the concept [school](../concepts/school.md). Measured: each `satscores` row has at most one school; 2058 of 17686 `schools` keys have SAT score records, 1.0 on average.

Meaning: for a `satscores` row, the referenced `schools` row is the The school or district to which the SAT score results apply, as the concept [school](../concepts/school.md) (candidate) states for `satscores.cds`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `satscores` row refers to exactly 1 `schools` row; each `schools` row is referred to by any number of `satscores` rows.

## What the data shows

- `satscores` has 2269 rows; all have a value in `cds`.
- 2058 of the 2269 rows with a value match a row in `schools`; 211 do not, so an inner join drops them.
- `CDSCode` is unique in `schools` (17686 rows, 17686 distinct values): the join returns at most one `schools` row for each `satscores` row.
- The rows of `satscores` use 2058 of these 17686 values; 211 further values of `cds` have no match.

Example of a value without a match: `1100170000000`.

Measured on the full tables with the query template `kordp:join-coverage-sqlite` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): too few referring rows find a match (`row-coverage-below-policy`); too few distinct keys find a match (`distinct-key-coverage-below-policy`).
- Fails the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (incompatible): too few referring rows find a match (`row-coverage-below-policy`); too few distinct keys find a match (`distinct-key-coverage-below-policy`).
