---
type: table
title: client
description: SQLite table client with 4 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/financial/
'@id': tables/client
'@type': Table
isPartOf: ./
page: tables/client.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://financial/client
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/client#col-client-id
    '@type': Column
    name: client_id
    belongsToTable: tables/client
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: client.client_id
    evidence: [references/database-schema#client]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5369
      nullCount: 0
      distinctCount: 5369
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 13998
    claim:
    - '@id': tables/client#col-client-id-description
      '@type': Claim
      statement: the unique number
      about: tables/client#col-client-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#client-client-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/client#col-gender
    '@type': Column
    name: gender
    belongsToTable: tables/client
    sqlType: TEXT
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: client.gender
    evidence: [references/database-schema#client]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5369
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: F
      maxValue: M
      frequentValue:
      - {'@type': ValueCount, storedValue: M, valueRowCount: 2724}
      - {'@type': ValueCount, storedValue: F, valueRowCount: 2645}
      frequentValuesComplete: true
    claim:
    - '@id': tables/client#col-gender-description
      '@type': Claim
      statement: The gender of the client, with values 'F' for female and 'M' for male.
      about: tables/client#col-gender
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#client-gender]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: "F：female \nM：male"
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/client#col-birth-date
    '@type': Column
    name: birth_date
    belongsToTable: tables/client
    sqlType: DATE
    position: 3
    required: true
    declaredNotNull: true
    datatype: xsd:date
    label: client.birth_date
    evidence: [references/database-schema#client]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5369
      nullCount: 0
      distinctCount: 4738
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '1911-08-20'
      maxValue: '1987-09-27'
      description: Stored as text in the date format YYYY-MM-DD; in the first 1000 non-NULL values.
    claim:
    - '@id': tables/client#col-birth-date-description
      '@type': Claim
      statement: The date of birth of the client.
      about: tables/client#col-birth-date
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#client, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/client#col-district-id
    '@type': Column
    name: district_id
    belongsToTable: tables/client
    sqlType: INTEGER
    position: 4
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: client.district_id
    evidence: [references/database-schema#client]
    semanticRole: reference
    altLabel: location of branch
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5369
      nullCount: 0
      distinctCount: 77
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 77
    claim:
    - '@id': tables/client#col-district-id-description
      '@type': Claim
      statement: The location of the branch associated with the client, referencing the district table.
      about: tables/client#col-district-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#client-district-id]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: location of branch
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [client_id]
foreignKey: [mappings/client-district-id-to-district]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 5369
claim:
- '@id': tables/client#row-meaning
  '@type': Claim
  statement: A single row represents one client of the financial institution, identified by a unique client ID and characterized by gender, birth date, and the district where the client is located.
  about: tables/client
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#client, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/client#table-description
  '@type': Claim
  statement: The client table stores basic demographic and geographic information about each client. Each client is uniquely identified by client_id, and the table records the client's gender, birth date, and the district associated with the client. The district_id column links each client to a district in the district table.
  about: tables/client
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#client, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `client`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one client of the financial institution, identified by a unique client ID and characterized by gender, birth date, and the district where the client is located.
- **table description** (candidate, hypothesized, model-proposal): The client table stores basic demographic and geographic information about each client. Each client is uniquely identified by client_id, and the table records the client's gender, birth date, and the district associated with the client. The district_id column links each client to a district in the district table.

Each row is one [client](../concepts/client.md) (candidate): A client of the financial institution, identified by client_id, with gender, birth date, and district.

Rows: 5369.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `client_id` | INTEGER | PK | 0 | 5369 | 1 | 13998 |  | the unique number (accepted, documented, verbatim) |
| `gender` | TEXT |  | 0 | 2 | F | M | all 2 values: `M` (2724), `F` (2645) | The gender of the client, with values 'F' for female and 'M' for male. (candidate, documented, model-extraction, data check not-possible) Quote: “F：female  M：male” <br> documented codes: `F` = female; `M` = male ([codes with quotes](../values/client-col-gender.md)) |
| `birth_date` | DATE |  | 0 | 4738 | 1911-08-20 | 1987-09-27 |  | The date of birth of the client. (candidate, hypothesized, model-proposal) |
| `district_id` | INTEGER | FK | 0 | 77 | 1 | 77 |  | The location of the branch associated with the client, referencing the district table. (candidate, documented, model-extraction, data check not-possible) Quote: “location of branch” <br> refers to concept [district](../concepts/district.md): district where the client is located (candidate) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `birth_date`: Stored as text in the date format YYYY-MM-DD; in the first 1000 non-NULL values.

Documented alternative names: `district_id`: location of branch

## Relationships

- [client.district_id → district.district_id](../mappings/client-district-id-to-district.md) (accepted, declared): *district* (inverse *clients*), the `district` row is the district where the client is located ([district](../concepts/district.md))
- [disp.client_id → client.client_id](../mappings/disp-client-id-to-client.md) (accepted, declared): *client* (inverse *dispositions*), the `client` row is the client who holds the disposition ([client](../concepts/client.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`disp`](../tables/disp.md) to [`account`](../tables/account.md); `disp` rows per `client` row that has any (`disp.client_id`: 1.0 on average).

## Values and rules

- Values: [Codes of client.gender](../values/client-col-gender.md)
