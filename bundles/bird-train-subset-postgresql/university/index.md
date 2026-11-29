---
okf_version: '0.3'
title: bird-train-subset-postgresql university
description: Knowledge bundle for writing SQL against the PostgreSQL database university (bird-train-subset-postgresql), built automatically from its schema, data and documentation.
license: CC-BY-SA-4.0
---

# university

Automatically built bundle for `university` (bird-train-subset-postgresql). SQL dialect: PostgreSQL. Model proposals are published as candidates with their status; there was no independent human review. The same records are an RDF graph (`graph/context.ttl`, written once the bundle is validated) and, as a conceptual model in RDF/OWL terms, with a class per table and a property per relationship and column ([graph/conceptual-model.ttl](graph/conceptual-model.ttl)).

## Tables

| Table | Rows | One row is |
|---|---|---|
| [`country`](tables/country.md) | 74 | A single row represents one country, identified by a unique id and its name. (candidate) |
| [`ranking_criteria`](tables/ranking-criteria.md) | 21 | A single row represents one criterion used by a particular ranking system to evaluate universities. (candidate) |
| [`ranking_system`](tables/ranking-system.md) | 3 | A row represents a single university ranking system, identified by a unique id and a system name. (candidate) |
| [`university`](tables/university.md) | 1247 | Each row represents a university with a unique identifier, its country, and its name. (candidate) |
| [`university_ranking_year`](tables/university-ranking-year.md) | 29612 | Each row records the score a university received for a particular ranking criterion in a given year. (candidate) |
| [`university_year`](tables/university-year.md) | 1085 | Each row records a set of annual statistics for one university in a given year. (candidate) |

## Mappings

Relationships between tables: which column refers to which.

- [ranking_criteria.ranking_system_id → ranking_system.id](mappings/ranking-criteria-ranking-system-id-to-ranking-system.md) (accepted, declared)
- [university.country_id → country.id](mappings/university-country-id-to-country.md) (accepted, declared)
- [university_ranking_year.ranking_criteria_id → ranking_criteria.id](mappings/university-ranking-year-ranking-criteria-id-to-ranking-criteria.md) (accepted, declared)
- [university_ranking_year.university_id → university.id](mappings/university-ranking-year-university-id-to-university.md) (accepted, declared)
- [university_year.university_id → university.id](mappings/university-year-university-id-to-university.md) (accepted, declared)

## Concepts

- [country](concepts/country.md) (candidate): A country is identified by a unique id and has a name; universities are located in a country.
- [ranking criterion](concepts/ranking-criterion.md) (candidate): A ranking criterion is identified by a unique id, belongs to a ranking system, and has a criteria name; it is used to evaluate universities in a given year.
- [ranking system](concepts/ranking-system.md) (candidate): A ranking system is identified by a unique id and has a system name; it is used to define ranking criteria.
- [university](concepts/university.md) (candidate): A university is identified by a unique id, has a name, and is located in a country; it has annual statistics and ranking scores.
- [university annual statistics](concepts/university-annual-statistics.md) (candidate): University annual statistics are a set of annual statistics for one university in a given year.
- [university ranking score](concepts/university-ranking-score.md) (candidate): A university ranking score is the score a university received for a particular ranking criterion in a given year.

## Rules

Documented calculations, categories and thresholds.

- [pct_female_students formula](rules/pct-female-students-formula.md) (candidate): pct_female_students = number of female students / number of students
- [pct international students formula](rules/pct-international-students-formula.md) (candidate): pct_international_student = number of interbational students / number of students
- [student staff ratio](rules/student-staff-ratio.md) (candidate): student_staff_ratio = number of students / number of staff

## References

- [Database description files](references/database-description.md): The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
- [Declared PostgreSQL schema](references/database-schema.md): The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
- [Database snapshot](references/database-snapshot.md): Read-only PostgreSQL database university as inspected by this build.
- [Original SQLite schema](references/original-schema.md): The CREATE TABLE statements of the database's original SQLite file university.sqlite, from which the PostgreSQL database was made, one passage per table; it declares foreign keys that the PostgreSQL catalog leaves out.

## Policies

A lookup policy is a measurable test of whether a column pair works as a lookup: each referring row finds exactly one row of the referenced table. A relationship page states for each policy whether its measured counts pass it. Passing means the counts fit; it does not show that the relationship is meant.

- [Pipeline optional lookup policy](policies/pipeline-optional-lookup-v1.md): passing means that a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
- [Pipeline required lookup policy](policies/pipeline-required-lookup-v1.md): passing means that every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.

