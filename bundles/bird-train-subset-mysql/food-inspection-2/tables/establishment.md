---
type: table
title: establishment
description: MySQL table establishment with 12 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-mysql/food-inspection-2/
'@id': tables/establishment
'@type': Table
isPartOf: ./
page: tables/establishment.md
generated: {'@id': activities/build-bird-train-subset-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: mysql://food-inspection-2/establishment
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/establishment#col-license-no
    '@type': Column
    name: license_no
    belongsToTable: tables/establishment
    sqlType: int
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: establishment.license_no
    evidence: [references/database-schema#establishment]
    primaryKeyPosition: 1
    semanticRole: identifier
    altLabel: license number
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 31642
      nullCount: 0
      distinctCount: 31642
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 1
      maxValue: 9999999
    claim:
    - '@id': tables/establishment#col-license-no-description
      '@type': Claim
      statement: the license number of the facility
      about: tables/establishment#col-license-no
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#establishment-license-no]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/establishment#col-dba-name
    '@type': Column
    name: dba_name
    belongsToTable: tables/establishment
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: establishment.dba_name
    evidence: [references/database-schema#establishment]
    altLabel: doing business as name
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 31642
      nullCount: 0
      distinctCount: 23341
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: '#1 CHINA EXPRESS, LTD.'
      maxValue: vitino pizzeria
      frequentValue:
      - {'@type': ValueCount, storedValue: SUBWAY, valueRowCount: 287}
      - {'@type': ValueCount, storedValue: DUNKIN DONUTS, valueRowCount: 161}
      - {'@type': ValueCount, storedValue: 7-ELEVEN, valueRowCount: 82}
      frequentValuesComplete: false
      foldedDistinctCount: 23105
      collationDistinctCount: 23105
      comparisonCollation: utf8mb4_0900_ai_ci
    claim:
    - '@id': tables/establishment#col-dba-name-description
      '@type': Claim
      statement: the dba name of the facility
      about: tables/establishment#col-dba-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#establishment-dba-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/establishment#col-aka-name
    '@type': Column
    name: aka_name
    belongsToTable: tables/establishment
    sqlType: text
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: establishment.aka_name
    evidence: [references/database-schema#establishment]
    altLabel: as know as name
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 31642
      nullCount: 25731
      distinctCount: 4279
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: '#1 CHINA EXPRESS , LTD'
      maxValue: the FRENCH LUNCHBOX
      frequentValue:
      - {'@type': ValueCount, storedValue: 7-ELEVEN, valueRowCount: 69}
      - {'@type': ValueCount, storedValue: WALGREENS, valueRowCount: 55}
      - {'@type': ValueCount, storedValue: SUBWAY, valueRowCount: 46}
      frequentValuesComplete: false
      foldedDistinctCount: 4237
      collationDistinctCount: 4237
      comparisonCollation: utf8mb4_0900_ai_ci
    claim:
    - '@id': tables/establishment#col-aka-name-description
      '@type': Claim
      statement: the aka name of the facility
      about: tables/establishment#col-aka-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#establishment-aka-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/establishment#col-facility-type
    '@type': Column
    name: facility_type
    belongsToTable: tables/establishment
    sqlType: text
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: establishment.facility_type
    evidence: [references/database-schema#establishment]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 31642
      nullCount: 4105
      distinctCount: 396
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: (convenience store)
      maxValue: weight loss program
      frequentValue:
      - {'@type': ValueCount, storedValue: Restaurant, valueRowCount: 16149}
      - {'@type': ValueCount, storedValue: Grocery Store, valueRowCount: 5315}
      - {'@type': ValueCount, storedValue: School, valueRowCount: 1118}
      - {'@type': ValueCount, storedValue: Daycare (2 - 6 Years), valueRowCount: 627}
      - {'@type': ValueCount, storedValue: Daycare Above and Under 2 Years, valueRowCount: 448}
      - {'@type': ValueCount, storedValue: Children's Services Facility, valueRowCount: 419}
      - {'@type': ValueCount, storedValue: Bakery, valueRowCount: 410}
      - {'@type': ValueCount, storedValue: Mobile Food Dispenser, valueRowCount: 394}
      - {'@type': ValueCount, storedValue: Liquor, valueRowCount: 321}
      - {'@type': ValueCount, storedValue: Wholesale, valueRowCount: 257}
      frequentValuesComplete: false
      foldedDistinctCount: 354
      collationDistinctCount: 354
      comparisonCollation: utf8mb4_0900_ai_ci
    claim:
    - '@id': tables/establishment#col-facility-type-description
      '@type': Claim
      statement: the facility type
      about: tables/establishment#col-facility-type
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#establishment-facility-type]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/establishment#col-risk-level
    '@type': Column
    name: risk_level
    belongsToTable: tables/establishment
    sqlType: int
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: establishment.risk_level
    evidence: [references/database-schema#establishment]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 31642
      nullCount: 21
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 1
      maxValue: 3
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 17116}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 7967}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 6538}
      frequentValuesComplete: true
    claim:
    - '@id': tables/establishment#col-risk-level-description
      '@type': Claim
      statement: the risk level of the facility
      about: tables/establishment#col-risk-level
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#establishment-risk-level]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/establishment#col-risk-level-scale
      '@type': Claim
      statement: 'Scale: Facilities with higher risk level have more serious food safety issues'
      about: tables/establishment#col-risk-level
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#establishment-risk-level]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: Facilities with higher risk level have more serious food safety issues
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/establishment#col-address
    '@type': Column
    name: address
    belongsToTable: tables/establishment
    sqlType: text
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: establishment.address
    evidence: [references/database-schema#establishment]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 31642
      nullCount: 0
      distinctCount: 16450
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: '1 E 113TH ST '
      maxValue: '9956 S WESTERN AVE '
      frequentValue:
      - {'@type': ValueCount, storedValue: '11601 W TOUHY AVE ', valueRowCount: 282}
      - {'@type': ValueCount, storedValue: '324 N LEAVITT ST ', valueRowCount: 151}
      - {'@type': ValueCount, storedValue: '2637 S THROOP ST ', valueRowCount: 70}
      frequentValuesComplete: false
      foldedDistinctCount: 16319
      collationDistinctCount: 16319
      comparisonCollation: utf8mb4_0900_ai_ci
    claim:
    - '@id': tables/establishment#col-address-description
      '@type': Claim
      statement: physical street address of the facility
      about: tables/establishment#col-address
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#establishment-address]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/establishment#col-city
    '@type': Column
    name: city
    belongsToTable: tables/establishment
    sqlType: text
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: establishment.city
    evidence: [references/database-schema#establishment]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 31642
      nullCount: 49
      distinctCount: 16
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 'ALSIP  '
      maxValue: chicago
      frequentValue:
      - {'@type': ValueCount, storedValue: CHICAGO, valueRowCount: 31498}
      - {'@type': ValueCount, storedValue: Chicago, valueRowCount: 52}
      - {'@type': ValueCount, storedValue: chicago, valueRowCount: 12}
      - {'@type': ValueCount, storedValue: MAYWOOD, valueRowCount: 11}
      - {'@type': ValueCount, storedValue: 'CICERO ', valueRowCount: 5}
      - {'@type': ValueCount, storedValue: 'SKOKIE ', valueRowCount: 3}
      - {'@type': ValueCount, storedValue: 'ALSIP  ', valueRowCount: 2}
      - {'@type': ValueCount, storedValue: 'SUMMIT ', valueRowCount: 2}
      frequentValuesComplete: false
      foldedDistinctCount: 12
      collationDistinctCount: 12
      comparisonCollation: utf8mb4_0900_ai_ci
    claim:
    - '@id': tables/establishment#col-city-description
      '@type': Claim
      statement: city of the facility's address
      about: tables/establishment#col-city
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#establishment-city]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/establishment#col-state
    '@type': Column
    name: state
    belongsToTable: tables/establishment
    sqlType: text
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: establishment.state
    evidence: [references/database-schema#establishment]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 31642
      nullCount: 2
      distinctCount: 1
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: IL
      maxValue: IL
      frequentValue:
      - {'@type': ValueCount, storedValue: IL, valueRowCount: 31640}
      frequentValuesComplete: true
    claim:
    - '@id': tables/establishment#col-state-description
      '@type': Claim
      statement: state of the facility's address
      about: tables/establishment#col-state
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#establishment-state]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/establishment#col-zip
    '@type': Column
    name: zip
    belongsToTable: tables/establishment
    sqlType: int
    position: 9
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: establishment.zip
    evidence: [references/database-schema#establishment]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 31642
      nullCount: 37
      distinctCount: 71
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 60022
      maxValue: 60827
    claim:
    - '@id': tables/establishment#col-zip-description
      '@type': Claim
      statement: postal code of the facility's address
      about: tables/establishment#col-zip
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#establishment-zip]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/establishment#col-latitude
    '@type': Column
    name: latitude
    belongsToTable: tables/establishment
    sqlType: double
    position: 10
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: establishment.latitude
    evidence: [references/database-schema#establishment]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 31642
      nullCount: 104
      distinctCount: 15488
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: {'@value': '41.6446701321981', '@type': 'xsd:decimal'}
      maxValue: {'@value': '42.0210642478255', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/establishment#col-latitude-description
      '@type': Claim
      statement: the latitude of the facility
      about: tables/establishment#col-latitude
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#establishment-latitude]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/establishment#col-longitude
    '@type': Column
    name: longitude
    belongsToTable: tables/establishment
    sqlType: double
    position: 11
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: establishment.longitude
    evidence: [references/database-schema#establishment]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 31642
      nullCount: 104
      distinctCount: 15488
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: {'@value': '-87.9144284392705', '@type': 'xsd:decimal'}
      maxValue: {'@value': '-87.5250941359867', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/establishment#col-longitude-description
      '@type': Claim
      statement: the longitude of the facility
      about: tables/establishment#col-longitude
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#establishment-longitude]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/establishment#col-ward
    '@type': Column
    name: ward
    belongsToTable: tables/establishment
    sqlType: int
    position: 12
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: establishment.ward
    evidence: [references/database-schema#establishment]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 31642
      nullCount: 98
      distinctCount: 51
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 0
      maxValue: 50
    claim:
    - '@id': tables/establishment#col-ward-description
      '@type': Claim
      statement: the ward number of the facility
      about: tables/establishment#col-ward
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#establishment-ward]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [license_no]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 31642
claim:
- '@id': tables/establishment#row-meaning
  '@type': Claim
  statement: A single row represents one licensed food establishment, identified by its license number, with its name, facility type, risk level, and location details.
  about: tables/establishment
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#establishment, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/establishment#table-description
  '@type': Claim
  statement: The table contains records of food establishments, each with a unique license number, business names (DBA and AKA), facility type, risk level, and address information including city, state, zip, coordinates, and ward. It appears to cover establishments primarily in the Chicago, Illinois area, as indicated by the sample rows and the state column.
  about: tables/establishment
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#establishment, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `establishment`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one licensed food establishment, identified by its license number, with its name, facility type, risk level, and location details.
- **table description** (candidate, hypothesized, model-proposal): The table contains records of food establishments, each with a unique license number, business names (DBA and AKA), facility type, risk level, and address information including city, state, zip, coordinates, and ward. It appears to cover establishments primarily in the Chicago, Illinois area, as indicated by the sample rows and the state column.

Each row is one [establishment](../concepts/establishment.md) (candidate): A licensed food establishment that is subject to inspections, identified by its license number. Named by `dba_name`.

Rows: 31642.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `license_no` | int | PK | 0 | 31642 | 1 | 9999999 |  | the license number of the facility (accepted, documented, verbatim) |
| `dba_name` | text |  | 0 | 23341 | #1 CHINA EXPRESS, LTD. | vitino pizzeria | 3 most frequent of 23341 values, 1% of the non-NULL rows: `SUBWAY` (287), `DUNKIN DONUTS` (161), `7-ELEVEN` (82) | the dba name of the facility (accepted, documented, verbatim) <br> names concept [establishment](../concepts/establishment.md): name of the establishment, derived from the column name and its distinct values, not stated by a document or the model (candidate) |
| `aka_name` | text |  | 25731 | 4279 | #1 CHINA EXPRESS , LTD | the FRENCH LUNCHBOX | 3 most frequent of 4279 values, 2% of the non-NULL rows: `7-ELEVEN` (69), `WALGREENS` (55), `SUBWAY` (46) | the aka name of the facility (accepted, documented, verbatim) |
| `facility_type` | text |  | 4105 | 396 | (convenience store) | weight loss program | 10 most frequent of 396 values, 92% of the non-NULL rows: `Restaurant` (16149), `Grocery Store` (5315), `School` (1118), `Daycare (2 - 6 Years)` (627), `Daycare Above and Under 2 Years` (448), `Children's Services Facility` (419), `Bakery` (410), `Mobile Food Dispenser` (394), `Liquor` (321), `Wholesale` (257) | the facility type (accepted, documented, verbatim) <br> documented codes: `Restaurant` = restaurants; `Cafeteria` = restaurants; `PASTRY school` = Education or School; `CULINARY ARTS SCHOOL` = Education or School ([codes with quotes](../values/establishment-col-facility-type.md)) |
| `risk_level` | int |  | 21 | 3 | 1 | 3 | all 3 values: `1` (17116), `3` (7967), `2` (6538) | the risk level of the facility (accepted, documented, verbatim) <br> Scale: Facilities with higher risk level have more serious food safety issues (candidate, documented, model-extraction, data check not-possible) Quote: “Facilities with higher risk level have more serious food safety issues” |
| `address` | text |  | 0 | 16450 | 1 E 113TH ST  | 9956 S WESTERN AVE  | 3 most frequent of 16450 values, 1% of the non-NULL rows: `11601 W TOUHY AVE ` (282), `324 N LEAVITT ST ` (151), `2637 S THROOP ST ` (70) | physical street address of the facility (accepted, documented, verbatim) |
| `city` | text |  | 49 | 16 | ALSIP   | chicago | 8 most frequent of 16 values, 99% of the non-NULL rows: `CHICAGO` (31498), `Chicago` (52), `chicago` (12), `MAYWOOD` (11), `CICERO ` (5), `SKOKIE ` (3), `ALSIP  ` (2), `SUMMIT ` (2) | city of the facility's address (accepted, documented, verbatim) |
| `state` | text |  | 2 | 1 | IL | IL | the only value: `IL` (31640) | state of the facility's address (accepted, documented, verbatim) |
| `zip` | int |  | 37 | 71 | 60022 | 60827 |  | postal code of the facility's address (accepted, documented, verbatim) |
| `latitude` | double |  | 104 | 15488 | 41.6446701321981 | 42.0210642478255 |  | the latitude of the facility (accepted, documented, verbatim) |
| `longitude` | double |  | 104 | 15488 | -87.9144284392705 | -87.5250941359867 |  | the longitude of the facility (accepted, documented, verbatim) |
| `ward` | int |  | 98 | 51 | 0 | 50 |  | the ward number of the facility (accepted, documented, verbatim) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Documented alternative names: `license_no`: license number; `dba_name`: doing business as name; `aka_name`: as know as name

Values that differ only in case or surrounding spaces: `dba_name` has 23341 distinct values, 23105 when case and surrounding spaces are ignored; MySQL compares `dba_name` under its collation utf8mb4_0900_ai_ci, in which `=`, `IN`, `GROUP BY` and `DISTINCT` treat its 23341 stored values as 23105 (case and accents ignored); `aka_name` has 4279 distinct values, 4237 when case and surrounding spaces are ignored; MySQL compares `aka_name` under its collation utf8mb4_0900_ai_ci, in which `=`, `IN`, `GROUP BY` and `DISTINCT` treat its 4279 stored values as 4237 (case and accents ignored); `facility_type` has 396 distinct values, 354 when case and surrounding spaces are ignored; MySQL compares `facility_type` under its collation utf8mb4_0900_ai_ci, in which `=`, `IN`, `GROUP BY` and `DISTINCT` treat its 396 stored values as 354 (case and accents ignored); `address` has 16450 distinct values, 16319 when case and surrounding spaces are ignored; MySQL compares `address` under its collation utf8mb4_0900_ai_ci, in which `=`, `IN`, `GROUP BY` and `DISTINCT` treat its 16450 stored values as 16319 (case and accents ignored); `city` has 16 distinct values, 12 when case and surrounding spaces are ignored; MySQL compares `city` under its collation utf8mb4_0900_ai_ci, in which `=`, `IN`, `GROUP BY` and `DISTINCT` treat its 16 stored values as 12 (case and accents ignored). Where the collation merges spellings, a filter or GROUP BY treats them as one value; everywhere else SQL compares the stored strings. That they mean the same is not documented.

## Relationships

- [inspection.license_no → establishment.license_no](../mappings/inspection-license-no-to-establishment.md) (accepted, original-schema): *inspected establishment* (inverse *inspections*), the `establishment` row is the establishment that was inspected ([establishment](../concepts/establishment.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`inspection`](../tables/inspection.md) to [`employee`](../tables/employee.md); `inspection` rows per `establishment` row that has any (`inspection.license_no`: 4.5 on average).

## Values and rules

- Values: [Codes of establishment.facility_type](../values/establishment-col-facility-type.md)
