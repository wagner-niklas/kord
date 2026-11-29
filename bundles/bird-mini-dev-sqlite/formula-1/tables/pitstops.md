---
type: table
title: pitStops
description: SQLite table pitStops with 7 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-sqlite/formula-1/
'@id': tables/pitstops
'@type': Table
isPartOf: ./
page: tables/pitstops.md
generated: {'@id': activities/build-bird-mini-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://formula-1/pitStops
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/pitstops#col-raceid
    '@type': Column
    name: raceId
    belongsToTable: tables/pitstops
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: pitStops.raceId
    evidence: [references/database-schema#pitstops]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5815
      nullCount: 0
      distinctCount: 124
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 842
      maxValue: 982
    claim:
    - '@id': tables/pitstops#col-raceid-description
      '@type': Claim
      statement: the identification number identifying race
      about: tables/pitstops#col-raceid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#pitstops-raceid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/pitstops#col-driverid
    '@type': Column
    name: driverId
    belongsToTable: tables/pitstops
    sqlType: INTEGER
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: pitStops.driverId
    evidence: [references/database-schema#pitstops]
    primaryKeyPosition: 2
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5815
      nullCount: 0
      distinctCount: 54
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 841
    claim:
    - '@id': tables/pitstops#col-driverid-description
      '@type': Claim
      statement: the identification number identifying each driver
      about: tables/pitstops#col-driverid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#pitstops-driverid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/pitstops#col-stop
    '@type': Column
    name: stop
    belongsToTable: tables/pitstops
    sqlType: INTEGER
    position: 3
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: pitStops.stop
    evidence: [references/database-schema#pitstops]
    primaryKeyPosition: 3
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5815
      nullCount: 0
      distinctCount: 6
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 6
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 2552}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 2005}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 932}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 250}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 63}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 13}
      frequentValuesComplete: true
    claim:
    - '@id': tables/pitstops#col-stop-description
      '@type': Claim
      statement: stop number
      about: tables/pitstops#col-stop
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#pitstops-stop]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/pitstops#col-lap
    '@type': Column
    name: lap
    belongsToTable: tables/pitstops
    sqlType: INTEGER
    position: 4
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: pitStops.lap
    evidence: [references/database-schema#pitstops]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5815
      nullCount: 0
      distinctCount: 73
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 74
    claim:
    - '@id': tables/pitstops#col-lap-description
      '@type': Claim
      statement: lap number
      about: tables/pitstops#col-lap
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#pitstops-lap]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/pitstops#col-time
    '@type': Column
    name: time
    belongsToTable: tables/pitstops
    sqlType: TEXT
    position: 5
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: pitStops.time
    evidence: [references/database-schema#pitstops]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5815
      nullCount: 0
      distinctCount: 4650
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '13:04:51'
      maxValue: '21:53:08'
      description: 'Stored as text in 1 form (of 5815 non-NULL rows): like `14:56:46` (5815 rows). Min and Max compare these values as text, not by size.'
    claim:
    - '@id': tables/pitstops#col-time-description
      '@type': Claim
      statement: The exact time of the pit stop, as documented by the value description.
      about: tables/pitstops#col-time
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#pitstops-time]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: exact time
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/pitstops#col-duration
    '@type': Column
    name: duration
    belongsToTable: tables/pitstops
    sqlType: TEXT
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: pitStops.duration
    evidence: [references/database-schema#pitstops]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5815
      nullCount: 0
      distinctCount: 4580
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '12.897'
      maxValue: '59.555'
      description: 'Stored as text in 2 forms (of 5815 non-NULL rows): like `22.838` (5701 rows), like `13:30.454` (114 rows). Min and Max compare these values as text, not by size.'
    claim:
    - '@id': tables/pitstops#col-duration-description
      '@type': Claim
      statement: duration time
      about: tables/pitstops#col-duration
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#pitstops-duration]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/pitstops#col-duration-unit
      '@type': Claim
      statement: 'Unit: seconds'
      about: tables/pitstops#col-duration
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#pitstops-duration]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: seconds/
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/pitstops#col-milliseconds
    '@type': Column
    name: milliseconds
    belongsToTable: tables/pitstops
    sqlType: INTEGER
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: pitStops.milliseconds
    evidence: [references/database-schema#pitstops]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5815
      nullCount: 0
      distinctCount: 4580
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 12897
      maxValue: 2011266
    claim:
    - '@id': tables/pitstops#col-milliseconds-description
      '@type': Claim
      statement: The duration of the pit stop expressed in milliseconds, consistent with the duration column.
      about: tables/pitstops#col-milliseconds
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#pitstops, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/pitstops#col-milliseconds-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Duration of a pit stop in milliseconds; summing durations across pit stops is meaningful when the same unit applies.'
      about: tables/pitstops#col-milliseconds
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#pitstops, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [raceId, driverId, stop]
foreignKey: [mappings/pitstops-driverid-to-drivers, mappings/pitstops-raceid-to-races]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 5815
claim:
- '@id': tables/pitstops#row-meaning
  '@type': Claim
  statement: A row records one pit stop made by a driver during a race, identified by race, driver, and stop number.
  about: tables/pitstops
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#pitstops, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/pitstops#table-description
  '@type': Claim
  statement: The table contains records of pit stops during Formula 1 races, including the lap and time of the stop and the duration of the stop. Each row is uniquely identified by the combination of race, driver, and stop number.
  about: tables/pitstops
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#pitstops, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `pitStops`

- **row meaning** (candidate, hypothesized, model-proposal): A row records one pit stop made by a driver during a race, identified by race, driver, and stop number.
- **table description** (candidate, hypothesized, model-proposal): The table contains records of pit stops during Formula 1 races, including the lap and time of the stop and the duration of the stop. Each row is uniquely identified by the combination of race, driver, and stop number.

Each row is one [pit stop](../concepts/pit-stop.md) (candidate): A pit stop is a stop made by a driver during a race, identified by race, driver, and stop number, with lap, time, and duration.

Rows: 5815.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `raceId` | INTEGER | PK, FK | 0 | 124 | 842 | 982 |  | the identification number identifying race (accepted, documented, verbatim) <br> refers to concept [race](../concepts/race.md): race in which the pit stop occurred (candidate); a race is named by `races.name` |
| `driverId` | INTEGER | PK, FK | 0 | 54 | 1 | 841 |  | the identification number identifying each driver (accepted, documented, verbatim) <br> refers to concept [driver](../concepts/driver.md): driver who made the pit stop (candidate); a driver is named by `drivers.forename`, `drivers.surname` |
| `stop` | INTEGER | PK | 0 | 6 | 1 | 6 | all 6 values: `1` (2552), `2` (2005), `3` (932), `4` (250), `5` (63), `6` (13) | stop number (accepted, documented, verbatim) |
| `lap` | INTEGER |  | 0 | 73 | 1 | 74 |  | lap number (accepted, documented, verbatim) |
| `time` | TEXT |  | 0 | 4650 | 13:04:51 (as text) | 21:53:08 (as text) |  | The exact time of the pit stop, as documented by the value description. (candidate, documented, model-extraction, data check not-possible) Quote: “exact time” |
| `duration` | TEXT |  | 0 | 4580 | 12.897 (as text) | 59.555 (as text) |  | duration time (accepted, documented, verbatim) <br> Unit: seconds (candidate, documented, model-extraction, data check not-possible) Quote: “seconds/” |
| `milliseconds` | INTEGER |  | 0 | 4580 | 12897 | 2011266 |  | The duration of the pit stop expressed in milliseconds, consistent with the duration column. (candidate, hypothesized, model-proposal) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Duration of a pit stop in milliseconds; summing durations across pit stops is meaningful when the same unit applies. (candidate, hypothesized, model-proposal, data check not-possible) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `time`: Stored as text in 1 form (of 5815 non-NULL rows): like `14:56:46` (5815 rows). Min and Max compare these values as text, not by size. `duration`: Stored as text in 2 forms (of 5815 non-NULL rows): like `22.838` (5701 rows), like `13:30.454` (114 rows). Min and Max compare these values as text, not by size.

## Relationships

- [pitStops.driverId → drivers.driverId](../mappings/pitstops-driverid-to-drivers.md) (accepted, declared): *driver* (inverse *pit stops*), the `drivers` row is the driver who made the pit stop ([driver](../concepts/driver.md))
- [pitStops.raceId → races.raceId](../mappings/pitstops-raceid-to-races.md) (accepted, declared): *race* (inverse *pit stops*), the `races` row is the race in which the pit stop occurred ([race](../concepts/race.md))
