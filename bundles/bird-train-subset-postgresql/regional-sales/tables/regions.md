---
type: table
title: regions
description: PostgreSQL table regions with 3 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/regional-sales/
'@id': tables/regions
'@type': Table
isPartOf: ./
page: tables/regions.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://regional-sales/regions
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/regions#col-statecode
    '@type': Column
    name: statecode
    belongsToTable: tables/regions
    sqlType: text
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: regions.statecode
    evidence: [references/database-schema#regions]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 48
      nullCount: 0
      distinctCount: 48
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: AL
      maxValue: WY
    claim:
    - '@id': tables/regions#col-statecode-description
      '@type': Claim
      statement: the unique code identifying the state
      about: tables/regions#col-statecode
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#regions-statecode]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/regions#col-state
    '@type': Column
    name: state
    belongsToTable: tables/regions
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: regions.state
    evidence: [references/database-schema#regions]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 48
      nullCount: 0
      distinctCount: 48
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Alabama
      maxValue: Wyoming
    claim:
    - '@id': tables/regions#col-state-description
      '@type': Claim
      statement: full state name
      about: tables/regions#col-state
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#regions-state]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/regions#col-region
    '@type': Column
    name: region
    belongsToTable: tables/regions
    sqlType: text
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: regions.region
    evidence: [references/database-schema#regions]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 48
      nullCount: 0
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Midwest
      maxValue: West
      frequentValue:
      - {'@type': ValueCount, storedValue: South, valueRowCount: 16}
      - {'@type': ValueCount, storedValue: Midwest, valueRowCount: 12}
      - {'@type': ValueCount, storedValue: West, valueRowCount: 12}
      - {'@type': ValueCount, storedValue: Northeast, valueRowCount: 8}
      frequentValuesComplete: true
    claim:
    - '@id': tables/regions#col-region-description
      '@type': Claim
      statement: the region where the state is located in
      about: tables/regions#col-region
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#regions-region]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [statecode]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 48
claim:
- '@id': tables/regions#row-meaning
  '@type': Claim
  statement: A row represents a single U.S. state, identified by its two-letter state code, with its full name and the region it belongs to.
  about: tables/regions
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#regions, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/regions#table-description
  '@type': Claim
  statement: The table lists U.S. states and their assigned regions. It provides a mapping from state codes to state names and to one of four regions (Northeast, Midwest, South, West).
  about: tables/regions
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#regions, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `regions`

- **row meaning** (candidate, hypothesized, model-proposal): A row represents a single U.S. state, identified by its two-letter state code, with its full name and the region it belongs to.
- **table description** (candidate, hypothesized, model-proposal): The table lists U.S. states and their assigned regions. It provides a mapping from state codes to state names and to one of four regions (Northeast, Midwest, South, West).

Each row is one [state](../concepts/state.md) (candidate): A state is identified by a two-letter state code and has a full name and a region. Named by `state`.

Rows: 48.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `statecode` | text | PK | 0 | 48 | AL | WY |  | the unique code identifying the state (accepted, documented, verbatim) |
| `state` | text |  | 0 | 48 | Alabama | Wyoming |  | full state name (accepted, documented, verbatim) <br> names concept [state](../concepts/state.md): full name of the state (candidate) |
| `region` | text |  | 0 | 4 | Midwest | West | all 4 values: `South` (16), `Midwest` (12), `West` (12), `Northeast` (8) | the region where the state is located in (accepted, documented, verbatim) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [store locations.statecode → regions.statecode](../mappings/store-locations-statecode-to-regions.md) (accepted, declared): *state* (inverse *store locations*), the `regions` row is the state where the store is located ([state](../concepts/state.md))
