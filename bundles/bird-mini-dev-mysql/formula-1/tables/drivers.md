---
type: table
title: drivers
description: MySQL table drivers with 9 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/formula-1/
'@id': tables/drivers
'@type': Table
isPartOf: ./
page: tables/drivers.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: mysql://formula-1/drivers
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/drivers#col-driverid
    '@type': Column
    name: driverId
    belongsToTable: tables/drivers
    sqlType: int
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: drivers.driverId
    evidence: [references/database-schema#drivers]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 840
      nullCount: 0
      distinctCount: 840
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 1
      maxValue: 841
    claim:
    - '@id': tables/drivers#col-driverid-description
      '@type': Claim
      statement: the unique identification number identifying each driver
      about: tables/drivers#col-driverid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#drivers-driverid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/drivers#col-driverref
    '@type': Column
    name: driverRef
    belongsToTable: tables/drivers
    sqlType: varchar(256)
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: drivers.driverRef
    evidence: [references/database-schema#drivers]
    altLabel: driver reference name
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 840
      nullCount: 0
      distinctCount: 840
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: Cannoc
      maxValue: zunino
    claim:
    - '@id': tables/drivers#col-driverref-description
      '@type': Claim
      statement: A short text reference name for the driver, as indicated by the expanded name 'driver reference name'.
      about: tables/drivers#col-driverref
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#drivers-driverref]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: driver reference name
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/drivers#col-number
    '@type': Column
    name: number
    belongsToTable: tables/drivers
    sqlType: int
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: drivers.number
    evidence: [references/database-schema#drivers]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 840
      nullCount: 804
      distinctCount: 36
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 2
      maxValue: 99
    claim:
    - '@id': tables/drivers#col-number-description
      '@type': Claim
      statement: The race number assigned to the driver, which is often missing for many drivers.
      about: tables/drivers#col-number
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#drivers, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/drivers#col-code
    '@type': Column
    name: code
    belongsToTable: tables/drivers
    sqlType: text
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: drivers.code
    evidence: [references/database-schema#drivers]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 840
      nullCount: 757
      distinctCount: 80
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: ALB
      maxValue: ZON
    claim:
    - '@id': tables/drivers#col-code-description
      '@type': Claim
      statement: abbreviated code for drivers
      about: tables/drivers#col-code
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#drivers-code]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/drivers#col-code-missing-values
      '@type': Claim
      statement: 'Missing values (null or empty string): it doesn''t have code. Stored: 757 SQL NULL, 0 empty strings.'
      about: tables/drivers#col-code
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#drivers-code]
      lifecycle: accepted
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: passed
      quote: if "null" or empty, it means it doesn't have code
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/drivers#col-forename
    '@type': Column
    name: forename
    belongsToTable: tables/drivers
    sqlType: varchar(256)
    position: 5
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: drivers.forename
    evidence: [references/database-schema#drivers]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 840
      nullCount: 0
      distinctCount: 465
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: Adolf
      maxValue: Óscar
      frequentValue:
      - {'@type': ValueCount, storedValue: John, valueRowCount: 14}
      - {'@type': ValueCount, storedValue: Mike, valueRowCount: 14}
      - {'@type': ValueCount, storedValue: Peter, valueRowCount: 13}
      frequentValuesComplete: false
      collationDistinctCount: 461
      comparisonCollation: utf8mb4_0900_ai_ci
    claim:
    - '@id': tables/drivers#col-forename-description
      '@type': Claim
      statement: The first name of the driver.
      about: tables/drivers#col-forename
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#drivers, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/drivers#col-surname
    '@type': Column
    name: surname
    belongsToTable: tables/drivers
    sqlType: varchar(256)
    position: 6
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: drivers.surname
    evidence: [references/database-schema#drivers]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 840
      nullCount: 0
      distinctCount: 784
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: Abate
      maxValue: Étancelin
    claim:
    - '@id': tables/drivers#col-surname-description
      '@type': Claim
      statement: The last name or family name of the driver.
      about: tables/drivers#col-surname
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#drivers, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/drivers#col-dob
    '@type': Column
    name: dob
    belongsToTable: tables/drivers
    sqlType: date
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:date
    label: drivers.dob
    evidence: [references/database-schema#drivers]
    semanticRole: time
    altLabel: date of birth
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 840
      nullCount: 1
      distinctCount: 821
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: '1896-12-28'
      maxValue: '1998-10-29'
    claim:
    - '@id': tables/drivers#col-dob-description
      '@type': Claim
      statement: The date of birth of the driver, as indicated by the expanded name 'date of birth'.
      about: tables/drivers#col-dob
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#drivers-dob]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: date of birth
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/drivers#col-nationality
    '@type': Column
    name: nationality
    belongsToTable: tables/drivers
    sqlType: text
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: drivers.nationality
    evidence: [references/database-schema#drivers]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 840
      nullCount: 0
      distinctCount: 41
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: American
      maxValue: Venezuelan
      frequentValue:
      - {'@type': ValueCount, storedValue: British, valueRowCount: 162}
      - {'@type': ValueCount, storedValue: American, valueRowCount: 157}
      - {'@type': ValueCount, storedValue: Italian, valueRowCount: 99}
      - {'@type': ValueCount, storedValue: French, valueRowCount: 72}
      - {'@type': ValueCount, storedValue: German, valueRowCount: 49}
      - {'@type': ValueCount, storedValue: Brazilian, valueRowCount: 31}
      - {'@type': ValueCount, storedValue: Argentine, valueRowCount: 24}
      - {'@type': ValueCount, storedValue: Belgian, valueRowCount: 23}
      - {'@type': ValueCount, storedValue: South African, valueRowCount: 23}
      - {'@type': ValueCount, storedValue: Swiss, valueRowCount: 23}
      frequentValuesComplete: false
    claim:
    - '@id': tables/drivers#col-nationality-description
      '@type': Claim
      statement: nationality of drivers
      about: tables/drivers#col-nationality
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#drivers-nationality]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/drivers#col-url
    '@type': Column
    name: url
    belongsToTable: tables/drivers
    sqlType: varchar(256)
    position: 9
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: drivers.url
    evidence: [references/database-schema#drivers]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 840
      nullCount: 0
      distinctCount: 840
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: ''
      maxValue: http://en.wikipedia.org/wiki/Zsolt_Baumgartner
    claim:
    - '@id': tables/drivers#col-url-description
      '@type': Claim
      statement: the introduction website of the drivers
      about: tables/drivers#col-url
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#drivers-url]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [driverId]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 840
alternateKey:
- '@id': tables/drivers#key-1
  '@type': Key
  label: Declared unique key url
  keyKind: alternate
  keyColumn: [tables/drivers#col-url]
  declared: true
  evidence: [references/database-schema#drivers]
claim:
- '@id': tables/drivers#row-meaning
  '@type': Claim
  statement: Each row represents one Formula 1 driver, identified by a unique driverId and described by personal details such as name, date of birth, nationality, and a reference URL.
  about: tables/drivers
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#drivers, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/drivers#table-description
  '@type': Claim
  statement: The table stores information about individual Formula 1 drivers, including their unique identifier, a reference name, optional race number and code, personal details, and a link to an introductory website. It appears to cover a wide range of drivers, with many entries lacking a race number or code, and includes drivers from various nationalities.
  about: tables/drivers
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#drivers, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `drivers`

- **row meaning** (candidate, hypothesized, model-proposal): Each row represents one Formula 1 driver, identified by a unique driverId and described by personal details such as name, date of birth, nationality, and a reference URL.
- **table description** (candidate, hypothesized, model-proposal): The table stores information about individual Formula 1 drivers, including their unique identifier, a reference name, optional race number and code, personal details, and a link to an introductory website. It appears to cover a wide range of drivers, with many entries lacking a race number or code, and includes drivers from various nationalities.

Each row is one [driver](../concepts/driver.md) (candidate): A Formula 1 driver identified by driverId and described by personal details such as name, date of birth, nationality, and URL. Named by `forename`, `surname`.

Rows: 840.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `driverId` | int | PK | 0 | 840 | 1 | 841 |  | the unique identification number identifying each driver (accepted, documented, verbatim) |
| `driverRef` | varchar(256) |  | 0 | 840 | Cannoc | zunino |  | A short text reference name for the driver, as indicated by the expanded name 'driver reference name'. (candidate, documented, model-extraction, data check not-possible) Quote: “driver reference name” |
| `number` | int |  | 804 | 36 | 2 | 99 |  | The race number assigned to the driver, which is often missing for many drivers. (candidate, hypothesized, model-proposal) |
| `code` | text |  | 757 | 80 | ALB | ZON |  | abbreviated code for drivers (accepted, documented, verbatim) <br> missing-values: Missing values (null or empty string): it doesn't have code. Stored: 757 SQL NULL, 0 empty strings. (accepted, documented, model-extraction, data check passed) Quote: “if "null" or empty, it means it doesn't have code” |
| `forename` | varchar(256) |  | 0 | 465 | Adolf | Óscar | 3 most frequent of 465 values, 4% of the non-NULL rows: `John` (14), `Mike` (14), `Peter` (13) | The first name of the driver. (candidate, hypothesized, model-proposal) <br> names concept [driver](../concepts/driver.md): first name of the driver (candidate) |
| `surname` | varchar(256) |  | 0 | 784 | Abate | Étancelin |  | The last name or family name of the driver. (candidate, hypothesized, model-proposal) <br> names concept [driver](../concepts/driver.md): last name of the driver (candidate) |
| `dob` | date |  | 1 | 821 | 1896-12-28 | 1998-10-29 |  | The date of birth of the driver, as indicated by the expanded name 'date of birth'. (candidate, documented, model-extraction, data check not-possible) Quote: “date of birth” |
| `nationality` | text |  | 0 | 41 | American | Venezuelan | 10 most frequent of 41 values, 78% of the non-NULL rows: `British` (162), `American` (157), `Italian` (99), `French` (72), `German` (49), `Brazilian` (31), `Argentine` (24), `Belgian` (23), `South African` (23), `Swiss` (23) | nationality of drivers (accepted, documented, verbatim) |
| `url` | varchar(256) |  | 0 | 840 |  | http://en.wikipedia.org/wiki/Zsolt_Baumg… |  | the introduction website of the drivers (accepted, documented, verbatim) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Documented alternative names: `driverRef`: driver reference name; `dob`: date of birth

Declared unique keys: url

Values that differ only in case or surrounding spaces: MySQL compares `forename` under its collation utf8mb4_0900_ai_ci, in which `=`, `IN`, `GROUP BY` and `DISTINCT` treat its 465 stored values as 461 (case and accents ignored). Where the collation merges spellings, a filter or GROUP BY treats them as one value; everywhere else SQL compares the stored strings. That they mean the same is not documented.

## Relationships

- [driverStandings.driverId → drivers.driverId](../mappings/driverstandings-driverid-to-drivers.md) (accepted, declared): *driver* (inverse *driver standings*), the `drivers` row is the driver whose standing is recorded ([driver](../concepts/driver.md))
- [lapTimes.driverId → drivers.driverId](../mappings/laptimes-driverid-to-drivers.md) (accepted, declared): *driver* (inverse *lap times*), the `drivers` row is the driver who set the lap time ([driver](../concepts/driver.md))
- [pitStops.driverId → drivers.driverId](../mappings/pitstops-driverid-to-drivers.md) (accepted, declared): *driver* (inverse *pit stops*), the `drivers` row is the driver who made the pit stop ([driver](../concepts/driver.md))
- [qualifying.driverId → drivers.driverId](../mappings/qualifying-driverid-to-drivers.md) (accepted, declared): *driver* (inverse *qualifying entries*), the `drivers` row is the driver who participated in qualifying ([driver](../concepts/driver.md))
- [results.driverId → drivers.driverId](../mappings/results-driverid-to-drivers.md) (accepted, declared): *driver* (inverse *results*), the `drivers` row is the driver who achieved the race result ([driver](../concepts/driver.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`driverStandings`](../tables/driverstandings.md) to [`races`](../tables/races.md); `driverStandings` rows per `drivers` row that has any (`driverStandings.driverId`: 37.5 on average).
- through [`lapTimes`](../tables/laptimes.md) to [`races`](../tables/races.md); `lapTimes` rows per `drivers` row that has any (`lapTimes.driverId`: 3310.1 on average).
- through [`pitStops`](../tables/pitstops.md) to [`races`](../tables/races.md); `pitStops` rows per `drivers` row that has any (`pitStops.driverId`: 107.7 on average).
- through [`qualifying`](../tables/qualifying.md) to [`constructors`](../tables/constructors.md), [`races`](../tables/races.md); `qualifying` rows per `drivers` row that has any (`qualifying.driverId`: 46.1 on average).
- through [`results`](../tables/results.md) to [`constructors`](../tables/constructors.md), [`races`](../tables/races.md), [`status`](../tables/status.md); `results` rows per `drivers` row that has any (`results.driverId`: 27.6 on average).
