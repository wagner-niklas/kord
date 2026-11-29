---
type: table
title: constructorStandings
description: SQLite table constructorStandings with 7 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-sqlite/formula-1/
'@id': tables/constructorstandings
'@type': Table
isPartOf: ./
page: tables/constructorstandings.md
generated: {'@id': activities/build-bird-mini-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://formula-1/constructorStandings
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/constructorstandings#col-constructorstandingsid
    '@type': Column
    name: constructorStandingsId
    belongsToTable: tables/constructorstandings
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: false
    datatype: xsd:integer
    label: constructorStandings.constructorStandingsId
    evidence: [references/database-schema#constructorstandings]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 11836
      nullCount: 0
      distinctCount: 11836
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 26872
    claim:
    - '@id': tables/constructorstandings#col-constructorstandingsid-description
      '@type': Claim
      statement: unique identification of the constructor standing records
      about: tables/constructorstandings#col-constructorstandingsid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#constructorstandings-constructorstandingsid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/constructorstandings#col-raceid
    '@type': Column
    name: raceId
    belongsToTable: tables/constructorstandings
    sqlType: INTEGER
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: constructorStandings.raceId
    evidence: [references/database-schema#constructorstandings]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 11836
      nullCount: 0
      distinctCount: 906
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 982
    claim:
    - '@id': tables/constructorstandings#col-raceid-description
      '@type': Claim
      statement: id number identifying which races
      about: tables/constructorstandings#col-raceid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#constructorstandings-raceid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/constructorstandings#col-constructorid
    '@type': Column
    name: constructorId
    belongsToTable: tables/constructorstandings
    sqlType: INTEGER
    position: 3
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: constructorStandings.constructorId
    evidence: [references/database-schema#constructorstandings]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 11836
      nullCount: 0
      distinctCount: 156
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 210
    claim:
    - '@id': tables/constructorstandings#col-constructorid-description
      '@type': Claim
      statement: id number identifying which id
      about: tables/constructorstandings#col-constructorid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#constructorstandings-constructorid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The description ''id number identifying which id'' is nonsensical and does not match the passage, which only states ''id number identifying which id'' verbatim; the passage itself is uninformative but the record reproduces it, so the issue is that the description is not a meaningful description of the constructorId column.'}
  - '@id': tables/constructorstandings#col-points
    '@type': Column
    name: points
    belongsToTable: tables/constructorstandings
    sqlType: REAL
    position: 4
    required: true
    declaredNotNull: true
    datatype: xsd:double
    label: constructorStandings.points
    evidence: [references/database-schema#constructorstandings]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 11836
      nullCount: 0
      distinctCount: 436
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '765.0', '@type': 'xsd:decimal'}
      frequentValue:
      - {'@type': ValueCount, storedValue: {'@value': '0.0', '@type': 'xsd:decimal'}, valueRowCount: 3800}
      - {'@type': ValueCount, storedValue: {'@value': '1.0', '@type': 'xsd:decimal'}, valueRowCount: 600}
      - {'@type': ValueCount, storedValue: {'@value': '3.0', '@type': 'xsd:decimal'}, valueRowCount: 438}
      - {'@type': ValueCount, storedValue: {'@value': '2.0', '@type': 'xsd:decimal'}, valueRowCount: 424}
      - {'@type': ValueCount, storedValue: {'@value': '6.0', '@type': 'xsd:decimal'}, valueRowCount: 380}
      - {'@type': ValueCount, storedValue: {'@value': '4.0', '@type': 'xsd:decimal'}, valueRowCount: 359}
      - {'@type': ValueCount, storedValue: {'@value': '5.0', '@type': 'xsd:decimal'}, valueRowCount: 284}
      - {'@type': ValueCount, storedValue: {'@value': '8.0', '@type': 'xsd:decimal'}, valueRowCount: 259}
      - {'@type': ValueCount, storedValue: {'@value': '10.0', '@type': 'xsd:decimal'}, valueRowCount: 243}
      - {'@type': ValueCount, storedValue: {'@value': '9.0', '@type': 'xsd:decimal'}, valueRowCount: 223}
      frequentValuesComplete: false
    claim:
    - '@id': tables/constructorstandings#col-points-description
      '@type': Claim
      statement: how many points acquired in each race
      about: tables/constructorstandings#col-points
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#constructorstandings-points]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/constructorstandings#col-points-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Points are a quantity acquired per race and can be summed across races for a constructor.'
      about: tables/constructorstandings#col-points
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#constructorstandings, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/constructorstandings#col-position
    '@type': Column
    name: position
    belongsToTable: tables/constructorstandings
    sqlType: INTEGER
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: constructorStandings.position
    evidence: [references/database-schema#constructorstandings]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 11836
      nullCount: 0
      distinctCount: 22
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 22
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 906}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 906}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 906}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 905}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 905}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 905}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 901}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 889}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 875}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 839}
      frequentValuesComplete: false
    claim:
    - '@id': tables/constructorstandings#col-position-description
      '@type': Claim
      statement: position or track of circuits
      about: tables/constructorstandings#col-position
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#constructorstandings-position]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The description ''position or track of circuits'' is nonsensical for a standings position column; the stored values are integers 1-22 representing race positions, not circuit tracks.'}
    - '@id': tables/constructorstandings#col-position-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity; a rank within `raceId`. Position is a rank within each race and summing it is not meaningful.'
      about: tables/constructorstandings#col-position
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#constructorstandings, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: passed
      profile:
        '@type': Profile
        snapshot: references/database-snapshot
        sampled: false
        populationSize: 11836
        validValueCount: 11836
        invalidValueCount: 0
        sqlQuery: WITH r AS (SELECT "position" AS v, COUNT(*) OVER (PARTITION BY "raceId", "position") AS c FROM "constructorStandings" WHERE "position" IS NOT NULL) SELECT COUNT(*), COALESCE(SUM(CASE WHEN c = 1 AND v >= 1 AND v = CAST(v AS INTEGER) THEN 1 ELSE 0 END), 0) FROM r
        description: Rows whose `position` is a whole number from 1 that no other row of the same `raceId` holds.
      aggregation: non-additive
      rankWithin: [tables/constructorstandings#col-raceid]
      assessment: {'@type': Assessment, supportState: unknown, rationale: 'The data fit it (Rows whose `position` is a whole number from 1 that no other row of the same `raceId` holds), which supports but does not establish how the value aggregates.'}
  - '@id': tables/constructorstandings#col-positiontext
    '@type': Column
    name: positionText
    belongsToTable: tables/constructorstandings
    sqlType: TEXT
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: constructorStandings.positionText
    evidence: [references/database-schema#constructorstandings]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 11836
      nullCount: 0
      distinctCount: 23
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '1'
      maxValue: E
      description: 'Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
      frequentValue:
      - {'@type': ValueCount, storedValue: '1', valueRowCount: 906}
      - {'@type': ValueCount, storedValue: '2', valueRowCount: 906}
      - {'@type': ValueCount, storedValue: '3', valueRowCount: 906}
      - {'@type': ValueCount, storedValue: '4', valueRowCount: 905}
      - {'@type': ValueCount, storedValue: '5', valueRowCount: 905}
      - {'@type': ValueCount, storedValue: '6', valueRowCount: 905}
      - {'@type': ValueCount, storedValue: '7', valueRowCount: 901}
      - {'@type': ValueCount, storedValue: '8', valueRowCount: 889}
      - {'@type': ValueCount, storedValue: '9', valueRowCount: 875}
      - {'@type': ValueCount, storedValue: '10', valueRowCount: 839}
      frequentValuesComplete: false
    claim:
    - '@id': tables/constructorstandings#col-positiontext-description
      '@type': Claim
      statement: The position of the constructor in the standings, stored as text, which appears to mirror the numeric position column.
      about: tables/constructorstandings#col-positiontext
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#constructorstandings-positiontext]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: same with position, not quite useful
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/constructorstandings#col-wins
    '@type': Column
    name: wins
    belongsToTable: tables/constructorstandings
    sqlType: INTEGER
    position: 7
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: constructorStandings.wins
    evidence: [references/database-schema#constructorstandings]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 11836
      nullCount: 0
      distinctCount: 20
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 19
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 9272}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 1019}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 484}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 330}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 207}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 153}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 123}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 82}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 56}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 32}
      frequentValuesComplete: false
    claim:
    - '@id': tables/constructorstandings#col-wins-description
      '@type': Claim
      statement: The number of race wins accumulated by the constructor up to or at that race.
      about: tables/constructorstandings#col-wins
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#constructorstandings, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/constructorstandings#col-wins-aggregation
      '@type': Claim
      statement: 'Aggregation: semi-additive over `raceId` per `constructorId`; a running total: each row holds the value at one `raceId`, so a SUM over several `raceId` values adds the same entity more than once; which `raceId` a question means is not stated here. Wins is a cumulative count of race wins up to each race for a constructor, so summing over races double counts.'
      about: tables/constructorstandings#col-wins
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#constructorstandings, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: passed
      profile:
        '@type': Profile
        snapshot: references/database-snapshot
        sampled: false
        populationSize: 11680
        validValueCount: 11470
        invalidValueCount: 210
        sqlQuery: WITH s AS (SELECT "wins" AS v, LAG("wins") OVER (PARTITION BY "constructorId" ORDER BY "raceId", "constructorStandingsId") AS prev FROM "constructorStandings" WHERE "wins" IS NOT NULL AND "raceId" IS NOT NULL) SELECT COUNT(prev), COALESCE(SUM(CASE WHEN v >= prev THEN 1 ELSE 0 END), 0) FROM s
        description: Consecutive pairs along `raceId` within each `constructorId` (rows of one `raceId` in `constructorStandingsId` order) in which `wins` does not decrease.
      aggregation: semi-additive
      aggregatedOver: tables/constructorstandings#col-raceid
      aggregatedPer: [tables/constructorstandings#col-constructorid]
      cumulative: true
      assessment: {'@type': Assessment, supportState: unknown, rationale: 'The data fit it (Consecutive pairs along `raceId` within each `constructorId` (rows of one `raceId` in `constructorStandingsId` order) in which `wins` does not decrease), which supports but does not establish how the value aggregates.'}
  primaryKey: [constructorStandingsId]
foreignKey: [mappings/constructorstandings-constructorid-to-constructors, mappings/constructorstandings-raceid-to-races]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 11836
claim:
- '@id': tables/constructorstandings#row-meaning
  '@type': Claim
  statement: A single row records the cumulative or race-specific standing of one constructor in one race, including its points, position, and number of wins.
  about: tables/constructorstandings
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#constructorstandings, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/constructorstandings#table-description
  '@type': Claim
  statement: This table stores standings for constructors (teams) across races, with one row per constructor per race. It links to the races and constructors tables via foreign keys and provides points, position, and wins for each constructor at each race.
  about: tables/constructorstandings
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#constructorstandings, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/constructorstandings#gap-3
  '@type': KnowledgeGap
  label: Meaning of wins columns
  description: What do the wins columns count?
  scope: scopes/snapshot-v1
  about: [tables/constructorstandings#col-wins, tables/driverstandings#col-wins]
---

# Table `constructorStandings`

- **row meaning** (candidate, hypothesized, model-proposal): A single row records the cumulative or race-specific standing of one constructor in one race, including its points, position, and number of wins.
- **table description** (candidate, hypothesized, model-proposal): This table stores standings for constructors (teams) across races, with one row per constructor per race. It links to the races and constructors tables via foreign keys and provides points, position, and wins for each constructor at each race.

Each row is one [constructor standing](../concepts/constructor-standing.md) (candidate): A constructor standing is the cumulative or race-specific standing of a constructor in a race, including points, position, and wins.

Rows: 11836.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `constructorStandingsId` | INTEGER | PK | 0 | 11836 | 1 | 26872 |  | unique identification of the constructor standing records (accepted, documented, verbatim) |
| `raceId` | INTEGER | FK | 0 | 906 | 1 | 982 |  | id number identifying which races (accepted, documented, verbatim) <br> refers to concept [race](../concepts/race.md): race for which the constructor standing is recorded (candidate); a race is named by `races.name` |
| `constructorId` | INTEGER | FK | 0 | 156 | 1 | 210 |  | id number identifying which id (accepted, documented, verbatim) Note: Critic: The description 'id number identifying which id' is nonsensical and does not match the passage, which only states 'id number identifying which id' verbatim; the passage itself is uninformative but the record reproduces it, so the issue is that the description is not a meaningful description of the constructorId column. <br> refers to concept [constructor](../concepts/constructor.md): constructor whose standing is recorded (candidate); a constructor is named by `constructors.name` |
| `points` | REAL |  | 0 | 436 | 0.0 | 765.0 | 10 most frequent of 436 values, 59% of the non-NULL rows: `0.0` (3800), `1.0` (600), `3.0` (438), `2.0` (424), `6.0` (380), `4.0` (359), `5.0` (284), `8.0` (259), `10.0` (243), `9.0` (223) | how many points acquired in each race (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Points are a quantity acquired per race and can be summed across races for a constructor. (candidate, hypothesized, model-proposal, data check not-possible) <br> measurement of concept [points](../concepts/points.md): points accumulated by the constructor in the standings (candidate) |
| `position` | INTEGER |  | 0 | 22 | 1 | 22 | 10 most frequent of 22 values, 75% of the non-NULL rows: `1` (906), `2` (906), `3` (906), `4` (905), `5` (905), `6` (905), `7` (901), `8` (889), `9` (875), `10` (839) | position or track of circuits (accepted, documented, verbatim) Note: Critic: The description 'position or track of circuits' is nonsensical for a standings position column; the stored values are integers 1-22 representing race positions, not circuit tracks. <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity; a rank within `raceId`. Position is a rank within each race and summing it is not meaningful. (candidate, hypothesized, model-proposal, data fit: 11836 of 11836 hold (Rows whose `position` is a whole number from 1 that no other row of the same `raceId` holds); a fit, not a proof of how it aggregates) Note: The data fit it (Rows whose `position` is a whole number from 1 that no other row of the same `raceId` holds), which supports but does not establish how the value aggregates. <br> measurement of concept [finishing position](../concepts/finishing-position.md): position of the constructor in the standings (candidate) |
| `positionText` | TEXT |  | 0 | 23 | 1 (as text) | E (as text) | 10 most frequent of 23 values, 75% of the non-NULL rows: `1` (906), `2` (906), `3` (906), `4` (905), `5` (905), `6` (905), `7` (901), `8` (889), `9` (875), `10` (839) | The position of the constructor in the standings, stored as text, which appears to mirror the numeric position column. (candidate, documented, model-extraction, data check not-possible) Quote: “same with position, not quite useful” |
| `wins` | INTEGER |  | 0 | 20 | 0 | 19 | 10 most frequent of 20 values, 99% of the non-NULL rows: `0` (9272), `1` (1019), `2` (484), `3` (330), `4` (207), `5` (153), `6` (123), `7` (82), `8` (56), `9` (32) | The number of race wins accumulated by the constructor up to or at that race. (candidate, hypothesized, model-proposal) <br> Aggregation: semi-additive over `raceId` per `constructorId`; a running total: each row holds the value at one `raceId`, so a SUM over several `raceId` values adds the same entity more than once; which `raceId` a question means is not stated here. Wins is a cumulative count of race wins up to each race for a constructor, so summing over races double counts. (candidate, hypothesized, model-proposal, data fit: 11470 of 11680 hold (Consecutive pairs along `raceId` within each `constructorId` (rows of one `raceId` in `constructorStandingsId` order) in which `wins` does not decrease); a fit, not a proof of how it aggregates) Note: The data fit it (Consecutive pairs along `raceId` within each `constructorId` (rows of one `raceId` in `constructorStandingsId` order) in which `wins` does not decrease), which supports but does not establish how the value aggregates. <br> measurement of concept [wins](../concepts/wins.md): wins accumulated by the constructor (candidate) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `positionText`: Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).

## Relationships

- [constructorStandings.constructorId → constructors.constructorId](../mappings/constructorstandings-constructorid-to-constructors.md) (accepted, declared): *constructor* (inverse *constructor standings*), the `constructors` row is the constructor whose standing is recorded ([constructor](../concepts/constructor.md))
- [constructorStandings.raceId → races.raceId](../mappings/constructorstandings-raceid-to-races.md) (accepted, declared): *race* (inverse *constructor standings*), the `races` row is the race for which the constructor standing is recorded ([race](../concepts/race.md))

## Open questions

Raised by the builder model; the documentation does not answer them.

- What do the wins columns count? Affects: constructorStandings.wins, driverStandings.wins.
