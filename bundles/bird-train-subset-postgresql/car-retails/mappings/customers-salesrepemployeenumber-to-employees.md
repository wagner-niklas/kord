---
type: relationship
title: customers.salesrepemployeenumber → employees.employeenumber
description: Rows of customers refer to rows of employees, the sales representative assigned to the customer; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/car-retails/
'@id': mappings/customers-salesrepemployeenumber-to-employees
'@type': Relationship
isPartOf: ./
page: mappings/customers-salesrepemployeenumber-to-employees.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/customers
referencedTable: tables/employees
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/customers#col-salesrepemployeenumber
  rightColumn: tables/employees#col-employeenumber
profile:
  '@id': mappings/customers-salesrepemployeenumber-to-employees#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 122
  nullKeyRowCount: 22
  sourceDistinctKeyCount: 15
  matchedSourceRowCount: 100
  matchedDistinctKeyCount: 15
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
  '@id': mappings/customers-salesrepemployeenumber-to-employees#predicate
  '@type': ObjectProperty
  label: sales representative
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/customers-salesrepemployeenumber-to-employees#inverse
    '@type': ObjectProperty
    label: customers
    namingBasis: concept-binding
  subjectConcept: concepts/customer
  objectConcept: concepts/employee
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/customers-salesrepemployeenumber-to-employees
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/customers-salesrepemployeenumber-to-employees#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
  violation: [required-source-key-is-null]
- '@type': LookupAssessment
  binding: mappings/customers-salesrepemployeenumber-to-employees
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/customers-salesrepemployeenumber-to-employees#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
claim:
- '@id': mappings/customers-salesrepemployeenumber-to-employees#membership
  '@type': Claim
  statement: customers rows refer to employees rows through customers.salesrepemployeenumber = employees.employeenumber.
  about: mappings/customers-salesrepemployeenumber-to-employees
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#customers]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship customers.salesrepemployeenumber → employees.employeenumber

customers rows refer to employees rows through customers.salesrepemployeenumber = employees.employeenumber.

Predicate *sales representative* (`customers` → `employees`), inverse *customers* (`employees` → `customers`); named in the concept [employee](../concepts/employee.md). Measured: each `customers` row has at most one sales representative; 15 of 23 `employees` keys have customers, 6.7 on average.

Meaning: for a `customers` row, the referenced `employees` row is the sales representative assigned to the customer, as the concept [employee](../concepts/employee.md) (candidate) states for `customers.salesrepemployeenumber`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `customers` row refers to 0 or 1 `employees` row; each `employees` row is referred to by any number of `customers` rows.

## What the data shows

- `customers` has 122 rows; 22 with NULL in `salesrepemployeenumber` match nothing.
- 100 of the 100 rows with a value match a row in `employees`; none is unmatched.
- `employeenumber` is unique in `employees` (23 rows, 23 distinct values): the join returns at most one `employees` row for each `customers` row.
- The rows of `customers` use 15 of these 23 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): some referring rows have no key (NULL) (`required-source-key-is-null`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
