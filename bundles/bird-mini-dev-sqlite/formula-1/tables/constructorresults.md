---
type: table
title: constructorResults
description: SQLite table constructorResults with 5 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-sqlite/formula-1/
'@id': tables/constructorresults
'@type': Table
isPartOf: ./
page: tables/constructorresults.md
generated: {'@id': activities/build-bird-mini-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://formula-1/constructorResults
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/constructorresults#col-constructorresultsid
    '@type': Column
    name: constructorResultsId
    belongsToTable: tables/constructorresults
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: false
    datatype: xsd:integer
    label: constructorResults.constructorResultsId
    evidence: [references/database-schema#constructorresults]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 11082
      nullCount: 0
      distinctCount: 11082
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 15579
    claim:
    - '@id': tables/constructorresults#col-constructorresultsid-description
      '@type': Claim
      statement: A unique identifier for each constructor result row.
      about: tables/constructorresults#col-constructorresultsid
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#constructorresults, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/constructorresults#col-raceid
    '@type': Column
    name: raceId
    belongsToTable: tables/constructorresults
    sqlType: INTEGER
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: constructorResults.raceId
    evidence: [references/database-schema#constructorresults]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 11082
      nullCount: 0
      distinctCount: 907
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 982
    claim:
    - '@id': tables/constructorresults#col-raceid-description
      '@type': Claim
      statement: The identifier of the race to which this constructor result belongs.
      about: tables/constructorresults#col-raceid
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#constructorresults, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/constructorresults#col-constructorid
    '@type': Column
    name: constructorId
    belongsToTable: tables/constructorresults
    sqlType: INTEGER
    position: 3
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: constructorResults.constructorId
    evidence: [references/database-schema#constructorresults]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 11082
      nullCount: 0
      distinctCount: 172
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 210
    claim:
    - '@id': tables/constructorresults#col-constructorid-description
      '@type': Claim
      statement: The identifier of the constructor (team) that achieved this result.
      about: tables/constructorresults#col-constructorid
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#constructorresults, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/constructorresults#col-points
    '@type': Column
    name: points
    belongsToTable: tables/constructorresults
    sqlType: REAL
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: constructorResults.points
    evidence: [references/database-schema#constructorresults]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 11082
      nullCount: 0
      distinctCount: 45
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '66.0', '@type': 'xsd:decimal'}
      frequentValue:
      - {'@type': ValueCount, storedValue: {'@value': '0.0', '@type': 'xsd:decimal'}, valueRowCount: 6458}
      - {'@type': ValueCount, storedValue: {'@value': '1.0', '@type': 'xsd:decimal'}, valueRowCount: 588}
      - {'@type': ValueCount, storedValue: {'@value': '2.0', '@type': 'xsd:decimal'}, valueRowCount: 563}
      - {'@type': ValueCount, storedValue: {'@value': '4.0', '@type': 'xsd:decimal'}, valueRowCount: 529}
      - {'@type': ValueCount, storedValue: {'@value': '3.0', '@type': 'xsd:decimal'}, valueRowCount: 528}
      - {'@type': ValueCount, storedValue: {'@value': '6.0', '@type': 'xsd:decimal'}, valueRowCount: 507}
      - {'@type': ValueCount, storedValue: {'@value': '9.0', '@type': 'xsd:decimal'}, valueRowCount: 370}
      - {'@type': ValueCount, storedValue: {'@value': '10.0', '@type': 'xsd:decimal'}, valueRowCount: 271}
      - {'@type': ValueCount, storedValue: {'@value': '8.0', '@type': 'xsd:decimal'}, valueRowCount: 163}
      - {'@type': ValueCount, storedValue: {'@value': '5.0', '@type': 'xsd:decimal'}, valueRowCount: 138}
      frequentValuesComplete: false
    claim:
    - '@id': tables/constructorresults#col-points-description
      '@type': Claim
      statement: The number of points awarded to the constructor for this race.
      about: tables/constructorresults#col-points
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#constructorresults, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/constructorresults#col-points-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Points are awarded per race and constructor, so summing them across races gives the total points for a constructor.'
      about: tables/constructorresults#col-points
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#constructorresults, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/constructorresults#col-status
    '@type': Column
    name: status
    belongsToTable: tables/constructorresults
    sqlType: TEXT
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: constructorResults.status
    evidence: [references/database-schema#constructorresults]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 11082
      nullCount: 11065
      distinctCount: 1
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: D
      maxValue: D
      frequentValue:
      - {'@type': ValueCount, storedValue: D, valueRowCount: 17}
      frequentValuesComplete: true
    claim:
    - '@id': tables/constructorresults#col-status-description
      '@type': Claim
      statement: A status value associated with the result.
      about: tables/constructorresults#col-status
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#constructorresults, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [constructorResultsId]
foreignKey: [mappings/constructorresults-constructorid-to-constructors, mappings/constructorresults-raceid-to-races]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 11082
claim:
- '@id': tables/constructorresults#row-meaning
  '@type': Claim
  statement: A row represents the points awarded to a particular constructor for a particular race.
  about: tables/constructorresults
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#constructorresults, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/constructorresults#table-description
  '@type': Claim
  statement: This table stores the results of constructors (teams) in individual races, including the points they earned. Each row links a race and a constructor via foreign keys, and records the points and an optional status.
  about: tables/constructorresults
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#constructorresults, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/constructorresults#gap-1
  '@type': KnowledgeGap
  label: Units of points columns
  description: Which unit or scale do the points columns use?
  scope: scopes/snapshot-v1
  about: [tables/constructorresults#col-points, tables/constructorstandings#col-points, tables/driverstandings#col-points, tables/results#col-points]
- '@id': tables/constructorresults#gap-2
  '@type': KnowledgeGap
  label: Meaning of constructorResults.status
  description: What does the value 'D' in constructorResults.status mean?
  scope: scopes/snapshot-v1
  about: [tables/constructorresults#col-status]
---

# Table `constructorResults`

- **row meaning** (candidate, hypothesized, model-proposal): A row represents the points awarded to a particular constructor for a particular race.
- **table description** (candidate, hypothesized, model-proposal): This table stores the results of constructors (teams) in individual races, including the points they earned. Each row links a race and a constructor via foreign keys, and records the points and an optional status.

Each row is one [constructor race result](../concepts/constructor-race-result.md) (candidate): A constructor race result is the points awarded to a constructor for a race, with an optional status.

Rows: 11082.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `constructorResultsId` | INTEGER | PK | 0 | 11082 | 1 | 15579 |  | A unique identifier for each constructor result row. (candidate, hypothesized, model-proposal) |
| `raceId` | INTEGER | FK | 0 | 907 | 1 | 982 |  | The identifier of the race to which this constructor result belongs. (candidate, hypothesized, model-proposal) <br> refers to concept [race](../concepts/race.md): race for which the constructor result is recorded (candidate); a race is named by `races.name` |
| `constructorId` | INTEGER | FK | 0 | 172 | 1 | 210 |  | The identifier of the constructor (team) that achieved this result. (candidate, hypothesized, model-proposal) <br> refers to concept [constructor](../concepts/constructor.md): constructor that achieved the result (candidate); a constructor is named by `constructors.name` |
| `points` | REAL |  | 0 | 45 | 0.0 | 66.0 | 10 most frequent of 45 values, 91% of the non-NULL rows: `0.0` (6458), `1.0` (588), `2.0` (563), `4.0` (529), `3.0` (528), `6.0` (507), `9.0` (370), `10.0` (271), `8.0` (163), `5.0` (138) | The number of points awarded to the constructor for this race. (candidate, hypothesized, model-proposal) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Points are awarded per race and constructor, so summing them across races gives the total points for a constructor. (candidate, hypothesized, model-proposal, data check not-possible) <br> measurement of concept [points](../concepts/points.md): points awarded to the constructor for the race (candidate) |
| `status` | TEXT |  | 11065 | 1 | D | D | the only value: `D` (17) | A status value associated with the result. (candidate, hypothesized, model-proposal) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [constructorResults.constructorId → constructors.constructorId](../mappings/constructorresults-constructorid-to-constructors.md) (accepted, declared): *constructor* (inverse *constructor results*), the `constructors` row is the constructor that achieved the result ([constructor](../concepts/constructor.md))
- [constructorResults.raceId → races.raceId](../mappings/constructorresults-raceid-to-races.md) (accepted, declared): *race* (inverse *constructor results*), the `races` row is the race for which the constructor result is recorded ([race](../concepts/race.md))

## Open questions

Raised by the builder model; the documentation does not answer them.

- Which unit or scale do the points columns use? Affects: constructorResults.points, constructorStandings.points, driverStandings.points, results.points.
- What does the value 'D' in constructorResults.status mean? Affects: constructorResults.status.
