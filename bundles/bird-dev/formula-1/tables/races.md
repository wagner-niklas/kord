---
type: table
title: races
description: SQLite table races with 8 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/formula-1/
'@id': tables/races
'@type': Table
isPartOf: ./
page: tables/races.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://formula-1/races
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/races#col-raceid
    '@type': Column
    name: raceId
    belongsToTable: tables/races
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: false
    datatype: xsd:integer
    label: races.raceId
    evidence: [references/database-schema#races]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 976
      nullCount: 0
      distinctCount: 976
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 988
    claim:
    - '@id': tables/races#col-raceid-description
      '@type': Claim
      statement: the unique identification number identifying the race
      about: tables/races#col-raceid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#races-raceid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/races#col-year
    '@type': Column
    name: year
    belongsToTable: tables/races
    sqlType: INTEGER
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: races.year
    evidence: [references/database-schema#races]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 976
      nullCount: 0
      distinctCount: 68
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1950
      maxValue: 2017
    claim:
    - '@id': tables/races#col-year-description
      '@type': Claim
      statement: The year of the season to which the race belongs, referencing the seasons table.
      about: tables/races#col-year
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#races, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/races#col-round
    '@type': Column
    name: round
    belongsToTable: tables/races
    sqlType: INTEGER
    position: 3
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: races.round
    evidence: [references/database-schema#races]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 976
      nullCount: 0
      distinctCount: 21
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 21
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 68}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 68}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 68}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 68}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 68}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 68}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 68}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 66}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 61}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 56}
      frequentValuesComplete: false
    claim:
    - '@id': tables/races#col-round-description
      '@type': Claim
      statement: The round number of the race within its season's calendar.
      about: tables/races#col-round
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#races, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/races#col-circuitid
    '@type': Column
    name: circuitId
    belongsToTable: tables/races
    sqlType: INTEGER
    position: 4
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: races.circuitId
    evidence: [references/database-schema#races]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 976
      nullCount: 0
      distinctCount: 72
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 73
    claim:
    - '@id': tables/races#col-circuitid-description
      '@type': Claim
      statement: The identifier of the circuit where the race is held, referencing the circuits table.
      about: tables/races#col-circuitid
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#races, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/races#col-name
    '@type': Column
    name: name
    belongsToTable: tables/races
    sqlType: TEXT
    position: 5
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: races.name
    evidence: [references/database-schema#races]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 976
      nullCount: 0
      distinctCount: 42
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: Abu Dhabi Grand Prix
      maxValue: United States Grand Prix West
      frequentValue:
      - {'@type': ValueCount, storedValue: British Grand Prix, valueRowCount: 68}
      - {'@type': ValueCount, storedValue: Italian Grand Prix, valueRowCount: 68}
      - {'@type': ValueCount, storedValue: Monaco Grand Prix, valueRowCount: 64}
      - {'@type': ValueCount, storedValue: Belgian Grand Prix, valueRowCount: 62}
      - {'@type': ValueCount, storedValue: German Grand Prix, valueRowCount: 62}
      - {'@type': ValueCount, storedValue: French Grand Prix, valueRowCount: 58}
      - {'@type': ValueCount, storedValue: Canadian Grand Prix, valueRowCount: 48}
      - {'@type': ValueCount, storedValue: Spanish Grand Prix, valueRowCount: 47}
      - {'@type': ValueCount, storedValue: Brazilian Grand Prix, valueRowCount: 45}
      - {'@type': ValueCount, storedValue: United States Grand Prix, valueRowCount: 39}
      frequentValuesComplete: false
    claim:
    - '@id': tables/races#col-name-description
      '@type': Claim
      statement: name of the race
      about: tables/races#col-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#races-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/races#col-date
    '@type': Column
    name: date
    belongsToTable: tables/races
    sqlType: DATE
    position: 6
    required: true
    declaredNotNull: true
    datatype: xsd:date
    label: races.date
    evidence: [references/database-schema#races]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 976
      nullCount: 0
      distinctCount: 976
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '1950-05-13'
      maxValue: '2017-11-26'
      description: Stored as text in the date format YYYY-MM-DD; in the first 976 non-NULL values.
    claim:
    - '@id': tables/races#col-date-description
      '@type': Claim
      statement: duration time
      about: tables/races#col-date
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#races-date]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The column stores calendar dates (e.g., 1950-05-13) but the description says ''duration time'', which is plainly contradicted by the stored values.'}
  - '@id': tables/races#col-time
    '@type': Column
    name: time
    belongsToTable: tables/races
    sqlType: TEXT
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: races.time
    evidence: [references/database-schema#races]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 976
      nullCount: 731
      distinctCount: 20
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 03:00:00
      maxValue: '20:00:00'
      description: 'Stored as text in 1 form (of 245 non-NULL rows): like `12:00:00` (245 rows). Min and Max compare these values as text, not by size.'
      frequentValue:
      - {'@type': ValueCount, storedValue: '12:00:00', valueRowCount: 107}
      - {'@type': ValueCount, storedValue: '14:00:00', valueRowCount: 28}
      - {'@type': ValueCount, storedValue: '06:00:00', valueRowCount: 19}
      - {'@type': ValueCount, storedValue: '07:00:00', valueRowCount: 11}
      - {'@type': ValueCount, storedValue: '13:00:00', valueRowCount: 11}
      - {'@type': ValueCount, storedValue: '16:00:00', valueRowCount: 11}
      - {'@type': ValueCount, storedValue: '05:00:00', valueRowCount: 8}
      - {'@type': ValueCount, storedValue: '15:00:00', valueRowCount: 8}
      - {'@type': ValueCount, storedValue: '19:00:00', valueRowCount: 8}
      - {'@type': ValueCount, storedValue: '17:00:00', valueRowCount: 6}
      frequentValuesComplete: false
    claim:
    - '@id': tables/races#col-time-description
      '@type': Claim
      statement: time of the location
      about: tables/races#col-time
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#races-time]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/races#col-url
    '@type': Column
    name: url
    belongsToTable: tables/races
    sqlType: TEXT
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: races.url
    evidence: [references/database-schema#races]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 976
      nullCount: 0
      distinctCount: 976
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: http://en.wikipedia.org/wiki/1950_Belgian_Grand_Prix
      maxValue: https://en.wikipedia.org/wiki/2017_United_States_Grand_Prix
    claim:
    - '@id': tables/races#col-url-description
      '@type': Claim
      statement: introduction of races
      about: tables/races#col-url
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#races-url]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [raceId]
foreignKey: [mappings/races-circuitid-to-circuits, mappings/races-year-to-seasons]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 976
alternateKey:
- '@id': tables/races#key-1
  '@type': Key
  label: Declared unique key url
  keyKind: alternate
  keyColumn: [tables/races#col-url]
  declared: true
  evidence: [references/database-schema#races]
claim:
- '@id': tables/races#row-meaning
  '@type': Claim
  statement: A single row represents one Formula 1 race event held at a specific circuit on a specific date.
  about: tables/races
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#races, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/races#table-description
  '@type': Claim
  statement: The table lists individual race events, each identified by a unique raceId and linked to a season year and a circuit. It includes the race's name, date, time, and a URL to a Wikipedia page. The table appears to cover Formula 1 Grand Prix races from 1950 to 2017.
  about: tables/races
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#races, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/races#gap-5
  '@type': KnowledgeGap
  label: Meaning of races.time
  description: What does the `races.time` value represent?
  scope: scopes/snapshot-v1
  about: [tables/races#col-time]
---

# Table `races`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one Formula 1 race event held at a specific circuit on a specific date.
- **table description** (candidate, hypothesized, model-proposal): The table lists individual race events, each identified by a unique raceId and linked to a season year and a circuit. It includes the race's name, date, time, and a URL to a Wikipedia page. The table appears to cover Formula 1 Grand Prix races from 1950 to 2017.

Each row is one [race](../concepts/race.md) (candidate): A Formula 1 race event held at a specific circuit on a specific date, identified by raceId. Named by `name`.

Rows: 976.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `raceId` | INTEGER | PK | 0 | 976 | 1 | 988 |  | the unique identification number identifying the race (accepted, documented, verbatim) |
| `year` | INTEGER | FK | 0 | 68 | 1950 | 2017 |  | The year of the season to which the race belongs, referencing the seasons table. (candidate, hypothesized, model-proposal) <br> refers to concept [season](../concepts/season.md): season to which the race belongs (candidate) |
| `round` | INTEGER |  | 0 | 21 | 1 | 21 | 10 most frequent of 21 values, 67% of the non-NULL rows: `1` (68), `2` (68), `3` (68), `4` (68), `5` (68), `6` (68), `7` (68), `8` (66), `9` (61), `10` (56) | The round number of the race within its season's calendar. (candidate, hypothesized, model-proposal) |
| `circuitId` | INTEGER | FK | 0 | 72 | 1 | 73 |  | The identifier of the circuit where the race is held, referencing the circuits table. (candidate, hypothesized, model-proposal) <br> refers to concept [circuit](../concepts/circuit.md): circuit where the race is held (candidate); a circuit is named by `circuits.name` |
| `name` | TEXT |  | 0 | 42 | Abu Dhabi Grand Prix | United States Grand Prix West | 10 most frequent of 42 values, 57% of the non-NULL rows: `British Grand Prix` (68), `Italian Grand Prix` (68), `Monaco Grand Prix` (64), `Belgian Grand Prix` (62), `German Grand Prix` (62), `French Grand Prix` (58), `Canadian Grand Prix` (48), `Spanish Grand Prix` (47), `Brazilian Grand Prix` (45), `United States Grand Prix` (39) | name of the race (accepted, documented, verbatim) <br> names concept [race](../concepts/race.md): name of the race (candidate) |
| `date` | DATE |  | 0 | 976 | 1950-05-13 | 2017-11-26 |  | duration time (accepted, documented, verbatim) Note: Critic: The column stores calendar dates (e.g., 1950-05-13) but the description says 'duration time', which is plainly contradicted by the stored values. |
| `time` | TEXT |  | 731 | 20 | 03:00:00 (as text) | 20:00:00 (as text) | 10 most frequent of 20 values, 88% of the non-NULL rows: `12:00:00` (107), `14:00:00` (28), `06:00:00` (19), `07:00:00` (11), `13:00:00` (11), `16:00:00` (11), `05:00:00` (8), `15:00:00` (8), `19:00:00` (8), `17:00:00` (6) | time of the location (accepted, documented, verbatim) <br> time of concept [race time](../concepts/race-time.md): start time of the race (candidate) |
| `url` | TEXT |  | 0 | 976 | http://en.wikipedia.org/wiki/1950_Belgia… | https://en.wikipedia.org/wiki/2017_Unite… |  | introduction of races (accepted, documented, verbatim) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `date`: Stored as text in the date format YYYY-MM-DD; in the first 976 non-NULL values. `time`: Stored as text in 1 form (of 245 non-NULL rows): like `12:00:00` (245 rows). Min and Max compare these values as text, not by size.

Declared unique keys: url

## Relationships

- [constructorResults.raceId → races.raceId](../mappings/constructorresults-raceid-to-races.md) (accepted, declared): *race* (inverse *constructor results*), the `races` row is the race for which the constructor result is recorded ([race](../concepts/race.md))
- [constructorStandings.raceId → races.raceId](../mappings/constructorstandings-raceid-to-races.md) (accepted, declared): *race* (inverse *constructor standings*), the `races` row is the race for which the constructor standing is recorded ([race](../concepts/race.md))
- [driverStandings.raceId → races.raceId](../mappings/driverstandings-raceid-to-races.md) (accepted, declared): *race* (inverse *driver standings*), the `races` row is the race for which the driver standing is recorded ([race](../concepts/race.md))
- [lapTimes.raceId → races.raceId](../mappings/laptimes-raceid-to-races.md) (accepted, declared): *race* (inverse *lap times*), the `races` row is the race in which the lap time was recorded ([race](../concepts/race.md))
- [pitStops.raceId → races.raceId](../mappings/pitstops-raceid-to-races.md) (accepted, declared): *race* (inverse *pit stops*), the `races` row is the race in which the pit stop occurred ([race](../concepts/race.md))
- [qualifying.raceId → races.raceId](../mappings/qualifying-raceid-to-races.md) (accepted, declared): *race* (inverse *qualifying entries*), the `races` row is the race for which the qualifying result is recorded ([race](../concepts/race.md))
- [races.circuitId → circuits.circuitId](../mappings/races-circuitid-to-circuits.md) (accepted, declared): *circuit* (inverse *races*), the `circuits` row is the circuit where the race is held ([circuit](../concepts/circuit.md))
- [races.year → seasons.year](../mappings/races-year-to-seasons.md) (accepted, declared): *season* (inverse *races*), the `seasons` row is the season to which the race belongs ([season](../concepts/season.md))
- [results.raceId → races.raceId](../mappings/results-raceid-to-races.md) (accepted, declared): *race* (inverse *results*), the `races` row is the race for which the result is recorded ([race](../concepts/race.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`constructorResults`](../tables/constructorresults.md) to [`constructors`](../tables/constructors.md); `constructorResults` rows per `races` row that has any (`constructorResults.raceId`: 12.2 on average).
- through [`constructorStandings`](../tables/constructorstandings.md) to [`constructors`](../tables/constructors.md); `constructorStandings` rows per `races` row that has any (`constructorStandings.raceId`: 13.1 on average).
- through [`driverStandings`](../tables/driverstandings.md) to [`drivers`](../tables/drivers.md); `driverStandings` rows per `races` row that has any (`driverStandings.raceId`: 32.6 on average).
- through [`lapTimes`](../tables/laptimes.md) to [`drivers`](../tables/drivers.md); `lapTimes` rows per `races` row that has any (`lapTimes.raceId`: 1080.6 on average).
- through [`pitStops`](../tables/pitstops.md) to [`drivers`](../tables/drivers.md); `pitStops` rows per `races` row that has any (`pitStops.raceId`: 46.3 on average).
- through [`qualifying`](../tables/qualifying.md) to [`constructors`](../tables/constructors.md), [`drivers`](../tables/drivers.md); `qualifying` rows per `races` row that has any (`qualifying.raceId`: 21.8 on average).
- through [`results`](../tables/results.md) to [`constructors`](../tables/constructors.md), [`drivers`](../tables/drivers.md), [`status`](../tables/status.md); `results` rows per `races` row that has any (`results.raceId`: 24.4 on average).

## Open questions

Raised by the builder model; the documentation does not answer them.

- What does the `races.time` value represent? Affects: races.time.
