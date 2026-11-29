---
type: concept
title: employee
description: An employee of the organization, identified by a unique employee ID, who can perform inspections and supervise other employees.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/food-inspection-2/
'@id': concepts/employee
'@type': Concept
isPartOf: ./
page: concepts/employee.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/employee]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/inspection#col-employee-id
  scopeTable: tables/inspection
  role: reference
  description: employee who performed the inspection
  label: inspection.employee_id
- '@type': Mapping
  mapsColumn: tables/employee#col-first-name
  scopeTable: tables/employee
  role: label
  description: name of the employee, derived from the column name and its distinct values, not stated by a document or the model
  label: employee.first_name
- '@type': Mapping
  mapsColumn: tables/employee#col-last-name
  scopeTable: tables/employee
  role: label
  description: name of the employee, derived from the column name and its distinct values, not stated by a document or the model
  label: employee.last_name
claim:
- '@id': concepts/employee#definition
  '@type': Claim
  statement: An employee of the organization, identified by a unique employee ID, who can perform inspections and supervise other employees.
  about: concepts/employee
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#employee-employee-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the unique id for the employee
  assessment: {'@type': Assessment, supportState: supported}
---

# employee

An employee of the organization, identified by a unique employee ID, who can perform inspections and supervise other employees.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#employee-employee-id`](../references/database-description.md#employee-employee-id): “the unique id for the employee”

Instances: rows of [`employee`](../tables/employee.md), named by `first_name`, `last_name`; its other columns are on the table page.

## Columns

- [`inspection.employee_id`](../tables/inspection.md) (reference): employee who performed the inspection. Refers to `employee` through [mappings/inspection-employee-id-to-employee](../mappings/inspection-employee-id-to-employee.md) (accepted).
- [`employee.first_name`](../tables/employee.md) (label): name of the employee, derived from the column name and its distinct values, not stated by a document or the model. Reached from `inspection` via `employee_id` ([mappings/inspection-employee-id-to-employee](../mappings/inspection-employee-id-to-employee.md), accepted).
- [`employee.last_name`](../tables/employee.md) (label): name of the employee, derived from the column name and its distinct values, not stated by a document or the model. Reached from `inspection` via `employee_id` ([mappings/inspection-employee-id-to-employee](../mappings/inspection-employee-id-to-employee.md), accepted).

## Rules computed per employee

- [monthly salary](../rules/monthly-salary.md) (candidate): salary / 12

## Relationships of its table

- [employee.supervisor → employee.employee_id](../mappings/employee-supervisor-to-employee.md) (accepted)
- [inspection.employee_id → employee.employee_id](../mappings/inspection-employee-id-to-employee.md) (accepted)

## Code lists of its columns

- [`employee.title`](../values/employee-col-title.md)
