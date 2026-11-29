---
type: relationship
title: employee.supervisor → employee.employee_id
description: Rows of employee refer to rows of employee; declared in the original SQLite schema of the database, not in this server's.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/food-inspection-2/
'@id': mappings/employee-supervisor-to-employee
'@type': Relationship
isPartOf: ./
page: mappings/employee-supervisor-to-employee.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/employee
referencedTable: tables/employee
candidateSource: original-schema
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/employee#col-supervisor
  rightColumn: tables/employee#col-employee-id
profile:
  '@id': mappings/employee-supervisor-to-employee#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 75
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 8
  matchedSourceRowCount: 74
  matchedDistinctKeyCount: 7
  orphanRowCount: 1
  targetRowCount: 75
  targetDistinctKeyCount: 75
  targetNullKeyRowCount: 0
  counterexample: ['Example of a value without a match: 204603.']
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/employee-supervisor-to-employee#predicate
  '@type': ObjectProperty
  label: supervisor
  namingBasis: column-name
  inverseOf:
    '@id': mappings/employee-supervisor-to-employee#inverse
    '@type': ObjectProperty
    label: employee
    namingBasis: column-name
  subjectConcept: concepts/employee
  objectConcept: concepts/employee
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/employee-supervisor-to-employee
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/employee-supervisor-to-employee#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '0.986667'
  distinctKeyCoverage: '0.875'
  observation: [unmatched-nonnull-source-keys]
  violation: [row-coverage-below-policy, distinct-key-coverage-below-policy]
- '@type': LookupAssessment
  binding: mappings/employee-supervisor-to-employee
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/employee-supervisor-to-employee#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '0.986667'
  distinctKeyCoverage: '0.875'
  observation: [unmatched-nonnull-source-keys]
  violation: [distinct-key-coverage-below-policy]
claim:
- '@id': mappings/employee-supervisor-to-employee#membership
  '@type': Claim
  statement: employee rows refer to employee rows through employee.supervisor = employee.employee_id.
  about: mappings/employee-supervisor-to-employee
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/original-schema#employee]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship employee.supervisor → employee.employee_id

employee rows refer to employee rows through employee.supervisor = employee.employee_id.

Predicate *supervisor* (`employee` → `employee`), inverse *employee* (`employee` → `employee`); named from the column, not by a concept. Measured: each `employee` row has at most one supervisor; 7 of 75 `employee` keys have employee, 9.4 on average.

Status: accepted, documented, verbatim; declared in the original SQLite schema of the database, not in this server's (`original-schema`).

Declared cardinality: each `employee` row refers to 0 or 1 row of the same table; each row is referred to by any number of rows.

## What the data shows

- `employee` has 75 rows; all have a value in `supervisor`.
- 74 of the 75 rows with a value match a row in `employee`; 1 do not, so an inner join drops them.
- `employee_id` is unique in `employee` (75 rows, 75 distinct values): the join returns at most one referenced row for each `employee` row.
- The rows of `employee` use 7 of these 75 values; 1 further value of `supervisor` has no match.

Example of a value without a match: `204603`.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): too few referring rows find a match (`row-coverage-below-policy`); too few distinct keys find a match (`distinct-key-coverage-below-policy`).
- Fails the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (incompatible): too few distinct keys find a match (`distinct-key-coverage-below-policy`).
