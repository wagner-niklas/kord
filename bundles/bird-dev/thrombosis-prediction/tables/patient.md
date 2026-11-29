---
type: table
title: Patient
description: SQLite table Patient with 7 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/thrombosis-prediction/
'@id': tables/patient
'@type': Table
isPartOf: ./
page: tables/patient.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://thrombosis-prediction/Patient
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/patient#col-id
    '@type': Column
    name: ID
    belongsToTable: tables/patient
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: Patient.ID
    evidence: [references/database-schema#patient]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1238
      nullCount: 0
      distinctCount: 1238
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 2110
      maxValue: 5845877
    claim:
    - '@id': tables/patient#col-id-description
      '@type': Claim
      statement: identification of the patient
      about: tables/patient#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#patient-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/patient#col-sex
    '@type': Column
    name: SEX
    belongsToTable: tables/patient
    sqlType: TEXT
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: Patient.SEX
    evidence: [references/database-schema#patient]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1238
      nullCount: 0
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: ''
      maxValue: M
      frequentValue:
      - {'@type': ValueCount, storedValue: F, valueRowCount: 1023}
      - {'@type': ValueCount, storedValue: M, valueRowCount: 202}
      - {'@type': ValueCount, storedValue: '', valueRowCount: 13}
      frequentValuesComplete: true
    claim:
    - '@id': tables/patient#col-sex-description
      '@type': Claim
      statement: The sex of the patient, where F indicates female and M indicates male.
      about: tables/patient#col-sex
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#patient-sex]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: 'F: female; M: male'
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/patient#col-birthday
    '@type': Column
    name: Birthday
    belongsToTable: tables/patient
    sqlType: DATE
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:date
    label: Patient.Birthday
    evidence: [references/database-schema#patient]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1238
      nullCount: 1
      distinctCount: 1193
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '1912-08-28'
      maxValue: '2007-05-28'
      description: Stored as text in the date format YYYY-MM-DD; in the first 1000 non-NULL values.
    claim:
    - '@id': tables/patient#col-birthday-description
      '@type': Claim
      statement: The date of birth of the patient.
      about: tables/patient#col-birthday
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#patient, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/patient#col-description
    '@type': Column
    name: Description
    belongsToTable: tables/patient
    sqlType: DATE
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:date
    label: Patient.Description
    evidence: [references/database-schema#patient]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1238
      nullCount: 216
      distinctCount: 97
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '1991-06-10'
      maxValue: '1998-12-03'
      description: Stored as text in the date format YYYY-MM-DD; in the first 1000 non-NULL values.
    claim:
    - '@id': tables/patient#col-description-description
      '@type': Claim
      statement: the first date when a patient data was recorded
      about: tables/patient#col-description
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#patient-description]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/patient#col-description-missing-values
      '@type': Claim
      statement: 'Missing values (null or empty string): not recorded. Stored: 216 SQL NULL, 0 empty strings.'
      about: tables/patient#col-description
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#patient-description]
      lifecycle: accepted
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: passed
      quote: 'null or empty: not recorded'
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/patient#col-first-date
    '@type': Column
    name: First Date
    belongsToTable: tables/patient
    sqlType: DATE
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:date
    label: Patient.First Date
    evidence: [references/database-schema#patient]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1238
      nullCount: 251
      distinctCount: 797
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '1972-08-02'
      maxValue: '1998-08-28'
      description: Stored as text in the date format YYYY-MM-DD; in the first 987 non-NULL values.
    claim:
    - '@id': tables/patient#col-first-date-description
      '@type': Claim
      statement: the date when a patient came to the hospital
      about: tables/patient#col-first-date
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#patient-first-date]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/patient#col-admission
    '@type': Column
    name: Admission
    belongsToTable: tables/patient
    sqlType: TEXT
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: Patient.Admission
    evidence: [references/database-schema#patient]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1238
      nullCount: 0
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: ''
      maxValue: '-'
      frequentValue:
      - {'@type': ValueCount, storedValue: '-', valueRowCount: 713}
      - {'@type': ValueCount, storedValue: +, valueRowCount: 488}
      - {'@type': ValueCount, storedValue: '', valueRowCount: 34}
      - {'@type': ValueCount, storedValue: +(, valueRowCount: 3}
      frequentValuesComplete: true
    claim:
    - '@id': tables/patient#col-admission-description
      '@type': Claim
      statement: patient was admitted to the hospital (+) or followed at the outpatient clinic (-)
      about: tables/patient#col-admission
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#patient-admission]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/patient#col-diagnosis
    '@type': Column
    name: Diagnosis
    belongsToTable: tables/patient
    sqlType: TEXT
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: Patient.Diagnosis
    evidence: [references/database-schema#patient]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1238
      nullCount: 0
      distinctCount: 220
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: ''
      maxValue: vasculitis, TA susp
      frequentValue:
      - {'@type': ValueCount, storedValue: SLE, valueRowCount: 195}
      - {'@type': ValueCount, storedValue: SJS, valueRowCount: 160}
      - {'@type': ValueCount, storedValue: RA, valueRowCount: 152}
      - {'@type': ValueCount, storedValue: BEHCET, valueRowCount: 90}
      - {'@type': ValueCount, storedValue: PSS, valueRowCount: 45}
      - {'@type': ValueCount, storedValue: MCTD, valueRowCount: 35}
      - {'@type': ValueCount, storedValue: 'SLE, SJS', valueRowCount: 35}
      - {'@type': ValueCount, storedValue: SJS susp, valueRowCount: 26}
      - {'@type': ValueCount, storedValue: 'RA, SJS', valueRowCount: 25}
      - {'@type': ValueCount, storedValue: RA susp, valueRowCount: 19}
      frequentValuesComplete: false
      foldedDistinctCount: 219
    claim:
    - '@id': tables/patient#col-diagnosis-description
      '@type': Claim
      statement: disease names
      about: tables/patient#col-diagnosis
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#patient-diagnosis]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [ID]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 1238
claim:
- '@id': tables/patient#row-meaning
  '@type': Claim
  statement: A single row represents one patient, identified by a unique ID, with demographic and clinical information such as sex, birth date, and diagnosis.
  about: tables/patient
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#patient, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/patient#table-description
  '@type': Claim
  statement: The Patient table stores basic demographic and clinical data for patients in a thrombosis prediction context. It includes a unique identifier, sex, birth date, and several date fields related to hospital visits, along with admission status and diagnosis. The table appears to be a central entity that other tables may reference.
  about: tables/patient
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#patient, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/patient#gap-4
  '@type': KnowledgeGap
  label: Which date is the relevant date in Patient
  description: Which of `Patient.Birthday`, `Patient.Description`, and `Patient.First Date` is the relevant date for a patient's record, and what does `Patient.Description` actually represent?
  scope: scopes/snapshot-v1
  about: [tables/patient#col-birthday, tables/patient#col-description, tables/patient#col-first-date]
---

# Table `Patient`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one patient, identified by a unique ID, with demographic and clinical information such as sex, birth date, and diagnosis.
- **table description** (candidate, hypothesized, model-proposal): The Patient table stores basic demographic and clinical data for patients in a thrombosis prediction context. It includes a unique identifier, sex, birth date, and several date fields related to hospital visits, along with admission status and diagnosis. The table appears to be a central entity that other tables may reference.

Each row is one [patient](../concepts/patient.md) (candidate): A patient identified by a unique ID, with demographic and clinical information such as sex, birth date, and diagnosis.

Rows: 1238.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `ID` | INTEGER | PK | 0 | 1238 | 2110 | 5845877 |  | identification of the patient (accepted, documented, verbatim) |
| `SEX` | TEXT |  | 0 | 3 |  | M | all 3 values: `F` (1023), `M` (202), (empty string) (13) | The sex of the patient, where F indicates female and M indicates male. (candidate, documented, model-extraction, data check not-possible) Quote: “F: female; M: male” <br> documented codes: `F` = female; `M` = male ([codes with quotes](../values/patient-col-sex.md)) |
| `Birthday` | DATE |  | 1 | 1193 | 1912-08-28 | 2007-05-28 |  | The date of birth of the patient. (candidate, hypothesized, model-proposal) |
| `Description` | DATE |  | 216 | 97 | 1991-06-10 | 1998-12-03 |  | the first date when a patient data was recorded (accepted, documented, verbatim) <br> missing-values: Missing values (null or empty string): not recorded. Stored: 216 SQL NULL, 0 empty strings. (accepted, documented, model-extraction, data check passed) Quote: “null or empty: not recorded” |
| `First Date` | DATE |  | 251 | 797 | 1972-08-02 | 1998-08-28 |  | the date when a patient came to the hospital (accepted, documented, verbatim) |
| `Admission` | TEXT |  | 0 | 4 |  | - | all 4 values: `-` (713), `+` (488), (empty string) (34), `+(` (3) | patient was admitted to the hospital (+) or followed at the outpatient clinic (-) (accepted, documented, verbatim) <br> documented codes: `+` = patient was admitted to the hospital; `-` = followed at the outpatient clinic ([codes with quotes](../values/patient-col-admission.md)) |
| `Diagnosis` | TEXT |  | 0 | 220 |  | vasculitis, TA susp | 10 most frequent of 220 values, 63% of the non-NULL rows: `SLE` (195), `SJS` (160), `RA` (152), `BEHCET` (90), `PSS` (45), `MCTD` (35), `SLE, SJS` (35), `SJS susp` (26), `RA, SJS` (25), `RA susp` (19) | disease names (accepted, documented, verbatim) <br> names concept [diagnosis](../concepts/diagnosis.md): disease names of the patient (candidate) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `Birthday`: Stored as text in the date format YYYY-MM-DD; in the first 1000 non-NULL values. `Description`: Stored as text in the date format YYYY-MM-DD; in the first 1000 non-NULL values. `First Date`: Stored as text in the date format YYYY-MM-DD; in the first 987 non-NULL values.

Values that differ only in case or surrounding spaces: `Diagnosis` has 220 distinct values, 219 when case and surrounding spaces are ignored. SQL compares the stored strings, so a filter or GROUP BY treats them as different values; that they mean the same is not documented.

## Relationships

- [Examination.ID → Patient.ID](../mappings/examination-id-to-patient.md) (accepted, declared): *patient* (inverse *examinations*), the `Patient` row is the patient who underwent the examination ([patient](../concepts/patient.md))
- [Laboratory.ID → Patient.ID](../mappings/laboratory-id-to-patient.md) (accepted, declared): *patient* (inverse *laboratory results*), the `Patient` row is the patient whose laboratory results are recorded ([patient](../concepts/patient.md))

## Open questions

Raised by the builder model; the documentation does not answer them.

- Which of `Patient.Birthday`, `Patient.Description`, and `Patient.First Date` is the relevant date for a patient's record, and what does `Patient.Description` actually represent? Affects: Patient.Birthday, Patient.Description, Patient.First Date.

## Values and rules

- Values: [Codes of Patient.Admission](../values/patient-col-admission.md)
- Values: [Codes of Patient.SEX](../values/patient-col-sex.md)
- Rule: [Normal range for uric acid](../rules/normal-range-for-uric-acid.md)
