---
type: table
title: results
description: SQLite table results with 18 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/formula-1/
'@id': tables/results
'@type': Table
isPartOf: ./
page: tables/results.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://formula-1/results
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/results#col-resultid
    '@type': Column
    name: resultId
    belongsToTable: tables/results
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: false
    datatype: xsd:integer
    label: results.resultId
    evidence: [references/database-schema#results]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23657
      nullCount: 0
      distinctCount: 23657
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 23661
    claim:
    - '@id': tables/results#col-resultid-description
      '@type': Claim
      statement: the unique identification number identifying race result
      about: tables/results#col-resultid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#results-resultid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/results#col-raceid
    '@type': Column
    name: raceId
    belongsToTable: tables/results
    sqlType: INTEGER
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: results.raceId
    evidence: [references/database-schema#results]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23657
      nullCount: 0
      distinctCount: 970
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 982
    claim:
    - '@id': tables/results#col-raceid-description
      '@type': Claim
      statement: the identification number identifying the race
      about: tables/results#col-raceid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#results-raceid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/results#col-driverid
    '@type': Column
    name: driverId
    belongsToTable: tables/results
    sqlType: INTEGER
    position: 3
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: results.driverId
    evidence: [references/database-schema#results]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23657
      nullCount: 0
      distinctCount: 840
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 841
    claim:
    - '@id': tables/results#col-driverid-description
      '@type': Claim
      statement: the identification number identifying the driver
      about: tables/results#col-driverid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#results-driverid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/results#col-constructorid
    '@type': Column
    name: constructorId
    belongsToTable: tables/results
    sqlType: INTEGER
    position: 4
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: results.constructorId
    evidence: [references/database-schema#results]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23657
      nullCount: 0
      distinctCount: 207
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 210
    claim:
    - '@id': tables/results#col-constructorid-description
      '@type': Claim
      statement: the identification number identifying which constructors
      about: tables/results#col-constructorid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#results-constructorid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/results#col-number
    '@type': Column
    name: number
    belongsToTable: tables/results
    sqlType: INTEGER
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: results.number
    evidence: [references/database-schema#results]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23657
      nullCount: 6
      distinctCount: 128
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 208
    claim:
    - '@id': tables/results#col-number-description
      '@type': Claim
      statement: The car number assigned to the driver for the race.
      about: tables/results#col-number
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#results, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/results#col-grid
    '@type': Column
    name: grid
    belongsToTable: tables/results
    sqlType: INTEGER
    position: 6
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: results.grid
    evidence: [references/database-schema#results]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23657
      nullCount: 0
      distinctCount: 35
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 34
    claim:
    - '@id': tables/results#col-grid-description
      '@type': Claim
      statement: the number identifying the area where cars are set into a grid formation in order to start the race.
      about: tables/results#col-grid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#results-grid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/results#col-position
    '@type': Column
    name: position
    belongsToTable: tables/results
    sqlType: INTEGER
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: results.position
    evidence: [references/database-schema#results]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23657
      nullCount: 10528
      distinctCount: 33
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 33
      frequentValue:
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 980}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 980}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 978}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 976}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 973}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 969}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 949}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 921}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 883}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 823}
      frequentValuesComplete: false
    claim:
    - '@id': tables/results#col-position-description
      '@type': Claim
      statement: The finishing position or track of circuits
      about: tables/results#col-position
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#results-position]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/results#col-position-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity; a rank within `raceId`. Finishing position is a rank within a race, so summing it over rows is not meaningful.'
      about: tables/results#col-position
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#results, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: passed
      profile:
        '@type': Profile
        snapshot: references/database-snapshot
        sampled: false
        populationSize: 13129
        validValueCount: 12979
        invalidValueCount: 150
        sqlQuery: WITH r AS (SELECT "position" AS v, COUNT(*) OVER (PARTITION BY "raceId", "position") AS c FROM "results" WHERE "position" IS NOT NULL) SELECT COUNT(*), COALESCE(SUM(CASE WHEN c = 1 AND v >= 1 AND v = CAST(v AS INTEGER) THEN 1 ELSE 0 END), 0) FROM r
        description: Rows whose `position` is a whole number from 1 that no other row of the same `raceId` holds.
      aggregation: non-additive
      rankWithin: [tables/results#col-raceid]
      assessment: {'@type': Assessment, supportState: unknown, rationale: 'The data fit it (Rows whose `position` is a whole number from 1 that no other row of the same `raceId` holds), which supports but does not establish how the value aggregates.'}
  - '@id': tables/results#col-positiontext
    '@type': Column
    name: positionText
    belongsToTable: tables/results
    sqlType: TEXT
    position: 8
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: results.positionText
    evidence: [references/database-schema#results]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23657
      nullCount: 0
      distinctCount: 39
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '1'
      maxValue: W
      frequentValue:
      - {'@type': ValueCount, storedValue: R, valueRowCount: 8495}
      - {'@type': ValueCount, storedValue: F, valueRowCount: 1368}
      - {'@type': ValueCount, storedValue: '3', valueRowCount: 980}
      - {'@type': ValueCount, storedValue: '4', valueRowCount: 980}
      - {'@type': ValueCount, storedValue: '2', valueRowCount: 978}
      - {'@type': ValueCount, storedValue: '5', valueRowCount: 976}
      - {'@type': ValueCount, storedValue: '1', valueRowCount: 973}
      - {'@type': ValueCount, storedValue: '6', valueRowCount: 969}
      - {'@type': ValueCount, storedValue: '7', valueRowCount: 949}
      - {'@type': ValueCount, storedValue: '8', valueRowCount: 921}
      frequentValuesComplete: false
    claim:
    - '@id': tables/results#col-positiontext-description
      '@type': Claim
      statement: The finishing position of the driver, which may be a numeric position or a code such as 'R' for retired or 'F' for failed to qualify.
      about: tables/results#col-positiontext
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#results, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/results#col-positionorder
    '@type': Column
    name: positionOrder
    belongsToTable: tables/results
    sqlType: INTEGER
    position: 9
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: results.positionOrder
    evidence: [references/database-schema#results]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23657
      nullCount: 0
      distinctCount: 39
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 39
    claim:
    - '@id': tables/results#col-positionorder-description
      '@type': Claim
      statement: the finishing order of positions
      about: tables/results#col-positionorder
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#results-positionorder]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/results#col-positionorder-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity; a rank within `raceId`. Finishing order is a rank within a race, so summing it over rows is not meaningful.'
      about: tables/results#col-positionorder
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#results, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: passed
      profile:
        '@type': Profile
        snapshot: references/database-snapshot
        sampled: false
        populationSize: 23657
        validValueCount: 23433
        invalidValueCount: 224
        sqlQuery: WITH r AS (SELECT "positionOrder" AS v, COUNT(*) OVER (PARTITION BY "raceId", "positionOrder") AS c FROM "results" WHERE "positionOrder" IS NOT NULL) SELECT COUNT(*), COALESCE(SUM(CASE WHEN c = 1 AND v >= 1 AND v = CAST(v AS INTEGER) THEN 1 ELSE 0 END), 0) FROM r
        description: Rows whose `positionOrder` is a whole number from 1 that no other row of the same `raceId` holds.
      aggregation: non-additive
      rankWithin: [tables/results#col-raceid]
      assessment: {'@type': Assessment, supportState: unknown, rationale: 'The data fit it (Rows whose `positionOrder` is a whole number from 1 that no other row of the same `raceId` holds), which supports but does not establish how the value aggregates.'}
  - '@id': tables/results#col-points
    '@type': Column
    name: points
    belongsToTable: tables/results
    sqlType: REAL
    position: 10
    required: true
    declaredNotNull: true
    datatype: xsd:double
    label: results.points
    evidence: [references/database-schema#results]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23657
      nullCount: 0
      distinctCount: 33
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '50.0', '@type': 'xsd:decimal'}
      frequentValue:
      - {'@type': ValueCount, storedValue: {'@value': '0.0', '@type': 'xsd:decimal'}, valueRowCount: 17037}
      - {'@type': ValueCount, storedValue: {'@value': '2.0', '@type': 'xsd:decimal'}, valueRowCount: 972}
      - {'@type': ValueCount, storedValue: {'@value': '4.0', '@type': 'xsd:decimal'}, valueRowCount: 959}
      - {'@type': ValueCount, storedValue: {'@value': '6.0', '@type': 'xsd:decimal'}, valueRowCount: 943}
      - {'@type': ValueCount, storedValue: {'@value': '1.0', '@type': 'xsd:decimal'}, valueRowCount: 913}
      - {'@type': ValueCount, storedValue: {'@value': '3.0', '@type': 'xsd:decimal'}, valueRowCount: 820}
      - {'@type': ValueCount, storedValue: {'@value': '10.0', '@type': 'xsd:decimal'}, valueRowCount: 467}
      - {'@type': ValueCount, storedValue: {'@value': '9.0', '@type': 'xsd:decimal'}, valueRowCount: 437}
      - {'@type': ValueCount, storedValue: {'@value': '8.0', '@type': 'xsd:decimal'}, valueRowCount: 326}
      - {'@type': ValueCount, storedValue: {'@value': '12.0', '@type': 'xsd:decimal'}, valueRowCount: 150}
      frequentValuesComplete: false
    claim:
    - '@id': tables/results#col-points-description
      '@type': Claim
      statement: The number of championship points awarded to the driver for this race result.
      about: tables/results#col-points
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#results, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/results#col-points-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Points are awarded per race result and can be summed across races for a driver or team.'
      about: tables/results#col-points
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#results, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/results#col-laps
    '@type': Column
    name: laps
    belongsToTable: tables/results
    sqlType: INTEGER
    position: 11
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: results.laps
    evidence: [references/database-schema#results]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23657
      nullCount: 0
      distinctCount: 172
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 200
    claim:
    - '@id': tables/results#col-laps-description
      '@type': Claim
      statement: lap number
      about: tables/results#col-laps
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#results-laps]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/results#col-laps-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Laps completed in a race is a count that can be summed over rows, e.g., total laps completed by a driver.'
      about: tables/results#col-laps
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#results, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/results#col-time
    '@type': Column
    name: time
    belongsToTable: tables/results
    sqlType: TEXT
    position: 12
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: results.time
    evidence: [references/database-schema#results]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23657
      nullCount: 17696
      distinctCount: 5755
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: + 1:06.7
      maxValue: '4:04:39.537'
      description: 'Stored as text in 4 forms (of 5961 non-NULL rows): like `+0.7` (3264 rows), like `+8:22.19` (1719 rows), like `3:00:03.7` (970 rows), like `+ 25.6` (2 rows). Min and Max compare these values as text, not by size.'
    claim:
    - '@id': tables/results#col-time-description
      '@type': Claim
      statement: finish time
      about: tables/results#col-time
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#results-time]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/results#col-time-format
      '@type': Claim
      statement: 'Format: minutes: seconds.millionsecond'
      about: tables/results#col-time
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#results-time]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: 'Only the time of the champion shows in the format of "minutes: seconds.millionsecond", the time of the other drivers shows as "seconds.millionsecond"'
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/results#col-milliseconds
    '@type': Column
    name: milliseconds
    belongsToTable: tables/results
    sqlType: INTEGER
    position: 13
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: results.milliseconds
    evidence: [references/database-schema#results]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23657
      nullCount: 17697
      distinctCount: 5923
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1474899
      maxValue: 15090540
    claim:
    - '@id': tables/results#col-milliseconds-description
      '@type': Claim
      statement: the actual finishing time of drivers in milliseconds
      about: tables/results#col-milliseconds
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#results-milliseconds]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/results#col-milliseconds-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Finishing time in milliseconds is a duration that can be summed over rows, e.g., total race time across races.'
      about: tables/results#col-milliseconds
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#results, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/results#col-fastestlap
    '@type': Column
    name: fastestLap
    belongsToTable: tables/results
    sqlType: INTEGER
    position: 14
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: results.fastestLap
    evidence: [references/database-schema#results]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23657
      nullCount: 18389
      distinctCount: 77
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 2
      maxValue: 78
    claim:
    - '@id': tables/results#col-fastestlap-description
      '@type': Claim
      statement: fastest lap number
      about: tables/results#col-fastestlap
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#results-fastestlap]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/results#col-fastestlap-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Fastest lap number is a rank-like indicator of the fastest lap within a race, not a summable quantity.'
      about: tables/results#col-fastestlap
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#results, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: failed
      profile:
        '@type': Profile
        snapshot: references/database-snapshot
        sampled: false
        populationSize: 5268
        validValueCount: 2564
        invalidValueCount: 2704
        sqlQuery: WITH r AS (SELECT "fastestLap" AS v, COUNT(*) OVER (PARTITION BY "raceId", "fastestLap") AS c FROM "results" WHERE "fastestLap" IS NOT NULL) SELECT COUNT(*), COALESCE(SUM(CASE WHEN c = 1 AND v >= 1 AND v = CAST(v AS INTEGER) THEN 1 ELSE 0 END), 0) FROM r
        description: Rows whose `fastestLap` is a whole number from 1 that no other row of the same `raceId` holds.
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown, rationale: The data contradict the rank within `raceId` (2564 of 5268 tested hold); it is left out.}
  - '@id': tables/results#col-rank
    '@type': Column
    name: rank
    belongsToTable: tables/results
    sqlType: INTEGER
    position: 15
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: results.rank
    evidence: [references/database-schema#results]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23657
      nullCount: 18246
      distinctCount: 25
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 24
    claim:
    - '@id': tables/results#col-rank-description
      '@type': Claim
      statement: starting rank positioned by fastest lap speed
      about: tables/results#col-rank
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#results-rank]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/results#col-rank-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity; a rank within `raceId`. Rank is a position within a race, so summing it over rows is not meaningful.'
      about: tables/results#col-rank
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#results, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      profile:
        '@type': Profile
        snapshot: references/database-snapshot
        sampled: false
        populationSize: 5411
        validValueCount: 5268
        invalidValueCount: 143
        sqlQuery: WITH r AS (SELECT "rank" AS v, COUNT(*) OVER (PARTITION BY "raceId", "rank") AS c FROM "results" WHERE "rank" IS NOT NULL) SELECT COUNT(*), COALESCE(SUM(CASE WHEN c = 1 AND v >= 1 AND v = CAST(v AS INTEGER) THEN 1 ELSE 0 END), 0) FROM r
        description: Rows whose `rank` is a whole number from 1 that no other row of the same `raceId` holds.
      aggregation: non-additive
      rankWithin: [tables/results#col-raceid]
      assessment: {'@type': Assessment, supportState: unknown, rationale: 'The data check holds for 5268 of 5411 tested; too few to confirm, too many to reject.'}
  - '@id': tables/results#col-fastestlaptime
    '@type': Column
    name: fastestLapTime
    belongsToTable: tables/results
    sqlType: TEXT
    position: 16
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: results.fastestLapTime
    evidence: [references/database-schema#results]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23657
      nullCount: 18389
      distinctCount: 4955
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '1:07.411'
      maxValue: '3:22.300'
      description: 'Stored as text in 1 form (of 5268 non-NULL rows): like `1:14.117` (5268 rows). Min and Max compare these values as text, not by size.'
    claim:
    - '@id': tables/results#col-fastestlaptime-description
      '@type': Claim
      statement: The time of the driver's fastest lap, where a smaller value indicates a faster lap and a higher rank.
      about: tables/results#col-fastestlaptime
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#results-fastestlaptime]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: faster (smaller in the value) "fastestLapTime" leads to higher rank (smaller is higher rank)
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/results#col-fastestlaptime-scale
      '@type': Claim
      statement: 'Scale: faster (smaller in the value) "fastestLapTime" leads to higher rank (smaller is higher rank)'
      about: tables/results#col-fastestlaptime
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#results-fastestlaptime]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: faster (smaller in the value) "fastestLapTime" leads to higher rank (smaller is higher rank)
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/results#col-fastestlapspeed
    '@type': Column
    name: fastestLapSpeed
    belongsToTable: tables/results
    sqlType: TEXT
    position: 17
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: results.fastestLapSpeed
    evidence: [references/database-schema#results]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23657
      nullCount: 18389
      distinctCount: 5045
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '100.615'
      maxValue: '91.610'
      description: 'Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
    claim:
    - '@id': tables/results#col-fastestlapspeed-description
      '@type': Claim
      statement: The speed of the driver's fastest lap, expressed in kilometers per hour.
      about: tables/results#col-fastestlapspeed
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#results-fastestlapspeed]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: (km / h)
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/results#col-fastestlapspeed-unit
      '@type': Claim
      statement: 'Unit: km / h'
      about: tables/results#col-fastestlapspeed
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#results-fastestlapspeed]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: (km / h)
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/results#col-statusid
    '@type': Column
    name: statusId
    belongsToTable: tables/results
    sqlType: INTEGER
    position: 18
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: results.statusId
    evidence: [references/database-schema#results]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23657
      nullCount: 0
      distinctCount: 132
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 136
    claim:
    - '@id': tables/results#col-statusid-description
      '@type': Claim
      statement: The status of the driver's race result, with its category description appearing in the status table.
      about: tables/results#col-statusid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#results-statusid]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: its category description appear in the table status
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [resultId]
foreignKey: [mappings/results-constructorid-to-constructors, mappings/results-driverid-to-drivers, mappings/results-raceid-to-races, mappings/results-statusid-to-status]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 23657
claim:
- '@id': tables/results#row-meaning
  '@type': Claim
  statement: A single row represents the result of one driver in one race, including their starting grid position, finishing position, points, laps, and race time.
  about: tables/results
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#results, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/results#table-description
  '@type': Claim
  statement: The results table contains the outcome of each driver's participation in each race, linking to the race, driver, constructor, and status tables. It records the starting grid position, finishing position, points awarded, laps completed, race time, and fastest lap details for each driver-race combination.
  about: tables/results
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#results, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `results`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents the result of one driver in one race, including their starting grid position, finishing position, points, laps, and race time.
- **table description** (candidate, hypothesized, model-proposal): The results table contains the outcome of each driver's participation in each race, linking to the race, driver, constructor, and status tables. It records the starting grid position, finishing position, points awarded, laps completed, race time, and fastest lap details for each driver-race combination.

Each row is one [race result](../concepts/race-result.md) (candidate): A race result is the outcome of a driver in a race, including grid, finishing position, points, laps, and time.

Rows: 23657.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `resultId` | INTEGER | PK | 0 | 23657 | 1 | 23661 |  | the unique identification number identifying race result (accepted, documented, verbatim) |
| `raceId` | INTEGER | FK | 0 | 970 | 1 | 982 |  | the identification number identifying the race (accepted, documented, verbatim) <br> refers to concept [race](../concepts/race.md): race for which the result is recorded (candidate); a race is named by `races.name` |
| `driverId` | INTEGER | FK | 0 | 840 | 1 | 841 |  | the identification number identifying the driver (accepted, documented, verbatim) <br> refers to concept [driver](../concepts/driver.md): driver whose race result is recorded (candidate); a driver is named by `drivers.forename`, `drivers.surname` |
| `constructorId` | INTEGER | FK | 0 | 207 | 1 | 210 |  | the identification number identifying which constructors (accepted, documented, verbatim) <br> refers to concept [constructor](../concepts/constructor.md): constructor the driver raced for in the race (candidate); a constructor is named by `constructors.name` |
| `number` | INTEGER |  | 6 | 128 | 0 | 208 |  | The car number assigned to the driver for the race. (candidate, hypothesized, model-proposal) |
| `grid` | INTEGER |  | 0 | 35 | 0 | 34 |  | the number identifying the area where cars are set into a grid formation in order to start the race. (accepted, documented, verbatim) |
| `position` | INTEGER |  | 10528 | 33 | 1 | 33 | 10 most frequent of 33 values, 71% of the non-NULL rows: `3` (980), `4` (980), `2` (978), `5` (976), `1` (973), `6` (969), `7` (949), `8` (921), `9` (883), `10` (823) | The finishing position or track of circuits (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity; a rank within `raceId`. Finishing position is a rank within a race, so summing it over rows is not meaningful. (candidate, hypothesized, model-proposal, data fit: 12979 of 13129 hold (Rows whose `position` is a whole number from 1 that no other row of the same `raceId` holds); a fit, not a proof of how it aggregates) Note: The data fit it (Rows whose `position` is a whole number from 1 that no other row of the same `raceId` holds), which supports but does not establish how the value aggregates. <br> measurement of concept [finishing position](../concepts/finishing-position.md): finishing position of the driver in the race (candidate) |
| `positionText` | TEXT |  | 0 | 39 | 1 | W | 10 most frequent of 39 values, 74% of the non-NULL rows: `R` (8495), `F` (1368), `3` (980), `4` (980), `2` (978), `5` (976), `1` (973), `6` (969), `7` (949), `8` (921) | The finishing position of the driver, which may be a numeric position or a code such as 'R' for retired or 'F' for failed to qualify. (candidate, hypothesized, model-proposal) <br> names concept [finishing position](../concepts/finishing-position.md): text representation of the finishing position, may include codes like 'R' (candidate) |
| `positionOrder` | INTEGER |  | 0 | 39 | 1 | 39 |  | the finishing order of positions (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity; a rank within `raceId`. Finishing order is a rank within a race, so summing it over rows is not meaningful. (candidate, hypothesized, model-proposal, data fit: 23433 of 23657 hold (Rows whose `positionOrder` is a whole number from 1 that no other row of the same `raceId` holds); a fit, not a proof of how it aggregates) Note: The data fit it (Rows whose `positionOrder` is a whole number from 1 that no other row of the same `raceId` holds), which supports but does not establish how the value aggregates. <br> measurement of concept [finishing position](../concepts/finishing-position.md): finishing order of positions (candidate) |
| `points` | REAL |  | 0 | 33 | 0.0 | 50.0 | 10 most frequent of 33 values, 97% of the non-NULL rows: `0.0` (17037), `2.0` (972), `4.0` (959), `6.0` (943), `1.0` (913), `3.0` (820), `10.0` (467), `9.0` (437), `8.0` (326), `12.0` (150) | The number of championship points awarded to the driver for this race result. (candidate, hypothesized, model-proposal) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Points are awarded per race result and can be summed across races for a driver or team. (candidate, hypothesized, model-proposal, data check not-possible) |
| `laps` | INTEGER |  | 0 | 172 | 0 | 200 |  | lap number (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Laps completed in a race is a count that can be summed over rows, e.g., total laps completed by a driver. (candidate, hypothesized, model-proposal, data check not-possible) |
| `time` | TEXT |  | 17696 | 5755 | + 1:06.7 (as text) | 4:04:39.537 (as text) |  | finish time (accepted, documented, verbatim) <br> Format: minutes: seconds.millionsecond (candidate, documented, model-extraction, data check not-possible) Quote: “Only the time of the champion shows in the format of "minutes: seconds.millionsecond", the time of the other drivers shows as "seconds.millionsecond"” <br> time of concept [race time](../concepts/race-time.md): finish time of the driver in the race (candidate) |
| `milliseconds` | INTEGER |  | 17697 | 5923 | 1474899 | 15090540 |  | the actual finishing time of drivers in milliseconds (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Finishing time in milliseconds is a duration that can be summed over rows, e.g., total race time across races. (candidate, hypothesized, model-proposal, data check not-possible) <br> measurement of concept [race time](../concepts/race-time.md): finish time of the driver in milliseconds (candidate) |
| `fastestLap` | INTEGER |  | 18389 | 77 | 2 | 78 |  | fastest lap number (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Fastest lap number is a rank-like indicator of the fastest lap within a race, not a summable quantity. (candidate, hypothesized, model-proposal, data check failed: 2564 of 5268 hold (Rows whose `fastestLap` is a whole number from 1 that no other row of the same `raceId` holds)) Note: The data contradict the rank within `raceId` (2564 of 5268 tested hold); it is left out. |
| `rank` | INTEGER |  | 18246 | 25 | 0 | 24 |  | starting rank positioned by fastest lap speed (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity; a rank within `raceId`. Rank is a position within a race, so summing it over rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible: 5268 of 5411 hold (Rows whose `rank` is a whole number from 1 that no other row of the same `raceId` holds)) Note: The data check holds for 5268 of 5411 tested; too few to confirm, too many to reject. |
| `fastestLapTime` | TEXT |  | 18389 | 4955 | 1:07.411 (as text) | 3:22.300 (as text) |  | The time of the driver's fastest lap, where a smaller value indicates a faster lap and a higher rank. (candidate, documented, model-extraction, data check not-possible) Quote: “faster (smaller in the value) "fastestLapTime" leads to higher rank (smaller is higher rank)” <br> Scale: faster (smaller in the value) "fastestLapTime" leads to higher rank (smaller is higher rank) (candidate, documented, model-extraction, data check not-possible) Quote: “faster (smaller in the value) "fastestLapTime" leads to higher rank (smaller is higher rank)” <br> time of concept [lap time (lapTimes, results)](../concepts/lap-time.md): time of the driver's fastest lap in the race (candidate) |
| `fastestLapSpeed` | TEXT |  | 18389 | 5045 | 100.615 (as text) | 91.610 (as text) |  | The speed of the driver's fastest lap, expressed in kilometers per hour. (candidate, documented, model-extraction, data check not-possible) Quote: “(km / h)” <br> Unit: km / h (candidate, documented, model-extraction, data check not-possible) Quote: “(km / h)” <br> measurement of concept [lap time (lapTimes, results)](../concepts/lap-time.md): speed of the driver's fastest lap in km/h (candidate) |
| `statusId` | INTEGER | FK | 0 | 132 | 1 | 136 |  | The status of the driver's race result, with its category description appearing in the status table. (candidate, documented, model-extraction, data check not-possible) Quote: “its category description appear in the table status” <br> refers to concept [race result status](../concepts/race-result-status.md): status of the driver's race result (candidate); a race result status is named by `status.status` |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `time`: Stored as text in 4 forms (of 5961 non-NULL rows): like `+0.7` (3264 rows), like `+8:22.19` (1719 rows), like `3:00:03.7` (970 rows), like `+ 25.6` (2 rows). Min and Max compare these values as text, not by size. `fastestLapTime`: Stored as text in 1 form (of 5268 non-NULL rows): like `1:14.117` (5268 rows). Min and Max compare these values as text, not by size. `fastestLapSpeed`: Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).

## Relationships

- [results.constructorId → constructors.constructorId](../mappings/results-constructorid-to-constructors.md) (accepted, declared): *constructor* (inverse *results*), the `constructors` row is the constructor the driver raced for in the race ([constructor](../concepts/constructor.md))
- [results.driverId → drivers.driverId](../mappings/results-driverid-to-drivers.md) (accepted, declared): *driver* (inverse *results*), the `drivers` row is the driver whose race result is recorded ([driver](../concepts/driver.md))
- [results.raceId → races.raceId](../mappings/results-raceid-to-races.md) (accepted, declared): *race* (inverse *results*), the `races` row is the race for which the result is recorded ([race](../concepts/race.md))
- [results.statusId → status.statusId](../mappings/results-statusid-to-status.md) (accepted, declared): *status* (inverse *results*), the `status` row is the status of the driver's race result ([race result status](../concepts/race-result-status.md))
