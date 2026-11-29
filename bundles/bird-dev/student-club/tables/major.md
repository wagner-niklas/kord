---
type: table
title: major
description: SQLite table major with 4 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/student-club/
'@id': tables/major
'@type': Table
isPartOf: ./
page: tables/major.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://student-club/major
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/major#col-major-id
    '@type': Column
    name: major_id
    belongsToTable: tables/major
    sqlType: TEXT
    position: 1
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: major.major_id
    evidence: [references/database-schema#major]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 113
      nullCount: 0
      distinctCount: 113
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: rec06DF6vZ1CyPKpc
      maxValue: recz2waxrgL2KJEHe
    claim:
    - '@id': tables/major#col-major-id-description
      '@type': Claim
      statement: A unique identifier for each major
      about: tables/major#col-major-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#major-major-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/major#col-major-name
    '@type': Column
    name: major_name
    belongsToTable: tables/major
    sqlType: TEXT
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: major.major_name
    evidence: [references/database-schema#major]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 113
      nullCount: 0
      distinctCount: 113
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: Accounting
      maxValue: Wildlife Ecology and Management
    claim:
    - '@id': tables/major#col-major-name-description
      '@type': Claim
      statement: The name of the major, as shown in the sample values such as 'Accounting' and 'Wildlife Ecology and Management'.
      about: tables/major#col-major-name
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#major, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/major#col-department
    '@type': Column
    name: department
    belongsToTable: tables/major
    sqlType: TEXT
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: major.department
    evidence: [references/database-schema#major]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 113
      nullCount: 0
      distinctCount: 47
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: Aerospace Studies Program
      maxValue: Wildland Resources Department
      frequentValue:
      - {'@type': ValueCount, storedValue: 'School of Applied Sciences, Technology and Education', valueRowCount: 21}
      - {'@type': ValueCount, storedValue: 'Languages, Philosophy and Communication Studies Department', valueRowCount: 8}
      - {'@type': ValueCount, storedValue: 'Plants, Soils, and Climate Department', valueRowCount: 6}
      - {'@type': ValueCount, storedValue: 'Sociology, Social Work and Anthropology Department', valueRowCount: 4}
      - {'@type': ValueCount, storedValue: Wildland Resources Department, valueRowCount: 4}
      - {'@type': ValueCount, storedValue: Applied Economics Department, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: Art and Design Department, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: Chemistry and Biochemistry Department, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: Environment and Society Department, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: Mathematics and Statistics Department, valueRowCount: 3}
      frequentValuesComplete: false
    claim:
    - '@id': tables/major#col-department-description
      '@type': Claim
      statement: The name of the department that offers the major
      about: tables/major#col-department
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#major-department]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/major#col-college
    '@type': Column
    name: college
    belongsToTable: tables/major
    sqlType: TEXT
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: major.college
    evidence: [references/database-schema#major]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 113
      nullCount: 0
      distinctCount: 8
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: College of Agriculture and Applied Sciences
      maxValue: School of Business
      frequentValue:
      - {'@type': ValueCount, storedValue: College of Agriculture and Applied Sciences, valueRowCount: 36}
      - {'@type': ValueCount, storedValue: College of Humanities and Social Sciences, valueRowCount: 24}
      - {'@type': ValueCount, storedValue: College of Education & Human Services, valueRowCount: 13}
      - {'@type': ValueCount, storedValue: College of Science, valueRowCount: 12}
      - {'@type': ValueCount, storedValue: College of Natural Resources, valueRowCount: 9}
      - {'@type': ValueCount, storedValue: School of Business, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: College of Engineering, valueRowCount: 6}
      - {'@type': ValueCount, storedValue: College of the Arts, valueRowCount: 6}
      frequentValuesComplete: true
    claim:
    - '@id': tables/major#col-college-description
      '@type': Claim
      statement: The name college that houses the department that offers the major
      about: tables/major#col-college
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#major-college]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [major_id]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 113
claim:
- '@id': tables/major#row-meaning
  '@type': Claim
  statement: A single row represents one academic major offered by a department within a college.
  about: tables/major
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#major, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/major#table-description
  '@type': Claim
  statement: The table lists academic majors, each identified by a unique major_id and described by its major_name, the department that offers it, and the college that houses that department. It appears to be a reference table of majors for the student club database.
  about: tables/major
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#major, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `major`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one academic major offered by a department within a college.
- **table description** (candidate, hypothesized, model-proposal): The table lists academic majors, each identified by a unique major_id and described by its major_name, the department that offers it, and the college that houses that department. It appears to be a reference table of majors for the student club database.

Each row is one [major](../concepts/major.md) (candidate): An academic major offered by a department within a college. Named by `major_name`.

Rows: 113.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `major_id` | TEXT | PK | 0 | 113 | rec06DF6vZ1CyPKpc | recz2waxrgL2KJEHe |  | A unique identifier for each major (accepted, documented, verbatim) |
| `major_name` | TEXT |  | 0 | 113 | Accounting | Wildlife Ecology and Management |  | The name of the major, as shown in the sample values such as 'Accounting' and 'Wildlife Ecology and Management'. (candidate, hypothesized, model-proposal) <br> names concept [major](../concepts/major.md): name of the major (candidate) |
| `department` | TEXT |  | 0 | 47 | Aerospace Studies Program | Wildland Resources Department | 10 most frequent of 47 values, 51% of the non-NULL rows: `School of Applied Sciences, Technology and Education` (21), `Languages, Philosophy and Communication Studies Department` (8), `Plants, Soils, and Climate Department` (6), `Sociology, Social Work and Anthropology Department` (4), `Wildland Resources Department` (4), `Applied Economics Department` (3), `Art and Design Department` (3), `Chemistry and Biochemistry Department` (3), `Environment and Society Department` (3), `Mathematics and Statistics Department` (3) | The name of the department that offers the major (accepted, documented, verbatim) |
| `college` | TEXT |  | 0 | 8 | College of Agriculture and Applied Scien… | School of Business | all 8 values: `College of Agriculture and Applied Sciences` (36), `College of Humanities and Social Sciences` (24), `College of Education & Human Services` (13), `College of Science` (12), `College of Natural Resources` (9), `School of Business` (7), `College of Engineering` (6), `College of the Arts` (6) | The name college that houses the department that offers the major (accepted, documented, verbatim) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [member.link_to_major → major.major_id](../mappings/member-link-to-major-to-major.md) (accepted, declared): *major* (inverse *members*), the `major` row is the major of the member ([major](../concepts/major.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`member`](../tables/member.md) to [`zip_code`](../tables/zip-code.md); `member` rows per `major` row that has any (`member.link_to_major`: 1.2 on average).
