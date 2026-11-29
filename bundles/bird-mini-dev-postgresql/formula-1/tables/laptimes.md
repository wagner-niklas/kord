---
type: table
title: laptimes
description: PostgreSQL table laptimes with 6 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/formula-1/
'@id': tables/laptimes
'@type': Table
isPartOf: ./
page: tables/laptimes.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://formula-1/laptimes
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/laptimes#col-raceid
    '@type': Column
    name: raceid
    belongsToTable: tables/laptimes
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: laptimes.raceid
    evidence: [references/database-schema#laptimes]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 400524
      nullCount: 0
      distinctCount: 367
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2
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
    name: driverid
    belongsToTable: tables/laptimes
    sqlType: bigint
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: laptimes.driverid
    evidence: [references/database-schema#laptimes]
    primaryKeyPosition: 2
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 400524
      nullCount: 0
      distinctCount: 121
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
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
    sqlType: bigint
    position: 3
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: laptimes.lap
    evidence: [references/database-schema#laptimes]
    primaryKeyPosition: 3
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 400524
      nullCount: 0
      distinctCount: 78
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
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
    sqlType: bigint
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: laptimes.position
    evidence: [references/database-schema#laptimes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 400524
      nullCount: 0
      distinctCount: 24
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 24
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 22641}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 22641}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 22635}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 22623}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 22598}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 22560}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 22420}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 22359}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 22255}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 22066}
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
      assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The description ''position or track of circuits'' is nonsensical for a lap position column; the stored values are integers 1-24 representing race positions, not circuit tracks.'}
    - '@id': tables/laptimes#col-position-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity; a rank within `raceid`, `lap`. Position is a rank of a driver within a race and lap, so summing positions across rows is not meaningful.'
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
        populationSize: 400524
        validValueCount: 400524
        invalidValueCount: 0
        sqlQuery: WITH r AS (SELECT "position" AS v, COUNT(*) OVER (PARTITION BY "raceid", "lap", "position") AS c FROM "laptimes" WHERE "position" IS NOT NULL) SELECT COUNT(*), COALESCE(SUM(CASE WHEN c = 1 AND v >= 1 AND v = CAST(v AS BIGINT) THEN 1 ELSE 0 END), 0) FROM r
        description: Rows whose `position` is a whole number from 1 that no other row of the same `raceid`, `lap` holds.
      aggregation: non-additive
      rankWithin: [tables/laptimes#col-raceid, tables/laptimes#col-lap]
      assessment: {'@type': Assessment, supportState: unknown, rationale: 'The data fit it (Rows whose `position` is a whole number from 1 that no other row of the same `raceid`, `lap` holds), which supports but does not establish how the value aggregates.'}
  - '@id': tables/laptimes#col-time
    '@type': Column
    name: time
    belongsToTable: tables/laptimes
    sqlType: text
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: laptimes.time
    evidence: [references/database-schema#laptimes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 400524
      nullCount: 0
      distinctCount: 66694
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '1:01:07.384'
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
    sqlType: bigint
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: laptimes.milliseconds
    evidence: [references/database-schema#laptimes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 400524
      nullCount: 0
      distinctCount: 66694
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 67411
      maxValue: 7507547
    claim:
    - '@id': tables/laptimes#col-milliseconds-description
      '@type': Claim
      statement: The lap time expressed in milliseconds, corresponding to the time value.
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
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Milliseconds is a duration of a lap, and summing lap times over laps is meaningful when the unit is consistent.'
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
    - '@id': tables/laptimes#col-milliseconds-unit
      '@type': Claim
      statement: 'Unit: milliseconds'
      about: tables/laptimes#col-milliseconds
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laptimes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown, rationale: 'Not documented: proposed from the column name and the stored values from 67411 to 7507547 (The column name and description state the lap time is expressed in milliseconds).'}
  primaryKey: [raceid, driverid, lap]
foreignKey: [mappings/laptimes-driverid-to-drivers, mappings/laptimes-raceid-to-races]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 400524
claim:
- '@id': tables/laptimes#row-meaning
  '@type': Claim
  statement: One row records the lap time and position of a specific driver in a specific lap of a specific race.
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
  statement: The table contains per-lap timing data for drivers in races, with each row identified by the combination of race, driver, and lap number. It stores the driver's position during that lap and the lap time both as a text string and in milliseconds.
  about: tables/laptimes
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#laptimes, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `laptimes`

- **row meaning** (candidate, hypothesized, model-proposal): One row records the lap time and position of a specific driver in a specific lap of a specific race.
- **table description** (candidate, hypothesized, model-proposal): The table contains per-lap timing data for drivers in races, with each row identified by the combination of race, driver, and lap number. It stores the driver's position during that lap and the lap time both as a text string and in milliseconds.

Each row is one [lap time (laptimes)](../concepts/lap-time-2.md) (candidate): A lap time is the time and position of a driver in a specific lap of a race.

Rows: 400524.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `raceid` | bigint | PK, FK | 0 | 367 | 2 | 982 |  | the identification number identifying race (accepted, documented, verbatim) <br> refers to concept [race](../concepts/race.md): race in which the lap time was recorded (candidate); a race is named by `races.name` |
| `driverid` | bigint | PK, FK | 0 | 121 | 1 | 841 |  | the identification number identifying each driver (accepted, documented, verbatim) <br> refers to concept [driver](../concepts/driver.md): driver who set the lap time (candidate); a driver is named by `drivers.forename`, `drivers.surname` |
| `lap` | bigint | PK | 0 | 78 | 1 | 78 |  | lap number (accepted, documented, verbatim) |
| `position` | bigint |  | 0 | 24 | 1 | 24 | 10 most frequent of 24 values, 56% of the non-NULL rows: `1` (22641), `2` (22641), `3` (22635), `4` (22623), `5` (22598), `6` (22560), `7` (22420), `8` (22359), `9` (22255), `10` (22066) | position or track of circuits (accepted, documented, verbatim) Note: Critic: The description 'position or track of circuits' is nonsensical for a lap position column; the stored values are integers 1-24 representing race positions, not circuit tracks. <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity; a rank within `raceid`, `lap`. Position is a rank of a driver within a race and lap, so summing positions across rows is not meaningful. (candidate, hypothesized, model-proposal, data fit: 400524 of 400524 hold (Rows whose `position` is a whole number from 1 that no other row of the same `raceid`, `lap` holds); a fit, not a proof of how it aggregates) Note: The data fit it (Rows whose `position` is a whole number from 1 that no other row of the same `raceid`, `lap` holds), which supports but does not establish how the value aggregates. <br> measurement of concept [finishing position](../concepts/finishing-position.md): position of the driver during the lap (candidate) |
| `time` | text |  | 0 | 66694 | 1:01:07.384 | 9:45.712 | 3 most frequent of 66694 values, under 1% of the non-NULL rows: `1:23.794` (31), `1:19.613` (29), `1:20.329` (29) | lap time (accepted, documented, verbatim) <br> Format: in minutes / seconds / ... (candidate, documented, model-extraction, data check not-possible) Quote: “in minutes / seconds / ...” <br> time of concept [lap time (laptimes, results)](../concepts/lap-time.md): lap time of the driver in the race (candidate) |
| `milliseconds` | bigint |  | 0 | 66694 | 67411 | 7507547 |  | The lap time expressed in milliseconds, corresponding to the time value. (candidate, hypothesized, model-proposal) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Milliseconds is a duration of a lap, and summing lap times over laps is meaningful when the unit is consistent. (candidate, hypothesized, model-proposal, data check not-possible) <br> Unit: milliseconds (candidate, hypothesized, model-proposal) Note: Not documented: proposed from the column name and the stored values from 67411 to 7507547 (The column name and description state the lap time is expressed in milliseconds). <br> measurement of concept [lap time (laptimes, results)](../concepts/lap-time.md): lap time in milliseconds (candidate) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [laptimes.driverid → drivers.driverid](../mappings/laptimes-driverid-to-drivers.md) (accepted, declared): *driver* (inverse *lap times*), the `drivers` row is the driver who set the lap time ([driver](../concepts/driver.md))
- [laptimes.raceid → races.raceid](../mappings/laptimes-raceid-to-races.md) (accepted, declared): *race* (inverse *lap times*), the `races` row is the race in which the lap time was recorded ([race](../concepts/race.md))
