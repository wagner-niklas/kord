---
type: table
title: inspection
description: SQLite table inspection with 7 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset/food-inspection-2/
'@id': tables/inspection
'@type': Table
isPartOf: ./
page: tables/inspection.md
generated: {'@id': activities/build-bird-train-subset-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://food-inspection-2/inspection
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/inspection#col-inspection-id
    '@type': Column
    name: inspection_id
    belongsToTable: tables/inspection
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: false
    datatype: xsd:integer
    label: inspection.inspection_id
    evidence: [references/database-schema#inspection]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 143870
      nullCount: 0
      distinctCount: 143870
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 44247
      maxValue: 1992212
    claim:
    - '@id': tables/inspection#col-inspection-id-description
      '@type': Claim
      statement: the unique id for the inspection
      about: tables/inspection#col-inspection-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#inspection-inspection-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/inspection#col-inspection-date
    '@type': Column
    name: inspection_date
    belongsToTable: tables/inspection
    sqlType: DATE
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:date
    label: inspection.inspection_date
    evidence: [references/database-schema#inspection]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 143870
      nullCount: 0
      distinctCount: 1810
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '2010-01-04'
      maxValue: '2017-02-17'
      description: Stored as text in the date format YYYY-MM-DD; in the first 1000 non-NULL values.
    claim:
    - '@id': tables/inspection#col-inspection-date-description
      '@type': Claim
      statement: the date of the inspection
      about: tables/inspection#col-inspection-date
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#inspection-inspection-date]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/inspection#col-inspection-date-format
      '@type': Claim
      statement: 'Format: yyyy-mm-dd'
      about: tables/inspection#col-inspection-date
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#inspection-inspection-date]
      lifecycle: accepted
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: passed
      quote: 'value description: yyyy-mm-dd'
      profile:
        '@type': Profile
        snapshot: references/database-snapshot
        sampled: false
        populationSize: 143870
        validValueCount: 143870
        invalidValueCount: 0
        sqlQuery: SELECT COUNT("inspection_date"), COALESCE(SUM(CASE WHEN CAST("inspection_date" AS TEXT) GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]' THEN 1 ELSE 0 END), 0) FROM "inspection"
        description: Character-pattern check on every non-NULL value; not a calendar validity check.
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/inspection#col-inspection-type
    '@type': Column
    name: inspection_type
    belongsToTable: tables/inspection
    sqlType: TEXT
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: inspection.inspection_type
    evidence: [references/database-schema#inspection]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 143870
      nullCount: 1
      distinctCount: 106
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1315 license reinspection
      maxValue: task force(1470) liquor tavern
      frequentValue:
      - {'@type': ValueCount, storedValue: Canvass, valueRowCount: 76710}
      - {'@type': ValueCount, storedValue: License, valueRowCount: 18294}
      - {'@type': ValueCount, storedValue: Canvass Re-Inspection, valueRowCount: 14402}
      - {'@type': ValueCount, storedValue: Complaint, valueRowCount: 12825}
      - {'@type': ValueCount, storedValue: License Re-Inspection, valueRowCount: 6819}
      - {'@type': ValueCount, storedValue: Short Form Complaint, valueRowCount: 5498}
      - {'@type': ValueCount, storedValue: Complaint Re-Inspection, valueRowCount: 5273}
      - {'@type': ValueCount, storedValue: Suspected Food Poisoning, valueRowCount: 682}
      - {'@type': ValueCount, storedValue: Consultation, valueRowCount: 642}
      - {'@type': ValueCount, storedValue: License-Task Force, valueRowCount: 605}
      frequentValuesComplete: false
      foldedDistinctCount: 95
    claim:
    - '@id': tables/inspection#col-inspection-type-description
      '@type': Claim
      statement: the type of the inspection
      about: tables/inspection#col-inspection-type
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#inspection-inspection-type]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/inspection#col-results
    '@type': Column
    name: results
    belongsToTable: tables/inspection
    sqlType: TEXT
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: inspection.results
    evidence: [references/database-schema#inspection]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 143870
      nullCount: 0
      distinctCount: 7
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: Business Not Located
      maxValue: Pass w/ Conditions
      frequentValue:
      - {'@type': ValueCount, storedValue: Pass, valueRowCount: 84792}
      - {'@type': ValueCount, storedValue: Fail, valueRowCount: 27845}
      - {'@type': ValueCount, storedValue: Pass w/ Conditions, valueRowCount: 13567}
      - {'@type': ValueCount, storedValue: Out of Business, valueRowCount: 13243}
      - {'@type': ValueCount, storedValue: No Entry, valueRowCount: 3762}
      - {'@type': ValueCount, storedValue: Not Ready, valueRowCount: 618}
      - {'@type': ValueCount, storedValue: Business Not Located, valueRowCount: 43}
      frequentValuesComplete: true
    claim:
    - '@id': tables/inspection#col-results-description
      '@type': Claim
      statement: the inspection results
      about: tables/inspection#col-results
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#inspection-results]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/inspection#col-employee-id
    '@type': Column
    name: employee_id
    belongsToTable: tables/inspection
    sqlType: INTEGER
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: inspection.employee_id
    evidence: [references/database-schema#inspection]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 143870
      nullCount: 0
      distinctCount: 28
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 173558
    claim:
    - '@id': tables/inspection#col-employee-id-description
      '@type': Claim
      statement: the id of the employee who is responsible for the inspection
      about: tables/inspection#col-employee-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#inspection-employee-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/inspection#col-license-no
    '@type': Column
    name: license_no
    belongsToTable: tables/inspection
    sqlType: INTEGER
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: inspection.license_no
    evidence: [references/database-schema#inspection]
    semanticRole: reference
    altLabel: license number
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 143870
      nullCount: 0
      distinctCount: 31733
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 9999999
    claim:
    - '@id': tables/inspection#col-license-no-description
      '@type': Claim
      statement: the license number of the facility that is inspected
      about: tables/inspection#col-license-no
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#inspection-license-no]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/inspection#col-followup-to
    '@type': Column
    name: followup_to
    belongsToTable: tables/inspection
    sqlType: INTEGER
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: inspection.followup_to
    evidence: [references/database-schema#inspection]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 143870
      nullCount: 117207
      distinctCount: 26594
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 44255
      maxValue: 1992211
    claim:
    - '@id': tables/inspection#col-followup-to-description
      '@type': Claim
      statement: the id of inspections that this inspection is following up
      about: tables/inspection#col-followup-to
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#inspection-followup-to]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/inspection#col-followup-to-missing-values
      '@type': Claim
      statement: 'Missing values (unclear): the inspection has no followup. Stored: 117207 SQL NULL, 0 empty strings.'
      about: tables/inspection#col-followup-to
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#inspection-followup-to]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: 'commonsense evidence: ''No data'' means the inspection has no followup.'
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [inspection_id]
foreignKey: [mappings/inspection-employee-id-to-employee, mappings/inspection-followup-to-to-inspection, mappings/inspection-license-no-to-establishment]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 143870
claim:
- '@id': tables/inspection#row-meaning
  '@type': Claim
  statement: A single row represents one inspection of a food establishment, identified by a unique inspection_id, performed on a specific date by an employee, with a type, result, and optionally linked to a prior inspection as a follow-up.
  about: tables/inspection
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#inspection, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/inspection#table-description
  '@type': Claim
  statement: The inspection table records individual inspections of food establishments, including the date, type, result, responsible employee, and the establishment's license number. It also supports follow-up inspections by referencing a prior inspection via followup_to. The table links to employee and establishment tables through foreign keys.
  about: tables/inspection
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#inspection, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `inspection`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one inspection of a food establishment, identified by a unique inspection_id, performed on a specific date by an employee, with a type, result, and optionally linked to a prior inspection as a follow-up.
- **table description** (candidate, hypothesized, model-proposal): The inspection table records individual inspections of food establishments, including the date, type, result, responsible employee, and the establishment's license number. It also supports follow-up inspections by referencing a prior inspection via followup_to. The table links to employee and establishment tables through foreign keys.

Each row is one [inspection](../concepts/inspection.md) (candidate): An inspection of a food establishment performed by an employee on a specific date, with a type and result, and optionally linked to a prior inspection as a follow-up.

Rows: 143870.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `inspection_id` | INTEGER | PK | 0 | 143870 | 44247 | 1992212 |  | the unique id for the inspection (accepted, documented, verbatim) |
| `inspection_date` | DATE |  | 0 | 1810 | 2010-01-04 | 2017-02-17 |  | the date of the inspection (accepted, documented, verbatim) <br> Format: yyyy-mm-dd (accepted, documented, model-extraction, data check passed on all 143870 non-NULL values, 0 not matching) Quote: “value description: yyyy-mm-dd” |
| `inspection_type` | TEXT |  | 1 | 106 | 1315 license reinspection | task force(1470) liquor tavern | 10 most frequent of 106 values, 98% of the non-NULL rows: `Canvass` (76710), `License` (18294), `Canvass Re-Inspection` (14402), `Complaint` (12825), `License Re-Inspection` (6819), `Short Form Complaint` (5498), `Complaint Re-Inspection` (5273), `Suspected Food Poisoning` (682), `Consultation` (642), `License-Task Force` (605) | the type of the inspection (accepted, documented, verbatim) |
| `results` | TEXT |  | 0 | 7 | Business Not Located | Pass w/ Conditions | all 7 values: `Pass` (84792), `Fail` (27845), `Pass w/ Conditions` (13567), `Out of Business` (13243), `No Entry` (3762), `Not Ready` (618), `Business Not Located` (43) | the inspection results (accepted, documented, verbatim) <br> documented codes: `Pass`; `Pass w/ Conditions`; `Fail`; `Out of Business`; `Business Not Located`; `No Entry`; `Not Ready` ([codes with quotes](../values/inspection-col-results.md)) |
| `employee_id` | INTEGER | FK | 0 | 28 | 1 | 173558 |  | the id of the employee who is responsible for the inspection (accepted, documented, verbatim) <br> refers to concept [employee](../concepts/employee.md): employee who performed the inspection (candidate); a employee is named by `employee.first_name`, `employee.last_name` |
| `license_no` | INTEGER | FK | 0 | 31733 | 1 | 9999999 |  | the license number of the facility that is inspected (accepted, documented, verbatim) <br> refers to concept [establishment](../concepts/establishment.md): establishment that was inspected (candidate); a establishment is named by `establishment.dba_name` |
| `followup_to` | INTEGER | FK | 117207 | 26594 | 44255 | 1992211 |  | the id of inspections that this inspection is following up (accepted, documented, verbatim) <br> missing-values: Missing values (unclear): the inspection has no followup. Stored: 117207 SQL NULL, 0 empty strings. (candidate, documented, model-extraction, data check not-possible) Quote: “commonsense evidence: 'No data' means the inspection has no followup.” |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `inspection_date`: Stored as text in the date format YYYY-MM-DD; in the first 1000 non-NULL values.

Documented alternative names: `license_no`: license number

Values that differ only in case or surrounding spaces: `inspection_type` has 106 distinct values, 95 when case and surrounding spaces are ignored. SQL compares the stored strings, so a filter or GROUP BY treats them as different values; that they mean the same is not documented.

## Relationships

- [inspection.employee_id → employee.employee_id](../mappings/inspection-employee-id-to-employee.md) (accepted, declared): *inspector* (inverse *inspections*), the `employee` row is the employee who performed the inspection ([employee](../concepts/employee.md))
- [inspection.followup_to → inspection.inspection_id](../mappings/inspection-followup-to-to-inspection.md) (accepted, declared)
- [inspection.license_no → establishment.license_no](../mappings/inspection-license-no-to-establishment.md) (accepted, declared): *inspected establishment* (inverse *inspections*), the `establishment` row is the establishment that was inspected ([establishment](../concepts/establishment.md))
- [violation.inspection_id → inspection.inspection_id](../mappings/violation-inspection-id-to-inspection.md) (accepted, declared): *inspection with violation* (inverse *violations*), the `inspection` row is the inspection in which the violation was found ([inspection](../concepts/inspection.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`violation`](../tables/violation.md) to [`inspection_point`](../tables/inspection-point.md); `violation` rows per `inspection` row that has any (`violation.inspection_id`: 4.6 on average).

## Values and rules

- Values: [Codes of inspection.results](../values/inspection-col-results.md)
- Rule: [followup_to indicates parent inspection](../rules/followup-to-indicates-parent-inspection.md)
- Rule: [Passing inspection results](../rules/passing-inspection-results.md)
