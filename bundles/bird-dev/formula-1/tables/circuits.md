---
type: table
title: circuits
description: SQLite table circuits with 9 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/formula-1/
'@id': tables/circuits
'@type': Table
isPartOf: ./
page: tables/circuits.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://formula-1/circuits
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/circuits#col-circuitid
    '@type': Column
    name: circuitId
    belongsToTable: tables/circuits
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: false
    datatype: xsd:integer
    label: circuits.circuitId
    evidence: [references/database-schema#circuits]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 72
      nullCount: 0
      distinctCount: 72
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 2
      maxValue: 73
    claim:
    - '@id': tables/circuits#col-circuitid-description
      '@type': Claim
      statement: unique identification number of the circuit
      about: tables/circuits#col-circuitid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#circuits-circuitid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/circuits#col-circuitref
    '@type': Column
    name: circuitRef
    belongsToTable: tables/circuits
    sqlType: TEXT
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: circuits.circuitRef
    evidence: [references/database-schema#circuits]
    altLabel: circuit reference name
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 72
      nullCount: 0
      distinctCount: 72
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: BAK
      maxValue: zolder
    claim:
    - '@id': tables/circuits#col-circuitref-description
      '@type': Claim
      statement: A short reference name for the circuit, as indicated by its expanded name 'circuit reference name'.
      about: tables/circuits#col-circuitref
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#circuits-circuitref]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: circuit reference name
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/circuits#col-name
    '@type': Column
    name: name
    belongsToTable: tables/circuits
    sqlType: TEXT
    position: 3
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: circuits.name
    evidence: [references/database-schema#circuits]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 72
      nullCount: 0
      distinctCount: 72
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: A1-Ring
      maxValue: Zolder
    claim:
    - '@id': tables/circuits#col-name-description
      '@type': Claim
      statement: full name of circuit
      about: tables/circuits#col-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#circuits-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/circuits#col-location
    '@type': Column
    name: location
    belongsToTable: tables/circuits
    sqlType: TEXT
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: circuits.location
    evidence: [references/database-schema#circuits]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 72
      nullCount: 0
      distinctCount: 69
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: Abu Dhabi
      maxValue: Zandvoort
    claim:
    - '@id': tables/circuits#col-location-description
      '@type': Claim
      statement: location of circuit
      about: tables/circuits#col-location
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#circuits-location]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/circuits#col-country
    '@type': Column
    name: country
    belongsToTable: tables/circuits
    sqlType: TEXT
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: circuits.country
    evidence: [references/database-schema#circuits]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 72
      nullCount: 0
      distinctCount: 32
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: Argentina
      maxValue: USA
      frequentValue:
      - {'@type': ValueCount, storedValue: USA, valueRowCount: 11}
      - {'@type': ValueCount, storedValue: France, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: Spain, valueRowCount: 6}
      - {'@type': ValueCount, storedValue: UK, valueRowCount: 4}
      - {'@type': ValueCount, storedValue: Austria, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: Belgium, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: Canada, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: Germany, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: Italy, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: Japan, valueRowCount: 3}
      frequentValuesComplete: false
    claim:
    - '@id': tables/circuits#col-country-description
      '@type': Claim
      statement: country of circuit
      about: tables/circuits#col-country
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#circuits-country]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/circuits#col-lat
    '@type': Column
    name: lat
    belongsToTable: tables/circuits
    sqlType: REAL
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: circuits.lat
    evidence: [references/database-schema#circuits]
    altLabel: latitude
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 72
      nullCount: 0
      distinctCount: 71
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: {'@value': '-34.9272', '@type': 'xsd:decimal'}
      maxValue: {'@value': '57.2653', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/circuits#col-lat-description
      '@type': Claim
      statement: latitude of location of circuit
      about: tables/circuits#col-lat
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#circuits-lat]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/circuits#col-lng
    '@type': Column
    name: lng
    belongsToTable: tables/circuits
    sqlType: REAL
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: circuits.lng
    evidence: [references/database-schema#circuits]
    altLabel: longitude
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 72
      nullCount: 0
      distinctCount: 71
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: {'@value': '-118.189', '@type': 'xsd:decimal'}
      maxValue: {'@value': '138.927', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/circuits#col-lng-description
      '@type': Claim
      statement: longitude of location of circuit
      about: tables/circuits#col-lng
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#circuits-lng]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/circuits#col-alt
    '@type': Column
    name: alt
    belongsToTable: tables/circuits
    sqlType: INTEGER
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: circuits.alt
    evidence: [references/database-schema#circuits]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 72
      nullCount: 72
      distinctCount: 0
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
  - '@id': tables/circuits#col-url
    '@type': Column
    name: url
    belongsToTable: tables/circuits
    sqlType: TEXT
    position: 9
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: circuits.url
    evidence: [references/database-schema#circuits]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 72
      nullCount: 0
      distinctCount: 72
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: http://en.wikipedia.org/wiki/A1-Ring
      maxValue: http://en.wikipedia.org/wiki/Zolder
    claim:
    - '@id': tables/circuits#col-url-description
      '@type': Claim
      statement: A URL, likely a Wikipedia link, providing external information about the circuit.
      about: tables/circuits#col-url
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#circuits, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [circuitId]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 72
alternateKey:
- '@id': tables/circuits#key-1
  '@type': Key
  label: Declared unique key url
  keyKind: alternate
  keyColumn: [tables/circuits#col-url]
  declared: true
  evidence: [references/database-schema#circuits]
claim:
- '@id': tables/circuits#row-meaning
  '@type': Claim
  statement: Each row represents a single racing circuit, identified by a unique circuitId, with its reference name, full name, location, country, coordinates, and a Wikipedia URL.
  about: tables/circuits
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#circuits, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/circuits#table-description
  '@type': Claim
  statement: The circuits table stores information about Formula 1 racing circuits, including their names, locations, countries, and geographic coordinates. It also provides a unique reference code and a link to a Wikipedia page for each circuit. The altitude column is present but contains no data in the current rows.
  about: tables/circuits
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#circuits, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/circuits#gap-1
  '@type': KnowledgeGap
  label: Unit of circuit coordinates
  description: Which unit do the coordinate values in `circuits.lat` and `circuits.lng` use?
  scope: scopes/snapshot-v1
  about: [tables/circuits#col-lat, tables/circuits#col-lng]
---

# Table `circuits`

- **row meaning** (candidate, hypothesized, model-proposal): Each row represents a single racing circuit, identified by a unique circuitId, with its reference name, full name, location, country, coordinates, and a Wikipedia URL.
- **table description** (candidate, hypothesized, model-proposal): The circuits table stores information about Formula 1 racing circuits, including their names, locations, countries, and geographic coordinates. It also provides a unique reference code and a link to a Wikipedia page for each circuit. The altitude column is present but contains no data in the current rows.

Each row is one [circuit](../concepts/circuit.md) (candidate): A racing circuit where Formula 1 races are held, identified by circuitId and described by its name, location, country, coordinates, and URL. Named by `name`.

Rows: 72.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `circuitId` | INTEGER | PK | 0 | 72 | 2 | 73 |  | unique identification number of the circuit (accepted, documented, verbatim) |
| `circuitRef` | TEXT |  | 0 | 72 | BAK | zolder |  | A short reference name for the circuit, as indicated by its expanded name 'circuit reference name'. (candidate, documented, model-extraction, data check not-possible) Quote: “circuit reference name” |
| `name` | TEXT |  | 0 | 72 | A1-Ring | Zolder |  | full name of circuit (accepted, documented, verbatim) <br> names concept [circuit](../concepts/circuit.md): full name of the circuit (candidate) |
| `location` | TEXT |  | 0 | 69 | Abu Dhabi | Zandvoort |  | location of circuit (accepted, documented, verbatim) |
| `country` | TEXT |  | 0 | 32 | Argentina | USA | 10 most frequent of 32 values, 63% of the non-NULL rows: `USA` (11), `France` (7), `Spain` (6), `UK` (4), `Austria` (3), `Belgium` (3), `Canada` (3), `Germany` (3), `Italy` (3), `Japan` (3) | country of circuit (accepted, documented, verbatim) |
| `lat` | REAL |  | 0 | 71 | -34.9272 | 57.2653 |  | latitude of location of circuit (accepted, documented, verbatim) |
| `lng` | REAL |  | 0 | 71 | -118.189 | 138.927 |  | longitude of location of circuit (accepted, documented, verbatim) |
| `alt` | INTEGER |  | 72 | 0 |  |  |  |  |
| `url` | TEXT |  | 0 | 72 | http://en.wikipedia.org/wiki/A1-Ring | http://en.wikipedia.org/wiki/Zolder |  | A URL, likely a Wikipedia link, providing external information about the circuit. (candidate, hypothesized, model-proposal) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Documented alternative names: `circuitRef`: circuit reference name; `lat`: latitude; `lng`: longitude

Declared unique keys: url

## Relationships

- [races.circuitId → circuits.circuitId](../mappings/races-circuitid-to-circuits.md) (accepted, declared): *circuit* (inverse *races*), the `circuits` row is the circuit where the race is held ([circuit](../concepts/circuit.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`races`](../tables/races.md) to [`seasons`](../tables/seasons.md); `races` rows per `circuits` row that has any (`races.circuitId`: 13.6 on average).

## Open questions

Raised by the builder model; the documentation does not answer them.

- Which unit do the coordinate values in `circuits.lat` and `circuits.lng` use? Affects: circuits.lat, circuits.lng.
