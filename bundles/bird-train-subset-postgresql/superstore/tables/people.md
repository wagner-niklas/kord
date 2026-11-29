---
type: table
title: people
description: PostgreSQL table people with 8 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/superstore/
'@id': tables/people
'@type': Table
isPartOf: ./
page: tables/people.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://superstore/people
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/people#col-customer-id
    '@type': Column
    name: Customer ID
    belongsToTable: tables/people
    sqlType: text
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: people.Customer ID
    evidence: [references/database-schema#people]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 2501
      nullCount: 0
      distinctCount: 793
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: AA-10315
      maxValue: ZD-21925
    claim:
    - '@id': tables/people#col-customer-id-description
      '@type': Claim
      statement: the id of the customers
      about: tables/people#col-customer-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#people-customer-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/people#col-customer-name
    '@type': Column
    name: Customer Name
    belongsToTable: tables/people
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: people.Customer Name
    evidence: [references/database-schema#people]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 2501
      nullCount: 0
      distinctCount: 793
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Aaron Bergman
      maxValue: Zuschuss Donatelli
    claim:
    - '@id': tables/people#col-customer-name-description
      '@type': Claim
      statement: the name of the customers
      about: tables/people#col-customer-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#people-customer-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/people#col-segment
    '@type': Column
    name: segment
    belongsToTable: tables/people
    sqlType: text
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: people.segment
    evidence: [references/database-schema#people]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 2501
      nullCount: 0
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Consumer
      maxValue: Home Office
      frequentValue:
      - {'@type': ValueCount, storedValue: Consumer, valueRowCount: 1306}
      - {'@type': ValueCount, storedValue: Corporate, valueRowCount: 742}
      - {'@type': ValueCount, storedValue: Home Office, valueRowCount: 453}
      frequentValuesComplete: true
    claim:
    - '@id': tables/people#col-segment-description
      '@type': Claim
      statement: the segment that the customers belong to
      about: tables/people#col-segment
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#people-segment]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/people#col-country
    '@type': Column
    name: country
    belongsToTable: tables/people
    sqlType: text
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: people.country
    evidence: [references/database-schema#people]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 2501
      nullCount: 0
      distinctCount: 1
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: United States
      maxValue: United States
      frequentValue:
      - {'@type': ValueCount, storedValue: United States, valueRowCount: 2501}
      frequentValuesComplete: true
    claim:
    - '@id': tables/people#col-country-description
      '@type': Claim
      statement: the country of people
      about: tables/people#col-country
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#people-country]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/people#col-city
    '@type': Column
    name: city
    belongsToTable: tables/people
    sqlType: text
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: people.city
    evidence: [references/database-schema#people]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 2501
      nullCount: 0
      distinctCount: 434
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Akron
      maxValue: York
      frequentValue:
      - {'@type': ValueCount, storedValue: New York City, valueRowCount: 223}
      - {'@type': ValueCount, storedValue: Los Angeles, valueRowCount: 165}
      - {'@type': ValueCount, storedValue: Philadelphia, valueRowCount: 133}
      frequentValuesComplete: false
    claim:
    - '@id': tables/people#col-city-description
      '@type': Claim
      statement: the city of people
      about: tables/people#col-city
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#people-city]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/people#col-state
    '@type': Column
    name: state
    belongsToTable: tables/people
    sqlType: text
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: people.state
    evidence: [references/database-schema#people]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 2501
      nullCount: 0
      distinctCount: 45
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Alabama
      maxValue: Wisconsin
      frequentValue:
      - {'@type': ValueCount, storedValue: California, valueRowCount: 443}
      - {'@type': ValueCount, storedValue: New York, valueRowCount: 283}
      - {'@type': ValueCount, storedValue: Texas, valueRowCount: 264}
      - {'@type': ValueCount, storedValue: Illinois, valueRowCount: 149}
      - {'@type': ValueCount, storedValue: Pennsylvania, valueRowCount: 145}
      - {'@type': ValueCount, storedValue: Florida, valueRowCount: 131}
      - {'@type': ValueCount, storedValue: Washington, valueRowCount: 103}
      - {'@type': ValueCount, storedValue: Ohio, valueRowCount: 98}
      - {'@type': ValueCount, storedValue: North Carolina, valueRowCount: 87}
      - {'@type': ValueCount, storedValue: Virginia, valueRowCount: 76}
      frequentValuesComplete: false
    claim:
    - '@id': tables/people#col-state-description
      '@type': Claim
      statement: the state of people
      about: tables/people#col-state
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#people-state]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/people#col-postal-code
    '@type': Column
    name: Postal Code
    belongsToTable: tables/people
    sqlType: bigint
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: people.Postal Code
    evidence: [references/database-schema#people]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 2501
      nullCount: 0
      distinctCount: 523
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1752
      maxValue: 99301
    claim:
    - '@id': tables/people#col-postal-code-description
      '@type': Claim
      statement: the postal code
      about: tables/people#col-postal-code
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#people-postal-code]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/people#col-region
    '@type': Column
    name: region
    belongsToTable: tables/people
    sqlType: text
    position: 8
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: people.region
    evidence: [references/database-schema#people]
    primaryKeyPosition: 2
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 2501
      nullCount: 0
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Central
      maxValue: West
      frequentValue:
      - {'@type': ValueCount, storedValue: West, valueRowCount: 686}
      - {'@type': ValueCount, storedValue: East, valueRowCount: 674}
      - {'@type': ValueCount, storedValue: Central, valueRowCount: 629}
      - {'@type': ValueCount, storedValue: South, valueRowCount: 512}
      frequentValuesComplete: true
    claim:
    - '@id': tables/people#col-region-description
      '@type': Claim
      statement: the region of people
      about: tables/people#col-region
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#people-region]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [Customer ID, region]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 2501
claim:
- '@id': tables/people#row-meaning
  '@type': Claim
  statement: A row represents a person (customer) identified by a customer ID and located in a specific region, with their name, segment, and address details.
  about: tables/people
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#people, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/people#table-description
  '@type': Claim
  statement: The table contains information about people (customers) in the United States, including their customer ID, name, segment, and geographic location (country, city, state, postal code, and region). Each person can appear in multiple rows, one per region, as the primary key is the combination of Customer ID and Region.
  about: tables/people
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#people, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `people`

- **row meaning** (candidate, hypothesized, model-proposal): A row represents a person (customer) identified by a customer ID and located in a specific region, with their name, segment, and address details.
- **table description** (candidate, hypothesized, model-proposal): The table contains information about people (customers) in the United States, including their customer ID, name, segment, and geographic location (country, city, state, postal code, and region). Each person can appear in multiple rows, one per region, as the primary key is the combination of Customer ID and Region.

Each row is one [customer](../concepts/customer.md) (candidate): A person who places orders, identified by Customer ID and located in a region, with name, segment, and address details. Named by `Customer Name`.

Rows: 2501.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `Customer ID` | text | PK | 0 | 793 | AA-10315 | ZD-21925 |  | the id of the customers (accepted, documented, verbatim) |
| `Customer Name` | text |  | 0 | 793 | Aaron Bergman | Zuschuss Donatelli |  | the name of the customers (accepted, documented, verbatim) <br> names concept [customer](../concepts/customer.md): the name of the customer (candidate) |
| `segment` | text |  | 0 | 3 | Consumer | Home Office | all 3 values: `Consumer` (1306), `Corporate` (742), `Home Office` (453) | the segment that the customers belong to (accepted, documented, verbatim) <br> documented codes: `Consumer`; `Home Office` = headquarter; `Corporate` ([codes with quotes](../values/people-col-segment.md)) |
| `country` | text |  | 0 | 1 | United States | United States | the only value: `United States` (2501) | the country of people (accepted, documented, verbatim) |
| `city` | text |  | 0 | 434 | Akron | York | 3 most frequent of 434 values, 20% of the non-NULL rows: `New York City` (223), `Los Angeles` (165), `Philadelphia` (133) | the city of people (accepted, documented, verbatim) |
| `state` | text |  | 0 | 45 | Alabama | Wisconsin | 10 most frequent of 45 values, 71% of the non-NULL rows: `California` (443), `New York` (283), `Texas` (264), `Illinois` (149), `Pennsylvania` (145), `Florida` (131), `Washington` (103), `Ohio` (98), `North Carolina` (87), `Virginia` (76) | the state of people (accepted, documented, verbatim) |
| `Postal Code` | bigint |  | 0 | 523 | 1752 | 99301 |  | the postal code (accepted, documented, verbatim) |
| `region` | text | PK | 0 | 4 | Central | West | all 4 values: `West` (686), `East` (674), `Central` (629), `South` (512) | the region of people (accepted, documented, verbatim) <br> documented codes: `Central`; `East`; `West`; `South` ([codes with quotes](../values/people-col-region.md)) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [central_superstore (Customer ID, region) → people (Customer ID, region)](../mappings/central-superstore-customer-id-region-to-people.md) (accepted, declared)
- [east_superstore (Customer ID, region) → people (Customer ID, region)](../mappings/east-superstore-customer-id-region-to-people.md) (accepted, declared)
- [south_superstore (Customer ID, region) → people (Customer ID, region)](../mappings/south-superstore-customer-id-region-to-people.md) (accepted, declared)
- [west_superstore (Customer ID, region) → people (Customer ID, region)](../mappings/west-superstore-customer-id-region-to-people.md) (accepted, declared)

## Values and rules

- Values: [Codes of people.region](../values/people-col-region.md)
- Values: [Codes of people.segment](../values/people-col-segment.md)
