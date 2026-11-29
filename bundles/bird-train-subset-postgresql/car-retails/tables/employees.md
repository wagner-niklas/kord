---
type: table
title: employees
description: PostgreSQL table employees with 8 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/car-retails/
'@id': tables/employees
'@type': Table
isPartOf: ./
page: tables/employees.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://car-retails/employees
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/employees#col-employeenumber
    '@type': Column
    name: employeenumber
    belongsToTable: tables/employees
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: employees.employeenumber
    evidence: [references/database-schema#employees]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23
      nullCount: 0
      distinctCount: 23
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1002
      maxValue: 1702
    claim:
    - '@id': tables/employees#col-employeenumber-description
      '@type': Claim
      statement: unique string ID of the employees
      about: tables/employees#col-employeenumber
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#employees-employeenumber]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The description says ''unique string ID'' but the stored values are integers (min 1002, max 1702), so the description contradicts the actual data type.'}
  - '@id': tables/employees#col-lastname
    '@type': Column
    name: lastname
    belongsToTable: tables/employees
    sqlType: text
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: employees.lastname
    evidence: [references/database-schema#employees]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23
      nullCount: 0
      distinctCount: 19
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Bondur
      maxValue: Vanauf
    claim:
    - '@id': tables/employees#col-lastname-description
      '@type': Claim
      statement: last name of employees
      about: tables/employees#col-lastname
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#employees-lastname]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/employees#col-firstname
    '@type': Column
    name: firstname
    belongsToTable: tables/employees
    sqlType: text
    position: 3
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: employees.firstname
    evidence: [references/database-schema#employees]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23
      nullCount: 0
      distinctCount: 21
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Andy
      maxValue: Yoshimi
    claim:
    - '@id': tables/employees#col-firstname-description
      '@type': Claim
      statement: first name of employees
      about: tables/employees#col-firstname
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#employees-firstname]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/employees#col-extension
    '@type': Column
    name: extension
    belongsToTable: tables/employees
    sqlType: text
    position: 4
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: employees.extension
    evidence: [references/database-schema#employees]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23
      nullCount: 0
      distinctCount: 20
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: x101
      maxValue: x9273
    claim:
    - '@id': tables/employees#col-extension-description
      '@type': Claim
      statement: extension number
      about: tables/employees#col-extension
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#employees-extension]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/employees#col-email
    '@type': Column
    name: email
    belongsToTable: tables/employees
    sqlType: text
    position: 5
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: employees.email
    evidence: [references/database-schema#employees]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23
      nullCount: 0
      distinctCount: 22
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: abow@classicmodelcars.com
      maxValue: ykato@classicmodelcars.com
    claim:
    - '@id': tables/employees#col-email-description
      '@type': Claim
      statement: The email address of the employee, used for contact.
      about: tables/employees#col-email
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#employees, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/employees#col-officecode
    '@type': Column
    name: officecode
    belongsToTable: tables/employees
    sqlType: text
    position: 6
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: employees.officecode
    evidence: [references/database-schema#employees]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23
      nullCount: 0
      distinctCount: 7
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '1'
      maxValue: '7'
      description: 'Stored as text: number stored as text; in the first 23 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
      frequentValue:
      - {'@type': ValueCount, storedValue: '1', valueRowCount: 6}
      - {'@type': ValueCount, storedValue: '4', valueRowCount: 5}
      - {'@type': ValueCount, storedValue: '6', valueRowCount: 4}
      - {'@type': ValueCount, storedValue: '2', valueRowCount: 2}
      - {'@type': ValueCount, storedValue: '3', valueRowCount: 2}
      - {'@type': ValueCount, storedValue: '5', valueRowCount: 2}
      - {'@type': ValueCount, storedValue: '7', valueRowCount: 2}
      frequentValuesComplete: true
    claim:
    - '@id': tables/employees#col-officecode-description
      '@type': Claim
      statement: office code of the employees
      about: tables/employees#col-officecode
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#employees-officecode]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/employees#col-reportsto
    '@type': Column
    name: reportsto
    belongsToTable: tables/employees
    sqlType: bigint
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: employees.reportsto
    evidence: [references/database-schema#employees]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23
      nullCount: 1
      distinctCount: 6
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1002
      maxValue: 1621
      frequentValue:
      - {'@type': ValueCount, storedValue: 1102, valueRowCount: 6}
      - {'@type': ValueCount, storedValue: 1143, valueRowCount: 6}
      - {'@type': ValueCount, storedValue: 1056, valueRowCount: 4}
      - {'@type': ValueCount, storedValue: 1088, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: 1002, valueRowCount: 2}
      - {'@type': ValueCount, storedValue: 1621, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/employees#col-reportsto-description
      '@type': Claim
      statement: represents for organization structure such as who reports to whom
      about: tables/employees#col-reportsto
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#employees-reportsto]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/employees#col-jobtitle
    '@type': Column
    name: jobtitle
    belongsToTable: tables/employees
    sqlType: text
    position: 8
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: employees.jobtitle
    evidence: [references/database-schema#employees]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23
      nullCount: 0
      distinctCount: 7
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: President
      maxValue: VP Sales
      frequentValue:
      - {'@type': ValueCount, storedValue: Sales Rep, valueRowCount: 17}
      - {'@type': ValueCount, storedValue: President, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Sale Manager (EMEA), valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Sales Manager (APAC), valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Sales Manager (NA), valueRowCount: 1}
      - {'@type': ValueCount, storedValue: VP Marketing, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: VP Sales, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/employees#col-jobtitle-description
      '@type': Claim
      statement: The job title of the employee, indicating their role or position within the company.
      about: tables/employees#col-jobtitle
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#employees, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [employeenumber]
foreignKey: [mappings/employees-officecode-to-offices, mappings/employees-reportsto-to-employees]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 23
claim:
- '@id': tables/employees#row-meaning
  '@type': Claim
  statement: A single row represents one employee of the car retail company, identified by a unique employee number.
  about: tables/employees
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#employees, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/employees#table-description
  '@type': Claim
  statement: The employees table stores information about the company's staff, including their names, contact details, office assignment, reporting relationship, and job title. Each employee is linked to an office via officeCode and to a manager via reportsTo, forming an organizational hierarchy.
  about: tables/employees
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#employees, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `employees`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one employee of the car retail company, identified by a unique employee number.
- **table description** (candidate, hypothesized, model-proposal): The employees table stores information about the company's staff, including their names, contact details, office assignment, reporting relationship, and job title. Each employee is linked to an office via officeCode and to a manager via reportsTo, forming an organizational hierarchy.

Each row is one [employee](../concepts/employee.md) (candidate): An employee of the car retail company, identified by a unique employee number. Named by `lastname`, `firstname`.

Rows: 23.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `employeenumber` | bigint | PK | 0 | 23 | 1002 | 1702 |  | unique string ID of the employees (accepted, documented, verbatim) Note: Critic: The description says 'unique string ID' but the stored values are integers (min 1002, max 1702), so the description contradicts the actual data type. |
| `lastname` | text |  | 0 | 19 | Bondur | Vanauf |  | last name of employees (accepted, documented, verbatim) <br> names concept [employee](../concepts/employee.md): last name of employees (candidate) |
| `firstname` | text |  | 0 | 21 | Andy | Yoshimi |  | first name of employees (accepted, documented, verbatim) <br> names concept [employee](../concepts/employee.md): first name of employees (candidate) |
| `extension` | text |  | 0 | 20 | x101 | x9273 |  | extension number (accepted, documented, verbatim) |
| `email` | text |  | 0 | 22 | abow@classicmodelcars.com | ykato@classicmodelcars.com |  | The email address of the employee, used for contact. (candidate, hypothesized, model-proposal) |
| `officecode` | text | FK | 0 | 7 | 1 (as text) | 7 (as text) | all 7 values: `1` (6), `4` (5), `6` (4), `2` (2), `3` (2), `5` (2), `7` (2) | office code of the employees (accepted, documented, verbatim) <br> refers to concept [office](../concepts/office.md): office where the employee works (candidate) |
| `reportsto` | bigint | FK | 1 | 6 | 1002 | 1621 | all 6 values: `1102` (6), `1143` (6), `1056` (4), `1088` (3), `1002` (2), `1621` (1) | represents for organization structure such as who reports to whom (accepted, documented, verbatim) |
| `jobtitle` | text |  | 0 | 7 | President | VP Sales | all 7 values: `Sales Rep` (17), `President` (1), `Sale Manager (EMEA)` (1), `Sales Manager (APAC)` (1), `Sales Manager (NA)` (1), `VP Marketing` (1), `VP Sales` (1) | The job title of the employee, indicating their role or position within the company. (candidate, hypothesized, model-proposal) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `officecode`: Stored as text: number stored as text; in the first 23 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).

## Relationships

- [customers.salesrepemployeenumber → employees.employeenumber](../mappings/customers-salesrepemployeenumber-to-employees.md) (accepted, declared): *sales representative* (inverse *customers*), the `employees` row is the sales representative assigned to the customer ([employee](../concepts/employee.md))
- [employees.officecode → offices.officecode](../mappings/employees-officecode-to-offices.md) (accepted, declared): *office* (inverse *employees*), the `offices` row is the office where the employee works ([office](../concepts/office.md))
- [employees.reportsto → employees.employeenumber](../mappings/employees-reportsto-to-employees.md) (accepted, declared)
