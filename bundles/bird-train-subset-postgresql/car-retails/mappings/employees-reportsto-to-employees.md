---
type: relationship
title: employees.reportsto → employees.employeenumber
description: Rows of employees refer to rows of employees; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/car-retails/
'@id': mappings/employees-reportsto-to-employees
'@type': Relationship
isPartOf: ./
page: mappings/employees-reportsto-to-employees.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/employees
referencedTable: tables/employees
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/employees#col-reportsto
  rightColumn: tables/employees#col-employeenumber
profile:
  '@id': mappings/employees-reportsto-to-employees#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 23
  nullKeyRowCount: 1
  sourceDistinctKeyCount: 6
  matchedSourceRowCount: 22
  matchedDistinctKeyCount: 6
  orphanRowCount: 0
  targetRowCount: 23
  targetDistinctKeyCount: 23
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/employees-reportsto-to-employees#predicate
  '@type': ObjectProperty
  label: reports to
  namingBasis: column-name
  inverseOf:
    '@id': mappings/employees-reportsto-to-employees#inverse
    '@type': ObjectProperty
    label: employees
    namingBasis: column-name
  subjectConcept: concepts/employee
  objectConcept: concepts/employee
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/employees-reportsto-to-employees
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/employees-reportsto-to-employees#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
  violation: [required-source-key-is-null]
- '@type': LookupAssessment
  binding: mappings/employees-reportsto-to-employees
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/employees-reportsto-to-employees#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
claim:
- '@id': mappings/employees-reportsto-to-employees#membership
  '@type': Claim
  statement: employees rows refer to employees rows through employees.reportsto = employees.employeenumber.
  about: mappings/employees-reportsto-to-employees
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#employees]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship employees.reportsto → employees.employeenumber

employees rows refer to employees rows through employees.reportsto = employees.employeenumber.

Predicate *reports to* (`employees` → `employees`), inverse *employees* (`employees` → `employees`); named from the column, not by a concept. Measured: each `employees` row has at most one reports to; 6 of 23 `employees` keys have employees, 3.7 on average.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `employees` row refers to 0 or 1 row of the same table; each row is referred to by any number of rows.

## What the data shows

- `employees` has 23 rows; 1 with NULL in `reportsto` matches nothing.
- 22 of the 22 rows with a value match a row in `employees`; none is unmatched.
- `employeenumber` is unique in `employees` (23 rows, 23 distinct values): the join returns at most one referenced row for each `employees` row.
- The rows of `employees` use 6 of these 23 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): some referring rows have no key (NULL) (`required-source-key-is-null`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
