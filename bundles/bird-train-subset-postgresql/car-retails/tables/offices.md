---
type: table
title: offices
description: PostgreSQL table offices with 9 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/car-retails/
'@id': tables/offices
'@type': Table
isPartOf: ./
page: tables/offices.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://car-retails/offices
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/offices#col-officecode
    '@type': Column
    name: officecode
    belongsToTable: tables/offices
    sqlType: text
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: offices.officecode
    evidence: [references/database-schema#offices]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7
      nullCount: 0
      distinctCount: 7
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '1'
      maxValue: '7'
      description: 'Stored as text: number stored as text; in the first 7 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
      frequentValue:
      - {'@type': ValueCount, storedValue: '1', valueRowCount: 1}
      - {'@type': ValueCount, storedValue: '2', valueRowCount: 1}
      - {'@type': ValueCount, storedValue: '3', valueRowCount: 1}
      - {'@type': ValueCount, storedValue: '4', valueRowCount: 1}
      - {'@type': ValueCount, storedValue: '5', valueRowCount: 1}
      - {'@type': ValueCount, storedValue: '6', valueRowCount: 1}
      - {'@type': ValueCount, storedValue: '7', valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/offices#col-officecode-description
      '@type': Claim
      statement: unique ID of the office
      about: tables/offices#col-officecode
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#offices-officecode]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/offices#col-city
    '@type': Column
    name: city
    belongsToTable: tables/offices
    sqlType: text
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: offices.city
    evidence: [references/database-schema#offices]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7
      nullCount: 0
      distinctCount: 7
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Boston
      maxValue: Tokyo
      frequentValue:
      - {'@type': ValueCount, storedValue: Boston, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: London, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: NYC, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Paris, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: San Francisco, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Sydney, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Tokyo, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/offices#col-city-description
      '@type': Claim
      statement: The city where the office is located.
      about: tables/offices#col-city
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#offices, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/offices#col-phone
    '@type': Column
    name: phone
    belongsToTable: tables/offices
    sqlType: text
    position: 3
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: offices.phone
    evidence: [references/database-schema#offices]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7
      nullCount: 0
      distinctCount: 7
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: +1 212 555 3000
      maxValue: +81 33 224 5000
      description: 'Stored as text in 1 form (of 7 non-NULL rows): like `+1 212 555 3000` (7 rows). Min and Max compare these values as text, not by size.'
      frequentValue:
      - {'@type': ValueCount, storedValue: +1 212 555 3000, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: +1 215 837 0825, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: +1 650 219 4782, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: +33 14 723 4404, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: +44 20 7877 2041, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: +61 2 9264 2451, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: +81 33 224 5000, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/offices#col-phone-description
      '@type': Claim
      statement: phone number
      about: tables/offices#col-phone
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#offices-phone]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/offices#col-addressline1
    '@type': Column
    name: addressline1
    belongsToTable: tables/offices
    sqlType: text
    position: 4
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: offices.addressline1
    evidence: [references/database-schema#offices]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7
      nullCount: 0
      distinctCount: 7
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 100 Market Street
      maxValue: 523 East 53rd Street
      frequentValue:
      - {'@type': ValueCount, storedValue: 100 Market Street, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 1550 Court Place, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 25 Old Broad Street, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 4-1 Kioicho, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 43 Rue Jouffroy D'abbans, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 5-11 Wentworth Avenue, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 523 East 53rd Street, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/offices#col-addressline1-description
      '@type': Claim
      statement: The first line of the office's street address.
      about: tables/offices#col-addressline1
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#offices, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/offices#col-addressline2
    '@type': Column
    name: addressline2
    belongsToTable: tables/offices
    sqlType: text
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: offices.addressline2
    evidence: [references/database-schema#offices]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7
      nullCount: 2
      distinctCount: 5
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: apt. 5A
      maxValue: Suite 300
      frequentValue:
      - {'@type': ValueCount, storedValue: apt. 5A, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 'Floor #2', valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Level 7, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Suite 102, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Suite 300, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/offices#col-addressline2-description
      '@type': Claim
      statement: The second line of the office's address, which together with addressLine1 forms the entire address.
      about: tables/offices#col-addressline2
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#offices-addressline2]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: addressLine1 + addressLine2 = entire address
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/offices#col-state
    '@type': Column
    name: state
    belongsToTable: tables/offices
    sqlType: text
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: offices.state
    evidence: [references/database-schema#offices]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7
      nullCount: 3
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: CA
      maxValue: NY
      frequentValue:
      - {'@type': ValueCount, storedValue: CA, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Chiyoda-Ku, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: MA, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: NY, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/offices#col-state-description
      '@type': Claim
      statement: The state or administrative division where the office is located, when applicable.
      about: tables/offices#col-state
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#offices, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/offices#col-country
    '@type': Column
    name: country
    belongsToTable: tables/offices
    sqlType: text
    position: 7
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: offices.country
    evidence: [references/database-schema#offices]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7
      nullCount: 0
      distinctCount: 5
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Australia
      maxValue: USA
      frequentValue:
      - {'@type': ValueCount, storedValue: USA, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: Australia, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: France, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Japan, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: UK, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/offices#col-country-description
      '@type': Claim
      statement: The country where the office is located.
      about: tables/offices#col-country
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#offices, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/offices#col-postalcode
    '@type': Column
    name: postalcode
    belongsToTable: tables/offices
    sqlType: text
    position: 8
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: offices.postalcode
    evidence: [references/database-schema#offices]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7
      nullCount: 0
      distinctCount: 7
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '02107'
      maxValue: NSW 2010
      description: 'Stored as text in 4 forms (of 7 non-NULL rows): like `02107` (4 rows), like `102-8578` (1 rows), like `NSW 2010` (1 rows), like `EC2N 1HN` (1 rows). Min and Max compare these values as text, not by size.'
      frequentValue:
      - {'@type': ValueCount, storedValue: '02107', valueRowCount: 1}
      - {'@type': ValueCount, storedValue: '10022', valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 102-8578, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: '75017', valueRowCount: 1}
      - {'@type': ValueCount, storedValue: '94080', valueRowCount: 1}
      - {'@type': ValueCount, storedValue: EC2N 1HN, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: NSW 2010, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/offices#col-postalcode-description
      '@type': Claim
      statement: The postal code for the office's address.
      about: tables/offices#col-postalcode
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#offices, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/offices#col-territory
    '@type': Column
    name: territory
    belongsToTable: tables/offices
    sqlType: text
    position: 9
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: offices.territory
    evidence: [references/database-schema#offices]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7
      nullCount: 0
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: APAC
      maxValue: NA
      frequentValue:
      - {'@type': ValueCount, storedValue: NA, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: EMEA, valueRowCount: 2}
      - {'@type': ValueCount, storedValue: APAC, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Japan, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/offices#col-territory-description
      '@type': Claim
      statement: The sales territory to which the office belongs.
      about: tables/offices#col-territory
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#offices, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [officecode]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 7
claim:
- '@id': tables/offices#row-meaning
  '@type': Claim
  statement: A single row represents one office location of the car retail company, identified by a unique office code.
  about: tables/offices
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#offices, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/offices#table-description
  '@type': Claim
  statement: The table stores information about the company's offices, including their location (city, address, state, country, postal code), contact phone number, and sales territory. Each office has a unique office code and is located in a specific city and country.
  about: tables/offices
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#offices, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/offices#gap-3
  '@type': KnowledgeGap
  label: Meaning of country codes
  description: What do the values in `offices.country` represent? Are they country names, ISO codes, or other identifiers?
  scope: scopes/snapshot-v1
  about: [tables/offices#col-country]
- '@id': tables/offices#gap-4
  '@type': KnowledgeGap
  label: Meaning of territory codes
  description: What do the values in `offices.territory` represent? Are they sales regions, geographic areas, or other categories?
  scope: scopes/snapshot-v1
  about: [tables/offices#col-territory]
---

# Table `offices`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one office location of the car retail company, identified by a unique office code.
- **table description** (candidate, hypothesized, model-proposal): The table stores information about the company's offices, including their location (city, address, state, country, postal code), contact phone number, and sales territory. Each office has a unique office code and is located in a specific city and country.

Each row is one [office](../concepts/office.md) (candidate): An office location of the car retail company, identified by a unique office code.

Rows: 7.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `officecode` | text | PK | 0 | 7 | 1 (as text) | 7 (as text) | all 7 values: `1` (1), `2` (1), `3` (1), `4` (1), `5` (1), `6` (1), `7` (1) | unique ID of the office (accepted, documented, verbatim) |
| `city` | text |  | 0 | 7 | Boston | Tokyo | all 7 values: `Boston` (1), `London` (1), `NYC` (1), `Paris` (1), `San Francisco` (1), `Sydney` (1), `Tokyo` (1) | The city where the office is located. (candidate, hypothesized, model-proposal) |
| `phone` | text |  | 0 | 7 | +1 212 555 3000 (as text) | +81 33 224 5000 (as text) | all 7 values: `+1 212 555 3000` (1), `+1 215 837 0825` (1), `+1 650 219 4782` (1), `+33 14 723 4404` (1), `+44 20 7877 2041` (1), `+61 2 9264 2451` (1), `+81 33 224 5000` (1) | phone number (accepted, documented, verbatim) |
| `addressline1` | text |  | 0 | 7 | 100 Market Street | 523 East 53rd Street | all 7 values: `100 Market Street` (1), `1550 Court Place` (1), `25 Old Broad Street` (1), `4-1 Kioicho` (1), `43 Rue Jouffroy D'abbans` (1), `5-11 Wentworth Avenue` (1), `523 East 53rd Street` (1) | The first line of the office's street address. (candidate, hypothesized, model-proposal) |
| `addressline2` | text |  | 2 | 5 | apt. 5A | Suite 300 | all 5 values: `apt. 5A` (1), `Floor #2` (1), `Level 7` (1), `Suite 102` (1), `Suite 300` (1) | The second line of the office's address, which together with addressLine1 forms the entire address. (candidate, documented, model-extraction, data check not-possible) Quote: “addressLine1 + addressLine2 = entire address” |
| `state` | text |  | 3 | 4 | CA | NY | all 4 values: `CA` (1), `Chiyoda-Ku` (1), `MA` (1), `NY` (1) | The state or administrative division where the office is located, when applicable. (candidate, hypothesized, model-proposal) |
| `country` | text |  | 0 | 5 | Australia | USA | all 5 values: `USA` (3), `Australia` (1), `France` (1), `Japan` (1), `UK` (1) | The country where the office is located. (candidate, hypothesized, model-proposal) |
| `postalcode` | text |  | 0 | 7 | 02107 (as text) | NSW 2010 (as text) | all 7 values: `02107` (1), `10022` (1), `102-8578` (1), `75017` (1), `94080` (1), `EC2N 1HN` (1), `NSW 2010` (1) | The postal code for the office's address. (candidate, hypothesized, model-proposal) |
| `territory` | text |  | 0 | 4 | APAC | NA | all 4 values: `NA` (3), `EMEA` (2), `APAC` (1), `Japan` (1) | The sales territory to which the office belongs. (candidate, hypothesized, model-proposal) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `officecode`: Stored as text: number stored as text; in the first 7 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`). `phone`: Stored as text in 1 form (of 7 non-NULL rows): like `+1 212 555 3000` (7 rows). Min and Max compare these values as text, not by size. `postalcode`: Stored as text in 4 forms (of 7 non-NULL rows): like `02107` (4 rows), like `102-8578` (1 rows), like `NSW 2010` (1 rows), like `EC2N 1HN` (1 rows). Min and Max compare these values as text, not by size.

## Relationships

- [employees.officecode → offices.officecode](../mappings/employees-officecode-to-offices.md) (accepted, declared): *office* (inverse *employees*), the `offices` row is the office where the employee works ([office](../concepts/office.md))

## Open questions

Raised by the builder model; the documentation does not answer them.

- What do the values in `offices.country` represent? Are they country names, ISO codes, or other identifiers? Affects: offices.country.
- What do the values in `offices.territory` represent? Are they sales regions, geographic areas, or other categories? Affects: offices.territory.
