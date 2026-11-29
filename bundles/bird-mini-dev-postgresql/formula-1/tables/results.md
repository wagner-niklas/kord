---
type: table
title: results
description: PostgreSQL table results with 18 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/formula-1/
'@id': tables/results
'@type': Table
isPartOf: ./
page: tables/results.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://formula-1/results
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/results#col-resultid
    '@type': Column
    name: resultid
    belongsToTable: tables/results
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: results.resultid
    evidence: [references/database-schema#results]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23179
      nullCount: 0
      distinctCount: 23179
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 23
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
    name: raceid
    belongsToTable: tables/results
    sqlType: bigint
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: results.raceid
    evidence: [references/database-schema#results]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23179
      nullCount: 0
      distinctCount: 948
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2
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
    name: driverid
    belongsToTable: tables/results
    sqlType: bigint
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: results.driverid
    evidence: [references/database-schema#results]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23179
      nullCount: 0
      distinctCount: 839
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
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
    name: constructorid
    belongsToTable: tables/results
    sqlType: bigint
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: results.constructorid
    evidence: [references/database-schema#results]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23179
      nullCount: 0
      distinctCount: 207
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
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
    sqlType: bigint
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: results.number
    evidence: [references/database-schema#results]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23179
      nullCount: 6
      distinctCount: 128
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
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
    sqlType: bigint
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: results.grid
    evidence: [references/database-schema#results]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23179
      nullCount: 0
      distinctCount: 35
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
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
    sqlType: bigint
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: results.position
    evidence: [references/database-schema#results]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23179
      nullCount: 10326
      distinctCount: 33
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 33
      frequentValue:
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 958}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 958}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 956}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 954}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 951}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 947}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 927}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 899}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 864}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 806}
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
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity; a rank within `raceid`. Finishing position is a rank within a race, so summing it is not meaningful.'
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
        populationSize: 12853
        validValueCount: 12703
        invalidValueCount: 150
        sqlQuery: WITH r AS (SELECT "position" AS v, COUNT(*) OVER (PARTITION BY "raceid", "position") AS c FROM "results" WHERE "position" IS NOT NULL) SELECT COUNT(*), COALESCE(SUM(CASE WHEN c = 1 AND v >= 1 AND v = CAST(v AS BIGINT) THEN 1 ELSE 0 END), 0) FROM r
        description: Rows whose `position` is a whole number from 1 that no other row of the same `raceid` holds.
      aggregation: non-additive
      rankWithin: [tables/results#col-raceid]
      assessment: {'@type': Assessment, supportState: unknown, rationale: 'The data fit it (Rows whose `position` is a whole number from 1 that no other row of the same `raceid` holds), which supports but does not establish how the value aggregates.'}
  - '@id': tables/results#col-positiontext
    '@type': Column
    name: positiontext
    belongsToTable: tables/results
    sqlType: text
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: results.positiontext
    evidence: [references/database-schema#results]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23179
      nullCount: 0
      distinctCount: 39
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '1'
      maxValue: W
      frequentValue:
      - {'@type': ValueCount, storedValue: R, valueRowCount: 8322}
      - {'@type': ValueCount, storedValue: F, valueRowCount: 1360}
      - {'@type': ValueCount, storedValue: '3', valueRowCount: 958}
      - {'@type': ValueCount, storedValue: '4', valueRowCount: 958}
      - {'@type': ValueCount, storedValue: '2', valueRowCount: 956}
      - {'@type': ValueCount, storedValue: '5', valueRowCount: 954}
      - {'@type': ValueCount, storedValue: '1', valueRowCount: 951}
      - {'@type': ValueCount, storedValue: '6', valueRowCount: 947}
      - {'@type': ValueCount, storedValue: '7', valueRowCount: 927}
      - {'@type': ValueCount, storedValue: '8', valueRowCount: 899}
      frequentValuesComplete: false
    claim:
    - '@id': tables/results#col-positiontext-description
      '@type': Claim
      statement: The finishing position expressed as text, which may include non-numeric values such as 'R' for retired or 'F' for failed to qualify.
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
    name: positionorder
    belongsToTable: tables/results
    sqlType: bigint
    position: 9
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: results.positionorder
    evidence: [references/database-schema#results]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23179
      nullCount: 0
      distinctCount: 39
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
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
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity; a rank within `raceid`. Finishing order is a rank within a race, so summing it is not meaningful.'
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
        populationSize: 23179
        validValueCount: 22955
        invalidValueCount: 224
        sqlQuery: WITH r AS (SELECT "positionorder" AS v, COUNT(*) OVER (PARTITION BY "raceid", "positionorder") AS c FROM "results" WHERE "positionorder" IS NOT NULL) SELECT COUNT(*), COALESCE(SUM(CASE WHEN c = 1 AND v >= 1 AND v = CAST(v AS BIGINT) THEN 1 ELSE 0 END), 0) FROM r
        description: Rows whose `positionorder` is a whole number from 1 that no other row of the same `raceid` holds.
      aggregation: non-additive
      rankWithin: [tables/results#col-raceid]
      assessment: {'@type': Assessment, supportState: unknown, rationale: 'The data fit it (Rows whose `positionorder` is a whole number from 1 that no other row of the same `raceid` holds), which supports but does not establish how the value aggregates.'}
  - '@id': tables/results#col-points
    '@type': Column
    name: points
    belongsToTable: tables/results
    sqlType: real
    position: 10
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: results.points
    evidence: [references/database-schema#results]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23179
      nullCount: 0
      distinctCount: 33
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '50.0', '@type': 'xsd:decimal'}
      frequentValue:
      - {'@type': ValueCount, storedValue: {'@value': '0.0', '@type': 'xsd:decimal'}, valueRowCount: 16737}
      - {'@type': ValueCount, storedValue: {'@value': '2.0', '@type': 'xsd:decimal'}, valueRowCount: 950}
      - {'@type': ValueCount, storedValue: {'@value': '4.0', '@type': 'xsd:decimal'}, valueRowCount: 937}
      - {'@type': ValueCount, storedValue: {'@value': '6.0', '@type': 'xsd:decimal'}, valueRowCount: 921}
      - {'@type': ValueCount, storedValue: {'@value': '1.0', '@type': 'xsd:decimal'}, valueRowCount: 891}
      - {'@type': ValueCount, storedValue: {'@value': '3.0', '@type': 'xsd:decimal'}, valueRowCount: 806}
      - {'@type': ValueCount, storedValue: {'@value': '10.0', '@type': 'xsd:decimal'}, valueRowCount: 445}
      - {'@type': ValueCount, storedValue: {'@value': '9.0', '@type': 'xsd:decimal'}, valueRowCount: 437}
      - {'@type': ValueCount, storedValue: {'@value': '8.0', '@type': 'xsd:decimal'}, valueRowCount: 311}
      - {'@type': ValueCount, storedValue: {'@value': '12.0', '@type': 'xsd:decimal'}, valueRowCount: 142}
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
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Championship points are an amount awarded per race result and can be summed across results.'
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
    sqlType: bigint
    position: 11
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: results.laps
    evidence: [references/database-schema#results]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23179
      nullCount: 0
      distinctCount: 172
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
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
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Laps is a count of laps completed by a driver in a race and can be summed across results.'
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
    sqlType: text
    position: 12
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: results.time
    evidence: [references/database-schema#results]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23179
      nullCount: 17390
      distinctCount: 5588
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '+0.01'
      maxValue: '+9.966'
      description: 'Stored as text in 4 forms (of 5789 non-NULL rows): like `+0.7` (3159 rows), like `+8:22.19` (1674 rows), like `3:00:03.7` (948 rows), like `+ 25.6` (2 rows). Min and Max compare these values as text, not by size.'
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
  - '@id': tables/results#col-milliseconds
    '@type': Column
    name: milliseconds
    belongsToTable: tables/results
    sqlType: bigint
    position: 13
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: results.milliseconds
    evidence: [references/database-schema#results]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23179
      nullCount: 17391
      distinctCount: 5751
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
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
    - '@id': tables/results#col-milliseconds-unit
      '@type': Claim
      statement: 'Unit: milliseconds'
      about: tables/results#col-milliseconds
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#results-milliseconds]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: the actual finishing time of drivers in milliseconds
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/results#col-milliseconds-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Finishing time in milliseconds is a duration that can be summed across results.'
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
    name: fastestlap
    belongsToTable: tables/results
    sqlType: bigint
    position: 14
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: results.fastestlap
    evidence: [references/database-schema#results]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23179
      nullCount: 18185
      distinctCount: 77
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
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
  - '@id': tables/results#col-rank
    '@type': Column
    name: rank
    belongsToTable: tables/results
    sqlType: bigint
    position: 15
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: results.rank
    evidence: [references/database-schema#results]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23179
      nullCount: 18057
      distinctCount: 25
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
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
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity; a rank within `raceid`. Rank is a position within a race, so summing it is not meaningful.'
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
        populationSize: 5122
        validValueCount: 4994
        invalidValueCount: 128
        sqlQuery: WITH r AS (SELECT "rank" AS v, COUNT(*) OVER (PARTITION BY "raceid", "rank") AS c FROM "results" WHERE "rank" IS NOT NULL) SELECT COUNT(*), COALESCE(SUM(CASE WHEN c = 1 AND v >= 1 AND v = CAST(v AS BIGINT) THEN 1 ELSE 0 END), 0) FROM r
        description: Rows whose `rank` is a whole number from 1 that no other row of the same `raceid` holds.
      aggregation: non-additive
      rankWithin: [tables/results#col-raceid]
      assessment: {'@type': Assessment, supportState: unknown, rationale: 'The data check holds for 4994 of 5122 tested; too few to confirm, too many to reject.'}
  - '@id': tables/results#col-fastestlaptime
    '@type': Column
    name: fastestlaptime
    belongsToTable: tables/results
    sqlType: text
    position: 16
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: results.fastestlaptime
    evidence: [references/database-schema#results]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23179
      nullCount: 18185
      distinctCount: 4709
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '1:07.411'
      maxValue: '3:22.300'
      description: 'Stored as text in 1 form (of 4994 non-NULL rows): like `1:14.117` (4994 rows). Min and Max compare these values as text, not by size.'
    claim:
    - '@id': tables/results#col-fastestlaptime-description
      '@type': Claim
      statement: The time of the driver's fastest lap, where a smaller value indicates a faster lap and thus a higher rank.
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
    name: fastestlapspeed
    belongsToTable: tables/results
    sqlType: text
    position: 17
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: results.fastestlapspeed
    evidence: [references/database-schema#results]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23179
      nullCount: 18185
      distinctCount: 4794
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '100.615'
      maxValue: '91.610'
      description: 'Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
    claim:
    - '@id': tables/results#col-fastestlapspeed-description
      '@type': Claim
      statement: The speed achieved during the fastest lap, expressed in kilometers per hour.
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
    name: statusid
    belongsToTable: tables/results
    sqlType: bigint
    position: 18
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: results.statusid
    evidence: [references/database-schema#results]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 23179
      nullCount: 0
      distinctCount: 131
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 136
    claim:
    - '@id': tables/results#col-statusid-description
      '@type': Claim
      statement: The identifier for the status of the race result, with its category description appearing in the status table.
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
  primaryKey: [resultid]
foreignKey: [mappings/results-constructorid-to-constructors, mappings/results-driverid-to-drivers, mappings/results-raceid-to-races, mappings/results-statusid-to-status]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 23179
claim:
- '@id': tables/results#row-meaning
  '@type': Claim
  statement: A single row records the result of one driver in one race, including their grid position, finishing position, points, laps, and timing details.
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
  statement: The results table contains one row per driver per race, capturing the outcome of each race entry. It links to races, drivers, constructors, and status tables via foreign keys. The table includes both final classification data and performance metrics such as fastest lap information.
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

- **row meaning** (candidate, hypothesized, model-proposal): A single row records the result of one driver in one race, including their grid position, finishing position, points, laps, and timing details.
- **table description** (candidate, hypothesized, model-proposal): The results table contains one row per driver per race, capturing the outcome of each race entry. It links to races, drivers, constructors, and status tables via foreign keys. The table includes both final classification data and performance metrics such as fastest lap information.

Each row is one [race result](../concepts/race-result.md) (candidate): A race result is the result of a driver in a race, including grid, finishing position, points, laps, and timing details.

Rows: 23179.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `resultid` | bigint | PK | 0 | 23179 | 23 | 23661 |  | the unique identification number identifying race result (accepted, documented, verbatim) |
| `raceid` | bigint | FK | 0 | 948 | 2 | 982 |  | the identification number identifying the race (accepted, documented, verbatim) <br> refers to concept [race](../concepts/race.md): race for which the result is recorded (candidate); a race is named by `races.name` |
| `driverid` | bigint | FK | 0 | 839 | 1 | 841 |  | the identification number identifying the driver (accepted, documented, verbatim) <br> refers to concept [driver](../concepts/driver.md): driver who achieved the race result (candidate); a driver is named by `drivers.forename`, `drivers.surname` |
| `constructorid` | bigint | FK | 0 | 207 | 1 | 210 |  | the identification number identifying which constructors (accepted, documented, verbatim) <br> refers to concept [constructor](../concepts/constructor.md): constructor that achieved the race result (candidate); a constructor is named by `constructors.name` |
| `number` | bigint |  | 6 | 128 | 0 | 208 |  | The car number assigned to the driver for the race. (candidate, hypothesized, model-proposal) |
| `grid` | bigint |  | 0 | 35 | 0 | 34 |  | the number identifying the area where cars are set into a grid formation in order to start the race. (accepted, documented, verbatim) |
| `position` | bigint |  | 10326 | 33 | 1 | 33 | 10 most frequent of 33 values, 71% of the non-NULL rows: `3` (958), `4` (958), `2` (956), `5` (954), `1` (951), `6` (947), `7` (927), `8` (899), `9` (864), `10` (806) | The finishing position or track of circuits (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity; a rank within `raceid`. Finishing position is a rank within a race, so summing it is not meaningful. (candidate, hypothesized, model-proposal, data fit: 12703 of 12853 hold (Rows whose `position` is a whole number from 1 that no other row of the same `raceid` holds); a fit, not a proof of how it aggregates) Note: The data fit it (Rows whose `position` is a whole number from 1 that no other row of the same `raceid` holds), which supports but does not establish how the value aggregates. <br> measurement of concept [finishing position](../concepts/finishing-position.md): finishing position of the driver in the race (candidate) |
| `positiontext` | text |  | 0 | 39 | 1 | W | 10 most frequent of 39 values, 74% of the non-NULL rows: `R` (8322), `F` (1360), `3` (958), `4` (958), `2` (956), `5` (954), `1` (951), `6` (947), `7` (927), `8` (899) | The finishing position expressed as text, which may include non-numeric values such as 'R' for retired or 'F' for failed to qualify. (candidate, hypothesized, model-proposal) |
| `positionorder` | bigint |  | 0 | 39 | 1 | 39 |  | the finishing order of positions (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity; a rank within `raceid`. Finishing order is a rank within a race, so summing it is not meaningful. (candidate, hypothesized, model-proposal, data fit: 22955 of 23179 hold (Rows whose `positionorder` is a whole number from 1 that no other row of the same `raceid` holds); a fit, not a proof of how it aggregates) Note: The data fit it (Rows whose `positionorder` is a whole number from 1 that no other row of the same `raceid` holds), which supports but does not establish how the value aggregates. |
| `points` | real |  | 0 | 33 | 0.0 | 50.0 | 10 most frequent of 33 values, 97% of the non-NULL rows: `0.0` (16737), `2.0` (950), `4.0` (937), `6.0` (921), `1.0` (891), `3.0` (806), `10.0` (445), `9.0` (437), `8.0` (311), `12.0` (142) | The number of championship points awarded to the driver for this race result. (candidate, hypothesized, model-proposal) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Championship points are an amount awarded per race result and can be summed across results. (candidate, hypothesized, model-proposal, data check not-possible) <br> measurement of concept [points](../concepts/points.md): points awarded to the driver for the race result (candidate) |
| `laps` | bigint |  | 0 | 172 | 0 | 200 |  | lap number (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Laps is a count of laps completed by a driver in a race and can be summed across results. (candidate, hypothesized, model-proposal, data check not-possible) |
| `time` | text |  | 17390 | 5588 | +0.01 (as text) | +9.966 (as text) |  | finish time (accepted, documented, verbatim) <br> time of concept [race time](../concepts/race-time.md): finish time of the driver in the race (candidate) |
| `milliseconds` | bigint |  | 17391 | 5751 | 1474899 | 15090540 |  | the actual finishing time of drivers in milliseconds (accepted, documented, verbatim) <br> Unit: milliseconds (candidate, documented, model-extraction, data check not-possible) Quote: “the actual finishing time of drivers in milliseconds” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Finishing time in milliseconds is a duration that can be summed across results. (candidate, hypothesized, model-proposal, data check not-possible) |
| `fastestlap` | bigint |  | 18185 | 77 | 2 | 78 |  | fastest lap number (accepted, documented, verbatim) |
| `rank` | bigint |  | 18057 | 25 | 0 | 24 |  | starting rank positioned by fastest lap speed (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity; a rank within `raceid`. Rank is a position within a race, so summing it is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible: 4994 of 5122 hold (Rows whose `rank` is a whole number from 1 that no other row of the same `raceid` holds)) Note: The data check holds for 4994 of 5122 tested; too few to confirm, too many to reject. |
| `fastestlaptime` | text |  | 18185 | 4709 | 1:07.411 (as text) | 3:22.300 (as text) |  | The time of the driver's fastest lap, where a smaller value indicates a faster lap and thus a higher rank. (candidate, documented, model-extraction, data check not-possible) Quote: “faster (smaller in the value) "fastestLapTime" leads to higher rank (smaller is higher rank)” <br> Scale: faster (smaller in the value) "fastestLapTime" leads to higher rank (smaller is higher rank) (candidate, documented, model-extraction, data check not-possible) Quote: “faster (smaller in the value) "fastestLapTime" leads to higher rank (smaller is higher rank)” <br> time of concept [lap time (laptimes, results)](../concepts/lap-time.md): fastest lap time of the driver in the race (candidate) |
| `fastestlapspeed` | text |  | 18185 | 4794 | 100.615 (as text) | 91.610 (as text) |  | The speed achieved during the fastest lap, expressed in kilometers per hour. (candidate, documented, model-extraction, data check not-possible) Quote: “(km / h)” <br> Unit: km / h (candidate, documented, model-extraction, data check not-possible) Quote: “(km / h)” |
| `statusid` | bigint | FK | 0 | 131 | 1 | 136 |  | The identifier for the status of the race result, with its category description appearing in the status table. (candidate, documented, model-extraction, data check not-possible) Quote: “its category description appear in the table status” <br> refers to concept [status](../concepts/status.md): status of the race result (candidate); a status is named by `status.status` |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `time`: Stored as text in 4 forms (of 5789 non-NULL rows): like `+0.7` (3159 rows), like `+8:22.19` (1674 rows), like `3:00:03.7` (948 rows), like `+ 25.6` (2 rows). Min and Max compare these values as text, not by size. `fastestlaptime`: Stored as text in 1 form (of 4994 non-NULL rows): like `1:14.117` (4994 rows). Min and Max compare these values as text, not by size. `fastestlapspeed`: Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).

## Relationships

- [results.constructorid → constructors.constructorid](../mappings/results-constructorid-to-constructors.md) (accepted, declared): *constructor* (inverse *results*), the `constructors` row is the constructor that achieved the race result ([constructor](../concepts/constructor.md))
- [results.driverid → drivers.driverid](../mappings/results-driverid-to-drivers.md) (accepted, declared): *driver* (inverse *results*), the `drivers` row is the driver who achieved the race result ([driver](../concepts/driver.md))
- [results.raceid → races.raceid](../mappings/results-raceid-to-races.md) (accepted, declared): *race* (inverse *results*), the `races` row is the race for which the result is recorded ([race](../concepts/race.md))
- [results.statusid → status.statusid](../mappings/results-statusid-to-status.md) (accepted, declared): *status* (inverse *results*), the `status` row is the status of the race result ([status](../concepts/status.md))
