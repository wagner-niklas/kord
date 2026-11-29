---
type: table
title: Sales Team
description: SQLite table Sales Team with 3 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset/regional-sales/
'@id': tables/sales-team
'@type': Table
isPartOf: ./
page: tables/sales-team.md
generated: {'@id': activities/build-bird-train-subset-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://regional-sales/Sales Team
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/sales-team#col-salesteamid
    '@type': Column
    name: SalesTeamID
    belongsToTable: tables/sales-team
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: false
    datatype: xsd:integer
    label: Sales Team.SalesTeamID
    evidence: [references/database-schema#sales-team]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 28
      nullCount: 0
      distinctCount: 28
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 28
    claim:
    - '@id': tables/sales-team#col-salesteamid-description
      '@type': Claim
      statement: unique sales team id
      about: tables/sales-team#col-salesteamid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sales-team-salesteamid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/sales-team#col-sales-team
    '@type': Column
    name: Sales Team
    belongsToTable: tables/sales-team
    sqlType: TEXT
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: Sales Team.Sales Team
    evidence: [references/database-schema#sales-team]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 28
      nullCount: 0
      distinctCount: 28
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: Adam Hernandez
      maxValue: Todd Roberts
    claim:
    - '@id': tables/sales-team#col-sales-team-description
      '@type': Claim
      statement: sales team names
      about: tables/sales-team#col-sales-team
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sales-team-sales-team]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/sales-team#col-region
    '@type': Column
    name: Region
    belongsToTable: tables/sales-team
    sqlType: TEXT
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: Sales Team.Region
    evidence: [references/database-schema#sales-team]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 28
      nullCount: 0
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: Midwest
      maxValue: West
      frequentValue:
      - {'@type': ValueCount, storedValue: Midwest, valueRowCount: 8}
      - {'@type': ValueCount, storedValue: Northeast, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: West, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: South, valueRowCount: 6}
      frequentValuesComplete: true
    claim:
    - '@id': tables/sales-team#col-region-description
      '@type': Claim
      statement: the region where the state is located in
      about: tables/sales-team#col-region
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sales-team-region]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [SalesTeamID]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 28
claim:
- '@id': tables/sales-team#row-meaning
  '@type': Claim
  statement: A row represents a sales team identified by a unique ID, with a team name and the region where the team operates.
  about: tables/sales-team
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#sales-team, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/sales-team#table-description
  '@type': Claim
  statement: The table lists sales teams, each with a unique identifier, a team name, and the region they belong to. The region values are broad geographic areas such as Northeast, West, and South.
  about: tables/sales-team
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#sales-team, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `Sales Team`

- **row meaning** (candidate, hypothesized, model-proposal): A row represents a sales team identified by a unique ID, with a team name and the region where the team operates.
- **table description** (candidate, hypothesized, model-proposal): The table lists sales teams, each with a unique identifier, a team name, and the region they belong to. The region values are broad geographic areas such as Northeast, West, and South.

Each row is one [sales team](../concepts/sales-team.md) (candidate): A sales team is identified by a unique sales team ID and has a name and a region. Named by `Sales Team`.

Rows: 28.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `SalesTeamID` | INTEGER | PK | 0 | 28 | 1 | 28 |  | unique sales team id (accepted, documented, verbatim) |
| `Sales Team` | TEXT |  | 0 | 28 | Adam Hernandez | Todd Roberts |  | sales team names (accepted, documented, verbatim) <br> names concept [sales team](../concepts/sales-team.md): name of the sales team (candidate) |
| `Region` | TEXT |  | 0 | 4 | Midwest | West | all 4 values: `Midwest` (8), `Northeast` (7), `West` (7), `South` (6) | the region where the state is located in (accepted, documented, verbatim) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [Sales Orders._SalesTeamID → Sales Team.SalesTeamID](../mappings/sales-orders-salesteamid-to-sales-team.md) (accepted, declared): *sales team* (inverse *orders*), the `Sales Team` row is the sales team associated with the order ([sales team](../concepts/sales-team.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`Sales Orders`](../tables/sales-orders.md) to [`Customers`](../tables/customers.md), [`Products`](../tables/products.md), [`Store Locations`](../tables/store-locations.md); `Sales Orders` rows per `Sales Team` row that has any (`Sales Orders._SalesTeamID`: 285.4 on average).
