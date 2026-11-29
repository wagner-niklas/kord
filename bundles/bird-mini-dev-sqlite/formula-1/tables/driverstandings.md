---
type: table
title: driverStandings
description: SQLite table driverStandings with 7 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-sqlite/formula-1/
'@id': tables/driverstandings
'@type': Table
isPartOf: ./
page: tables/driverstandings.md
generated: {'@id': activities/build-bird-mini-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://formula-1/driverStandings
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/driverstandings#col-driverstandingsid
    '@type': Column
    name: driverStandingsId
    belongsToTable: tables/driverstandings
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: false
    datatype: xsd:integer
    label: driverStandings.driverStandingsId
    evidence: [references/database-schema#driverstandings]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 31578
      nullCount: 0
      distinctCount: 31578
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 68460
    claim:
    - '@id': tables/driverstandings#col-driverstandingsid-description
      '@type': Claim
      statement: the unique identification number identifying driver standing records
      about: tables/driverstandings#col-driverstandingsid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#driverstandings-driverstandingsid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/driverstandings#col-raceid
    '@type': Column
    name: raceId
    belongsToTable: tables/driverstandings
    sqlType: INTEGER
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: driverStandings.raceId
    evidence: [references/database-schema#driverstandings]
    semanticRole: reference
    altLabel: constructor Reference name
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 31578
      nullCount: 0
      distinctCount: 970
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 982
    claim:
    - '@id': tables/driverstandings#col-raceid-description
      '@type': Claim
      statement: id number identifying which races
      about: tables/driverstandings#col-raceid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#driverstandings-raceid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The passage''s expanded name is ''constructor Reference name'', which is wrong for the raceId column; the record reproduces this incorrect expanded name, contradicting the column''s actual meaning.'}
  - '@id': tables/driverstandings#col-driverid
    '@type': Column
    name: driverId
    belongsToTable: tables/driverstandings
    sqlType: INTEGER
    position: 3
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: driverStandings.driverId
    evidence: [references/database-schema#driverstandings]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 31578
      nullCount: 0
      distinctCount: 833
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 841
    claim:
    - '@id': tables/driverstandings#col-driverid-description
      '@type': Claim
      statement: id number identifying which drivers
      about: tables/driverstandings#col-driverid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#driverstandings-driverid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/driverstandings#col-points
    '@type': Column
    name: points
    belongsToTable: tables/driverstandings
    sqlType: REAL
    position: 4
    required: true
    declaredNotNull: true
    datatype: xsd:double
    label: driverStandings.points
    evidence: [references/database-schema#driverstandings]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 31578
      nullCount: 0
      distinctCount: 337
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '397.0', '@type': 'xsd:decimal'}
      frequentValue:
      - {'@type': ValueCount, storedValue: {'@value': '0.0', '@type': 'xsd:decimal'}, valueRowCount: 16007}
      - {'@type': ValueCount, storedValue: {'@value': '1.0', '@type': 'xsd:decimal'}, valueRowCount: 1512}
      - {'@type': ValueCount, storedValue: {'@value': '2.0', '@type': 'xsd:decimal'}, valueRowCount: 1385}
      - {'@type': ValueCount, storedValue: {'@value': '3.0', '@type': 'xsd:decimal'}, valueRowCount: 1249}
      - {'@type': ValueCount, storedValue: {'@value': '4.0', '@type': 'xsd:decimal'}, valueRowCount: 1162}
      - {'@type': ValueCount, storedValue: {'@value': '6.0', '@type': 'xsd:decimal'}, valueRowCount: 990}
      - {'@type': ValueCount, storedValue: {'@value': '5.0', '@type': 'xsd:decimal'}, valueRowCount: 593}
      - {'@type': ValueCount, storedValue: {'@value': '9.0', '@type': 'xsd:decimal'}, valueRowCount: 543}
      - {'@type': ValueCount, storedValue: {'@value': '8.0', '@type': 'xsd:decimal'}, valueRowCount: 539}
      - {'@type': ValueCount, storedValue: {'@value': '10.0', '@type': 'xsd:decimal'}, valueRowCount: 492}
      frequentValuesComplete: false
    claim:
    - '@id': tables/driverstandings#col-points-description
      '@type': Claim
      statement: how many points acquired in each race
      about: tables/driverstandings#col-points
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#driverstandings-points]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/driverstandings#col-points-aggregation
      '@type': Claim
      statement: 'Aggregation: semi-additive over `raceId` per `driverId`; a running total: each row holds the value at one `raceId`, so a SUM over several `raceId` values adds the same entity more than once; which `raceId` a question means is not stated here. Points are accumulated championship points per driver after each race, so summing over races double counts the same driver''s running total.'
      about: tables/driverstandings#col-points
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#driverstandings, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      profile:
        '@type': Profile
        snapshot: references/database-snapshot
        sampled: false
        populationSize: 30745
        validValueCount: 29581
        invalidValueCount: 1164
        sqlQuery: WITH s AS (SELECT "points" AS v, LAG("points") OVER (PARTITION BY "driverId" ORDER BY "raceId", "driverStandingsId") AS prev FROM "driverStandings" WHERE "points" IS NOT NULL AND "raceId" IS NOT NULL) SELECT COUNT(prev), COALESCE(SUM(CASE WHEN v >= prev THEN 1 ELSE 0 END), 0) FROM s
        description: Consecutive pairs along `raceId` within each `driverId` (rows of one `raceId` in `driverStandingsId` order) in which `points` does not decrease.
      aggregation: semi-additive
      aggregatedOver: tables/driverstandings#col-raceid
      aggregatedPer: [tables/driverstandings#col-driverid]
      cumulative: true
      assessment: {'@type': Assessment, supportState: unknown, rationale: 'The data check holds for 29581 of 30745 tested; too few to confirm, too many to reject.'}
  - '@id': tables/driverstandings#col-position
    '@type': Column
    name: position
    belongsToTable: tables/driverstandings
    sqlType: INTEGER
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: driverStandings.position
    evidence: [references/database-schema#driverstandings]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 31578
      nullCount: 0
      distinctCount: 108
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 108
    claim:
    - '@id': tables/driverstandings#col-position-description
      '@type': Claim
      statement: position or track of circuits
      about: tables/driverstandings#col-position
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#driverstandings-position]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The description ''position or track of circuits'' is nonsensical for a standings position column; the stored values are integers 1-108 representing race positions, not circuit tracks.'}
    - '@id': tables/driverstandings#col-position-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity; a rank within `raceId`. Position is a rank of the driver within each race''s standings, so summing positions is not meaningful.'
      about: tables/driverstandings#col-position
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#driverstandings, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: passed
      profile:
        '@type': Profile
        snapshot: references/database-snapshot
        sampled: false
        populationSize: 31578
        validValueCount: 31578
        invalidValueCount: 0
        sqlQuery: WITH r AS (SELECT "position" AS v, COUNT(*) OVER (PARTITION BY "raceId", "position") AS c FROM "driverStandings" WHERE "position" IS NOT NULL) SELECT COUNT(*), COALESCE(SUM(CASE WHEN c = 1 AND v >= 1 AND v = CAST(v AS INTEGER) THEN 1 ELSE 0 END), 0) FROM r
        description: Rows whose `position` is a whole number from 1 that no other row of the same `raceId` holds.
      aggregation: non-additive
      rankWithin: [tables/driverstandings#col-raceid]
      assessment: {'@type': Assessment, supportState: unknown, rationale: 'The data fit it (Rows whose `position` is a whole number from 1 that no other row of the same `raceId` holds), which supports but does not establish how the value aggregates.'}
  - '@id': tables/driverstandings#col-positiontext
    '@type': Column
    name: positionText
    belongsToTable: tables/driverstandings
    sqlType: TEXT
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: driverStandings.positionText
    evidence: [references/database-schema#driverstandings]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 31578
      nullCount: 0
      distinctCount: 109
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '1'
      maxValue: D
      description: 'Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
    claim:
    - '@id': tables/driverstandings#col-positiontext-description
      '@type': Claim
      statement: The text representation of the driver's position, which appears to mirror the numeric position but may include non-numeric values such as 'D'.
      about: tables/driverstandings#col-positiontext
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#driverstandings-positiontext]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: same with position, not quite useful
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/driverstandings#col-wins
    '@type': Column
    name: wins
    belongsToTable: tables/driverstandings
    sqlType: INTEGER
    position: 7
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: driverStandings.wins
    evidence: [references/database-schema#driverstandings]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 31578
      nullCount: 0
      distinctCount: 14
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 13
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 27946}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 1898}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 744}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 382}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 223}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 145}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 116}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 50}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 25}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 21}
      frequentValuesComplete: false
    claim:
    - '@id': tables/driverstandings#col-wins-description
      '@type': Claim
      statement: The number of race wins the driver has accumulated up to that point in the season.
      about: tables/driverstandings#col-wins
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#driverstandings, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/driverstandings#col-wins-aggregation
      '@type': Claim
      statement: 'Aggregation: semi-additive over `raceId` per `driverId`; a running total: each row holds the value at one `raceId`, so a SUM over several `raceId` values adds the same entity more than once; which `raceId` a question means is not stated here. Wins is the cumulative number of race wins a driver has accumulated up to that race, so summing over races double counts the same driver''s running total.'
      about: tables/driverstandings#col-wins
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#driverstandings, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: passed
      profile:
        '@type': Profile
        snapshot: references/database-snapshot
        sampled: false
        populationSize: 30745
        validValueCount: 30405
        invalidValueCount: 340
        sqlQuery: WITH s AS (SELECT "wins" AS v, LAG("wins") OVER (PARTITION BY "driverId" ORDER BY "raceId", "driverStandingsId") AS prev FROM "driverStandings" WHERE "wins" IS NOT NULL AND "raceId" IS NOT NULL) SELECT COUNT(prev), COALESCE(SUM(CASE WHEN v >= prev THEN 1 ELSE 0 END), 0) FROM s
        description: Consecutive pairs along `raceId` within each `driverId` (rows of one `raceId` in `driverStandingsId` order) in which `wins` does not decrease.
      aggregation: semi-additive
      aggregatedOver: tables/driverstandings#col-raceid
      aggregatedPer: [tables/driverstandings#col-driverid]
      cumulative: true
      assessment: {'@type': Assessment, supportState: unknown, rationale: 'The data fit it (Consecutive pairs along `raceId` within each `driverId` (rows of one `raceId` in `driverStandingsId` order) in which `wins` does not decrease), which supports but does not establish how the value aggregates.'}
  primaryKey: [driverStandingsId]
foreignKey: [mappings/driverstandings-driverid-to-drivers, mappings/driverstandings-raceid-to-races]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 31578
claim:
- '@id': tables/driverstandings#row-meaning
  '@type': Claim
  statement: A single row records the championship standing of one driver after one race, including their accumulated points, position, and number of wins.
  about: tables/driverstandings
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#driverstandings, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/driverstandings#table-description
  '@type': Claim
  statement: The table stores the driver championship standings for each race, with one row per driver per race. It links to the races and drivers tables via foreign keys. The positionText column appears to provide a text representation of the position, possibly including special values like 'D' for disqualified.
  about: tables/driverstandings
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#driverstandings, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `driverStandings`

- **row meaning** (candidate, hypothesized, model-proposal): A single row records the championship standing of one driver after one race, including their accumulated points, position, and number of wins.
- **table description** (candidate, hypothesized, model-proposal): The table stores the driver championship standings for each race, with one row per driver per race. It links to the races and drivers tables via foreign keys. The positionText column appears to provide a text representation of the position, possibly including special values like 'D' for disqualified.

Each row is one [driver standing](../concepts/driver-standing.md) (candidate): A driver standing is the championship standing of a driver after a race, including points, position, and wins.

Rows: 31578.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `driverStandingsId` | INTEGER | PK | 0 | 31578 | 1 | 68460 |  | the unique identification number identifying driver standing records (accepted, documented, verbatim) |
| `raceId` | INTEGER | FK | 0 | 970 | 1 | 982 |  | id number identifying which races (accepted, documented, verbatim) Note: Critic: The passage's expanded name is 'constructor Reference name', which is wrong for the raceId column; the record reproduces this incorrect expanded name, contradicting the column's actual meaning. <br> refers to concept [race](../concepts/race.md): race for which the driver standing is recorded (candidate); a race is named by `races.name` |
| `driverId` | INTEGER | FK | 0 | 833 | 1 | 841 |  | id number identifying which drivers (accepted, documented, verbatim) <br> refers to concept [driver](../concepts/driver.md): driver whose standing is recorded (candidate); a driver is named by `drivers.forename`, `drivers.surname` |
| `points` | REAL |  | 0 | 337 | 0.0 | 397.0 | 10 most frequent of 337 values, 77% of the non-NULL rows: `0.0` (16007), `1.0` (1512), `2.0` (1385), `3.0` (1249), `4.0` (1162), `6.0` (990), `5.0` (593), `9.0` (543), `8.0` (539), `10.0` (492) | how many points acquired in each race (accepted, documented, verbatim) <br> Aggregation: semi-additive over `raceId` per `driverId`; a running total: each row holds the value at one `raceId`, so a SUM over several `raceId` values adds the same entity more than once; which `raceId` a question means is not stated here. Points are accumulated championship points per driver after each race, so summing over races double counts the same driver's running total. (candidate, hypothesized, model-proposal, data check not-possible: 29581 of 30745 hold (Consecutive pairs along `raceId` within each `driverId` (rows of one `raceId` in `driverStandingsId` order) in which `points` does not decrease)) Note: The data check holds for 29581 of 30745 tested; too few to confirm, too many to reject. <br> measurement of concept [points](../concepts/points.md): points accumulated by the driver in the standings (candidate) |
| `position` | INTEGER |  | 0 | 108 | 1 | 108 |  | position or track of circuits (accepted, documented, verbatim) Note: Critic: The description 'position or track of circuits' is nonsensical for a standings position column; the stored values are integers 1-108 representing race positions, not circuit tracks. <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity; a rank within `raceId`. Position is a rank of the driver within each race's standings, so summing positions is not meaningful. (candidate, hypothesized, model-proposal, data fit: 31578 of 31578 hold (Rows whose `position` is a whole number from 1 that no other row of the same `raceId` holds); a fit, not a proof of how it aggregates) Note: The data fit it (Rows whose `position` is a whole number from 1 that no other row of the same `raceId` holds), which supports but does not establish how the value aggregates. <br> measurement of concept [finishing position](../concepts/finishing-position.md): position of the driver in the standings (candidate) |
| `positionText` | TEXT |  | 0 | 109 | 1 (as text) | D (as text) |  | The text representation of the driver's position, which appears to mirror the numeric position but may include non-numeric values such as 'D'. (candidate, documented, model-extraction, data check not-possible) Quote: “same with position, not quite useful” |
| `wins` | INTEGER |  | 0 | 14 | 0 | 13 | 10 most frequent of 14 values, 99% of the non-NULL rows: `0` (27946), `1` (1898), `2` (744), `3` (382), `4` (223), `5` (145), `6` (116), `7` (50), `8` (25), `9` (21) | The number of race wins the driver has accumulated up to that point in the season. (candidate, hypothesized, model-proposal) <br> Aggregation: semi-additive over `raceId` per `driverId`; a running total: each row holds the value at one `raceId`, so a SUM over several `raceId` values adds the same entity more than once; which `raceId` a question means is not stated here. Wins is the cumulative number of race wins a driver has accumulated up to that race, so summing over races double counts the same driver's running total. (candidate, hypothesized, model-proposal, data fit: 30405 of 30745 hold (Consecutive pairs along `raceId` within each `driverId` (rows of one `raceId` in `driverStandingsId` order) in which `wins` does not decrease); a fit, not a proof of how it aggregates) Note: The data fit it (Consecutive pairs along `raceId` within each `driverId` (rows of one `raceId` in `driverStandingsId` order) in which `wins` does not decrease), which supports but does not establish how the value aggregates. <br> measurement of concept [wins](../concepts/wins.md): wins accumulated by the driver (candidate) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `positionText`: Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).

Documented alternative names: `raceId`: constructor Reference name

## Relationships

- [driverStandings.driverId → drivers.driverId](../mappings/driverstandings-driverid-to-drivers.md) (accepted, declared): *driver* (inverse *driver standings*), the `drivers` row is the driver whose standing is recorded ([driver](../concepts/driver.md))
- [driverStandings.raceId → races.raceId](../mappings/driverstandings-raceid-to-races.md) (accepted, declared): *race* (inverse *driver standings*), the `races` row is the race for which the driver standing is recorded ([race](../concepts/race.md))
