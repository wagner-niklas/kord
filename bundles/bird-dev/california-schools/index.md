---
okf_version: '0.3'
title: bird-dev california_schools
description: Knowledge bundle for writing SQL against the SQLite database california_schools (bird-dev), built automatically from its schema, data and documentation.
license: CC-BY-SA-4.0
---

# california_schools

Automatically built bundle for `california_schools` (bird-dev). SQL dialect: SQLite. Model proposals are published as candidates with their status; there was no independent human review. The same records are an RDF graph (`graph/context.ttl`, written once the bundle is validated) and, as a conceptual model in RDF/OWL terms, with a class per table and a property per relationship and column ([graph/conceptual-model.ttl](graph/conceptual-model.ttl)).

## Tables

| Table | Rows | One row is |
|---|---|---|
| [`frpm`](tables/frpm.md) | 9986 | One row represents a California public school (or district office) for the 2014-2015 academic year, identified by its CDSCode, with enrollment and meal eligibility counts. (candidate) |
| [`satscores`](tables/satscores.md) | 2269 | Each row represents SAT score results for a school or district in California, identified by a unique CDS code. (candidate) |
| [`schools`](tables/schools.md) | 17686 | Each row represents a school, school district, or administrative authority in California, identified by a unique CDSCode. (candidate) |

## Mappings

Relationships between tables: which column refers to which.

- [frpm.CDSCode → schools.CDSCode](mappings/frpm-cdscode-to-schools.md) (accepted, declared)
- [satscores.cds → schools.CDSCode](mappings/satscores-cds-to-schools.md) (accepted, declared)

## Concepts

- [meal eligibility record](concepts/meal-eligibility-record.md) (candidate): A meal eligibility record is a set of enrollment and meal eligibility counts for a California public school or district office for the 2014-2015 academic year, identified by its CDSCode.
- [SAT score report](concepts/sat-score-report.md) (candidate): A SAT score report is a set of SAT score results for a school or district in California, identified by a unique CDS code.
- [school](concepts/school.md) (candidate): A California public school, school district, or administrative authority, identified by a unique CDSCode, that is referenced by meal eligibility and SAT score records.

## Values

Documented codes of a column and their meaning.

- [`frpm.Charter School (Y/N)`](values/frpm-col-charter-school-y-n.md): `0`, `1`
- [`schools.Charter`](values/schools-col-charter.md): `1`, `0`
- [`schools.DOC`](values/schools-col-doc.md): `00`, `02`, `03`, `31`, `34`, `52`, `54`, `56`, `98`
- [`schools.EdOpsCode`](values/schools-col-edopscode.md): `ALTSOC`, `COMM`, `COMMDAY`, `CON`, `JUV`, `OPP`, `YTH`, `SSS`, `SPEC`, `TRAD` and 3 more
- [`schools.EILCode`](values/schools-col-eilcode.md): `A`, `ELEM`, `ELEMHIGH`, `HS`, `INTMIDJR`, `PS`, `UG`
- [`schools.FundingType`](values/schools-col-fundingtype.md): `Locally funded`, `Directly funded`
- [`schools.Magnet`](values/schools-col-magnet.md): `1`, `0`
- [`schools.SOC`](values/schools-col-soc.md): `08`, `09`, `11`, `13`, `14`, `15`, `31`, `60`, `61`, `62` and 9 more
- [`schools.StatusType`](values/schools-col-statustype.md): `Active`, `Closed`, `Merged`, `Pending`
- [`schools.Virtual`](values/schools-col-virtual.md): `F`, `V`, `C`, `N`, `P`

## Rules

Documented calculations, categories and thresholds.

- [eligible free rate (Enrollment (K-12), Free Meal Count (K-12))](rules/eligible-free-rate.md) (candidate): eligible free rate = Free Meal Count / Enrollment
- [eligible free rate (Enrollment (Ages 5-17), Free Meal Count (Ages 5-17))](rules/eligible-free-rate-2.md) (candidate): eligible free rate = Free Meal Count / Enrollment
- [eligible FRPM rate](rules/eligible-frpm-rate.md) (candidate): eligible FRPM rate = FRPM / Enrollment
- [Excellence Rate](rules/excellence-rate.md) (candidate): Excellence Rate = NumGE1500 / NumTstTakr

## References

- [Database description files](references/database-description.md): The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
- [Declared SQLite schema](references/database-schema.md): The CREATE statements of the database as stored in its SQLite catalog, one passage per table.
- [Database snapshot](references/database-snapshot.md): Read-only SQLite file california_schools.sqlite as inspected by this build.

## Policies

A lookup policy is a measurable test of whether a column pair works as a lookup: each referring row finds exactly one row of the referenced table. A relationship page states for each policy whether its measured counts pass it. Passing means the counts fit; it does not show that the relationship is meant.

- [Pipeline optional lookup policy](policies/pipeline-optional-lookup-v1.md): passing means that a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
- [Pipeline required lookup policy](policies/pipeline-required-lookup-v1.md): passing means that every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.

