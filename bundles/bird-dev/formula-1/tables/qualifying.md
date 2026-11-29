---
type: table
title: qualifying
description: SQLite table qualifying with 9 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/formula-1/
'@id': tables/qualifying
'@type': Table
isPartOf: ./
page: tables/qualifying.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://formula-1/qualifying
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/qualifying#col-qualifyid
    '@type': Column
    name: qualifyId
    belongsToTable: tables/qualifying
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: false
    datatype: xsd:integer
    label: qualifying.qualifyId
    evidence: [references/database-schema#qualifying]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7397
      nullCount: 0
      distinctCount: 7397
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 7419
    claim:
    - '@id': tables/qualifying#col-qualifyid-description
      '@type': Claim
      statement: the unique identification number identifying qualifying
      about: tables/qualifying#col-qualifyid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#qualifying-qualifyid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/qualifying#col-raceid
    '@type': Column
    name: raceId
    belongsToTable: tables/qualifying
    sqlType: INTEGER
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: qualifying.raceId
    evidence: [references/database-schema#qualifying]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7397
      nullCount: 0
      distinctCount: 339
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 982
    claim:
    - '@id': tables/qualifying#col-raceid-description
      '@type': Claim
      statement: the identification number identifying each race
      about: tables/qualifying#col-raceid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#qualifying-raceid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/qualifying#col-driverid
    '@type': Column
    name: driverId
    belongsToTable: tables/qualifying
    sqlType: INTEGER
    position: 3
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: qualifying.driverId
    evidence: [references/database-schema#qualifying]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7397
      nullCount: 0
      distinctCount: 151
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 841
    claim:
    - '@id': tables/qualifying#col-driverid-description
      '@type': Claim
      statement: the identification number identifying each driver
      about: tables/qualifying#col-driverid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#qualifying-driverid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/qualifying#col-constructorid
    '@type': Column
    name: constructorId
    belongsToTable: tables/qualifying
    sqlType: INTEGER
    position: 4
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: qualifying.constructorId
    evidence: [references/database-schema#qualifying]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7397
      nullCount: 0
      distinctCount: 41
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 210
    claim:
    - '@id': tables/qualifying#col-constructorid-description
      '@type': Claim
      statement: The identification number identifying each constructor (team) that the driver raced for in the qualifying session.
      about: tables/qualifying#col-constructorid
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#qualifying, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/qualifying#col-number
    '@type': Column
    name: number
    belongsToTable: tables/qualifying
    sqlType: INTEGER
    position: 5
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: qualifying.number
    evidence: [references/database-schema#qualifying]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7397
      nullCount: 0
      distinctCount: 48
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 99
    claim:
    - '@id': tables/qualifying#col-number-description
      '@type': Claim
      statement: The car number assigned to the driver for the qualifying session.
      about: tables/qualifying#col-number
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#qualifying, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/qualifying#col-position
    '@type': Column
    name: position
    belongsToTable: tables/qualifying
    sqlType: INTEGER
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: qualifying.position
    evidence: [references/database-schema#qualifying]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7397
      nullCount: 0
      distinctCount: 28
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 28
    claim:
    - '@id': tables/qualifying#col-position-description
      '@type': Claim
      statement: position or track of circuit
      about: tables/qualifying#col-position
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#qualifying-position]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/qualifying#col-position-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity; a rank within `raceId`. The final grid position is a rank within each race, so summing positions across rows is not meaningful.'
      about: tables/qualifying#col-position
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#qualifying, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: passed
      profile:
        '@type': Profile
        snapshot: references/database-snapshot
        sampled: false
        populationSize: 7397
        validValueCount: 7397
        invalidValueCount: 0
        sqlQuery: WITH r AS (SELECT "position" AS v, COUNT(*) OVER (PARTITION BY "raceId", "position") AS c FROM "qualifying" WHERE "position" IS NOT NULL) SELECT COUNT(*), COALESCE(SUM(CASE WHEN c = 1 AND v >= 1 AND v = CAST(v AS INTEGER) THEN 1 ELSE 0 END), 0) FROM r
        description: Rows whose `position` is a whole number from 1 that no other row of the same `raceId` holds.
      aggregation: non-additive
      rankWithin: [tables/qualifying#col-raceid]
      assessment: {'@type': Assessment, supportState: unknown, rationale: 'The data fit it (Rows whose `position` is a whole number from 1 that no other row of the same `raceId` holds), which supports but does not establish how the value aggregates.'}
  - '@id': tables/qualifying#col-q1
    '@type': Column
    name: q1
    belongsToTable: tables/qualifying
    sqlType: TEXT
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: qualifying.q1
    evidence: [references/database-schema#qualifying]
    altLabel: qualifying 1
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7397
      nullCount: 117
      distinctCount: 6635
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '16:42.640'
      maxValue: '2:33.885'
      description: 'Stored as text in 1 form (of 7280 non-NULL rows): like `1:20.888` (7280 rows). Min and Max compare these values as text, not by size.'
    claim:
    - '@id': tables/qualifying#col-q1-description
      '@type': Claim
      statement: time in qualifying 1
      about: tables/qualifying#col-q1
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#qualifying-q1]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/qualifying#col-q1-unit
      '@type': Claim
      statement: 'Unit: minutes / seconds'
      about: tables/qualifying#col-q1
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#qualifying-q1]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: in minutes / seconds / ...
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/qualifying#col-q2
    '@type': Column
    name: q2
    belongsToTable: tables/qualifying
    sqlType: TEXT
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: qualifying.q2
    evidence: [references/database-schema#qualifying]
    altLabel: qualifying 2
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7397
      nullCount: 3807
      distinctCount: 3403
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: ''
      maxValue: '2:12.470'
      description: 'Stored as text in 2 forms (of 3590 non-NULL rows): like `1:15.150` (3566 rows), like `1:48:552` (1 rows). Min and Max compare these values as text, not by size.'
    claim:
    - '@id': tables/qualifying#col-q2-description
      '@type': Claim
      statement: time in qualifying 2
      about: tables/qualifying#col-q2
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#qualifying-q2]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/qualifying#col-q2-unit
      '@type': Claim
      statement: 'Unit: minutes / seconds'
      about: tables/qualifying#col-q2
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#qualifying-q2]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: in minutes / seconds / ...
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/qualifying#col-q3
    '@type': Column
    name: q3
    belongsToTable: tables/qualifying
    sqlType: TEXT
    position: 9
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: qualifying.q3
    evidence: [references/database-schema#qualifying]
    altLabel: qualifying 3
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7397
      nullCount: 5251
      distinctCount: 2066
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: ''
      maxValue: '2:09.776'
      description: 'Stored as text in 1 form (of 2146 non-NULL rows): like `1:35.766` (2118 rows). Min and Max compare these values as text, not by size.'
    claim:
    - '@id': tables/qualifying#col-q3-description
      '@type': Claim
      statement: time in qualifying 3
      about: tables/qualifying#col-q3
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#qualifying-q3]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/qualifying#col-q3-unit
      '@type': Claim
      statement: 'Unit: minutes / seconds'
      about: tables/qualifying#col-q3
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#qualifying-q3]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: in minutes / seconds / ...
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [qualifyId]
foreignKey: [mappings/qualifying-constructorid-to-constructors, mappings/qualifying-driverid-to-drivers, mappings/qualifying-raceid-to-races]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 7397
claim:
- '@id': tables/qualifying#row-meaning
  '@type': Claim
  statement: A single row records one driver's qualifying session result for a specific race, including their car number, final grid position, and lap times from each qualifying segment.
  about: tables/qualifying
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#qualifying, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/qualifying#table-description
  '@type': Claim
  statement: This table stores the qualifying results for Formula 1 races, with one row per driver per race. It links to the races, drivers, and constructors tables via foreign keys. The q1, q2, and q3 columns hold the best lap times from each qualifying segment, with null or empty values indicating the driver did not participate in that segment.
  about: tables/qualifying
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#qualifying, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `qualifying`

- **row meaning** (candidate, hypothesized, model-proposal): A single row records one driver's qualifying session result for a specific race, including their car number, final grid position, and lap times from each qualifying segment.
- **table description** (candidate, hypothesized, model-proposal): This table stores the qualifying results for Formula 1 races, with one row per driver per race. It links to the races, drivers, and constructors tables via foreign keys. The q1, q2, and q3 columns hold the best lap times from each qualifying segment, with null or empty values indicating the driver did not participate in that segment.

Each row is one [qualifying result](../concepts/qualifying-result.md) (candidate): A qualifying result is a driver's qualifying session result for a race, including grid position and lap times.

Rows: 7397.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `qualifyId` | INTEGER | PK | 0 | 7397 | 1 | 7419 |  | the unique identification number identifying qualifying (accepted, documented, verbatim) |
| `raceId` | INTEGER | FK | 0 | 339 | 1 | 982 |  | the identification number identifying each race (accepted, documented, verbatim) <br> refers to concept [race](../concepts/race.md): race for which the qualifying result is recorded (candidate); a race is named by `races.name` |
| `driverId` | INTEGER | FK | 0 | 151 | 1 | 841 |  | the identification number identifying each driver (accepted, documented, verbatim) <br> refers to concept [driver](../concepts/driver.md): driver whose qualifying result is recorded (candidate); a driver is named by `drivers.forename`, `drivers.surname` |
| `constructorId` | INTEGER | FK | 0 | 41 | 1 | 210 |  | The identification number identifying each constructor (team) that the driver raced for in the qualifying session. (candidate, hypothesized, model-proposal) <br> refers to concept [constructor](../concepts/constructor.md): constructor the driver raced for in qualifying (candidate); a constructor is named by `constructors.name` |
| `number` | INTEGER |  | 0 | 48 | 0 | 99 |  | The car number assigned to the driver for the qualifying session. (candidate, hypothesized, model-proposal) |
| `position` | INTEGER |  | 0 | 28 | 1 | 28 |  | position or track of circuit (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity; a rank within `raceId`. The final grid position is a rank within each race, so summing positions across rows is not meaningful. (candidate, hypothesized, model-proposal, data fit: 7397 of 7397 hold (Rows whose `position` is a whole number from 1 that no other row of the same `raceId` holds); a fit, not a proof of how it aggregates) Note: The data fit it (Rows whose `position` is a whole number from 1 that no other row of the same `raceId` holds), which supports but does not establish how the value aggregates. <br> measurement of concept [finishing position](../concepts/finishing-position.md): grid position of the driver in qualifying (candidate) |
| `q1` | TEXT |  | 117 | 6635 | 16:42.640 (as text) | 2:33.885 (as text) |  | time in qualifying 1 (accepted, documented, verbatim) <br> Unit: minutes / seconds (candidate, documented, model-extraction, data check not-possible) Quote: “in minutes / seconds / ...” |
| `q2` | TEXT |  | 3807 | 3403 |  | 2:12.470 (as text) |  | time in qualifying 2 (accepted, documented, verbatim) <br> Unit: minutes / seconds (candidate, documented, model-extraction, data check not-possible) Quote: “in minutes / seconds / ...” |
| `q3` | TEXT |  | 5251 | 2066 |  | 2:09.776 (as text) |  | time in qualifying 3 (accepted, documented, verbatim) <br> Unit: minutes / seconds (candidate, documented, model-extraction, data check not-possible) Quote: “in minutes / seconds / ...” |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `q1`: Stored as text in 1 form (of 7280 non-NULL rows): like `1:20.888` (7280 rows). Min and Max compare these values as text, not by size. `q2`: Stored as text in 2 forms (of 3590 non-NULL rows): like `1:15.150` (3566 rows), like `1:48:552` (1 rows). Min and Max compare these values as text, not by size. `q3`: Stored as text in 1 form (of 2146 non-NULL rows): like `1:35.766` (2118 rows). Min and Max compare these values as text, not by size.

Documented alternative names: `q1`: qualifying 1; `q2`: qualifying 2; `q3`: qualifying 3

## Relationships

- [qualifying.constructorId → constructors.constructorId](../mappings/qualifying-constructorid-to-constructors.md) (accepted, declared): *constructor* (inverse *qualifying entries*), the `constructors` row is the constructor the driver raced for in qualifying ([constructor](../concepts/constructor.md))
- [qualifying.driverId → drivers.driverId](../mappings/qualifying-driverid-to-drivers.md) (accepted, declared): *driver* (inverse *qualifying entries*), the `drivers` row is the driver whose qualifying result is recorded ([driver](../concepts/driver.md))
- [qualifying.raceId → races.raceId](../mappings/qualifying-raceid-to-races.md) (accepted, declared): *race* (inverse *qualifying entries*), the `races` row is the race for which the qualifying result is recorded ([race](../concepts/race.md))
