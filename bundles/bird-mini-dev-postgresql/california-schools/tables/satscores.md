---
type: table
title: satscores
description: PostgreSQL table satscores with 11 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/california-schools/
'@id': tables/satscores
'@type': Table
isPartOf: ./
page: tables/satscores.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://california-schools/satscores
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/satscores#col-cds
    '@type': Column
    name: cds
    belongsToTable: tables/satscores
    sqlType: text
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: satscores.cds
    evidence: [references/database-schema#satscores]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 2269
      nullCount: 0
      distinctCount: 2269
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '01100170000000'
      maxValue: '58727695838305'
      description: 'Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
    claim:
    - '@id': tables/satscores#col-cds-description
      '@type': Claim
      statement: California Department Schools
      about: tables/satscores#col-cds
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#satscores-cds]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/satscores#col-rtype
    '@type': Column
    name: rtype
    belongsToTable: tables/satscores
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: satscores.rtype
    evidence: [references/database-schema#satscores]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 2269
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: D
      maxValue: S
      frequentValue:
      - {'@type': ValueCount, storedValue: S, valueRowCount: 1749}
      - {'@type': ValueCount, storedValue: D, valueRowCount: 520}
      frequentValuesComplete: true
    claim:
    - '@id': tables/satscores#col-rtype-description
      '@type': Claim
      statement: The record type, where 'S' indicates a school-level record and 'D' indicates a district-level record.
      about: tables/satscores#col-rtype
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#satscores, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/satscores#col-sname
    '@type': Column
    name: sname
    belongsToTable: tables/satscores
    sqlType: text
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: satscores.sname
    evidence: [references/database-schema#satscores]
    altLabel: school name
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 2269
      nullCount: 520
      distinctCount: 1665
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 21st Century Learning Institute
      maxValue: Zupanic High
    claim:
    - '@id': tables/satscores#col-sname-description
      '@type': Claim
      statement: The name of the school, as indicated by the expanded name 'school name'.
      about: tables/satscores#col-sname
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#satscores-sname]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: school name
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/satscores#col-dname
    '@type': Column
    name: dname
    belongsToTable: tables/satscores
    sqlType: text
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: satscores.dname
    evidence: [references/database-schema#satscores]
    altLabel: district name
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 2269
      nullCount: 0
      distinctCount: 520
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: ABC Unified
      maxValue: Yucaipa-Calimesa Joint Unified
      frequentValue:
      - {'@type': ValueCount, storedValue: Los Angeles Unified, valueRowCount: 202}
      - {'@type': ValueCount, storedValue: San Diego Unified, valueRowCount: 44}
      - {'@type': ValueCount, storedValue: Oakland Unified, valueRowCount: 27}
      frequentValuesComplete: false
    claim:
    - '@id': tables/satscores#col-dname-description
      '@type': Claim
      statement: district segment
      about: tables/satscores#col-dname
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#satscores-dname]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/satscores#col-cname
    '@type': Column
    name: cname
    belongsToTable: tables/satscores
    sqlType: text
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: satscores.cname
    evidence: [references/database-schema#satscores]
    altLabel: county name
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 2269
      nullCount: 0
      distinctCount: 57
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Alameda
      maxValue: Yuba
      frequentValue:
      - {'@type': ValueCount, storedValue: Los Angeles, valueRowCount: 467}
      - {'@type': ValueCount, storedValue: San Diego, valueRowCount: 167}
      - {'@type': ValueCount, storedValue: San Bernardino, valueRowCount: 116}
      - {'@type': ValueCount, storedValue: Riverside, valueRowCount: 109}
      - {'@type': ValueCount, storedValue: Orange, valueRowCount: 106}
      - {'@type': ValueCount, storedValue: Alameda, valueRowCount: 91}
      - {'@type': ValueCount, storedValue: Fresno, valueRowCount: 84}
      - {'@type': ValueCount, storedValue: Sacramento, valueRowCount: 78}
      - {'@type': ValueCount, storedValue: Santa Clara, valueRowCount: 72}
      - {'@type': ValueCount, storedValue: San Joaquin, valueRowCount: 56}
      frequentValuesComplete: false
    claim:
    - '@id': tables/satscores#col-cname-description
      '@type': Claim
      statement: The name of the county, as indicated by the expanded name 'county name'.
      about: tables/satscores#col-cname
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#satscores-cname]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: county name
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/satscores#col-enroll12
    '@type': Column
    name: enroll12
    belongsToTable: tables/satscores
    sqlType: bigint
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: satscores.enroll12
    evidence: [references/database-schema#satscores]
    altLabel: enrollment (1st-12nd grade)
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 2269
      nullCount: 0
      distinctCount: 835
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 43324
    claim:
    - '@id': tables/satscores#col-enroll12-description
      '@type': Claim
      statement: The enrollment count for grades 1 through 12, as indicated by the expanded name 'enrollment (1st-12nd grade)'.
      about: tables/satscores#col-enroll12
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#satscores-enroll12]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: enrollment (1st-12nd grade)
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/satscores#col-enroll12-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The column counts students enrolled in grades 1 through 12 for each school or district, so summing over rows gives the total enrollment across those entities.'
      about: tables/satscores#col-enroll12
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#satscores, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/satscores#col-numtsttakr
    '@type': Column
    name: numtsttakr
    belongsToTable: tables/satscores
    sqlType: bigint
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: satscores.numtsttakr
    evidence: [references/database-schema#satscores]
    altLabel: Number of Test Takers
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 2269
      nullCount: 0
      distinctCount: 547
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 24305
    claim:
    - '@id': tables/satscores#col-numtsttakr-description
      '@type': Claim
      statement: Number of Test Takers in this school
      about: tables/satscores#col-numtsttakr
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#satscores-numtsttakr]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/satscores#col-numtsttakr-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The column counts the number of test takers per school or district, so summing over rows gives the total number of test takers.'
      about: tables/satscores#col-numtsttakr
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#satscores, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/satscores#col-avgscrread
    '@type': Column
    name: avgscrread
    belongsToTable: tables/satscores
    sqlType: bigint
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: satscores.avgscrread
    evidence: [references/database-schema#satscores]
    altLabel: average scores in Reading
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 2269
      nullCount: 596
      distinctCount: 269
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 308
      maxValue: 653
    claim:
    - '@id': tables/satscores#col-avgscrread-description
      '@type': Claim
      statement: The average SAT score in Reading, as indicated by the expanded name 'average scores in Reading'.
      about: tables/satscores#col-avgscrread
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#satscores-avgscrread]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: average scores in Reading
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/satscores#col-avgscrread-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The column stores an average SAT score in Reading per school or district, so summing over rows is not meaningful.'
      about: tables/satscores#col-avgscrread
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#satscores, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/satscores#col-avgscrmath
    '@type': Column
    name: avgscrmath
    belongsToTable: tables/satscores
    sqlType: bigint
    position: 9
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: satscores.avgscrmath
    evidence: [references/database-schema#satscores]
    altLabel: average scores in Math
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 2269
      nullCount: 596
      distinctCount: 295
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 289
      maxValue: 699
    claim:
    - '@id': tables/satscores#col-avgscrmath-description
      '@type': Claim
      statement: The average SAT score in Math, as indicated by the expanded name 'average scores in Math'.
      about: tables/satscores#col-avgscrmath
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#satscores-avgscrmath]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: average scores in Math
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/satscores#col-avgscrmath-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The column stores an average SAT score in Math per school or district, so summing over rows is not meaningful.'
      about: tables/satscores#col-avgscrmath
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#satscores, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/satscores#col-avgscrwrite
    '@type': Column
    name: avgscrwrite
    belongsToTable: tables/satscores
    sqlType: bigint
    position: 10
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: satscores.avgscrwrite
    evidence: [references/database-schema#satscores]
    altLabel: average scores in writing
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 2269
      nullCount: 596
      distinctCount: 267
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 312
      maxValue: 671
    claim:
    - '@id': tables/satscores#col-avgscrwrite-description
      '@type': Claim
      statement: The average SAT score in writing, as indicated by the expanded name 'average scores in writing'.
      about: tables/satscores#col-avgscrwrite
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#satscores-avgscrwrite]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: average scores in writing
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/satscores#col-avgscrwrite-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The column stores an average SAT score in writing per school or district, so summing over rows is not meaningful.'
      about: tables/satscores#col-avgscrwrite
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#satscores, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/satscores#col-numge1500
    '@type': Column
    name: numge1500
    belongsToTable: tables/satscores
    sqlType: bigint
    position: 11
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: satscores.numge1500
    evidence: [references/database-schema#satscores]
    altLabel: Number of Test Takers Whose Total SAT Scores Are Greater or Equal to 1500
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 2269
      nullCount: 596
      distinctCount: 368
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 5837
    claim:
    - '@id': tables/satscores#col-numge1500-description
      '@type': Claim
      statement: The number of test takers whose total SAT scores are greater than or equal to 1500, as indicated by the expanded name.
      about: tables/satscores#col-numge1500
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#satscores-numge1500]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: Number of Test Takers Whose Total SAT Scores Are Greater or Equal to 1500
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/satscores#col-numge1500-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The column counts the number of test takers with total SAT scores at least 1500 per school or district, so summing over rows gives the total count.'
      about: tables/satscores#col-numge1500
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#satscores, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [cds]
foreignKey: [mappings/satscores-cds-to-schools]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 2269
claim:
- '@id': tables/satscores#row-meaning
  '@type': Claim
  statement: Each row represents the SAT score results for a single school or district in California, identified by its CDS code.
  about: tables/satscores
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#satscores, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/satscores#table-description
  '@type': Claim
  statement: This table contains SAT performance data for California schools and districts, including enrollment, number of test takers, average scores in reading, math, and writing, and the count of students scoring at least 1500. Rows with rtype 'D' are district-level aggregates, while rows with rtype 'S' are school-level records. The table is linked to the schools table via the cds column.
  about: tables/satscores
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#satscores, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/satscores#conceptual-role
  '@type': Claim
  statement: 'Its key is a key of `schools`, so it is a facet: each row describes one row of `schools`. Each satscores row describes a school''s or district''s SAT results, not a kind of school, so it is a facet of the schools table.'
  about: tables/satscores
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#satscores, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/satscores#gap-7
  '@type': KnowledgeGap
  label: Meaning of rtype codes
  description: What do the values 'S' and 'D' in satscores.rtype represent?
  scope: scopes/snapshot-v1
  about: [tables/satscores#col-rtype]
---

# Table `satscores`

- **row meaning** (candidate, hypothesized, model-proposal): Each row represents the SAT score results for a single school or district in California, identified by its CDS code.
- **table description** (candidate, hypothesized, model-proposal): This table contains SAT performance data for California schools and districts, including enrollment, number of test takers, average scores in reading, math, and writing, and the count of students scoring at least 1500. Rows with rtype 'D' are district-level aggregates, while rows with rtype 'S' are school-level records. The table is linked to the schools table via the cds column.
- **conceptual role** (candidate, hypothesized, model-proposal): Its key is a key of `schools`, so it is a facet: each row describes one row of `schools`. Each satscores row describes a school's or district's SAT results, not a kind of school, so it is a facet of the schools table.

Each row is one [SAT score results](../concepts/sat-score-results.md) (candidate): A SAT score result is the SAT score results for a single school or district in California, identified by its CDS code.

Rows: 2269.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `cds` | text | PK, FK | 0 | 2269 | 01100170000000 (as text) | 58727695838305 (as text) |  | California Department Schools (accepted, documented, verbatim) <br> refers to concept [school](../concepts/school.md): school or district whose SAT scores are recorded in this row (candidate); a school is named by `schools.school` |
| `rtype` | text |  | 0 | 2 | D | S | all 2 values: `S` (1749), `D` (520) | The record type, where 'S' indicates a school-level record and 'D' indicates a district-level record. (candidate, hypothesized, model-proposal) |
| `sname` | text |  | 520 | 1665 | 21st Century Learning Institute | Zupanic High |  | The name of the school, as indicated by the expanded name 'school name'. (candidate, documented, model-extraction, data check not-possible) Quote: “school name” <br> names concept [school name](../concepts/school-name.md): name of the school whose SAT scores are recorded (candidate) |
| `dname` | text |  | 0 | 520 | ABC Unified | Yucaipa-Calimesa Joint Unified | 3 most frequent of 520 values, 12% of the non-NULL rows: `Los Angeles Unified` (202), `San Diego Unified` (44), `Oakland Unified` (27) | district segment (accepted, documented, verbatim) |
| `cname` | text |  | 0 | 57 | Alameda | Yuba | 10 most frequent of 57 values, 59% of the non-NULL rows: `Los Angeles` (467), `San Diego` (167), `San Bernardino` (116), `Riverside` (109), `Orange` (106), `Alameda` (91), `Fresno` (84), `Sacramento` (78), `Santa Clara` (72), `San Joaquin` (56) | The name of the county, as indicated by the expanded name 'county name'. (candidate, documented, model-extraction, data check not-possible) Quote: “county name” <br> names concept [county name](../concepts/county-name.md): county name of the school or district (candidate) |
| `enroll12` | bigint |  | 0 | 835 | 0 | 43324 |  | The enrollment count for grades 1 through 12, as indicated by the expanded name 'enrollment (1st-12nd grade)'. (candidate, documented, model-extraction, data check not-possible) Quote: “enrollment (1st-12nd grade)” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The column counts students enrolled in grades 1 through 12 for each school or district, so summing over rows gives the total enrollment across those entities. (candidate, hypothesized, model-proposal, data check not-possible) <br> measurement of concept [enrollment](../concepts/enrollment.md): enrollment count for grades 1 through 12 (candidate) |
| `numtsttakr` | bigint |  | 0 | 547 | 0 | 24305 |  | Number of Test Takers in this school (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The column counts the number of test takers per school or district, so summing over rows gives the total number of test takers. (candidate, hypothesized, model-proposal, data check not-possible) |
| `avgscrread` | bigint |  | 596 | 269 | 308 | 653 |  | The average SAT score in Reading, as indicated by the expanded name 'average scores in Reading'. (candidate, documented, model-extraction, data check not-possible) Quote: “average scores in Reading” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The column stores an average SAT score in Reading per school or district, so summing over rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `avgscrmath` | bigint |  | 596 | 295 | 289 | 699 |  | The average SAT score in Math, as indicated by the expanded name 'average scores in Math'. (candidate, documented, model-extraction, data check not-possible) Quote: “average scores in Math” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The column stores an average SAT score in Math per school or district, so summing over rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `avgscrwrite` | bigint |  | 596 | 267 | 312 | 671 |  | The average SAT score in writing, as indicated by the expanded name 'average scores in writing'. (candidate, documented, model-extraction, data check not-possible) Quote: “average scores in writing” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The column stores an average SAT score in writing per school or district, so summing over rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `numge1500` | bigint |  | 596 | 368 | 0 | 5837 |  | The number of test takers whose total SAT scores are greater than or equal to 1500, as indicated by the expanded name. (candidate, documented, model-extraction, data check not-possible) Quote: “Number of Test Takers Whose Total SAT Scores Are Greater or Equal to 1500” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The column counts the number of test takers with total SAT scores at least 1500 per school or district, so summing over rows gives the total count. (candidate, hypothesized, model-proposal, data check not-possible) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `cds`: Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).

Documented alternative names: `sname`: school name; `dname`: district name; `cname`: county name; `enroll12`: enrollment (1st-12nd grade); `numtsttakr`: Number of Test Takers; `avgscrread`: average scores in Reading; `avgscrmath`: average scores in Math; `avgscrwrite`: average scores in writing; `numge1500`: Number of Test Takers Whose Total SAT Scores Are Greater or Equal to 1500

## Relationships

- [satscores.cds → schools.cdscode](../mappings/satscores-cds-to-schools.md) (accepted, declared): *school or district* (inverse *SAT score records*), the `schools` row is the school or district whose SAT scores are recorded in this row ([school](../concepts/school.md))

## Open questions

Raised by the builder model; the documentation does not answer them.

- What do the values 'S' and 'D' in satscores.rtype represent? Affects: satscores.rtype.

## Values and rules

- Rule: [Excellence Rate](../rules/excellence-rate.md)
