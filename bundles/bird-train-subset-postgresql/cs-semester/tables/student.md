---
type: table
title: student
description: PostgreSQL table student with 8 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cs-semester/
'@id': tables/student
'@type': Table
isPartOf: ./
page: tables/student.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://cs-semester/student
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/student#col-student-id
    '@type': Column
    name: student_id
    belongsToTable: tables/student
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: student.student_id
    evidence: [references/database-schema#student]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 38
      nullCount: 0
      distinctCount: 38
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 38
    claim:
    - '@id': tables/student#col-student-id-description
      '@type': Claim
      statement: the unique id to identify students
      about: tables/student#col-student-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#student-student-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/student#col-f-name
    '@type': Column
    name: f_name
    belongsToTable: tables/student
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: student.f_name
    evidence: [references/database-schema#student]
    altLabel: first name
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 38
      nullCount: 0
      distinctCount: 38
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Ahmed
      maxValue: Willie
    claim:
    - '@id': tables/student#col-f-name-description
      '@type': Claim
      statement: the first name of the student
      about: tables/student#col-f-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#student-f-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/student#col-l-name
    '@type': Column
    name: l_name
    belongsToTable: tables/student
    sqlType: text
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: student.l_name
    evidence: [references/database-schema#student]
    altLabel: last name
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 38
      nullCount: 0
      distinctCount: 37
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Antonio
      maxValue: Wolton
    claim:
    - '@id': tables/student#col-l-name-description
      '@type': Claim
      statement: the last name of the student
      about: tables/student#col-l-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#student-l-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/student#col-phone-number
    '@type': Column
    name: phone_number
    belongsToTable: tables/student
    sqlType: text
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: student.phone_number
    evidence: [references/database-schema#student]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 38
      nullCount: 0
      distinctCount: 38
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: (146) 4601553
      maxValue: (996) 8465427
      description: 'Stored as text in 1 form (of 38 non-NULL rows): like `(146) 4601553` (38 rows). Min and Max compare these values as text, not by size.'
    claim:
    - '@id': tables/student#col-phone-number-description
      '@type': Claim
      statement: The phone number of the student, stored as text.
      about: tables/student#col-phone-number
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#student, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/student#col-email
    '@type': Column
    name: email
    belongsToTable: tables/student
    sqlType: text
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: student.email
    evidence: [references/database-schema#student]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 38
      nullCount: 0
      distinctCount: 38
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: agayforths@hku.hk
      maxValue: wrechert5@columbia.edu
    claim:
    - '@id': tables/student#col-email-description
      '@type': Claim
      statement: The email address of the student, stored as text.
      about: tables/student#col-email
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#student, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/student#col-intelligence
    '@type': Column
    name: intelligence
    belongsToTable: tables/student
    sqlType: bigint
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: student.intelligence
    evidence: [references/database-schema#student]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 38
      nullCount: 0
      distinctCount: 5
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 5
      frequentValue:
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 10}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 10}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 9}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 6}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 3}
      frequentValuesComplete: true
    claim:
    - '@id': tables/student#col-intelligence-description
      '@type': Claim
      statement: intelligence of the student
      about: tables/student#col-intelligence
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#student-intelligence]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/student#col-intelligence-scale
      '@type': Claim
      statement: 'Scale: higher --> more intelligent'
      about: tables/student#col-intelligence
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#student-intelligence]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: higher --> more intelligent
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/student#col-intelligence-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Intelligence is a rating on a scale from 1 to 5, so summing ratings across students is not meaningful.'
      about: tables/student#col-intelligence
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#student, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/student#col-gpa
    '@type': Column
    name: gpa
    belongsToTable: tables/student
    sqlType: real
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: student.gpa
    evidence: [references/database-schema#student]
    altLabel: graduate point average
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 38
      nullCount: 0
      distinctCount: 16
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '2.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '3.9', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/student#col-gpa-description
      '@type': Claim
      statement: The graduate point average of the student, a real number indicating academic performance.
      about: tables/student#col-gpa
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#student-gpa]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: graduate point average
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/student#col-gpa-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. GPA is an average academic performance score, so summing GPAs across students is not meaningful.'
      about: tables/student#col-gpa
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#student, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/student#col-type
    '@type': Column
    name: type
    belongsToTable: tables/student
    sqlType: text
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: student.type
    evidence: [references/database-schema#student]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 38
      nullCount: 0
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: RPG
      maxValue: UG
      frequentValue:
      - {'@type': ValueCount, storedValue: TPG, valueRowCount: 15}
      - {'@type': ValueCount, storedValue: UG, valueRowCount: 12}
      - {'@type': ValueCount, storedValue: RPG, valueRowCount: 11}
      frequentValuesComplete: true
    claim:
    - '@id': tables/student#col-type-description
      '@type': Claim
      statement: type of the student
      about: tables/student#col-type
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#student-type]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [student_id]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 38
claim:
- '@id': tables/student#row-meaning
  '@type': Claim
  statement: A row represents one student enrolled in the academic program, identified by a unique student_id.
  about: tables/student
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#student, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/student#table-description
  '@type': Claim
  statement: The student table stores personal and academic information for each student, including names, contact details, intelligence level, GPA, and student type. It contains 38 rows, each with a unique student_id. The type column distinguishes between undergraduate and postgraduate students.
  about: tables/student
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#student, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/student#gap-2
  '@type': KnowledgeGap
  label: Unit of student.gpa
  description: What unit or scale does `student.gpa` use? Is it on a 0-4 scale, 0-5 scale, or some other scale?
  scope: scopes/snapshot-v1
  about: [tables/student#col-gpa]
---

# Table `student`

- **row meaning** (candidate, hypothesized, model-proposal): A row represents one student enrolled in the academic program, identified by a unique student_id.
- **table description** (candidate, hypothesized, model-proposal): The student table stores personal and academic information for each student, including names, contact details, intelligence level, GPA, and student type. It contains 38 rows, each with a unique student_id. The type column distinguishes between undergraduate and postgraduate students.

Each row is one [student](../concepts/student.md) (candidate): A student enrolled in the academic program, identified by a unique student_id, with personal details, contact information, and academic attributes. Named by `f_name`, `l_name`.

Rows: 38.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `student_id` | bigint | PK | 0 | 38 | 1 | 38 |  | the unique id to identify students (accepted, documented, verbatim) |
| `f_name` | text |  | 0 | 38 | Ahmed | Willie |  | the first name of the student (accepted, documented, verbatim) <br> names concept [student](../concepts/student.md): first name of the student (candidate) |
| `l_name` | text |  | 0 | 37 | Antonio | Wolton |  | the last name of the student (accepted, documented, verbatim) <br> names concept [student](../concepts/student.md): last name of the student (candidate) |
| `phone_number` | text |  | 0 | 38 | (146) 4601553 (as text) | (996) 8465427 (as text) |  | The phone number of the student, stored as text. (candidate, hypothesized, model-proposal) |
| `email` | text |  | 0 | 38 | agayforths@hku.hk | wrechert5@columbia.edu |  | The email address of the student, stored as text. (candidate, hypothesized, model-proposal) |
| `intelligence` | bigint |  | 0 | 5 | 1 | 5 | all 5 values: `2` (10), `5` (10), `3` (9), `1` (6), `4` (3) | intelligence of the student (accepted, documented, verbatim) <br> Scale: higher --> more intelligent (candidate, documented, model-extraction, data check not-possible) Quote: “higher --> more intelligent” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Intelligence is a rating on a scale from 1 to 5, so summing ratings across students is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `gpa` | real |  | 0 | 16 | 2.0 | 3.9 |  | The graduate point average of the student, a real number indicating academic performance. (candidate, documented, model-extraction, data check not-possible) Quote: “graduate point average” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. GPA is an average academic performance score, so summing GPAs across students is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `type` | text |  | 0 | 3 | RPG | UG | all 3 values: `TPG` (15), `UG` (12), `RPG` (11) | type of the student (accepted, documented, verbatim) <br> documented codes: `TPG` = taught postgraduate student(master); `RPG` = research postgraduate student (master); `UG` = undergraduate student(bachelor) ([codes with quotes](../values/student-col-type.md)) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `phone_number`: Stored as text in 1 form (of 38 non-NULL rows): like `(146) 4601553` (38 rows). Min and Max compare these values as text, not by size.

Documented alternative names: `f_name`: first name; `l_name`: last name; `gpa`: graduate point average

## Relationships

- [ra.student_id → student.student_id](../mappings/ra-student-id-to-student.md) (accepted, declared): *research assistant* (inverse *RA records*), the `student` row is the student who works as a research assistant ([student](../concepts/student.md))
- [registration.student_id → student.student_id](../mappings/registration-student-id-to-student.md) (accepted, declared): *enrolled student* (inverse *registrations*), the `student` row is the student who is enrolled in the course ([student](../concepts/student.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`ra`](../tables/ra.md) to [`prof`](../tables/prof.md); `ra` rows per `student` row that has any (`ra.student_id`: 1.7 on average).
- through [`registration`](../tables/registration.md) to [`course`](../tables/course.md); `registration` rows per `student` row that has any (`registration.student_id`: 2.8 on average).

## Open questions

Raised by the builder model; the documentation does not answer them.

- What unit or scale does `student.gpa` use? Is it on a 0-4 scale, 0-5 scale, or some other scale? Affects: student.gpa.

## Values and rules

- Values: [Codes of student.type](../values/student-col-type.md)
