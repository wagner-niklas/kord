---
type: table
title: store locations
description: PostgreSQL table store locations with 15 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/regional-sales/
'@id': tables/store-locations
'@type': Table
isPartOf: ./
page: tables/store-locations.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://regional-sales/store locations
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/store-locations#col-storeid
    '@type': Column
    name: storeid
    belongsToTable: tables/store-locations
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: store locations.storeid
    evidence: [references/database-schema#store-locations]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 367
      nullCount: 0
      distinctCount: 367
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 367
    claim:
    - '@id': tables/store-locations#col-storeid-description
      '@type': Claim
      statement: unique store id
      about: tables/store-locations#col-storeid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#store-locations-storeid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/store-locations#col-city-name
    '@type': Column
    name: City Name
    belongsToTable: tables/store-locations
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: store locations.City Name
    evidence: [references/database-schema#store-locations]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 367
      nullCount: 0
      distinctCount: 351
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Abilene
      maxValue: York
    claim:
    - '@id': tables/store-locations#col-city-name-description
      '@type': Claim
      statement: The name of the city where the store is located.
      about: tables/store-locations#col-city-name
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#store-locations, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/store-locations#col-county
    '@type': Column
    name: county
    belongsToTable: tables/store-locations
    sqlType: text
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: store locations.county
    evidence: [references/database-schema#store-locations]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 367
      nullCount: 0
      distinctCount: 228
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Ada County
      maxValue: Yellowstone County
      frequentValue:
      - {'@type': ValueCount, storedValue: Los Angeles County, valueRowCount: 16}
      - {'@type': ValueCount, storedValue: Cook County, valueRowCount: 11}
      - {'@type': ValueCount, storedValue: Orange County, valueRowCount: 9}
      frequentValuesComplete: false
    claim:
    - '@id': tables/store-locations#col-county-description
      '@type': Claim
      statement: full county name
      about: tables/store-locations#col-county
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#store-locations-county]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/store-locations#col-statecode
    '@type': Column
    name: statecode
    belongsToTable: tables/store-locations
    sqlType: text
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: store locations.statecode
    evidence: [references/database-schema#store-locations]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 367
      nullCount: 0
      distinctCount: 45
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: AL
      maxValue: WI
    claim:
    - '@id': tables/store-locations#col-statecode-description
      '@type': Claim
      statement: The two-letter abbreviation for the state, which references the Regions table.
      about: tables/store-locations#col-statecode
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#store-locations, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/store-locations#col-state
    '@type': Column
    name: state
    belongsToTable: tables/store-locations
    sqlType: text
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: store locations.state
    evidence: [references/database-schema#store-locations]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 367
      nullCount: 0
      distinctCount: 45
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Alabama
      maxValue: Wisconsin
      frequentValue:
      - {'@type': ValueCount, storedValue: California, valueRowCount: 74}
      - {'@type': ValueCount, storedValue: Texas, valueRowCount: 38}
      - {'@type': ValueCount, storedValue: Illinois, valueRowCount: 30}
      - {'@type': ValueCount, storedValue: Florida, valueRowCount: 25}
      - {'@type': ValueCount, storedValue: New York, valueRowCount: 20}
      - {'@type': ValueCount, storedValue: Colorado, valueRowCount: 13}
      - {'@type': ValueCount, storedValue: Indiana, valueRowCount: 13}
      - {'@type': ValueCount, storedValue: Arizona, valueRowCount: 10}
      - {'@type': ValueCount, storedValue: Connecticut, valueRowCount: 10}
      - {'@type': ValueCount, storedValue: North Carolina, valueRowCount: 9}
      frequentValuesComplete: false
    claim:
    - '@id': tables/store-locations#col-state-description
      '@type': Claim
      statement: full state name
      about: tables/store-locations#col-state
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#store-locations-state]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/store-locations#col-type
    '@type': Column
    name: type
    belongsToTable: tables/store-locations
    sqlType: text
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: store locations.type
    evidence: [references/database-schema#store-locations]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 367
      nullCount: 0
      distinctCount: 10
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Borough
      maxValue: 'Urban County '
      frequentValue:
      - {'@type': ValueCount, storedValue: City, valueRowCount: 292}
      - {'@type': ValueCount, storedValue: Township, valueRowCount: 33}
      - {'@type': ValueCount, storedValue: Town, valueRowCount: 18}
      - {'@type': ValueCount, storedValue: CDP, valueRowCount: 14}
      - {'@type': ValueCount, storedValue: Borough, valueRowCount: 5}
      - {'@type': ValueCount, storedValue: Consolidated Government, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Metropolitan Government, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Other, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Unified Government, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 'Urban County ', valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/store-locations#col-type-description
      '@type': Claim
      statement: type of the store
      about: tables/store-locations#col-type
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#store-locations-type]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/store-locations#col-latitude
    '@type': Column
    name: latitude
    belongsToTable: tables/store-locations
    sqlType: real
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: store locations.latitude
    evidence: [references/database-schema#store-locations]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 367
      nullCount: 0
      distinctCount: 365
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '21.32435', '@type': 'xsd:decimal'}
      maxValue: {'@value': '47.97898', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/store-locations#col-latitude-description
      '@type': Claim
      statement: The latitude coordinate of the store location.
      about: tables/store-locations#col-latitude
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#store-locations, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/store-locations#col-longitude
    '@type': Column
    name: longitude
    belongsToTable: tables/store-locations
    sqlType: real
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: store locations.longitude
    evidence: [references/database-schema#store-locations]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 367
      nullCount: 0
      distinctCount: 367
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '-157.84764', '@type': 'xsd:decimal'}
      maxValue: {'@value': '-71.05977', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/store-locations#col-longitude-description
      '@type': Claim
      statement: The longitude coordinate of the store location, which together with latitude forms the detailed position.
      about: tables/store-locations#col-longitude
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#store-locations-longitude]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: 'coordinates or detailed position: (Latitude, Longitude)'
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/store-locations#col-areacode
    '@type': Column
    name: areacode
    belongsToTable: tables/store-locations
    sqlType: bigint
    position: 9
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: store locations.areacode
    evidence: [references/database-schema#store-locations]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 367
      nullCount: 0
      distinctCount: 177
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 202
      maxValue: 979
    claim:
    - '@id': tables/store-locations#col-areacode-description
      '@type': Claim
      statement: The telephone area code associated with the store's location.
      about: tables/store-locations#col-areacode
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#store-locations, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/store-locations#col-population
    '@type': Column
    name: population
    belongsToTable: tables/store-locations
    sqlType: bigint
    position: 10
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: store locations.population
    evidence: [references/database-schema#store-locations]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 367
      nullCount: 0
      distinctCount: 361
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 100242
      maxValue: 8550405
    claim:
    - '@id': tables/store-locations#col-population-description
      '@type': Claim
      statement: The population of the area where the store is located.
      about: tables/store-locations#col-population
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#store-locations, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/store-locations#col-population-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Population is a count of people in an area, and summing over non-overlapping areas gives the total population.'
      about: tables/store-locations#col-population
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#store-locations, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/store-locations#col-household-income
    '@type': Column
    name: Household Income
    belongsToTable: tables/store-locations
    sqlType: bigint
    position: 11
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: store locations.Household Income
    evidence: [references/database-schema#store-locations]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 367
      nullCount: 0
      distinctCount: 362
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 3113535
    claim:
    - '@id': tables/store-locations#col-household-income-description
      '@type': Claim
      statement: The household income figure for the area, likely an aggregate measure.
      about: tables/store-locations#col-household-income
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#store-locations, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/store-locations#col-household-income-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Household income is an aggregate amount for an area, and summing over non-overlapping areas gives a total income figure.'
      about: tables/store-locations#col-household-income
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#store-locations, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/store-locations#col-median-income
    '@type': Column
    name: Median Income
    belongsToTable: tables/store-locations
    sqlType: bigint
    position: 12
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: store locations.Median Income
    evidence: [references/database-schema#store-locations]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 367
      nullCount: 0
      distinctCount: 357
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 114098
    claim:
    - '@id': tables/store-locations#col-median-income-description
      '@type': Claim
      statement: The median income for the area.
      about: tables/store-locations#col-median-income
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#store-locations, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/store-locations#col-median-income-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Median income is a statistical average, so summing over rows is not meaningful.'
      about: tables/store-locations#col-median-income
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#store-locations, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/store-locations#col-land-area
    '@type': Column
    name: Land Area
    belongsToTable: tables/store-locations
    sqlType: bigint
    position: 13
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: store locations.Land Area
    evidence: [references/database-schema#store-locations]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 367
      nullCount: 0
      distinctCount: 362
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 16556713
      maxValue: 1935873371
    claim:
    - '@id': tables/store-locations#col-land-area-description
      '@type': Claim
      statement: The land area of the location, with no documented unit.
      about: tables/store-locations#col-land-area
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#store-locations, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/store-locations#col-land-area-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Land area is a physical extent of a location, and summing over non-overlapping areas gives the total land area.'
      about: tables/store-locations#col-land-area
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#store-locations, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/store-locations#col-water-area
    '@type': Column
    name: Water Area
    belongsToTable: tables/store-locations
    sqlType: bigint
    position: 14
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: store locations.Water Area
    evidence: [references/database-schema#store-locations]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 367
      nullCount: 0
      distinctCount: 346
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 852118618
    claim:
    - '@id': tables/store-locations#col-water-area-description
      '@type': Claim
      statement: The water area of the location, with no documented unit.
      about: tables/store-locations#col-water-area
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#store-locations, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/store-locations#col-water-area-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Water area is a physical extent of a location, and summing over non-overlapping areas gives the total water area.'
      about: tables/store-locations#col-water-area
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#store-locations, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/store-locations#col-time-zone
    '@type': Column
    name: Time Zone
    belongsToTable: tables/store-locations
    sqlType: text
    position: 15
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: store locations.Time Zone
    evidence: [references/database-schema#store-locations]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 367
      nullCount: 0
      distinctCount: 9
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: America/Boise
      maxValue: Pacific/Honolulu
      frequentValue:
      - {'@type': ValueCount, storedValue: America/Chicago, valueRowCount: 112}
      - {'@type': ValueCount, storedValue: America/New York, valueRowCount: 111}
      - {'@type': ValueCount, storedValue: America/Los Angeles, valueRowCount: 95}
      - {'@type': ValueCount, storedValue: America/Denver, valueRowCount: 21}
      - {'@type': ValueCount, storedValue: America/Indiana/Indianapolis, valueRowCount: 10}
      - {'@type': ValueCount, storedValue: America/Phoenix, valueRowCount: 10}
      - {'@type': ValueCount, storedValue: America/Detroit, valueRowCount: 6}
      - {'@type': ValueCount, storedValue: America/Boise, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Pacific/Honolulu, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/store-locations#col-time-zone-description
      '@type': Claim
      statement: The time zone in which the store is located.
      about: tables/store-locations#col-time-zone
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#store-locations, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [storeid]
foreignKey: [mappings/store-locations-statecode-to-regions]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 367
claim:
- '@id': tables/store-locations#row-meaning
  '@type': Claim
  statement: Each row represents a store location, identified by a unique StoreID, with its geographic, demographic, and administrative attributes.
  about: tables/store-locations
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#store-locations, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/store-locations#table-description
  '@type': Claim
  statement: The table contains information about store locations, including their city, county, state, geographic coordinates, area code, population, income statistics, land and water areas, and time zone. It appears to be a reference table for store locations, with each row corresponding to a distinct store.
  about: tables/store-locations
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#store-locations, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/store-locations#gap-4
  '@type': KnowledgeGap
  label: Meaning of AreaCode
  description: What does `store locations.areacode` represent?
  scope: scopes/snapshot-v1
  about: [tables/store-locations#col-areacode]
- '@id': tables/store-locations#gap-5
  '@type': KnowledgeGap
  label: Units of Latitude and Longitude
  description: Which units do `store locations.latitude` and `store locations.longitude` use?
  scope: scopes/snapshot-v1
  about: [tables/store-locations#col-latitude, tables/store-locations#col-longitude]
---

# Table `store locations`

- **row meaning** (candidate, hypothesized, model-proposal): Each row represents a store location, identified by a unique StoreID, with its geographic, demographic, and administrative attributes.
- **table description** (candidate, hypothesized, model-proposal): The table contains information about store locations, including their city, county, state, geographic coordinates, area code, population, income statistics, land and water areas, and time zone. It appears to be a reference table for store locations, with each row corresponding to a distinct store.

Each row is one [store location](../concepts/store-location.md) (candidate): A store location is identified by a unique store ID and has geographic, demographic, and administrative attributes.

Rows: 367.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `storeid` | bigint | PK | 0 | 367 | 1 | 367 |  | unique store id (accepted, documented, verbatim) |
| `City Name` | text |  | 0 | 351 | Abilene | York |  | The name of the city where the store is located. (candidate, hypothesized, model-proposal) |
| `county` | text |  | 0 | 228 | Ada County | Yellowstone County | 3 most frequent of 228 values, 9% of the non-NULL rows: `Los Angeles County` (16), `Cook County` (11), `Orange County` (9) | full county name (accepted, documented, verbatim) |
| `statecode` | text | FK | 0 | 45 | AL | WI |  | The two-letter abbreviation for the state, which references the Regions table. (candidate, hypothesized, model-proposal) <br> refers to concept [state](../concepts/state.md): state where the store is located (candidate); a state is named by `regions.state` |
| `state` | text |  | 0 | 45 | Alabama | Wisconsin | 10 most frequent of 45 values, 65% of the non-NULL rows: `California` (74), `Texas` (38), `Illinois` (30), `Florida` (25), `New York` (20), `Colorado` (13), `Indiana` (13), `Arizona` (10), `Connecticut` (10), `North Carolina` (9) | full state name (accepted, documented, verbatim) <br> names concept [state](../concepts/state.md): full name of the state where the store is located (candidate) |
| `type` | text |  | 0 | 10 | Borough | Urban County  | all 10 values: `City` (292), `Township` (33), `Town` (18), `CDP` (14), `Borough` (5), `Consolidated Government` (1), `Metropolitan Government` (1), `Other` (1), `Unified Government` (1), `Urban County ` (1) | type of the store (accepted, documented, verbatim) <br> documented codes: `City`; `Town`; `CDP` = customer data platform; `Unified Government`; `Consolidated Government`; `Other`; `Township`; `Urban County `; `Borough`; `Metropolitan Government` ([codes with quotes](../values/store-locations-col-type.md)) |
| `latitude` | real |  | 0 | 365 | 21.32435 | 47.97898 |  | The latitude coordinate of the store location. (candidate, hypothesized, model-proposal) |
| `longitude` | real |  | 0 | 367 | -157.84764 | -71.05977 |  | The longitude coordinate of the store location, which together with latitude forms the detailed position. (candidate, documented, model-extraction, data check not-possible) Quote: “coordinates or detailed position: (Latitude, Longitude)” |
| `areacode` | bigint |  | 0 | 177 | 202 | 979 |  | The telephone area code associated with the store's location. (candidate, hypothesized, model-proposal) |
| `population` | bigint |  | 0 | 361 | 100242 | 8550405 |  | The population of the area where the store is located. (candidate, hypothesized, model-proposal) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Population is a count of people in an area, and summing over non-overlapping areas gives the total population. (candidate, hypothesized, model-proposal, data check not-possible) |
| `Household Income` | bigint |  | 0 | 362 | 0 | 3113535 |  | The household income figure for the area, likely an aggregate measure. (candidate, hypothesized, model-proposal) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Household income is an aggregate amount for an area, and summing over non-overlapping areas gives a total income figure. (candidate, hypothesized, model-proposal, data check not-possible) |
| `Median Income` | bigint |  | 0 | 357 | 0 | 114098 |  | The median income for the area. (candidate, hypothesized, model-proposal) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Median income is a statistical average, so summing over rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `Land Area` | bigint |  | 0 | 362 | 16556713 | 1935873371 |  | The land area of the location, with no documented unit. (candidate, hypothesized, model-proposal) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Land area is a physical extent of a location, and summing over non-overlapping areas gives the total land area. (candidate, hypothesized, model-proposal, data check not-possible) |
| `Water Area` | bigint |  | 0 | 346 | 0 | 852118618 |  | The water area of the location, with no documented unit. (candidate, hypothesized, model-proposal) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Water area is a physical extent of a location, and summing over non-overlapping areas gives the total water area. (candidate, hypothesized, model-proposal, data check not-possible) |
| `Time Zone` | text |  | 0 | 9 | America/Boise | Pacific/Honolulu | all 9 values: `America/Chicago` (112), `America/New York` (111), `America/Los Angeles` (95), `America/Denver` (21), `America/Indiana/Indianapolis` (10), `America/Phoenix` (10), `America/Detroit` (6), `America/Boise` (1), `Pacific/Honolulu` (1) | The time zone in which the store is located. (candidate, hypothesized, model-proposal) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [sales orders._storeid → store locations.storeid](../mappings/sales-orders-storeid-to-store-locations.md) (accepted, declared): *store* (inverse *orders*), the `store locations` row is the store associated with the order ([store location](../concepts/store-location.md))
- [store locations.statecode → regions.statecode](../mappings/store-locations-statecode-to-regions.md) (accepted, declared): *state* (inverse *store locations*), the `regions` row is the state where the store is located ([state](../concepts/state.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`sales orders`](../tables/sales-orders.md) to [`customers`](../tables/customers.md), [`products`](../tables/products.md), [`sales team`](../tables/sales-team.md); `sales orders` rows per `store locations` row that has any (`sales orders._storeid`: 21.8 on average).

## Open questions

Raised by the builder model; the documentation does not answer them.

- What does `store locations.areacode` represent? Affects: store locations.areacode.
- Which units do `store locations.latitude` and `store locations.longitude` use? Affects: store locations.latitude, store locations.longitude.

## Values and rules

- Values: [Codes of store locations.type](../values/store-locations-col-type.md)
