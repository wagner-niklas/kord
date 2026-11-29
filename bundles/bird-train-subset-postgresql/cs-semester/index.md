---
okf_version: '0.3'
title: bird-train-subset-postgresql cs_semester
description: Knowledge bundle for writing SQL against the PostgreSQL database cs_semester (bird-train-subset-postgresql), built automatically from its schema, data and documentation.
license: CC-BY-SA-4.0
---

# cs_semester

Automatically built bundle for `cs_semester` (bird-train-subset-postgresql). SQL dialect: PostgreSQL. Model proposals are published as candidates with their status; there was no independent human review. The same records are an RDF graph (`graph/context.ttl`, written once the bundle is validated) and, as a conceptual model in RDF/OWL terms, with a class per table and a property per relationship and column ([graph/conceptual-model.ttl](graph/conceptual-model.ttl)).

## Tables

| Table | Rows | One row is |
|---|---|---|
| [`course`](tables/course.md) | 13 | A single row represents one course offered in the semester. (candidate) |
| [`prof`](tables/prof.md) | 10 | Each row represents one professor, identified by a unique professor ID, with personal details, contact email, popularity and teaching ability ratings, and the school from which they graduated. (candidate) |
| [`ra`](tables/ra.md) | 35 | A row represents a student working as a research assistant under a professor, with the student's research capability and salary level. (candidate) |
| [`registration`](tables/registration.md) | 101 | A row records a student's enrollment in a course, including the grade received and the student's satisfaction with the course. (candidate) |
| [`student`](tables/student.md) | 38 | A row represents one student enrolled in the academic program, identified by a unique student_id. (candidate) |

## Mappings

Relationships between tables: which column refers to which.

- [ra.prof_id → prof.prof_id](mappings/ra-prof-id-to-prof.md) (accepted, original-schema)
- [ra.student_id → student.student_id](mappings/ra-student-id-to-student.md) (accepted, declared)
- [registration.course_id → course.course_id](mappings/registration-course-id-to-course.md) (accepted, declared)
- [registration.student_id → student.student_id](mappings/registration-student-id-to-student.md) (accepted, declared)

## Concepts

- [course](concepts/course.md) (candidate): A course offered in the semester, identified by a unique course ID, with name, credit, and difficulty.
- [course enrollment](concepts/course-enrollment.md) (candidate): A course enrollment is a student's registration in a course with a grade and satisfaction.
- [professor](concepts/professor.md) (candidate): A professor identified by a unique professor ID, with personal details, contact email, popularity and teaching ability ratings, and the school from which they graduated.
- [student](concepts/student.md) (candidate): A student enrolled in the academic program, identified by a unique student_id, with personal details, contact information, and academic attributes.

## Values

Documented codes of a column and their meaning.

- [`ra.salary`](values/ra-col-salary.md): `med`, `high`, `low`, `free`
- [`registration.grade`](values/registration-col-grade.md): `A`, `B`, `C`, `D`
- [`student.type`](values/student-col-type.md): `TPG`, `RPG`, `UG`

## Rules

Documented calculations, categories and thresholds.

- [GPA calculation](rules/gpa-calculation.md) (candidate): gpa of students for this semester = sum (credits x grade) / sum (credits)
- [professor advises more than 2 students](rules/professor-advises-more-than-2-students.md) (candidate): if a professor advise > 2 students in this semester

## References

- [Database description files](references/database-description.md): The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
- [Declared PostgreSQL schema](references/database-schema.md): The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
- [Database snapshot](references/database-snapshot.md): Read-only PostgreSQL database cs_semester as inspected by this build.
- [Original SQLite schema](references/original-schema.md): The CREATE TABLE statements of the database's original SQLite file cs_semester.sqlite, from which the PostgreSQL database was made, one passage per table; it declares foreign keys that the PostgreSQL catalog leaves out.

## Policies

A lookup policy is a measurable test of whether a column pair works as a lookup: each referring row finds exactly one row of the referenced table. A relationship page states for each policy whether its measured counts pass it. Passing means the counts fit; it does not show that the relationship is meant.

- [Pipeline optional lookup policy](policies/pipeline-optional-lookup-v1.md): passing means that a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
- [Pipeline required lookup policy](policies/pipeline-required-lookup-v1.md): passing means that every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.

