---
type: table
title: lapTimes
description: SQLite table lapTimes with 6 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/formula-1/
'@id': tables/laptimes
'@type': Table
isPartOf: ./
page: tables/laptimes.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://formula-1/lapTimes
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/laptimes#col-raceid
    '@type': Column
    name: raceId
    belongsToTable: tables/laptimes
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: lapTimes.raceId
    evidence: [references/database-schema#laptimes]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 420369
      nullCount: 0
      distinctCount: 389
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 982
    claim:
    - '@id': tables/laptimes#col-raceid-description
      '@type': Claim
      statement: the identification number identifying race
      about: tables/laptimes#col-raceid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laptimes-raceid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/laptimes#col-driverid
    '@type': Column
    name: driverId
    belongsToTable: tables/laptimes
    sqlType: INTEGER
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: lapTimes.driverId
    evidence: [references/database-schema#laptimes]
    primaryKeyPosition: 2
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 420369
      nullCount: 0
      distinctCount: 121
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 841
    claim:
    - '@id': tables/laptimes#col-driverid-description
      '@type': Claim
      statement: the identification number identifying each driver
      about: tables/laptimes#col-driverid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laptimes-driverid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/laptimes#col-lap
    '@type': Column
    name: lap
    belongsToTable: tables/laptimes
    sqlType: INTEGER
    position: 3
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: lapTimes.lap
    evidence: [references/database-schema#laptimes]
    primaryKeyPosition: 3
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 420369
      nullCount: 0
      distinctCount: 78
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 78
    claim:
    - '@id': tables/laptimes#col-lap-description
      '@type': Claim
      statement: lap number
      about: tables/laptimes#col-lap
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laptimes-lap]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/laptimes#col-position
    '@type': Column
    name: position
    belongsToTable: tables/laptimes
    sqlType: INTEGER
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: lapTimes.position
    evidence: [references/database-schema#laptimes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 420369
      nullCount: 0
      distinctCount: 24
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 24
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 23911}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 23911}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 23904}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 23891}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 23865}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 23825}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 23678}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 23610}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 23474}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 23249}
      frequentValuesComplete: false
    claim:
    - '@id': tables/laptimes#col-position-description
      '@type': Claim
      statement: position or track of circuits
      about: tables/laptimes#col-position
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laptimes-position]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The description ''position or track of circuits'' is nonsensical for a lap position column; the stored values are integers from 1 to 24 representing positions during a lap, not tracks. The description contradicts the data and the column''s context.'}
    - '@id': tables/laptimes#col-position-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity; a rank within `raceId`, `lap`. The position is a rank of a driver within a race and lap, so summing positions across rows is not meaningful.'
      about: tables/laptimes#col-position
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laptimes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: passed
      profile:
        '@type': Profile
        snapshot: references/database-snapshot
        sampled: false
        populationSize: 420369
        validValueCount: 420369
        invalidValueCount: 0
        sqlQuery: WITH r AS (SELECT "position" AS v, COUNT(*) OVER (PARTITION BY "raceId", "lap", "position") AS c FROM "lapTimes" WHERE "position" IS NOT NULL) SELECT COUNT(*), COALESCE(SUM(CASE WHEN c = 1 AND v >= 1 AND v = CAST(v AS INTEGER) THEN 1 ELSE 0 END), 0) FROM r
        description: Rows whose `position` is a whole number from 1 that no other row of the same `raceId`, `lap` holds.
      aggregation: non-additive
      rankWithin: [tables/laptimes#col-raceid, tables/laptimes#col-lap]
      assessment: {'@type': Assessment, supportState: unknown, rationale: 'The data fit it (Rows whose `position` is a whole number from 1 that no other row of the same `raceId`, `lap` holds), which supports but does not establish how the value aggregates.'}
  - '@id': tables/laptimes#col-time
    '@type': Column
    name: time
    belongsToTable: tables/laptimes
    sqlType: TEXT
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: lapTimes.time
    evidence: [references/database-schema#laptimes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 420369
      nullCount: 0
      distinctCount: 67578
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '10:32.179'
      maxValue: '9:45.712'
      frequentValue:
      - {'@type': ValueCount, storedValue: '1:23.794', valueRowCount: 31}
      - {'@type': ValueCount, storedValue: '1:19.613', valueRowCount: 29}
      - {'@type': ValueCount, storedValue: '1:20.329', valueRowCount: 29}
      frequentValuesComplete: false
    claim:
    - '@id': tables/laptimes#col-time-description
      '@type': Claim
      statement: lap time
      about: tables/laptimes#col-time
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laptimes-time]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/laptimes#col-time-format
      '@type': Claim
      statement: 'Format: in minutes / seconds / ...'
      about: tables/laptimes#col-time
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laptimes-time]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: in minutes / seconds / ...
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/laptimes#col-milliseconds
    '@type': Column
    name: milliseconds
    belongsToTable: tables/laptimes
    sqlType: INTEGER
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: lapTimes.milliseconds
    evidence: [references/database-schema#laptimes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 420369
      nullCount: 0
      distinctCount: 67578
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 67411
      maxValue: 7507547
    claim:
    - '@id': tables/laptimes#col-milliseconds-description
      '@type': Claim
      statement: The lap time expressed as a number of milliseconds, corresponding to the time value.
      about: tables/laptimes#col-milliseconds
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laptimes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/laptimes#col-milliseconds-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The lap time in milliseconds is a duration that can be summed across laps for a driver or race, as all values share the same unit.'
      about: tables/laptimes#col-milliseconds
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laptimes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [raceId, driverId, lap]
foreignKey: [mappings/laptimes-driverid-to-drivers, mappings/laptimes-raceid-to-races]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 420369
claim:
- '@id': tables/laptimes#row-meaning
  '@type': Claim
  statement: Each row records the lap time and position of a specific driver in a specific lap of a specific race.
  about: tables/laptimes
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#laptimes, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/laptimes#table-description
  '@type': Claim
  statement: The lapTimes table stores per-lap performance data for each driver in each race, including the lap number, the driver's position during that lap, and the lap time expressed both as a text string and in milliseconds. The primary key is the combination of raceId, driverId, and lap, ensuring one row per driver per lap per race.
  about: tables/laptimes
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#laptimes, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `lapTimes`

- **row meaning** (candidate, hypothesized, model-proposal): Each row records the lap time and position of a specific driver in a specific lap of a specific race.
- **table description** (candidate, hypothesized, model-proposal): The lapTimes table stores per-lap performance data for each driver in each race, including the lap number, the driver's position during that lap, and the lap time expressed both as a text string and in milliseconds. The primary key is the combination of raceId, driverId, and lap, ensuring one row per driver per lap per race.

Each row is one [lap time (lapTimes)](../concepts/lap-time-2.md) (candidate): A lap time is the time and position of a driver in a specific lap of a race.

Rows: 420369.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `raceId` | INTEGER | PK, FK | 0 | 389 | 1 | 982 |  | the identification number identifying race (accepted, documented, verbatim) <br> refers to concept [race](../concepts/race.md): race in which the lap time was recorded (candidate); a race is named by `races.name` |
| `driverId` | INTEGER | PK, FK | 0 | 121 | 1 | 841 |  | the identification number identifying each driver (accepted, documented, verbatim) <br> refers to concept [driver](../concepts/driver.md): driver who set the lap time (candidate); a driver is named by `drivers.forename`, `drivers.surname` |
| `lap` | INTEGER | PK | 0 | 78 | 1 | 78 |  | lap number (accepted, documented, verbatim) |
| `position` | INTEGER |  | 0 | 24 | 1 | 24 | 10 most frequent of 24 values, 56% of the non-NULL rows: `1` (23911), `2` (23911), `3` (23904), `4` (23891), `5` (23865), `6` (23825), `7` (23678), `8` (23610), `9` (23474), `10` (23249) | position or track of circuits (accepted, documented, verbatim) Note: Critic: The description 'position or track of circuits' is nonsensical for a lap position column; the stored values are integers from 1 to 24 representing positions during a lap, not tracks. The description contradicts the data and the column's context. <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity; a rank within `raceId`, `lap`. The position is a rank of a driver within a race and lap, so summing positions across rows is not meaningful. (candidate, hypothesized, model-proposal, data fit: 420369 of 420369 hold (Rows whose `position` is a whole number from 1 that no other row of the same `raceId`, `lap` holds); a fit, not a proof of how it aggregates) Note: The data fit it (Rows whose `position` is a whole number from 1 that no other row of the same `raceId`, `lap` holds), which supports but does not establish how the value aggregates. <br> measurement of concept [finishing position](../concepts/finishing-position.md): position of the driver during the lap (candidate) |
| `time` | TEXT |  | 0 | 67578 | 10:32.179 | 9:45.712 | 3 most frequent of 67578 values, under 1% of the non-NULL rows: `1:23.794` (31), `1:19.613` (29), `1:20.329` (29) | lap time (accepted, documented, verbatim) <br> Format: in minutes / seconds / ... (candidate, documented, model-extraction, data check not-possible) Quote: “in minutes / seconds / ...” <br> time of concept [lap time (lapTimes, results)](../concepts/lap-time.md): lap time of the driver for that lap (candidate) |
| `milliseconds` | INTEGER |  | 0 | 67578 | 67411 | 7507547 |  | The lap time expressed as a number of milliseconds, corresponding to the time value. (candidate, hypothesized, model-proposal) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The lap time in milliseconds is a duration that can be summed across laps for a driver or race, as all values share the same unit. (candidate, hypothesized, model-proposal, data check not-possible) <br> measurement of concept [lap time (lapTimes, results)](../concepts/lap-time.md): lap time expressed in milliseconds (candidate) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [lapTimes.driverId → drivers.driverId](../mappings/laptimes-driverid-to-drivers.md) (accepted, declared): *driver* (inverse *lap times*), the `drivers` row is the driver who set the lap time ([driver](../concepts/driver.md))
- [lapTimes.raceId → races.raceId](../mappings/laptimes-raceid-to-races.md) (accepted, declared): *race* (inverse *lap times*), the `races` row is the race in which the lap time was recorded ([race](../concepts/race.md))
