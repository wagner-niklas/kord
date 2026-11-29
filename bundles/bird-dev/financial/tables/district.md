---
type: table
title: district
description: SQLite table district with 16 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/financial/
'@id': tables/district
'@type': Table
isPartOf: ./
page: tables/district.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://financial/district
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/district#col-district-id
    '@type': Column
    name: district_id
    belongsToTable: tables/district
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: district.district_id
    evidence: [references/database-schema#district]
    primaryKeyPosition: 1
    semanticRole: identifier
    altLabel: location of branch
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 77
      nullCount: 0
      distinctCount: 77
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 77
    claim:
    - '@id': tables/district#col-district-id-description
      '@type': Claim
      statement: The primary key identifying each district, described as the location of the branch.
      about: tables/district#col-district-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#district-district-id]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: location of branch
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/district#col-a2
    '@type': Column
    name: A2
    belongsToTable: tables/district
    sqlType: TEXT
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: district.A2
    evidence: [references/database-schema#district]
    altLabel: district_name
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 77
      nullCount: 0
      distinctCount: 77
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: Benesov
      maxValue: Znojmo
    claim:
    - '@id': tables/district#col-a2-description
      '@type': Claim
      statement: The name of the district.
      about: tables/district#col-a2
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#district-a2]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: district_name
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/district#col-a3
    '@type': Column
    name: A3
    belongsToTable: tables/district
    sqlType: TEXT
    position: 3
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: district.A3
    evidence: [references/database-schema#district]
    altLabel: region
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 77
      nullCount: 0
      distinctCount: 8
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: Prague
      maxValue: west Bohemia
      frequentValue:
      - {'@type': ValueCount, storedValue: south Moravia, valueRowCount: 14}
      - {'@type': ValueCount, storedValue: central Bohemia, valueRowCount: 12}
      - {'@type': ValueCount, storedValue: east Bohemia, valueRowCount: 11}
      - {'@type': ValueCount, storedValue: north Moravia, valueRowCount: 11}
      - {'@type': ValueCount, storedValue: north Bohemia, valueRowCount: 10}
      - {'@type': ValueCount, storedValue: west Bohemia, valueRowCount: 10}
      - {'@type': ValueCount, storedValue: south Bohemia, valueRowCount: 8}
      - {'@type': ValueCount, storedValue: Prague, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/district#col-a3-description
      '@type': Claim
      statement: The region to which the district belongs.
      about: tables/district#col-a3
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#district-a3]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: region
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/district#col-a4
    '@type': Column
    name: A4
    belongsToTable: tables/district
    sqlType: TEXT
    position: 4
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: district.A4
    evidence: [references/database-schema#district]
    altLabel: number of inhabitants
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 77
      nullCount: 0
      distinctCount: 77
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '102609'
      maxValue: '95907'
      description: 'Stored as text: number stored as text; in the first 77 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
    claim:
    - '@id': tables/district#col-a4-description
      '@type': Claim
      statement: The number of inhabitants in the district.
      about: tables/district#col-a4
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#district-a4]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: number of inhabitants
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/district#col-a5
    '@type': Column
    name: A5
    belongsToTable: tables/district
    sqlType: TEXT
    position: 5
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: district.A5
    evidence: [references/database-schema#district]
    altLabel: no. of municipalities with inhabitants < 499
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 77
      nullCount: 0
      distinctCount: 53
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '0'
      maxValue: '99'
      description: 'Stored as text: number stored as text; in the first 77 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
    claim:
    - '@id': tables/district#col-a5-description
      '@type': Claim
      statement: municipality < district < region
      about: tables/district#col-a5
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#district-a5]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/district#col-a6
    '@type': Column
    name: A6
    belongsToTable: tables/district
    sqlType: TEXT
    position: 6
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: district.A6
    evidence: [references/database-schema#district]
    altLabel: no. of municipalities with inhabitants 500-1999
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 77
      nullCount: 0
      distinctCount: 36
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '0'
      maxValue: '8'
      description: 'Stored as text: number stored as text; in the first 77 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
    claim:
    - '@id': tables/district#col-a6-description
      '@type': Claim
      statement: municipality < district < region
      about: tables/district#col-a6
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#district-a6]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/district#col-a7
    '@type': Column
    name: A7
    belongsToTable: tables/district
    sqlType: TEXT
    position: 7
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: district.A7
    evidence: [references/database-schema#district]
    altLabel: no. of municipalities with inhabitants 2000-9999
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 77
      nullCount: 0
      distinctCount: 17
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '0'
      maxValue: '9'
      description: 'Stored as text: number stored as text; in the first 77 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
      frequentValue:
      - {'@type': ValueCount, storedValue: '4', valueRowCount: 12}
      - {'@type': ValueCount, storedValue: '6', valueRowCount: 11}
      - {'@type': ValueCount, storedValue: '7', valueRowCount: 10}
      - {'@type': ValueCount, storedValue: '5', valueRowCount: 9}
      - {'@type': ValueCount, storedValue: '10', valueRowCount: 5}
      - {'@type': ValueCount, storedValue: '3', valueRowCount: 5}
      - {'@type': ValueCount, storedValue: '8', valueRowCount: 5}
      - {'@type': ValueCount, storedValue: '0', valueRowCount: 4}
      - {'@type': ValueCount, storedValue: '1', valueRowCount: 3}
      - {'@type': ValueCount, storedValue: '2', valueRowCount: 3}
      frequentValuesComplete: false
    claim:
    - '@id': tables/district#col-a7-description
      '@type': Claim
      statement: municipality < district < region
      about: tables/district#col-a7
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#district-a7]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/district#col-a8
    '@type': Column
    name: A8
    belongsToTable: tables/district
    sqlType: INTEGER
    position: 8
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: district.A8
    evidence: [references/database-schema#district]
    altLabel: no. of municipalities with inhabitants > 10000
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 77
      nullCount: 0
      distinctCount: 6
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 5
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 34}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 23}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 12}
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 4}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/district#col-a8-description
      '@type': Claim
      statement: municipality < district < region
      about: tables/district#col-a8
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#district-a8]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/district#col-a9
    '@type': Column
    name: A9
    belongsToTable: tables/district
    sqlType: INTEGER
    position: 9
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: district.A9
    evidence: [references/database-schema#district]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 77
      nullCount: 0
      distinctCount: 11
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 11
      frequentValue:
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 14}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 12}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 11}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 10}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 4}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 2}
      - {'@type': ValueCount, storedValue: 11, valueRowCount: 2}
      frequentValuesComplete: false
    claim:
    - '@id': tables/district#col-a9-description
      '@type': Claim
      statement: The documented value description does not provide a usable meaning for this column.
      about: tables/district#col-a9
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#district-a9]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: not useful
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/district#col-a10
    '@type': Column
    name: A10
    belongsToTable: tables/district
    sqlType: REAL
    position: 10
    required: true
    declaredNotNull: true
    datatype: xsd:double
    label: district.A10
    evidence: [references/database-schema#district]
    altLabel: ratio of urban inhabitants
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 77
      nullCount: 0
      distinctCount: 70
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: {'@value': '33.9', '@type': 'xsd:decimal'}
      maxValue: {'@value': '100.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/district#col-a10-description
      '@type': Claim
      statement: The ratio of urban inhabitants in the district.
      about: tables/district#col-a10
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#district-a10]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: ratio of urban inhabitants
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/district#col-a10-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. It is a percentage (ratio of urban inhabitants), so summing across districts is not meaningful.'
      about: tables/district#col-a10
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#district, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/district#col-a11
    '@type': Column
    name: A11
    belongsToTable: tables/district
    sqlType: INTEGER
    position: 11
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: district.A11
    evidence: [references/database-schema#district]
    altLabel: average salary
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 77
      nullCount: 0
      distinctCount: 76
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 8110
      maxValue: 12541
    claim:
    - '@id': tables/district#col-a11-description
      '@type': Claim
      statement: The average salary in the district.
      about: tables/district#col-a11
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#district-a11]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: average salary
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/district#col-a11-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. It is an average salary, so summing across districts would not give a meaningful total.'
      about: tables/district#col-a11
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#district, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/district#col-a12
    '@type': Column
    name: A12
    belongsToTable: tables/district
    sqlType: REAL
    position: 12
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: district.A12
    evidence: [references/database-schema#district]
    altLabel: unemployment rate 1995
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 77
      nullCount: 1
      distinctCount: 41
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: {'@value': '0.2', '@type': 'xsd:decimal'}
      maxValue: {'@value': '7.3', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/district#col-a12-description
      '@type': Claim
      statement: The unemployment rate in 1995 for the district.
      about: tables/district#col-a12
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#district-a12]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: unemployment rate 1995
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/district#col-a12-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. It is a rate (unemployment rate), so summing across districts is not meaningful.'
      about: tables/district#col-a12
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#district, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/district#col-a13
    '@type': Column
    name: A13
    belongsToTable: tables/district
    sqlType: REAL
    position: 13
    required: true
    declaredNotNull: true
    datatype: xsd:double
    label: district.A13
    evidence: [references/database-schema#district]
    altLabel: unemployment rate 1996
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 77
      nullCount: 0
      distinctCount: 73
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: {'@value': '0.43', '@type': 'xsd:decimal'}
      maxValue: {'@value': '9.4', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/district#col-a13-description
      '@type': Claim
      statement: The unemployment rate in 1996 for the district.
      about: tables/district#col-a13
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#district-a13]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: unemployment rate 1996
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/district#col-a13-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. It is a rate (unemployment rate), so summing across districts is not meaningful.'
      about: tables/district#col-a13
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#district, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/district#col-a14
    '@type': Column
    name: A14
    belongsToTable: tables/district
    sqlType: INTEGER
    position: 14
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: district.A14
    evidence: [references/database-schema#district]
    altLabel: no. of entrepreneurs per 1000 inhabitants
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 77
      nullCount: 0
      distinctCount: 44
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 81
      maxValue: 167
    claim:
    - '@id': tables/district#col-a14-description
      '@type': Claim
      statement: The number of entrepreneurs per 1000 inhabitants in the district.
      about: tables/district#col-a14
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#district-a14]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: no. of entrepreneurs per 1000 inhabitants
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/district#col-a14-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. It is a rate per 1000 inhabitants, so summing across districts is not meaningful.'
      about: tables/district#col-a14
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#district, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/district#col-a15
    '@type': Column
    name: A15
    belongsToTable: tables/district
    sqlType: INTEGER
    position: 15
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: district.A15
    evidence: [references/database-schema#district]
    altLabel: no. of committed crimes 1995
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 77
      nullCount: 1
      distinctCount: 75
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 818
      maxValue: 85677
    claim:
    - '@id': tables/district#col-a15-description
      '@type': Claim
      statement: The number of committed crimes in 1995 in the district.
      about: tables/district#col-a15
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#district-a15]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: no. of committed crimes 1995
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/district#col-a15-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. It is a count of crimes in a year, so summing across districts gives the total number of crimes.'
      about: tables/district#col-a15
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#district, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/district#col-a16
    '@type': Column
    name: A16
    belongsToTable: tables/district
    sqlType: INTEGER
    position: 16
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: district.A16
    evidence: [references/database-schema#district]
    altLabel: no. of committed crimes 1996
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 77
      nullCount: 0
      distinctCount: 76
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 888
      maxValue: 99107
    claim:
    - '@id': tables/district#col-a16-description
      '@type': Claim
      statement: The number of committed crimes in 1996 in the district.
      about: tables/district#col-a16
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#district-a16]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: no. of committed crimes 1996
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/district#col-a16-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. It is a count of crimes in a year, so summing across districts gives the total number of crimes.'
      about: tables/district#col-a16
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#district, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [district_id]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 77
claim:
- '@id': tables/district#row-meaning
  '@type': Claim
  statement: One row represents a single district, identified by district_id, with its name, region, and various demographic and economic statistics.
  about: tables/district
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#district, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/district#table-description
  '@type': Claim
  statement: The table contains information about districts, including their names, regions, population, municipality counts, urban ratio, average salary, unemployment rates, entrepreneurship, and crime statistics. Each district is uniquely identified by district_id.
  about: tables/district
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#district, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/district#gap-1
  '@type': KnowledgeGap
  label: Unit of district.A10
  description: Which unit does `district.A10` use?
  scope: scopes/snapshot-v1
  about: [tables/district#col-a10]
- '@id': tables/district#gap-2
  '@type': KnowledgeGap
  label: Unit of district.A12 and district.A13
  description: Which units do `district.A12` and `district.A13` use?
  scope: scopes/snapshot-v1
  about: [tables/district#col-a12, tables/district#col-a13]
- '@id': tables/district#gap-4
  '@type': KnowledgeGap
  label: Meaning of district.A7 and district.A8 values
  description: What do the values of `district.A7` and `district.A8` represent?
  scope: scopes/snapshot-v1
  about: [tables/district#col-a7, tables/district#col-a8]
- '@id': tables/district#gap-5
  '@type': KnowledgeGap
  label: Meaning of district.A9 values
  description: What do the values of `district.A9` represent?
  scope: scopes/snapshot-v1
  about: [tables/district#col-a9]
---

# Table `district`

- **row meaning** (candidate, hypothesized, model-proposal): One row represents a single district, identified by district_id, with its name, region, and various demographic and economic statistics.
- **table description** (candidate, hypothesized, model-proposal): The table contains information about districts, including their names, regions, population, municipality counts, urban ratio, average salary, unemployment rates, entrepreneurship, and crime statistics. Each district is uniquely identified by district_id.

Each row is one [district](../concepts/district.md) (candidate): A district identified by district_id, with name, region, and demographic and economic statistics.

Rows: 77.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `district_id` | INTEGER | PK | 0 | 77 | 1 | 77 |  | The primary key identifying each district, described as the location of the branch. (candidate, documented, model-extraction, data check not-possible) Quote: “location of branch” |
| `A2` | TEXT |  | 0 | 77 | Benesov | Znojmo |  | The name of the district. (candidate, documented, model-extraction, data check not-possible) Quote: “district_name” |
| `A3` | TEXT |  | 0 | 8 | Prague | west Bohemia | all 8 values: `south Moravia` (14), `central Bohemia` (12), `east Bohemia` (11), `north Moravia` (11), `north Bohemia` (10), `west Bohemia` (10), `south Bohemia` (8), `Prague` (1) | The region to which the district belongs. (candidate, documented, model-extraction, data check not-possible) Quote: “region” |
| `A4` | TEXT |  | 0 | 77 | 102609 (as text) | 95907 (as text) |  | The number of inhabitants in the district. (candidate, documented, model-extraction, data check not-possible) Quote: “number of inhabitants” |
| `A5` | TEXT |  | 0 | 53 | 0 (as text) | 99 (as text) |  | municipality < district < region (accepted, documented, verbatim) |
| `A6` | TEXT |  | 0 | 36 | 0 (as text) | 8 (as text) |  | municipality < district < region (accepted, documented, verbatim) |
| `A7` | TEXT |  | 0 | 17 | 0 (as text) | 9 (as text) | 10 most frequent of 17 values, 87% of the non-NULL rows: `4` (12), `6` (11), `7` (10), `5` (9), `10` (5), `3` (5), `8` (5), `0` (4), `1` (3), `2` (3) | municipality < district < region (accepted, documented, verbatim) |
| `A8` | INTEGER |  | 0 | 6 | 0 | 5 | all 6 values: `1` (34), `2` (23), `3` (12), `0` (4), `4` (3), `5` (1) | municipality < district < region (accepted, documented, verbatim) |
| `A9` | INTEGER |  | 0 | 11 | 1 | 11 | 10 most frequent of 11 values, 98% of the non-NULL rows: `6` (14), `4` (12), `7` (11), `5` (10), `8` (7), `9` (7), `10` (7), `1` (4), `3` (2), `11` (2) | The documented value description does not provide a usable meaning for this column. (candidate, documented, model-extraction, data check not-possible) Quote: “not useful” |
| `A10` | REAL |  | 0 | 70 | 33.9 | 100.0 |  | The ratio of urban inhabitants in the district. (candidate, documented, model-extraction, data check not-possible) Quote: “ratio of urban inhabitants” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. It is a percentage (ratio of urban inhabitants), so summing across districts is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `A11` | INTEGER |  | 0 | 76 | 8110 | 12541 |  | The average salary in the district. (candidate, documented, model-extraction, data check not-possible) Quote: “average salary” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. It is an average salary, so summing across districts would not give a meaningful total. (candidate, hypothesized, model-proposal, data check not-possible) |
| `A12` | REAL |  | 1 | 41 | 0.2 | 7.3 |  | The unemployment rate in 1995 for the district. (candidate, documented, model-extraction, data check not-possible) Quote: “unemployment rate 1995” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. It is a rate (unemployment rate), so summing across districts is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `A13` | REAL |  | 0 | 73 | 0.43 | 9.4 |  | The unemployment rate in 1996 for the district. (candidate, documented, model-extraction, data check not-possible) Quote: “unemployment rate 1996” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. It is a rate (unemployment rate), so summing across districts is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `A14` | INTEGER |  | 0 | 44 | 81 | 167 |  | The number of entrepreneurs per 1000 inhabitants in the district. (candidate, documented, model-extraction, data check not-possible) Quote: “no. of entrepreneurs per 1000 inhabitants” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. It is a rate per 1000 inhabitants, so summing across districts is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `A15` | INTEGER |  | 1 | 75 | 818 | 85677 |  | The number of committed crimes in 1995 in the district. (candidate, documented, model-extraction, data check not-possible) Quote: “no. of committed crimes 1995” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. It is a count of crimes in a year, so summing across districts gives the total number of crimes. (candidate, hypothesized, model-proposal, data check not-possible) |
| `A16` | INTEGER |  | 0 | 76 | 888 | 99107 |  | The number of committed crimes in 1996 in the district. (candidate, documented, model-extraction, data check not-possible) Quote: “no. of committed crimes 1996” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. It is a count of crimes in a year, so summing across districts gives the total number of crimes. (candidate, hypothesized, model-proposal, data check not-possible) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `A4`: Stored as text: number stored as text; in the first 77 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`). `A5`: Stored as text: number stored as text; in the first 77 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`). `A6`: Stored as text: number stored as text; in the first 77 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`). `A7`: Stored as text: number stored as text; in the first 77 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).

Documented alternative names: `district_id`: location of branch; `A2`: district_name; `A3`: region; `A4`: number of inhabitants; `A5`: no. of municipalities with inhabitants < 499; `A6`: no. of municipalities with inhabitants 500-1999; `A7`: no. of municipalities with inhabitants 2000-9999; `A8`: no. of municipalities with inhabitants > 10000; `A10`: ratio of urban inhabitants; `A11`: average salary; `A12`: unemployment rate 1995; `A13`: unemployment rate 1996; `A14`: no. of entrepreneurs per 1000 inhabitants; `A15`: no. of committed crimes 1995; `A16`: no. of committed crimes 1996

## Relationships

- [account.district_id → district.district_id](../mappings/account-district-id-to-district.md) (accepted, declared): *district* (inverse *accounts*), the `district` row is the district where the account's branch is located ([district](../concepts/district.md))
- [client.district_id → district.district_id](../mappings/client-district-id-to-district.md) (accepted, declared): *district* (inverse *clients*), the `district` row is the district where the client is located ([district](../concepts/district.md))

## Open questions

Raised by the builder model; the documentation does not answer them.

- Which unit does `district.A10` use? Affects: district.A10.
- Which units do `district.A12` and `district.A13` use? Affects: district.A12, district.A13.
- What do the values of `district.A7` and `district.A8` represent? Affects: district.A7, district.A8.
- What do the values of `district.A9` represent? Affects: district.A9.
