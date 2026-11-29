---
type: table
title: constructors
description: PostgreSQL table constructors with 5 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/formula-1/
'@id': tables/constructors
'@type': Table
isPartOf: ./
page: tables/constructors.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://formula-1/constructors
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/constructors#col-constructorid
    '@type': Column
    name: constructorid
    belongsToTable: tables/constructors
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: constructors.constructorid
    evidence: [references/database-schema#constructors]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 208
      nullCount: 0
      distinctCount: 208
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 210
    claim:
    - '@id': tables/constructors#col-constructorid-description
      '@type': Claim
      statement: the unique identification number identifying constructors
      about: tables/constructors#col-constructorid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#constructors-constructorid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/constructors#col-constructorref
    '@type': Column
    name: constructorref
    belongsToTable: tables/constructors
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: constructors.constructorref
    evidence: [references/database-schema#constructors]
    altLabel: Constructor Reference name
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 208
      nullCount: 0
      distinctCount: 208
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: adams
      maxValue: zakspeed
    claim:
    - '@id': tables/constructors#col-constructorref-description
      '@type': Claim
      statement: A short reference name for the constructor, as indicated by its expanded name 'Constructor Reference name'.
      about: tables/constructors#col-constructorref
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#constructors-constructorref]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: Constructor Reference name
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/constructors#col-name
    '@type': Column
    name: name
    belongsToTable: tables/constructors
    sqlType: text
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: constructors.name
    evidence: [references/database-schema#constructors]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 208
      nullCount: 0
      distinctCount: 208
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Adams
      maxValue: Zakspeed
    claim:
    - '@id': tables/constructors#col-name-description
      '@type': Claim
      statement: full name of the constructor
      about: tables/constructors#col-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#constructors-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/constructors#col-nationality
    '@type': Column
    name: nationality
    belongsToTable: tables/constructors
    sqlType: text
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: constructors.nationality
    evidence: [references/database-schema#constructors]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 208
      nullCount: 0
      distinctCount: 24
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: American
      maxValue: Swiss
      frequentValue:
      - {'@type': ValueCount, storedValue: British, valueRowCount: 85}
      - {'@type': ValueCount, storedValue: American, valueRowCount: 39}
      - {'@type': ValueCount, storedValue: Italian, valueRowCount: 29}
      - {'@type': ValueCount, storedValue: French, valueRowCount: 12}
      - {'@type': ValueCount, storedValue: German, valueRowCount: 10}
      - {'@type': ValueCount, storedValue: Japanese, valueRowCount: 5}
      - {'@type': ValueCount, storedValue: Swiss, valueRowCount: 4}
      - {'@type': ValueCount, storedValue: Dutch, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: South African, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: Canadian, valueRowCount: 2}
      frequentValuesComplete: false
    claim:
    - '@id': tables/constructors#col-nationality-description
      '@type': Claim
      statement: nationality of the constructor
      about: tables/constructors#col-nationality
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#constructors-nationality]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/constructors#col-url
    '@type': Column
    name: url
    belongsToTable: tables/constructors
    sqlType: text
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: constructors.url
    evidence: [references/database-schema#constructors]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 208
      nullCount: 0
      distinctCount: 171
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: http://en.wikipedia.org/wiki/Adams_(constructor)
      maxValue: http://en.wikipedia.org/wiki/Zakspeed
      frequentValue:
      - {'@type': ValueCount, storedValue: 'http://en.wikipedia.org/wiki/Cooper_Car_Company', valueRowCount: 11}
      - {'@type': ValueCount, storedValue: 'http://en.wikipedia.org/wiki/Team_Lotus', valueRowCount: 7}
      - {'@type': ValueCount, storedValue: 'http://en.wikipedia.org/wiki/Brabham', valueRowCount: 6}
      frequentValuesComplete: false
    claim:
    - '@id': tables/constructors#col-url-description
      '@type': Claim
      statement: the introduction website of the constructor
      about: tables/constructors#col-url
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#constructors-url]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [constructorid]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 208
alternateKey:
- '@id': tables/constructors#key-1
  '@type': Key
  label: Declared unique key name
  keyKind: alternate
  keyColumn: [tables/constructors#col-name]
  declared: true
  evidence: [references/database-schema#constructors]
claim:
- '@id': tables/constructors#row-meaning
  '@type': Claim
  statement: A single row represents one Formula 1 constructor (team) with its unique identifier, reference name, full name, nationality, and a URL to its introduction page.
  about: tables/constructors
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#constructors, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/constructors#table-description
  '@type': Claim
  statement: This table lists Formula 1 constructors (teams) and their basic attributes. Each constructor has a unique identifier and a unique full name, along with a reference name, nationality, and a URL to an introduction website. The table appears to be a reference or dimension table for constructors in the formula_1 database.
  about: tables/constructors
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#constructors, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `constructors`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one Formula 1 constructor (team) with its unique identifier, reference name, full name, nationality, and a URL to its introduction page.
- **table description** (candidate, hypothesized, model-proposal): This table lists Formula 1 constructors (teams) and their basic attributes. Each constructor has a unique identifier and a unique full name, along with a reference name, nationality, and a URL to an introduction website. The table appears to be a reference or dimension table for constructors in the formula_1 database.

Each row is one [constructor](../concepts/constructor.md) (candidate): A Formula 1 constructor (team) identified by constructorId and described by its reference name, full name, nationality, and URL. Named by `name`.

Rows: 208.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `constructorid` | bigint | PK | 0 | 208 | 1 | 210 |  | the unique identification number identifying constructors (accepted, documented, verbatim) |
| `constructorref` | text |  | 0 | 208 | adams | zakspeed |  | A short reference name for the constructor, as indicated by its expanded name 'Constructor Reference name'. (candidate, documented, model-extraction, data check not-possible) Quote: “Constructor Reference name” |
| `name` | text |  | 0 | 208 | Adams | Zakspeed |  | full name of the constructor (accepted, documented, verbatim) <br> names concept [constructor](../concepts/constructor.md): full name of the constructor (candidate) |
| `nationality` | text |  | 0 | 24 | American | Swiss | 10 most frequent of 24 values, 92% of the non-NULL rows: `British` (85), `American` (39), `Italian` (29), `French` (12), `German` (10), `Japanese` (5), `Swiss` (4), `Dutch` (3), `South African` (3), `Canadian` (2) | nationality of the constructor (accepted, documented, verbatim) |
| `url` | text |  | 0 | 171 | http://en.wikipedia.org/wiki/Adams_(cons… | http://en.wikipedia.org/wiki/Zakspeed | 3 most frequent of 171 values, 11% of the non-NULL rows: `http://en.wikipedia.org/wiki/Cooper_Car_Company` (11), `http://en.wikipedia.org/wiki/Team_Lotus` (7), `http://en.wikipedia.org/wiki/Brabham` (6) | the introduction website of the constructor (accepted, documented, verbatim) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Documented alternative names: `constructorref`: Constructor Reference name

Declared unique keys: name

## Relationships

- [constructorresults.constructorid → constructors.constructorid](../mappings/constructorresults-constructorid-to-constructors.md) (accepted, declared): *constructor* (inverse *constructor results*), the `constructors` row is the constructor that achieved the result ([constructor](../concepts/constructor.md))
- [constructorstandings.constructorid → constructors.constructorid](../mappings/constructorstandings-constructorid-to-constructors.md) (accepted, declared): *constructor* (inverse *constructor standings*), the `constructors` row is the constructor whose standing is recorded ([constructor](../concepts/constructor.md))
- [qualifying.constructorid → constructors.constructorid](../mappings/qualifying-constructorid-to-constructors.md) (accepted, declared): *constructor* (inverse *qualifying entries*), the `constructors` row is the constructor the driver drove for in qualifying ([constructor](../concepts/constructor.md))
- [results.constructorid → constructors.constructorid](../mappings/results-constructorid-to-constructors.md) (accepted, declared): *constructor* (inverse *results*), the `constructors` row is the constructor that achieved the race result ([constructor](../concepts/constructor.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`constructorresults`](../tables/constructorresults.md) to [`races`](../tables/races.md); `constructorresults` rows per `constructors` row that has any (`constructorresults.constructorid`: 64.4 on average).
- through [`constructorstandings`](../tables/constructorstandings.md) to [`races`](../tables/races.md); `constructorstandings` rows per `constructors` row that has any (`constructorstandings.constructorid`: 75.9 on average).
- through [`qualifying`](../tables/qualifying.md) to [`drivers`](../tables/drivers.md), [`races`](../tables/races.md); `qualifying` rows per `constructors` row that has any (`qualifying.constructorid`: 169.9 on average).
- through [`results`](../tables/results.md) to [`drivers`](../tables/drivers.md), [`races`](../tables/races.md), [`status`](../tables/status.md); `results` rows per `constructors` row that has any (`results.constructorid`: 112.0 on average).
