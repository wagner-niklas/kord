---
okf_version: '0.3'
title: bird-mini-dev-postgresql california_schools
description: Knowledge bundle for writing SQL against the PostgreSQL database california_schools (bird-mini-dev-postgresql), built automatically from its schema, data and documentation.
license: CC-BY-SA-4.0
---

# california_schools

Automatically built bundle for `california_schools` (bird-mini-dev-postgresql). SQL dialect: PostgreSQL. Model proposals are published as candidates with their status; there was no independent human review. The same records are an RDF graph (`graph/context.ttl`, written once the bundle is validated) and, as a conceptual model in RDF/OWL terms, with a class per table and a property per relationship and column ([graph/conceptual-model.ttl](graph/conceptual-model.ttl)).

## Tables

| Table | Rows | One row is |
|---|---|---|
| [`frpm`](tables/frpm.md) | 9986 | One row represents a school's Free and Reduced Price Meal (FRPM) data for the 2014-2015 academic year, identified by its CDSCode. (candidate) |
| [`satscores`](tables/satscores.md) | 2269 | Each row represents the SAT score results for a single school or district in California, identified by its CDS code. (candidate) |
| [`schools`](tables/schools.md) | 17686 | Each row represents a school, school district, or administrative authority in California, identified by a unique CDSCode. (candidate) |

## Mappings

Relationships between tables: which column refers to which.

- [frpm.cdscode → schools.cdscode](mappings/frpm-cdscode-to-schools.md) (accepted, declared)
- [satscores.cds → schools.cdscode](mappings/satscores-cds-to-schools.md) (accepted, declared)

## Concepts

- [county name](concepts/county-name.md) (candidate): The name of a county, recorded in the schools table and in the FRPM and SAT score tables for the county where the school is located.
- [district name](concepts/district-name.md) (candidate): The name of a school district, recorded in the schools table and in the FRPM table for the district to which the school belongs.
- [enrollment](concepts/enrollment.md) (candidate): The number of students enrolled, recorded in the FRPM table for different grade and age ranges and in the SAT scores table for grades 1-12.
- [meal statistics](concepts/meal-statistics.md) (candidate): A meal statistics is a school's Free and Reduced Price Meal data for the 2014-2015 academic year, identified by its CDSCode.
- [SAT score results](concepts/sat-score-results.md) (candidate): A SAT score result is the SAT score results for a single school or district in California, identified by its CDS code.
- [school](concepts/school.md) (candidate): A school, school district, or administrative authority in California, identified by a unique CDSCode, that is referenced by FRPM and SAT score records.
- [school name](concepts/school-name.md) (candidate): The name of a school, recorded in the schools table and in the FRPM and SAT score tables for the school they describe.

## Values

Documented codes of a column and their meaning.

- [`frpm.Charter School (Y/N)`](values/frpm-col-charter-school-y-n.md): `0`, `1`
- [`schools.charter`](values/schools-col-charter.md): `1`, `0`
- [`schools.doc`](values/schools-col-doc.md): `00`, `02`, `03`, `31`, `34`, `52`, `54`, `56`, `98`
- [`schools.edopscode`](values/schools-col-edopscode.md): `ALTSOC`, `COMM`, `COMMDAY`, `CON`, `JUV`, `OPP`, `YTH`, `SSS`, `SPEC`, `TRAD` and 3 more
- [`schools.eilcode`](values/schools-col-eilcode.md): `A`, `ELEM`, `ELEMHIGH`, `HS`, `INTMIDJR`, `PS`, `UG`
- [`schools.fundingtype`](values/schools-col-fundingtype.md): `Not in CS (California School) funding model`, `Locally funded`, `Directly funded`
- [`schools.magnet`](values/schools-col-magnet.md): `1`, `0`
- [`schools.soc`](values/schools-col-soc.md): `08`, `09`, `11`, `13`, `14`, `15`, `31`, `60`, `61`, `62` and 9 more
- [`schools.statustype`](values/schools-col-statustype.md): `Active`, `Closed`, `Merged`, `Pending`
- [`schools.virtual`](values/schools-col-virtual.md): `F`, `V`, `C`, `N`, `P`

## Rules

Documented calculations, categories and thresholds.

- [eligible free rate (Enrollment (K-12), Free Meal Count (K-12))](rules/eligible-free-rate.md) (candidate): eligible free rate = Free Meal Count / Enrollment
- [eligible free rate (Enrollment (Ages 5-17), Free Meal Count (Ages 5-17))](rules/eligible-free-rate-2.md) (candidate): eligible free rate = Free Meal Count / Enrollment
- [eligible FRPM rate](rules/eligible-frpm-rate.md) (candidate): eligible FRPM rate = FRPM / Enrollment
- [Excellence Rate](rules/excellence-rate.md) (candidate): Excellence Rate = NumGE1500 / NumTstTakr

## References

- [Database description files](references/database-description.md): The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
- [Declared PostgreSQL schema](references/database-schema.md): The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
- [Database snapshot](references/database-snapshot.md): Read-only PostgreSQL database public as inspected by this build.
- [Original SQLite schema](references/original-schema.md): The CREATE TABLE statements of the database's original SQLite file california_schools.sqlite, from which the PostgreSQL database was made, one passage per table; it declares foreign keys that the PostgreSQL catalog leaves out.

## Policies

A lookup policy is a measurable test of whether a column pair works as a lookup: each referring row finds exactly one row of the referenced table. A relationship page states for each policy whether its measured counts pass it. Passing means the counts fit; it does not show that the relationship is meant.

- [Pipeline optional lookup policy](policies/pipeline-optional-lookup-v1.md): passing means that a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
- [Pipeline required lookup policy](policies/pipeline-required-lookup-v1.md): passing means that every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.

