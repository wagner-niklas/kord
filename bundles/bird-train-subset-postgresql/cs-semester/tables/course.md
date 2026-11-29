---
type: table
title: course
description: PostgreSQL table course with 4 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cs-semester/
'@id': tables/course
'@type': Table
isPartOf: ./
page: tables/course.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://cs-semester/course
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/course#col-course-id
    '@type': Column
    name: course_id
    belongsToTable: tables/course
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: course.course_id
    evidence: [references/database-schema#course]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13
      nullCount: 0
      distinctCount: 13
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 13
    claim:
    - '@id': tables/course#col-course-id-description
      '@type': Claim
      statement: unique id representing the course
      about: tables/course#col-course-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#course-course-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/course#col-name
    '@type': Column
    name: name
    belongsToTable: tables/course
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: course.name
    evidence: [references/database-schema#course]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13
      nullCount: 0
      distinctCount: 13
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Advanced Database Systems
      maxValue: Statistical learning
    claim:
    - '@id': tables/course#col-name-description
      '@type': Claim
      statement: name of the course
      about: tables/course#col-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#course-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/course#col-credit
    '@type': Column
    name: credit
    belongsToTable: tables/course
    sqlType: bigint
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: course.credit
    evidence: [references/database-schema#course]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2
      maxValue: 3
      frequentValue:
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 6}
      frequentValuesComplete: true
    claim:
    - '@id': tables/course#col-credit-description
      '@type': Claim
      statement: credit of the course
      about: tables/course#col-credit
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#course-credit]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/course#col-credit-scale
      '@type': Claim
      statement: 'Scale: higher means more important'
      about: tables/course#col-credit
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#course-credit]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: higher means more important
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/course#col-credit-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Credit is a quantity that can be summed across courses to get total credits.'
      about: tables/course#col-credit
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#course, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/course#col-diff
    '@type': Column
    name: diff
    belongsToTable: tables/course
    sqlType: bigint
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: course.diff
    evidence: [references/database-schema#course]
    altLabel: difficulty
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13
      nullCount: 0
      distinctCount: 5
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 5
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 2}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 2}
      frequentValuesComplete: true
    claim:
    - '@id': tables/course#col-diff-description
      '@type': Claim
      statement: difficulty of the course
      about: tables/course#col-diff
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#course-diff]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/course#col-diff-scale
      '@type': Claim
      statement: 'Scale: higher --> more difficult

        smaller --> less difficult'
      about: tables/course#col-diff
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#course-diff]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: 'higher --> more difficult

        smaller --> less difficult'
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/course#col-diff-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Difficulty is a rating on a scale, so summing it across courses is not meaningful.'
      about: tables/course#col-diff
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#course, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [course_id]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 13
claim:
- '@id': tables/course#row-meaning
  '@type': Claim
  statement: A single row represents one course offered in the semester.
  about: tables/course
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#course, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/course#table-description
  '@type': Claim
  statement: The table lists courses with their names, credit values, and difficulty ratings. Each course has a unique identifier. The data appears to cover a set of 13 distinct courses.
  about: tables/course
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#course, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `course`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one course offered in the semester.
- **table description** (candidate, hypothesized, model-proposal): The table lists courses with their names, credit values, and difficulty ratings. Each course has a unique identifier. The data appears to cover a set of 13 distinct courses.

Each row is one [course](../concepts/course.md) (candidate): A course offered in the semester, identified by a unique course ID, with name, credit, and difficulty. Named by `name`.

Rows: 13.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `course_id` | bigint | PK | 0 | 13 | 1 | 13 |  | unique id representing the course (accepted, documented, verbatim) |
| `name` | text |  | 0 | 13 | Advanced Database Systems | Statistical learning |  | name of the course (accepted, documented, verbatim) <br> names concept [course](../concepts/course.md): name of the course (candidate) |
| `credit` | bigint |  | 0 | 2 | 2 | 3 | all 2 values: `3` (7), `2` (6) | credit of the course (accepted, documented, verbatim) <br> Scale: higher means more important (candidate, documented, model-extraction, data check not-possible) Quote: “higher means more important” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Credit is a quantity that can be summed across courses to get total credits. (candidate, hypothesized, model-proposal, data check not-possible) |
| `diff` | bigint |  | 0 | 5 | 1 | 5 | all 5 values: `1` (3), `3` (3), `4` (3), `2` (2), `5` (2) | difficulty of the course (accepted, documented, verbatim) <br> Scale: higher --> more difficult smaller --> less difficult (candidate, documented, model-extraction, data check not-possible) Quote: “higher --> more difficult smaller --> less difficult” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Difficulty is a rating on a scale, so summing it across courses is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Documented alternative names: `diff`: difficulty

## Relationships

- [registration.course_id → course.course_id](../mappings/registration-course-id-to-course.md) (accepted, declared): *enrolled course* (inverse *registrations*), the `course` row is the course in which the student is enrolled ([course](../concepts/course.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`registration`](../tables/registration.md) to [`student`](../tables/student.md); `registration` rows per `course` row that has any (`registration.course_id`: 7.8 on average).

## Values and rules

- Rule: [GPA calculation](../rules/gpa-calculation.md)
