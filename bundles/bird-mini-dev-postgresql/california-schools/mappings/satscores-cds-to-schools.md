---
type: relationship
title: satscores.cds → schools.cdscode
description: Rows of satscores refer to rows of schools, the school or district whose SAT scores are recorded in this row; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/california-schools/
'@id': mappings/satscores-cds-to-schools
'@type': Relationship
isPartOf: ./
page: mappings/satscores-cds-to-schools.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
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
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 2269
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 2269
  matchedSourceRowCount: 2269
  matchedDistinctKeyCount: 2269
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
  '@id': mappings/satscores-cds-to-schools#predicate
  '@type': ObjectProperty
  label: school or district
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/satscores-cds-to-schools#inverse
    '@type': ObjectProperty
    label: SAT score records
    namingBasis: concept-binding
  subjectConcept: concepts/sat-score-results
  objectConcept: concepts/school
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/satscores-cds-to-schools
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/satscores-cds-to-schools#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/satscores-cds-to-schools
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/satscores-cds-to-schools#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/satscores-cds-to-schools#membership
  '@type': Claim
  statement: satscores rows refer to schools rows through satscores.cds = schools.cdscode.
  about: mappings/satscores-cds-to-schools
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#satscores]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship satscores.cds → schools.cdscode

satscores rows refer to schools rows through satscores.cds = schools.cdscode.

Predicate *school or district* (`satscores` → `schools`), inverse *SAT score records* (`schools` → `satscores`); named in the concept [school](../concepts/school.md). Measured: each `satscores` row has exactly one school or district; 2269 of 17686 `schools` keys have SAT score records, 1.0 on average.

Meaning: for a `satscores` row, the referenced `schools` row is the school or district whose SAT scores are recorded in this row, as the concept [school](../concepts/school.md) (candidate) states for `satscores.cds`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `satscores` row refers to exactly 1 `schools` row; each `schools` row is referred to by any number of `satscores` rows.

## What the data shows

- `satscores` has 2269 rows; all have a value in `cds`.
- 2269 of the 2269 rows with a value match a row in `schools`; none is unmatched.
- `cdscode` is unique in `schools` (17686 rows, 17686 distinct values): the join returns at most one `schools` row for each `satscores` row.
- The rows of `satscores` use 2269 of these 17686 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
