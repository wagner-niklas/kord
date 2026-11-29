---
type: table
title: registration
description: PostgreSQL table registration with 4 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cs-semester/
'@id': tables/registration
'@type': Table
isPartOf: ./
page: tables/registration.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://cs-semester/registration
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/registration#col-course-id
    '@type': Column
    name: course_id
    belongsToTable: tables/registration
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: registration.course_id
    evidence: [references/database-schema#registration]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 101
      nullCount: 0
      distinctCount: 13
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 13
    claim:
    - '@id': tables/registration#col-course-id-description
      '@type': Claim
      statement: the id of courses
      about: tables/registration#col-course-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#registration-course-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/registration#col-student-id
    '@type': Column
    name: student_id
    belongsToTable: tables/registration
    sqlType: bigint
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: registration.student_id
    evidence: [references/database-schema#registration]
    primaryKeyPosition: 2
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 101
      nullCount: 0
      distinctCount: 36
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2
      maxValue: 38
    claim:
    - '@id': tables/registration#col-student-id-description
      '@type': Claim
      statement: the id of students
      about: tables/registration#col-student-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#registration-student-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/registration#col-grade
    '@type': Column
    name: grade
    belongsToTable: tables/registration
    sqlType: text
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: registration.grade
    evidence: [references/database-schema#registration]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 101
      nullCount: 5
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: A
      maxValue: D
      frequentValue:
      - {'@type': ValueCount, storedValue: A, valueRowCount: 37}
      - {'@type': ValueCount, storedValue: B, valueRowCount: 28}
      - {'@type': ValueCount, storedValue: C, valueRowCount: 22}
      - {'@type': ValueCount, storedValue: D, valueRowCount: 9}
      frequentValuesComplete: true
    claim:
    - '@id': tables/registration#col-grade-description
      '@type': Claim
      statement: the grades that the students acquire in this course
      about: tables/registration#col-grade
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#registration-grade]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/registration#col-grade-missing-values
      '@type': Claim
      statement: 'Missing values (null or empty string): this student fails to pass this course. Stored: 5 SQL NULL, 0 empty strings.'
      about: tables/registration#col-grade
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#registration-grade]
      lifecycle: accepted
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: passed
      quote: 'null or empty: this student fails to pass this course'
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/registration#col-sat
    '@type': Column
    name: sat
    belongsToTable: tables/registration
    sqlType: bigint
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: registration.sat
    evidence: [references/database-schema#registration]
    altLabel: satisfying degree
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 101
      nullCount: 0
      distinctCount: 5
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 5
      frequentValue:
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 27}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 25}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 19}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 15}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 15}
      frequentValuesComplete: true
    claim:
    - '@id': tables/registration#col-sat-description
      '@type': Claim
      statement: student satisfaction with the course
      about: tables/registration#col-sat
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#registration-sat]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/registration#col-sat-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a satisfaction rating on a 1-5 scale, so summing ratings across rows is not meaningful.'
      about: tables/registration#col-sat
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#registration, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [course_id, student_id]
foreignKey: [mappings/registration-course-id-to-course, mappings/registration-student-id-to-student]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 101
claim:
- '@id': tables/registration#row-meaning
  '@type': Claim
  statement: A row records a student's enrollment in a course, including the grade received and the student's satisfaction with the course.
  about: tables/registration
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#registration, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/registration#table-description
  '@type': Claim
  statement: The registration table links students to courses, storing the grade each student earned in a course and a numeric satisfaction rating. It uses a composite primary key of course_id and student_id, ensuring each student-course pair appears at most once. The table also references the course and student tables through foreign keys.
  about: tables/registration
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#registration, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/registration#conceptual-role
  '@type': Claim
  statement: An entity in its own right that links `course`, `student`. A row records a student's enrollment in a course with a grade and satisfaction, which are properties of the enrollment itself, making it a thing of its own.
  about: tables/registration
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#registration, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/registration#gap-1
  '@type': KnowledgeGap
  label: Meaning of registration.sat values
  description: What do the integer values of `registration.sat` mean? Specifically, what is the direction and range of the satisfaction scale (e.g., 1 = low, 5 = high)?
  scope: scopes/snapshot-v1
  about: [tables/registration#col-sat]
---

# Table `registration`

- **row meaning** (candidate, hypothesized, model-proposal): A row records a student's enrollment in a course, including the grade received and the student's satisfaction with the course.
- **table description** (candidate, hypothesized, model-proposal): The registration table links students to courses, storing the grade each student earned in a course and a numeric satisfaction rating. It uses a composite primary key of course_id and student_id, ensuring each student-course pair appears at most once. The table also references the course and student tables through foreign keys.
- **conceptual role** (candidate, hypothesized, model-proposal): An entity in its own right that links `course`, `student`. A row records a student's enrollment in a course with a grade and satisfaction, which are properties of the enrollment itself, making it a thing of its own.

Each row is one [course enrollment](../concepts/course-enrollment.md) (candidate): A course enrollment is a student's registration in a course with a grade and satisfaction.

Rows: 101.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `course_id` | bigint | PK, FK | 0 | 13 | 1 | 13 |  | the id of courses (accepted, documented, verbatim) <br> refers to concept [course](../concepts/course.md): course in which the student is enrolled (candidate); a course is named by `course.name` |
| `student_id` | bigint | PK, FK | 0 | 36 | 2 | 38 |  | the id of students (accepted, documented, verbatim) <br> refers to concept [student](../concepts/student.md): student who is enrolled in the course (candidate); a student is named by `student.f_name`, `student.l_name` |
| `grade` | text |  | 5 | 4 | A | D | all 4 values: `A` (37), `B` (28), `C` (22), `D` (9) | the grades that the students acquire in this course (accepted, documented, verbatim) <br> missing-values: Missing values (null or empty string): this student fails to pass this course. Stored: 5 SQL NULL, 0 empty strings. (accepted, documented, model-extraction, data check passed) Quote: “null or empty: this student fails to pass this course” <br> documented codes: `A` = excellent -- 4; `B` = good -- 3; `C` = fair -- 2; `D` = poorly pass -- 1 ([codes with quotes](../values/registration-col-grade.md)) |
| `sat` | bigint |  | 0 | 5 | 1 | 5 | all 5 values: `5` (27), `4` (25), `2` (19), `1` (15), `3` (15) | student satisfaction with the course (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a satisfaction rating on a 1-5 scale, so summing ratings across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Documented alternative names: `sat`: satisfying degree

## Relationships

- [registration.course_id → course.course_id](../mappings/registration-course-id-to-course.md) (accepted, declared): *enrolled course* (inverse *registrations*), the `course` row is the course in which the student is enrolled ([course](../concepts/course.md))
- [registration.student_id → student.student_id](../mappings/registration-student-id-to-student.md) (accepted, declared): *enrolled student* (inverse *registrations*), the `student` row is the student who is enrolled in the course ([student](../concepts/student.md))

## Open questions

Raised by the builder model; the documentation does not answer them.

- What do the integer values of `registration.sat` mean? Specifically, what is the direction and range of the satisfaction scale (e.g., 1 = low, 5 = high)? Affects: registration.sat.

## Values and rules

- Values: [Codes of registration.grade](../values/registration-col-grade.md)
- Rule: [GPA calculation](../rules/gpa-calculation.md)
