---
type: table
title: zip_code
description: MySQL table zip_code with 6 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/student-club/
'@id': tables/zip-code
'@type': Table
isPartOf: ./
page: tables/zip-code.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: mysql://student-club/zip_code
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/zip-code#col-zip-code
    '@type': Column
    name: zip_code
    belongsToTable: tables/zip-code
    sqlType: int
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: zip_code.zip_code
    evidence: [references/database-schema#zip-code]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 41877
      nullCount: 0
      distinctCount: 41877
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 501
      maxValue: 99950
    claim:
    - '@id': tables/zip-code#col-zip-code-description
      '@type': Claim
      statement: The ZIP code itself. A five-digit number identifying a US post office.
      about: tables/zip-code#col-zip-code
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#zip-code-zip-code]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/zip-code#col-type
    '@type': Column
    name: type
    belongsToTable: tables/zip-code
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: zip_code.type
    evidence: [references/database-schema#zip-code]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 41877
      nullCount: 0
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: PO Box
      maxValue: Unique
      frequentValue:
      - {'@type': ValueCount, storedValue: Standard, valueRowCount: 29973}
      - {'@type': ValueCount, storedValue: PO Box, valueRowCount: 9438}
      - {'@type': ValueCount, storedValue: Unique, valueRowCount: 2466}
      frequentValuesComplete: true
    claim:
    - '@id': tables/zip-code#col-type-description
      '@type': Claim
      statement: The kind of ZIP code
      about: tables/zip-code#col-type
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#zip-code-type]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/zip-code#col-city
    '@type': Column
    name: city
    belongsToTable: tables/zip-code
    sqlType: text
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: zip_code.city
    evidence: [references/database-schema#zip-code]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 41877
      nullCount: 0
      distinctCount: 18729
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: Aaronsburg
      maxValue: Zwolle
      frequentValue:
      - {'@type': ValueCount, storedValue: Washington, valueRowCount: 300}
      - {'@type': ValueCount, storedValue: Houston, valueRowCount: 199}
      - {'@type': ValueCount, storedValue: New York, valueRowCount: 165}
      frequentValuesComplete: false
    claim:
    - '@id': tables/zip-code#col-city-description
      '@type': Claim
      statement: The city to which the ZIP pertains
      about: tables/zip-code#col-city
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#zip-code-city]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/zip-code#col-county
    '@type': Column
    name: county
    belongsToTable: tables/zip-code
    sqlType: text
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: zip_code.county
    evidence: [references/database-schema#zip-code]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 41877
      nullCount: 88
      distinctCount: 2010
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: Abbeville County
      maxValue: Ziebach County
      frequentValue:
      - {'@type': ValueCount, storedValue: Los Angeles County, valueRowCount: 527}
      - {'@type': ValueCount, storedValue: Jefferson County, valueRowCount: 471}
      - {'@type': ValueCount, storedValue: Washington County, valueRowCount: 447}
      frequentValuesComplete: false
      foldedDistinctCount: 1975
      collationDistinctCount: 1973
      comparisonCollation: utf8mb4_0900_ai_ci
    claim:
    - '@id': tables/zip-code#col-county-description
      '@type': Claim
      statement: The county to which the ZIP pertains
      about: tables/zip-code#col-county
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#zip-code-county]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/zip-code#col-state
    '@type': Column
    name: state
    belongsToTable: tables/zip-code
    sqlType: text
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: zip_code.state
    evidence: [references/database-schema#zip-code]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 41877
      nullCount: 0
      distinctCount: 52
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: Alabama
      maxValue: Wyoming
      frequentValue:
      - {'@type': ValueCount, storedValue: Texas, valueRowCount: 2658}
      - {'@type': ValueCount, storedValue: California, valueRowCount: 2654}
      - {'@type': ValueCount, storedValue: Pennsylvania, valueRowCount: 2213}
      frequentValuesComplete: false
    claim:
    - '@id': tables/zip-code#col-state-description
      '@type': Claim
      statement: The name of the state to which the ZIP pertains
      about: tables/zip-code#col-state
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#zip-code-state]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/zip-code#col-short-state
    '@type': Column
    name: short_state
    belongsToTable: tables/zip-code
    sqlType: text
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: zip_code.short_state
    evidence: [references/database-schema#zip-code]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 41877
      nullCount: 0
      distinctCount: 52
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: AK
      maxValue: WY
      frequentValue:
      - {'@type': ValueCount, storedValue: TX, valueRowCount: 2658}
      - {'@type': ValueCount, storedValue: CA, valueRowCount: 2654}
      - {'@type': ValueCount, storedValue: PA, valueRowCount: 2213}
      frequentValuesComplete: false
    claim:
    - '@id': tables/zip-code#col-short-state-description
      '@type': Claim
      statement: The abbreviation of the state to which the ZIP pertains
      about: tables/zip-code#col-short-state
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#zip-code-short-state]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [zip_code]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 41877
claim:
- '@id': tables/zip-code#row-meaning
  '@type': Claim
  statement: A single row represents one ZIP code and its associated geographic attributes (type, city, county, state, and state abbreviation).
  about: tables/zip-code
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#zip-code, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/zip-code#table-description
  '@type': Claim
  statement: The table is a reference list of US ZIP codes, each with its type (Standard, PO Box, or Unique), the city, county, state, and state abbreviation to which it pertains. It appears to be a comprehensive directory of ZIP codes across the United States and its territories.
  about: tables/zip-code
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#zip-code, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `zip_code`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one ZIP code and its associated geographic attributes (type, city, county, state, and state abbreviation).
- **table description** (candidate, hypothesized, model-proposal): The table is a reference list of US ZIP codes, each with its type (Standard, PO Box, or Unique), the city, county, state, and state abbreviation to which it pertains. It appears to be a comprehensive directory of ZIP codes across the United States and its territories.

Each row is one [ZIP code](../concepts/zip-code.md) (candidate): A ZIP code and its associated geographic attributes: type, city, county, state, and state abbreviation.

Rows: 41877.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `zip_code` | int | PK | 0 | 41877 | 501 | 99950 |  | The ZIP code itself. A five-digit number identifying a US post office. (accepted, documented, verbatim) |
| `type` | text |  | 0 | 3 | PO Box | Unique | all 3 values: `Standard` (29973), `PO Box` (9438), `Unique` (2466) | The kind of ZIP code (accepted, documented, verbatim) <br> documented codes: `Standard` = the normal codes with which most people are familiar; `PO Box` = zip codes have post office boxes; `Unique` = zip codes that are assigned to individual organizations ([codes with quotes](../values/zip-code-col-type.md)) |
| `city` | text |  | 0 | 18729 | Aaronsburg | Zwolle | 3 most frequent of 18729 values, 1% of the non-NULL rows: `Washington` (300), `Houston` (199), `New York` (165) | The city to which the ZIP pertains (accepted, documented, verbatim) |
| `county` | text |  | 88 | 2010 | Abbeville County | Ziebach County | 3 most frequent of 2010 values, 3% of the non-NULL rows: `Los Angeles County` (527), `Jefferson County` (471), `Washington County` (447) | The county to which the ZIP pertains (accepted, documented, verbatim) |
| `state` | text |  | 0 | 52 | Alabama | Wyoming | 3 most frequent of 52 values, 17% of the non-NULL rows: `Texas` (2658), `California` (2654), `Pennsylvania` (2213) | The name of the state to which the ZIP pertains (accepted, documented, verbatim) |
| `short_state` | text |  | 0 | 52 | AK | WY | 3 most frequent of 52 values, 17% of the non-NULL rows: `TX` (2658), `CA` (2654), `PA` (2213) | The abbreviation of the state to which the ZIP pertains (accepted, documented, verbatim) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

Values that differ only in case or surrounding spaces: `county` has 2010 distinct values, 1975 when case and surrounding spaces are ignored; MySQL compares `county` under its collation utf8mb4_0900_ai_ci, in which `=`, `IN`, `GROUP BY` and `DISTINCT` treat its 2010 stored values as 1973 (case and accents ignored). Where the collation merges spellings, a filter or GROUP BY treats them as one value; everywhere else SQL compares the stored strings. That they mean the same is not documented.

## Relationships

- [member.zip → zip_code.zip_code](../mappings/member-zip-to-zip-code.md) (accepted, declared): *hometown ZIP code* (inverse *members*), the `zip_code` row is the ZIP code of the member's hometown ([ZIP code](../concepts/zip-code.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`member`](../tables/member.md) to [`major`](../tables/major.md); `member` rows per `zip_code` row that has any (`member.zip`: 1.0 on average).

## Values and rules

- Values: [Codes of zip_code.type](../values/zip-code-col-type.md)
