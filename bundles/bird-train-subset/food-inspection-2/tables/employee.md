---
type: table
title: employee
description: SQLite table employee with 11 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset/food-inspection-2/
'@id': tables/employee
'@type': Table
isPartOf: ./
page: tables/employee.md
generated: {'@id': activities/build-bird-train-subset-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://food-inspection-2/employee
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/employee#col-employee-id
    '@type': Column
    name: employee_id
    belongsToTable: tables/employee
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: false
    datatype: xsd:integer
    label: employee.employee_id
    evidence: [references/database-schema#employee]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 75
      nullCount: 0
      distinctCount: 75
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 103705
      maxValue: 299239
    claim:
    - '@id': tables/employee#col-employee-id-description
      '@type': Claim
      statement: the unique id for the employee
      about: tables/employee#col-employee-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#employee-employee-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/employee#col-first-name
    '@type': Column
    name: first_name
    belongsToTable: tables/employee
    sqlType: TEXT
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: employee.first_name
    evidence: [references/database-schema#employee]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 75
      nullCount: 0
      distinctCount: 71
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: Aaron
      maxValue: Zachary
    claim:
    - '@id': tables/employee#col-first-name-description
      '@type': Claim
      statement: first name of the employee
      about: tables/employee#col-first-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#employee-first-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/employee#col-last-name
    '@type': Column
    name: last_name
    belongsToTable: tables/employee
    sqlType: TEXT
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: employee.last_name
    evidence: [references/database-schema#employee]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 75
      nullCount: 0
      distinctCount: 72
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: Adkins
      maxValue: William
    claim:
    - '@id': tables/employee#col-last-name-description
      '@type': Claim
      statement: last name of the employee
      about: tables/employee#col-last-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#employee-last-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/employee#col-address
    '@type': Column
    name: address
    belongsToTable: tables/employee
    sqlType: TEXT
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: employee.address
    evidence: [references/database-schema#employee]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 75
      nullCount: 0
      distinctCount: 75
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1000 N Lake Shore Plz
      maxValue: PO Box 546
    claim:
    - '@id': tables/employee#col-address-description
      '@type': Claim
      statement: physical street address of the employee
      about: tables/employee#col-address
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#employee-address]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/employee#col-city
    '@type': Column
    name: city
    belongsToTable: tables/employee
    sqlType: TEXT
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: employee.city
    evidence: [references/database-schema#employee]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 75
      nullCount: 0
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: Chicago
      maxValue: Park Forest
      frequentValue:
      - {'@type': ValueCount, storedValue: Chicago, valueRowCount: 73}
      - {'@type': ValueCount, storedValue: Hoffman Estates, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Park Forest, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/employee#col-city-description
      '@type': Claim
      statement: city of the employee's address
      about: tables/employee#col-city
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#employee-city]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/employee#col-state
    '@type': Column
    name: state
    belongsToTable: tables/employee
    sqlType: TEXT
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: employee.state
    evidence: [references/database-schema#employee]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 75
      nullCount: 0
      distinctCount: 1
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: IL
      maxValue: IL
      frequentValue:
      - {'@type': ValueCount, storedValue: IL, valueRowCount: 75}
      frequentValuesComplete: true
    claim:
    - '@id': tables/employee#col-state-description
      '@type': Claim
      statement: state of the customer's address
      about: tables/employee#col-state
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#employee-state]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The passage describes the column as ''state of the customer''s address'', but the table is about employees, not customers. This is a wrong-target issue.'}
  - '@id': tables/employee#col-zip
    '@type': Column
    name: zip
    belongsToTable: tables/employee
    sqlType: INTEGER
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: employee.zip
    evidence: [references/database-schema#employee]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 75
      nullCount: 0
      distinctCount: 37
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 60169
      maxValue: 60827
    claim:
    - '@id': tables/employee#col-zip-description
      '@type': Claim
      statement: postal code of the employee's address
      about: tables/employee#col-zip
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#employee-zip]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/employee#col-phone
    '@type': Column
    name: phone
    belongsToTable: tables/employee
    sqlType: TEXT
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: employee.phone
    evidence: [references/database-schema#employee]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 75
      nullCount: 0
      distinctCount: 75
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: (219) 473-0757
      maxValue: (773) 907-7655
      description: 'Stored as text in 1 form (of 75 non-NULL rows): like `(219) 473-0757` (75 rows). Min and Max compare these values as text, not by size.'
    claim:
    - '@id': tables/employee#col-phone-description
      '@type': Claim
      statement: telephone number to reach the customer
      about: tables/employee#col-phone
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#employee-phone]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The passage describes the column as ''telephone number to reach the customer'', but the table is about employees, not customers. This is a wrong-target issue.'}
  - '@id': tables/employee#col-title
    '@type': Column
    name: title
    belongsToTable: tables/employee
    sqlType: TEXT
    position: 9
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: employee.title
    evidence: [references/database-schema#employee]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 75
      nullCount: 0
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: Division Manager
      maxValue: Supervisor
      frequentValue:
      - {'@type': ValueCount, storedValue: Sanitarian, valueRowCount: 67}
      - {'@type': ValueCount, storedValue: Supervisor, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: Division Manager, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/employee#col-title-description
      '@type': Claim
      statement: career title of the employee
      about: tables/employee#col-title
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#employee-title]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/employee#col-salary
    '@type': Column
    name: salary
    belongsToTable: tables/employee
    sqlType: INTEGER
    position: 10
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: employee.salary
    evidence: [references/database-schema#employee]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 75
      nullCount: 0
      distinctCount: 68
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 62200
      maxValue: 135200
    claim:
    - '@id': tables/employee#col-salary-description
      '@type': Claim
      statement: the salary of the employee
      about: tables/employee#col-salary
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#employee-salary]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/employee#col-salary-unit
      '@type': Claim
      statement: 'Unit: us dollars / year'
      about: tables/employee#col-salary
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#employee-salary]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: us dollars / year
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/employee#col-salary-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The salary is an annual amount in US dollars per employee, so summing over employees is meaningful.'
      about: tables/employee#col-salary
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#employee, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/employee#col-supervisor
    '@type': Column
    name: supervisor
    belongsToTable: tables/employee
    sqlType: INTEGER
    position: 11
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: employee.supervisor
    evidence: [references/database-schema#employee]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 75
      nullCount: 0
      distinctCount: 8
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 177316
      maxValue: 204603
      frequentValue:
      - {'@type': ValueCount, storedValue: 179582, valueRowCount: 14}
      - {'@type': ValueCount, storedValue: 186498, valueRowCount: 14}
      - {'@type': ValueCount, storedValue: 186742, valueRowCount: 13}
      - {'@type': ValueCount, storedValue: 182205, valueRowCount: 10}
      - {'@type': ValueCount, storedValue: 177316, valueRowCount: 9}
      - {'@type': ValueCount, storedValue: 192462, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: 201781, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: 204603, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/employee#col-supervisor-description
      '@type': Claim
      statement: the employee id of the employee's supervisor
      about: tables/employee#col-supervisor
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#employee-supervisor]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [employee_id]
foreignKey: [mappings/employee-supervisor-to-employee]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 75
claim:
- '@id': tables/employee#row-meaning
  '@type': Claim
  statement: A single row represents one employee of the organization, identified by a unique employee ID and including personal, contact, job title, salary, and supervisor information.
  about: tables/employee
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#employee, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/employee#table-description
  '@type': Claim
  statement: The employee table stores information about employees, including their names, addresses, contact details, job titles, salaries, and supervisory relationships. Each employee has a unique employee_id, and the supervisor column references another employee in the same table, indicating a hierarchical structure. The table appears to contain records for staff involved in food inspection, as most employees have the title 'Sanitarian'.
  about: tables/employee
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#employee, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `employee`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one employee of the organization, identified by a unique employee ID and including personal, contact, job title, salary, and supervisor information.
- **table description** (candidate, hypothesized, model-proposal): The employee table stores information about employees, including their names, addresses, contact details, job titles, salaries, and supervisory relationships. Each employee has a unique employee_id, and the supervisor column references another employee in the same table, indicating a hierarchical structure. The table appears to contain records for staff involved in food inspection, as most employees have the title 'Sanitarian'.

Each row is one [employee](../concepts/employee.md) (candidate): An employee of the organization, identified by a unique employee ID, who can perform inspections and supervise other employees. Named by `first_name`, `last_name`.

Rows: 75.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `employee_id` | INTEGER | PK | 0 | 75 | 103705 | 299239 |  | the unique id for the employee (accepted, documented, verbatim) |
| `first_name` | TEXT |  | 0 | 71 | Aaron | Zachary |  | first name of the employee (accepted, documented, verbatim) <br> names concept [employee](../concepts/employee.md): name of the employee, derived from the column name and its distinct values, not stated by a document or the model (candidate) |
| `last_name` | TEXT |  | 0 | 72 | Adkins | William |  | last name of the employee (accepted, documented, verbatim) <br> names concept [employee](../concepts/employee.md): name of the employee, derived from the column name and its distinct values, not stated by a document or the model (candidate) |
| `address` | TEXT |  | 0 | 75 | 1000 N Lake Shore Plz | PO Box 546 |  | physical street address of the employee (accepted, documented, verbatim) |
| `city` | TEXT |  | 0 | 3 | Chicago | Park Forest | all 3 values: `Chicago` (73), `Hoffman Estates` (1), `Park Forest` (1) | city of the employee's address (accepted, documented, verbatim) |
| `state` | TEXT |  | 0 | 1 | IL | IL | the only value: `IL` (75) | state of the customer's address (accepted, documented, verbatim) Note: Critic: The passage describes the column as 'state of the customer's address', but the table is about employees, not customers. This is a wrong-target issue. |
| `zip` | INTEGER |  | 0 | 37 | 60169 | 60827 |  | postal code of the employee's address (accepted, documented, verbatim) |
| `phone` | TEXT |  | 0 | 75 | (219) 473-0757 (as text) | (773) 907-7655 (as text) |  | telephone number to reach the customer (accepted, documented, verbatim) Note: Critic: The passage describes the column as 'telephone number to reach the customer', but the table is about employees, not customers. This is a wrong-target issue. |
| `title` | TEXT |  | 0 | 3 | Division Manager | Supervisor | all 3 values: `Sanitarian` (67), `Supervisor` (7), `Division Manager` (1) | career title of the employee (accepted, documented, verbatim) <br> documented codes: `Sanitarian`; `Supervisor`; `Division Manager` ([codes with quotes](../values/employee-col-title.md)) |
| `salary` | INTEGER |  | 0 | 68 | 62200 | 135200 |  | the salary of the employee (accepted, documented, verbatim) <br> Unit: us dollars / year (candidate, documented, model-extraction, data check not-possible) Quote: “us dollars / year” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The salary is an annual amount in US dollars per employee, so summing over employees is meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `supervisor` | INTEGER | FK | 0 | 8 | 177316 | 204603 | all 8 values: `179582` (14), `186498` (14), `186742` (13), `182205` (10), `177316` (9), `192462` (7), `201781` (7), `204603` (1) | the employee id of the employee's supervisor (accepted, documented, verbatim) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `phone`: Stored as text in 1 form (of 75 non-NULL rows): like `(219) 473-0757` (75 rows). Min and Max compare these values as text, not by size.

## Relationships

- [employee.supervisor → employee.employee_id](../mappings/employee-supervisor-to-employee.md) (accepted, declared)
- [inspection.employee_id → employee.employee_id](../mappings/inspection-employee-id-to-employee.md) (accepted, declared): *inspector* (inverse *inspections*), the `employee` row is the employee who performed the inspection ([employee](../concepts/employee.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`inspection`](../tables/inspection.md) to [`establishment`](../tables/establishment.md); `inspection` rows per `employee` row that has any (`inspection.employee_id`: 5138.2 on average).

## Values and rules

- Values: [Codes of employee.title](../values/employee-col-title.md)
- Rule: [monthly salary](../rules/monthly-salary.md)
