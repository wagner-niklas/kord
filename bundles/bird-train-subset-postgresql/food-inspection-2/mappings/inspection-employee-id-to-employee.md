---
type: relationship
title: inspection.employee_id → employee.employee_id
description: Rows of inspection refer to rows of employee, the employee who performed the inspection; declared in the original SQLite schema of the database, not in this server's.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/food-inspection-2/
'@id': mappings/inspection-employee-id-to-employee
'@type': Relationship
isPartOf: ./
page: mappings/inspection-employee-id-to-employee.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/inspection
referencedTable: tables/employee
candidateSource: original-schema
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/inspection#col-employee-id
  rightColumn: tables/employee#col-employee-id
profile:
  '@id': mappings/inspection-employee-id-to-employee#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 143870
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 28
  matchedSourceRowCount: 143753
  matchedDistinctKeyCount: 27
  orphanRowCount: 117
  targetRowCount: 75
  targetDistinctKeyCount: 75
  targetNullKeyRowCount: 0
  counterexample: ['Example of a value without a match: 1.']
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/inspection-employee-id-to-employee#predicate
  '@type': ObjectProperty
  label: inspector
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/inspection-employee-id-to-employee#inverse
    '@type': ObjectProperty
    label: inspections
    namingBasis: concept-binding
  subjectConcept: concepts/inspection
  objectConcept: concepts/employee
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/inspection-employee-id-to-employee
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/inspection-employee-id-to-employee#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '0.999187'
  distinctKeyCoverage: '0.964286'
  observation: [unmatched-nonnull-source-keys]
  violation: [row-coverage-below-policy, distinct-key-coverage-below-policy]
- '@type': LookupAssessment
  binding: mappings/inspection-employee-id-to-employee
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/inspection-employee-id-to-employee#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '0.999187'
  distinctKeyCoverage: '0.964286'
  observation: [unmatched-nonnull-source-keys]
claim:
- '@id': mappings/inspection-employee-id-to-employee#membership
  '@type': Claim
  statement: inspection rows refer to employee rows through inspection.employee_id = employee.employee_id.
  about: mappings/inspection-employee-id-to-employee
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/original-schema#inspection]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship inspection.employee_id → employee.employee_id

inspection rows refer to employee rows through inspection.employee_id = employee.employee_id.

Predicate *inspector* (`inspection` → `employee`), inverse *inspections* (`employee` → `inspection`); named in the concept [employee](../concepts/employee.md). Measured: each `inspection` row has at most one inspector; 27 of 75 `employee` keys have inspections, 5138.2 on average.

Meaning: for a `inspection` row, the referenced `employee` row is the employee who performed the inspection, as the concept [employee](../concepts/employee.md) (candidate) states for `inspection.employee_id`.

Status: accepted, documented, verbatim; declared in the original SQLite schema of the database, not in this server's (`original-schema`).

Declared cardinality: each `inspection` row refers to 0 or 1 `employee` row; each `employee` row is referred to by any number of `inspection` rows.

## What the data shows

- `inspection` has 143870 rows; all have a value in `employee_id`.
- 143753 of the 143870 rows with a value match a row in `employee`; 117 do not, so an inner join drops them.
- `employee_id` is unique in `employee` (75 rows, 75 distinct values): the join returns at most one `employee` row for each `inspection` row.
- The rows of `inspection` use 27 of these 75 values; 1 further value of `employee_id` has no match.

Example of a value without a match: `1`.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): too few referring rows find a match (`row-coverage-below-policy`); too few distinct keys find a match (`distinct-key-coverage-below-policy`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
