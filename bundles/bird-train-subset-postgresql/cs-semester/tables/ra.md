---
type: table
title: ra
description: PostgreSQL table ra with 4 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cs-semester/
'@id': tables/ra
'@type': Table
isPartOf: ./
page: tables/ra.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://cs-semester/ra
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/ra#col-student-id
    '@type': Column
    name: student_id
    belongsToTable: tables/ra
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: ra.student_id
    evidence: [references/database-schema#ra]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 35
      nullCount: 0
      distinctCount: 21
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2
      maxValue: 38
    claim:
    - '@id': tables/ra#col-student-id-description
      '@type': Claim
      statement: the id numbe representing each student
      about: tables/ra#col-student-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#ra-student-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/ra#col-capability
    '@type': Column
    name: capability
    belongsToTable: tables/ra
    sqlType: bigint
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: ra.capability
    evidence: [references/database-schema#ra]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 35
      nullCount: 0
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2
      maxValue: 5
      frequentValue:
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 12}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 9}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 7}
      frequentValuesComplete: true
    claim:
    - '@id': tables/ra#col-capability-description
      '@type': Claim
      statement: 'the capability of student on research

        (Evaluated by the professor)'
      about: tables/ra#col-capability
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#ra-capability]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/ra#col-capability-scale
      '@type': Claim
      statement: 'Scale: higher --> higher research ability / capability'
      about: tables/ra#col-capability
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#ra-capability]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: higher --> higher research ability / capability
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/ra#col-capability-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Capability is a rating or score of a student''s research ability, so summing ratings across students is not meaningful.'
      about: tables/ra#col-capability
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#ra, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/ra#col-prof-id
    '@type': Column
    name: prof_id
    belongsToTable: tables/ra
    sqlType: bigint
    position: 3
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: ra.prof_id
    evidence: [references/database-schema#ra]
    primaryKeyPosition: 2
    semanticRole: identifier
    altLabel: professor id
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 35
      nullCount: 0
      distinctCount: 13
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 13
    claim:
    - '@id': tables/ra#col-prof-id-description
      '@type': Claim
      statement: professor who advises this student
      about: tables/ra#col-prof-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#ra-prof-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/ra#col-salary
    '@type': Column
    name: salary
    belongsToTable: tables/ra
    sqlType: text
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: ra.salary
    evidence: [references/database-schema#ra]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 35
      nullCount: 0
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: free
      maxValue: med
      frequentValue:
      - {'@type': ValueCount, storedValue: high, valueRowCount: 13}
      - {'@type': ValueCount, storedValue: med, valueRowCount: 9}
      - {'@type': ValueCount, storedValue: low, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: free, valueRowCount: 6}
      frequentValuesComplete: true
    claim:
    - '@id': tables/ra#col-salary-description
      '@type': Claim
      statement: the salary of this student.
      about: tables/ra#col-salary
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#ra-salary]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [student_id, prof_id]
foreignKey: [mappings/ra-student-id-to-student]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 35
claim:
- '@id': tables/ra#row-meaning
  '@type': Claim
  statement: A row represents a student working as a research assistant under a professor, with the student's research capability and salary level.
  about: tables/ra
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#ra, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/ra#table-description
  '@type': Claim
  statement: The RA table records research assistantships, linking students to their advising professors and storing each student's research capability and salary category. Each row is uniquely identified by the combination of student and professor, indicating a student can have multiple RA positions with different professors.
  about: tables/ra
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#ra, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/ra#conceptual-role
  '@type': Claim
  statement: 'Links `student` and `prof`: a row states that one student *works as research assistant under* one professor (inverse: *supervises as research assistant*); it also records `capability`, `salary`. A row states that a student works under a professor, with capability and salary as properties of that working relationship, so the table is best read as a relationship.'
  about: tables/ra
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#ra, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `ra`

- **row meaning** (candidate, hypothesized, model-proposal): A row represents a student working as a research assistant under a professor, with the student's research capability and salary level.
- **table description** (candidate, hypothesized, model-proposal): The RA table records research assistantships, linking students to their advising professors and storing each student's research capability and salary category. Each row is uniquely identified by the combination of student and professor, indicating a student can have multiple RA positions with different professors.
- **conceptual role** (candidate, hypothesized, model-proposal): Links `student` and `prof`: a row states that one student *works as research assistant under* one professor (inverse: *supervises as research assistant*); it also records `capability`, `salary`. A row states that a student works under a professor, with capability and salary as properties of that working relationship, so the table is best read as a relationship.

Rows: 35.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `student_id` | bigint | PK, FK | 0 | 21 | 2 | 38 |  | the id numbe representing each student (accepted, documented, verbatim) <br> refers to concept [student](../concepts/student.md): student who works as a research assistant (candidate); a student is named by `student.f_name`, `student.l_name` |
| `capability` | bigint |  | 0 | 4 | 2 | 5 | all 4 values: `3` (12), `5` (9), `2` (7), `4` (7) | the capability of student on research (Evaluated by the professor) (accepted, documented, verbatim) <br> Scale: higher --> higher research ability / capability (candidate, documented, model-extraction, data check not-possible) Quote: “higher --> higher research ability / capability” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Capability is a rating or score of a student's research ability, so summing ratings across students is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `prof_id` | bigint | PK, ref | 0 | 13 | 1 | 13 |  | professor who advises this student (accepted, documented, verbatim) <br> refers to concept [professor](../concepts/professor.md): professor who advises the research assistant (candidate); a professor is named by `prof.first_name`, `prof.last_name` |
| `salary` | text |  | 0 | 4 | free | med | all 4 values: `high` (13), `med` (9), `low` (7), `free` (6) | the salary of this student. (accepted, documented, verbatim) <br> documented codes: `med` = average salary; `high` = higher salary than others; `low` = lower salary; `free` = unpaid RA ([codes with quotes](../values/ra-col-salary.md)) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Documented alternative names: `prof_id`: professor id

## Relationships

- [ra.prof_id → prof.prof_id](../mappings/ra-prof-id-to-prof.md) (accepted, original-schema): *advisor* (inverse *RA records*), the `prof` row is the professor who advises the research assistant ([professor](../concepts/professor.md))
- [ra.student_id → student.student_id](../mappings/ra-student-id-to-student.md) (accepted, declared): *research assistant* (inverse *RA records*), the `student` row is the student who works as a research assistant ([student](../concepts/student.md))

## Values and rules

- Values: [Codes of ra.salary](../values/ra-col-salary.md)
- Rule: [professor advises more than 2 students](../rules/professor-advises-more-than-2-students.md)
