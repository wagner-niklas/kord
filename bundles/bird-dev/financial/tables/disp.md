---
type: table
title: disp
description: SQLite table disp with 4 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/financial/
'@id': tables/disp
'@type': Table
isPartOf: ./
page: tables/disp.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://financial/disp
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/disp#col-disp-id
    '@type': Column
    name: disp_id
    belongsToTable: tables/disp
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: disp.disp_id
    evidence: [references/database-schema#disp]
    primaryKeyPosition: 1
    semanticRole: identifier
    altLabel: disposition id
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5369
      nullCount: 0
      distinctCount: 5369
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 13690
    claim:
    - '@id': tables/disp#col-disp-id-description
      '@type': Claim
      statement: unique number of identifying this row of record
      about: tables/disp#col-disp-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#disp-disp-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/disp#col-client-id
    '@type': Column
    name: client_id
    belongsToTable: tables/disp
    sqlType: INTEGER
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: disp.client_id
    evidence: [references/database-schema#disp]
    semanticRole: reference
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
    - '@id': tables/disp#col-client-id-description
      '@type': Claim
      statement: id number of client
      about: tables/disp#col-client-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#disp-client-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/disp#col-account-id
    '@type': Column
    name: account_id
    belongsToTable: tables/disp
    sqlType: INTEGER
    position: 3
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: disp.account_id
    evidence: [references/database-schema#disp]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5369
      nullCount: 0
      distinctCount: 4500
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 11382
    claim:
    - '@id': tables/disp#col-account-id-description
      '@type': Claim
      statement: id number of account
      about: tables/disp#col-account-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#disp-account-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/disp#col-type
    '@type': Column
    name: type
    belongsToTable: tables/disp
    sqlType: TEXT
    position: 4
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: disp.type
    evidence: [references/database-schema#disp]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5369
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: DISPONENT
      maxValue: OWNER
      frequentValue:
      - {'@type': ValueCount, storedValue: OWNER, valueRowCount: 4500}
      - {'@type': ValueCount, storedValue: DISPONENT, valueRowCount: 869}
      frequentValuesComplete: true
    claim:
    - '@id': tables/disp#col-type-description
      '@type': Claim
      statement: type of disposition
      about: tables/disp#col-type
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#disp-type]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [disp_id]
foreignKey: [mappings/disp-account-id-to-account, mappings/disp-client-id-to-client]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 5369
claim:
- '@id': tables/disp#row-meaning
  '@type': Claim
  statement: A row represents a disposition, i.e., a relationship between a client and an account, indicating the client's role (owner or disponent) for that account.
  about: tables/disp
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#disp, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/disp#table-description
  '@type': Claim
  statement: The table links clients to accounts and records the type of disposition each client has for an account. Each account appears to have one owner and possibly additional disponents, as suggested by the sample rows and the frequent values. The table is a junction table between client and account.
  about: tables/disp
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#disp, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `disp`

- **row meaning** (candidate, hypothesized, model-proposal): A row represents a disposition, i.e., a relationship between a client and an account, indicating the client's role (owner or disponent) for that account.
- **table description** (candidate, hypothesized, model-proposal): The table links clients to accounts and records the type of disposition each client has for an account. Each account appears to have one owner and possibly additional disponents, as suggested by the sample rows and the frequent values. The table is a junction table between client and account.

Each row is one [disposition](../concepts/disposition.md) (candidate): A relationship between a client and an account, indicating the client's role (owner or disponent) for that account.

Rows: 5369.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `disp_id` | INTEGER | PK | 0 | 5369 | 1 | 13690 |  | unique number of identifying this row of record (accepted, documented, verbatim) |
| `client_id` | INTEGER | FK | 0 | 5369 | 1 | 13998 |  | id number of client (accepted, documented, verbatim) <br> refers to concept [client](../concepts/client.md): client who holds the disposition (candidate) |
| `account_id` | INTEGER | FK | 0 | 4500 | 1 | 11382 |  | id number of account (accepted, documented, verbatim) <br> refers to concept [account](../concepts/account.md): account that the disposition links to a client (candidate) |
| `type` | TEXT |  | 0 | 2 | DISPONENT | OWNER | all 2 values: `OWNER` (4500), `DISPONENT` (869) | type of disposition (accepted, documented, verbatim) <br> documented codes: `OWNER`; `USER` (candidate); `DISPONENT` ([codes with quotes](../values/disp-col-type.md)) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

Documented alternative names: `disp_id`: disposition id

## Relationships

- [card.disp_id → disp.disp_id](../mappings/card-disp-id-to-disp.md) (accepted, declared): *disposition* (inverse *credit cards*), the `disp` row is the disposition to which the credit card is issued ([disposition](../concepts/disposition.md))
- [disp.account_id → account.account_id](../mappings/disp-account-id-to-account.md) (accepted, declared): *account* (inverse *dispositions*), the `account` row is the account that the disposition links to a client ([account](../concepts/account.md))
- [disp.client_id → client.client_id](../mappings/disp-client-id-to-client.md) (accepted, declared): *client* (inverse *dispositions*), the `client` row is the client who holds the disposition ([client](../concepts/client.md))

## Values and rules

- Values: [Codes of disp.type](../values/disp-col-type.md)
