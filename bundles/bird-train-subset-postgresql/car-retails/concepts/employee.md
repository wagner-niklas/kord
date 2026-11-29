---
type: concept
title: employee
description: An employee of the car retail company, identified by a unique employee number.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/car-retails/
'@id': concepts/employee
'@type': Concept
isPartOf: ./
page: concepts/employee.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/employees]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/employees#col-lastname
  scopeTable: tables/employees
  role: label
  description: last name of employees
  label: employees.lastname
- '@type': Mapping
  mapsColumn: tables/employees#col-firstname
  scopeTable: tables/employees
  role: label
  description: first name of employees
  label: employees.firstname
- '@type': Mapping
  mapsColumn: tables/customers#col-salesrepemployeenumber
  scopeTable: tables/customers
  role: reference
  description: sales representative assigned to the customer
  label: customers.salesrepemployeenumber
claim:
- '@id': concepts/employee#definition
  '@type': Claim
  statement: An employee of the car retail company, identified by a unique employee number.
  about: concepts/employee
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#employees-employeenumber]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: unique string ID of the employees
  assessment: {'@type': Assessment, supportState: supported}
---

# employee

An employee of the car retail company, identified by a unique employee number.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#employees-employeenumber`](../references/database-description.md#employees-employeenumber): “unique string ID of the employees”

Instances: rows of [`employees`](../tables/employees.md), named by `lastname`, `firstname`; its other columns are on the table page.

## Columns

- [`employees.lastname`](../tables/employees.md) (label): last name of employees. Reached from `customers` via `salesrepemployeenumber` ([mappings/customers-salesrepemployeenumber-to-employees](../mappings/customers-salesrepemployeenumber-to-employees.md), accepted).
- [`employees.firstname`](../tables/employees.md) (label): first name of employees. Reached from `customers` via `salesrepemployeenumber` ([mappings/customers-salesrepemployeenumber-to-employees](../mappings/customers-salesrepemployeenumber-to-employees.md), accepted).
- [`customers.salesrepemployeenumber`](../tables/customers.md) (reference): sales representative assigned to the customer. Refers to `employees` through [mappings/customers-salesrepemployeenumber-to-employees](../mappings/customers-salesrepemployeenumber-to-employees.md) (accepted).

## Relationships of its table

- [customers.salesrepemployeenumber → employees.employeenumber](../mappings/customers-salesrepemployeenumber-to-employees.md) (accepted)
- [employees.officecode → offices.officecode](../mappings/employees-officecode-to-offices.md) (accepted)
- [employees.reportsto → employees.employeenumber](../mappings/employees-reportsto-to-employees.md) (accepted)
