---
type: table
title: bond
description: PostgreSQL table bond with 3 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/toxicology/
'@id': tables/bond
'@type': Table
isPartOf: ./
page: tables/bond.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://toxicology/bond
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/bond#col-bond-id
    '@type': Column
    name: bond_id
    belongsToTable: tables/bond
    sqlType: text
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: bond.bond_id
    evidence: [references/database-schema#bond]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 9156
      nullCount: 0
      distinctCount: 9156
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: TR000_1_2
      maxValue: TR501_9_21
    claim:
    - '@id': tables/bond#col-bond-id-description
      '@type': Claim
      statement: unique id representing bonds
      about: tables/bond#col-bond-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#bond-bond-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/bond#col-bond-id-format
      '@type': Claim
      statement: 'Format: TRxxx_A1_A2'
      about: tables/bond#col-bond-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#bond-bond-id]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: 'data format: text

        value description: TRxxx_A1_A2:

        TRXXX refers to which molecule

        A1 and A2 refers to which atom'
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/bond#col-molecule-id
    '@type': Column
    name: molecule_id
    belongsToTable: tables/bond
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: bond.molecule_id
    evidence: [references/database-schema#bond]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 9156
      nullCount: 0
      distinctCount: 343
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: TR000
      maxValue: TR501
    claim:
    - '@id': tables/bond#col-molecule-id-description
      '@type': Claim
      statement: identifying the molecule in which the bond appears
      about: tables/bond#col-molecule-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#bond-molecule-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/bond#col-bond-type
    '@type': Column
    name: bond_type
    belongsToTable: tables/bond
    sqlType: text
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: bond.bond_type
    evidence: [references/database-schema#bond]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 9156
      nullCount: 0
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '#'
      maxValue: '='
      frequentValue:
      - {'@type': ValueCount, storedValue: '-', valueRowCount: 7743}
      - {'@type': ValueCount, storedValue: '=', valueRowCount: 1408}
      - {'@type': ValueCount, storedValue: '#', valueRowCount: 5}
      frequentValuesComplete: true
    claim:
    - '@id': tables/bond#col-bond-type-description
      '@type': Claim
      statement: type of the bond
      about: tables/bond#col-bond-type
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#bond-bond-type]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [bond_id]
foreignKey: [mappings/bond-molecule-id-to-molecule]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 9156
claim:
- '@id': tables/bond#row-meaning
  '@type': Claim
  statement: A row represents a chemical bond between two atoms within a molecule, identified by the bond_id and associated with a molecule via molecule_id.
  about: tables/bond
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#bond, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/bond#table-description
  '@type': Claim
  statement: The bond table stores information about chemical bonds in molecules. Each bond has a unique identifier, belongs to a molecule, and has a bond type indicating whether it is single, double, or triple. The table links bonds to molecules through the molecule_id foreign key.
  about: tables/bond
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#bond, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `bond`

- **row meaning** (candidate, hypothesized, model-proposal): A row represents a chemical bond between two atoms within a molecule, identified by the bond_id and associated with a molecule via molecule_id.
- **table description** (candidate, hypothesized, model-proposal): The bond table stores information about chemical bonds in molecules. Each bond has a unique identifier, belongs to a molecule, and has a bond type indicating whether it is single, double, or triple. The table links bonds to molecules through the molecule_id foreign key.

Each row is one [bond](../concepts/bond.md) (candidate): A chemical bond between two atoms within a molecule, identified by a unique bond ID and associated with a molecule.

Rows: 9156.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `bond_id` | text | PK | 0 | 9156 | TR000_1_2 | TR501_9_21 |  | unique id representing bonds (accepted, documented, verbatim) <br> Format: TRxxx_A1_A2 (candidate, documented, model-extraction, data check not-possible) Quote: “data format: text value description: TRxxx_A1_A2: TRXXX refers to which molecule A1 and A2 refers to which atom” |
| `molecule_id` | text | FK | 0 | 343 | TR000 | TR501 |  | identifying the molecule in which the bond appears (accepted, documented, verbatim) <br> refers to concept [molecule](../concepts/molecule.md): molecule in which the bond appears (candidate) |
| `bond_type` | text |  | 0 | 3 | # | = | all 3 values: `-` (7743), `=` (1408), `#` (5) | type of the bond (accepted, documented, verbatim) <br> documented codes: `-` = single bond; `=` = double bond; `#` = triple bond ([codes with quotes](../values/bond-col-bond-type.md)) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [bond.molecule_id → molecule.molecule_id](../mappings/bond-molecule-id-to-molecule.md) (accepted, declared): *molecule* (inverse *bonds*), the `molecule` row is the molecule in which the bond appears ([molecule](../concepts/molecule.md))
- [connected.bond_id → bond.bond_id](../mappings/connected-bond-id-to-bond.md) (accepted, declared): *bond* (inverse *connections*), the `bond` row is the bond that connects the two atoms ([bond](../concepts/bond.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`connected`](../tables/connected.md) to [`atom`](../tables/atom.md); `connected` rows per `bond` row that has any (`connected.bond_id`: 2.0 on average).

## Values and rules

- Values: [Codes of bond.bond_type](../values/bond-col-bond-type.md)
