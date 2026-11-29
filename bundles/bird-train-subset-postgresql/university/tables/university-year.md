---
type: table
title: university_year
description: PostgreSQL table university_year with 6 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/university/
'@id': tables/university-year
'@type': Table
isPartOf: ./
page: tables/university-year.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://university/university_year
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/university-year#col-university-id
    '@type': Column
    name: university_id
    belongsToTable: tables/university-year
    sqlType: bigint
    position: 1
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: university_year.university_id
    evidence: [references/database-schema#university-year]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1085
      nullCount: 0
      distinctCount: 245
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 1107
    claim:
    - '@id': tables/university-year#col-university-id-description
      '@type': Claim
      statement: id of the university
      about: tables/university-year#col-university-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#university-year-university-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/university-year#col-year
    '@type': Column
    name: year
    belongsToTable: tables/university-year
    sqlType: bigint
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: university_year.year
    evidence: [references/database-schema#university-year]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1085
      nullCount: 0
      distinctCount: 6
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2011
      maxValue: 2016
      frequentValue:
      - {'@type': ValueCount, storedValue: 2015, valueRowCount: 199}
      - {'@type': ValueCount, storedValue: 2014, valueRowCount: 198}
      - {'@type': ValueCount, storedValue: 2013, valueRowCount: 197}
      - {'@type': ValueCount, storedValue: 2012, valueRowCount: 196}
      - {'@type': ValueCount, storedValue: 2011, valueRowCount: 185}
      - {'@type': ValueCount, storedValue: 2016, valueRowCount: 110}
      frequentValuesComplete: true
    claim:
    - '@id': tables/university-year#col-year-description
      '@type': Claim
      statement: The calendar year to which the row's statistics apply.
      about: tables/university-year#col-year
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#university-year, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/university-year#col-num-students
    '@type': Column
    name: num_students
    belongsToTable: tables/university-year
    sqlType: bigint
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: university_year.num_students
    evidence: [references/database-schema#university-year]
    altLabel: number of students
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1085
      nullCount: 0
      distinctCount: 245
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 462
      maxValue: 127431
    claim:
    - '@id': tables/university-year#col-num-students-description
      '@type': Claim
      statement: the total number of students for the year
      about: tables/university-year#col-num-students
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#university-year-num-students]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/university-year#col-num-students-aggregation
      '@type': Claim
      statement: 'Aggregation: semi-additive over `year` per `university_id`: each row holds the value at one `year`, so a SUM over several `year` values adds the same entity more than once; which `year` a question means is not stated here. The number of students is a count of the student body at a given year for a university, so summing over years would count the same students multiple times.'
      about: tables/university-year#col-num-students
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#university-year, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: passed
      profile:
        '@type': Profile
        snapshot: references/database-snapshot
        sampled: false
        populationSize: 1085
        validValueCount: 1085
        invalidValueCount: 0
        sqlQuery: WITH k AS (SELECT COUNT(*) OVER (PARTITION BY "university_id", "year") AS c FROM "university_year" WHERE "num_students" IS NOT NULL) SELECT COUNT(*), COALESCE(SUM(CASE WHEN c = 1 THEN 1 ELSE 0 END), 0) FROM k
        description: 'Rows that are the only row for their `university_id`, `year`: one state per entity and point.'
      aggregation: semi-additive
      aggregatedOver: tables/university-year#col-year
      aggregatedPer: [tables/university-year#col-university-id]
      cumulative: false
      assessment: {'@type': Assessment, supportState: unknown, rationale: 'The data fit it (Rows that are the only row for their `university_id`, `year`: one state per entity and point), which supports but does not establish how the value aggregates.'}
  - '@id': tables/university-year#col-student-staff-ratio
    '@type': Column
    name: student_staff_ratio
    belongsToTable: tables/university-year
    sqlType: real
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: university_year.student_staff_ratio
    evidence: [references/database-schema#university-year]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1085
      nullCount: 0
      distinctCount: 158
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '3.6', '@type': 'xsd:decimal'}
      maxValue: {'@value': '70.4', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/university-year#col-student-staff-ratio-description
      '@type': Claim
      statement: The ratio of the number of students to the number of staff, as defined by the value description.
      about: tables/university-year#col-student-staff-ratio
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#university-year-student-staff-ratio]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: student_staff_ratio = number of students / number of staff
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/university-year#col-student-staff-ratio-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a ratio of students to staff, so summing ratios is not meaningful.'
      about: tables/university-year#col-student-staff-ratio
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#university-year, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/university-year#col-pct-international-students
    '@type': Column
    name: pct_international_students
    belongsToTable: tables/university-year
    sqlType: bigint
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: university_year.pct_international_students
    evidence: [references/database-schema#university-year]
    altLabel: pct internation student
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1085
      nullCount: 0
      distinctCount: 44
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 54
    claim:
    - '@id': tables/university-year#col-pct-international-students-description
      '@type': Claim
      statement: the percentage of international students among all students
      about: tables/university-year#col-pct-international-students
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#university-year-pct-international-students]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/university-year#col-pct-international-students-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a percentage, so summing percentages is not meaningful.'
      about: tables/university-year#col-pct-international-students
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#university-year, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/university-year#col-pct-female-students
    '@type': Column
    name: pct_female_students
    belongsToTable: tables/university-year
    sqlType: bigint
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: university_year.pct_female_students
    evidence: [references/database-schema#university-year]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1085
      nullCount: 96
      distinctCount: 43
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 13
      maxValue: 70
      frequentValue:
      - {'@type': ValueCount, storedValue: 54, valueRowCount: 103}
      - {'@type': ValueCount, storedValue: 52, valueRowCount: 91}
      - {'@type': ValueCount, storedValue: 53, valueRowCount: 70}
      - {'@type': ValueCount, storedValue: 48, valueRowCount: 62}
      - {'@type': ValueCount, storedValue: 56, valueRowCount: 60}
      - {'@type': ValueCount, storedValue: 50, valueRowCount: 53}
      - {'@type': ValueCount, storedValue: 51, valueRowCount: 52}
      - {'@type': ValueCount, storedValue: 55, valueRowCount: 44}
      - {'@type': ValueCount, storedValue: 57, valueRowCount: 44}
      - {'@type': ValueCount, storedValue: 58, valueRowCount: 43}
      frequentValuesComplete: false
    claim:
    - '@id': tables/university-year#col-pct-female-students-description
      '@type': Claim
      statement: the percentage of female students
      about: tables/university-year#col-pct-female-students
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#university-year-pct-female-students]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/university-year#col-pct-female-students-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a percentage, so summing percentages is not meaningful.'
      about: tables/university-year#col-pct-female-students
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#university-year, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
foreignKey: [mappings/university-year-university-id-to-university]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 1085
claim:
- '@id': tables/university-year#row-meaning
  '@type': Claim
  statement: Each row records a set of annual statistics for one university in a given year.
  about: tables/university-year
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#university-year, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/university-year#table-description
  '@type': Claim
  statement: This table contains yearly statistics for universities, including student counts, student-staff ratio, and percentages of international and female students. Each row is identified by a combination of university and year, with the university referenced via a foreign key to the university table.
  about: tables/university-year
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#university-year, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/university-year#gap-1
  '@type': KnowledgeGap
  label: Meaning of year in university_year
  description: What does the `year` column in `university_year` represent? Is it the calendar year in which the annual statistics were recorded, the academic year, or some other period?
  scope: scopes/snapshot-v1
  about: [tables/university-year#col-year]
- '@id': tables/university-year#gap-3
  '@type': KnowledgeGap
  label: Unit of student_staff_ratio
  description: What unit does `university_year.student_staff_ratio` use? Is it a ratio of students per staff member, staff per student, or a percentage?
  scope: scopes/snapshot-v1
  about: [tables/university-year#col-student-staff-ratio]
---

# Table `university_year`

- **row meaning** (candidate, hypothesized, model-proposal): Each row records a set of annual statistics for one university in a given year.
- **table description** (candidate, hypothesized, model-proposal): This table contains yearly statistics for universities, including student counts, student-staff ratio, and percentages of international and female students. Each row is identified by a combination of university and year, with the university referenced via a foreign key to the university table.

Each row is one [university annual statistics](../concepts/university-annual-statistics.md) (candidate): University annual statistics are a set of annual statistics for one university in a given year.

Rows: 1085.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `university_id` | bigint | FK | 0 | 245 | 1 | 1107 |  | id of the university (accepted, documented, verbatim) <br> refers to concept [university](../concepts/university.md): university to which the annual statistics apply (candidate); a university is named by `university.university_name` |
| `year` | bigint |  | 0 | 6 | 2011 | 2016 | all 6 values: `2015` (199), `2014` (198), `2013` (197), `2012` (196), `2011` (185), `2016` (110) | The calendar year to which the row's statistics apply. (candidate, hypothesized, model-proposal) |
| `num_students` | bigint |  | 0 | 245 | 462 | 127431 |  | the total number of students for the year (accepted, documented, verbatim) <br> Aggregation: semi-additive over `year` per `university_id`: each row holds the value at one `year`, so a SUM over several `year` values adds the same entity more than once; which `year` a question means is not stated here. The number of students is a count of the student body at a given year for a university, so summing over years would count the same students multiple times. (candidate, hypothesized, model-proposal, data fit: 1085 of 1085 hold (Rows that are the only row for their `university_id`, `year`: one state per entity and point); a fit, not a proof of how it aggregates) Note: The data fit it (Rows that are the only row for their `university_id`, `year`: one state per entity and point), which supports but does not establish how the value aggregates. |
| `student_staff_ratio` | real |  | 0 | 158 | 3.6 | 70.4 |  | The ratio of the number of students to the number of staff, as defined by the value description. (candidate, documented, model-extraction, data check not-possible) Quote: “student_staff_ratio = number of students / number of staff” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a ratio of students to staff, so summing ratios is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `pct_international_students` | bigint |  | 0 | 44 | 1 | 54 |  | the percentage of international students among all students (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a percentage, so summing percentages is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `pct_female_students` | bigint |  | 96 | 43 | 13 | 70 | 10 most frequent of 43 values, 62% of the non-NULL rows: `54` (103), `52` (91), `53` (70), `48` (62), `56` (60), `50` (53), `51` (52), `55` (44), `57` (44), `58` (43) | the percentage of female students (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a percentage, so summing percentages is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Documented alternative names: `num_students`: number of students; `pct_international_students`: pct internation student

## Relationships

- [university_year.university_id → university.id](../mappings/university-year-university-id-to-university.md) (accepted, declared): *university* (inverse *annual statistics*), the `university` row is the university to which the annual statistics apply ([university](../concepts/university.md))

## Open questions

Raised by the builder model; the documentation does not answer them.

- What does the `year` column in `university_year` represent? Is it the calendar year in which the annual statistics were recorded, the academic year, or some other period? Affects: university_year.year.
- What unit does `university_year.student_staff_ratio` use? Is it a ratio of students per staff member, staff per student, or a percentage? Affects: university_year.student_staff_ratio.

## Values and rules

- Rule: [pct_female_students formula](../rules/pct-female-students-formula.md)
- Rule: [pct international students formula](../rules/pct-international-students-formula.md)
- Rule: [student staff ratio](../rules/student-staff-ratio.md)
