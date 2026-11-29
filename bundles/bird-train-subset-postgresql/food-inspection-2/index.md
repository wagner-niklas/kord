---
okf_version: '0.3'
title: bird-train-subset-postgresql food_inspection_2
description: Knowledge bundle for writing SQL against the PostgreSQL database food_inspection_2 (bird-train-subset-postgresql), built automatically from its schema, data and documentation.
license: CC-BY-SA-4.0
---

# food_inspection_2

Automatically built bundle for `food_inspection_2` (bird-train-subset-postgresql). SQL dialect: PostgreSQL. Model proposals are published as candidates with their status; there was no independent human review. The same records are an RDF graph (`graph/context.ttl`, written once the bundle is validated) and, as a conceptual model in RDF/OWL terms, with a class per table and a property per relationship and column ([graph/conceptual-model.ttl](graph/conceptual-model.ttl)).

## Tables

| Table | Rows | One row is |
|---|---|---|
| [`employee`](tables/employee.md) | 75 | A single row represents one employee of the organization, identified by a unique employee ID and including personal, contact, job title, salary, and supervisor information. (candidate) |
| [`establishment`](tables/establishment.md) | 31642 | A single row represents one licensed food establishment, identified by its license number, with its name, facility type, risk level, and location details. (candidate) |
| [`inspection`](tables/inspection.md) | 143870 | A single row represents one inspection of a food establishment, identified by a unique inspection_id, performed on a specific date by an employee, with a type, result, and optionally linked to a prior inspection as a follow-up. (candidate) |
| [`inspection_point`](tables/inspection-point.md) | 46 | A single row represents one specific inspection point, which is a particular food safety requirement or condition that is checked during an inspection, along with its category, code, fine, and severity level. (candidate) |
| [`violation`](tables/violation.md) | 525709 | A row records a single violation found during a specific inspection, identified by the inspection and the inspection point, with an associated fine and the inspector's comment. (candidate) |

## Mappings

Relationships between tables: which column refers to which.

- [employee.supervisor → employee.employee_id](mappings/employee-supervisor-to-employee.md) (accepted, original-schema)
- [inspection.employee_id → employee.employee_id](mappings/inspection-employee-id-to-employee.md) (accepted, original-schema)
- [inspection.followup_to → inspection.inspection_id](mappings/inspection-followup-to-to-inspection.md) (accepted, declared)
- [inspection.license_no → establishment.license_no](mappings/inspection-license-no-to-establishment.md) (accepted, original-schema)
- [violation.inspection_id → inspection.inspection_id](mappings/violation-inspection-id-to-inspection.md) (accepted, declared)
- [violation.point_id → inspection_point.point_id](mappings/violation-point-id-to-inspection-point.md) (accepted, declared)

## Concepts

- [employee](concepts/employee.md) (candidate): An employee of the organization, identified by a unique employee ID, who can perform inspections and supervise other employees.
- [establishment](concepts/establishment.md) (candidate): A licensed food establishment that is subject to inspections, identified by its license number.
- [fine](concepts/fine.md) (candidate): A monetary fine associated with an inspection point or a specific violation.
- [inspection](concepts/inspection.md) (candidate): An inspection of a food establishment performed by an employee on a specific date, with a type and result, and optionally linked to a prior inspection as a follow-up.
- [inspection point](concepts/inspection-point.md) (candidate): A specific food safety requirement or condition that is checked during an inspection, identified by a unique point ID and having a category, code, fine, and severity level.
- [violation](concepts/violation.md) (candidate): A violation is a food safety infraction identified at an inspection point during a specific inspection, with an associated fine and inspector's comment.

## Values

Documented codes of a column and their meaning.

- [`employee.title`](values/employee-col-title.md): `Sanitarian`, `Supervisor`, `Division Manager`
- [`establishment.facility_type`](values/establishment-col-facility-type.md): `Restaurant`, `Cafeteria`, `PASTRY school`, `CULINARY ARTS SCHOOL`
- [`inspection.results`](values/inspection-col-results.md): `Pass`, `Pass w/ Conditions`, `Fail`, `Out of Business`, `Business Not Located`, `No Entry`, `Not Ready`
- [`inspection_point.fine`](values/inspection-point-col-fine.md): `100`, `250`, `500`
- [`inspection_point.point_level`](values/inspection-point-col-point-level.md): `Critical`, `Serious `, `Minor   `
- [`violation.fine`](values/violation-col-fine.md): `100`, `250`, `500`

## Rules

Documented calculations, categories and thresholds.

- [followup_to indicates parent inspection](rules/followup-to-indicates-parent-inspection.md) (candidate): if followup_to has value: it's the parent inspection id, and this value represents child inspection id
- [monthly salary](rules/monthly-salary.md) (candidate): salary / 12
- [Passing inspection results](rules/passing-inspection-results.md) (candidate): Pass + Pass w/ Conditions

## References

- [Database description files](references/database-description.md): The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
- [Declared PostgreSQL schema](references/database-schema.md): The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
- [Database snapshot](references/database-snapshot.md): Read-only PostgreSQL database food_inspection_2 as inspected by this build.
- [Original SQLite schema](references/original-schema.md): The CREATE TABLE statements of the database's original SQLite file food_inspection_2.sqlite, from which the PostgreSQL database was made, one passage per table; it declares foreign keys that the PostgreSQL catalog leaves out.

## Policies

A lookup policy is a measurable test of whether a column pair works as a lookup: each referring row finds exactly one row of the referenced table. A relationship page states for each policy whether its measured counts pass it. Passing means the counts fit; it does not show that the relationship is meant.

- [Pipeline optional lookup policy](policies/pipeline-optional-lookup-v1.md): passing means that a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
- [Pipeline required lookup policy](policies/pipeline-required-lookup-v1.md): passing means that every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.

