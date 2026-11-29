---
type: relationship
title: employees.officecode → offices.officecode
description: Rows of employees refer to rows of offices, the office where the employee works; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/car-retails/
'@id': mappings/employees-officecode-to-offices
'@type': Relationship
isPartOf: ./
page: mappings/employees-officecode-to-offices.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/employees
referencedTable: tables/offices
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/employees#col-officecode
  rightColumn: tables/offices#col-officecode
profile:
  '@id': mappings/employees-officecode-to-offices#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 23
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 7
  matchedSourceRowCount: 23
  matchedDistinctKeyCount: 7
  orphanRowCount: 0
  targetRowCount: 7
  targetDistinctKeyCount: 7
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 1
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/employees-officecode-to-offices#predicate
  '@type': ObjectProperty
  label: office
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/employees-officecode-to-offices#inverse
    '@type': ObjectProperty
    label: employees
    namingBasis: concept-binding
  subjectConcept: concepts/employee
  objectConcept: concepts/office
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/employees-officecode-to-offices
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/employees-officecode-to-offices#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/employees-officecode-to-offices
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/employees-officecode-to-offices#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/employees-officecode-to-offices#membership
  '@type': Claim
  statement: employees rows refer to offices rows through employees.officecode = offices.officecode.
  about: mappings/employees-officecode-to-offices
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#employees]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship employees.officecode → offices.officecode

employees rows refer to offices rows through employees.officecode = offices.officecode.

Predicate *office* (`employees` → `offices`), inverse *employees* (`offices` → `employees`); named in the concept [office](../concepts/office.md). Measured: each `employees` row has exactly one office; 7 of 7 `offices` keys have employees, 3.3 on average.

Meaning: for a `employees` row, the referenced `offices` row is the office where the employee works, as the concept [office](../concepts/office.md) (candidate) states for `employees.officecode`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `employees` row refers to exactly 1 `offices` row; each `offices` row is referred to by any number of `employees` rows.

## What the data shows

- `employees` has 23 rows; all have a value in `officecode`.
- 23 of the 23 rows with a value match a row in `offices`; none is unmatched.
- `officecode` is unique in `offices` (7 rows, 7 distinct values): the join returns at most one `offices` row for each `employees` row.
- The rows of `employees` use 7 of these 7 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
