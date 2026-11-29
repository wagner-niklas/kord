---
type: table
title: atom
description: PostgreSQL table atom with 3 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/toxicology/
'@id': tables/atom
'@type': Table
isPartOf: ./
page: tables/atom.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://toxicology/atom
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/atom#col-atom-id
    '@type': Column
    name: atom_id
    belongsToTable: tables/atom
    sqlType: text
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: atom.atom_id
    evidence: [references/database-schema#atom]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 9111
      nullCount: 0
      distinctCount: 9111
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: TR000_1
      maxValue: TR501_9
    claim:
    - '@id': tables/atom#col-atom-id-description
      '@type': Claim
      statement: the unique id of atoms
      about: tables/atom#col-atom-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#atom-atom-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/atom#col-molecule-id
    '@type': Column
    name: molecule_id
    belongsToTable: tables/atom
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: atom.molecule_id
    evidence: [references/database-schema#atom]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 9111
      nullCount: 0
      distinctCount: 343
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: TR000
      maxValue: TR501
    claim:
    - '@id': tables/atom#col-molecule-id-description
      '@type': Claim
      statement: identifying the molecule to which the atom belongs
      about: tables/atom#col-molecule-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#atom-molecule-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/atom#col-molecule-id-format
      '@type': Claim
      statement: 'Format: TRXXX_i'
      about: tables/atom#col-molecule-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#atom-molecule-id]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: TRXXX_i represents ith atom of molecule TRXXX
      assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The format ''TRXXX_i'' describes atom_id, not molecule_id; the passage''s value description refers to the atom identifier, while the target column is molecule_id.'}
  - '@id': tables/atom#col-element
    '@type': Column
    name: element
    belongsToTable: tables/atom
    sqlType: text
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: atom.element
    evidence: [references/database-schema#atom]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 9111
      nullCount: 0
      distinctCount: 18
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: br
      maxValue: zn
      frequentValue:
      - {'@type': ValueCount, storedValue: h, valueRowCount: 4034}
      - {'@type': ValueCount, storedValue: c, valueRowCount: 3433}
      - {'@type': ValueCount, storedValue: o, valueRowCount: 737}
      - {'@type': ValueCount, storedValue: n, valueRowCount: 373}
      - {'@type': ValueCount, storedValue: cl, valueRowCount: 317}
      - {'@type': ValueCount, storedValue: s, valueRowCount: 94}
      - {'@type': ValueCount, storedValue: br, valueRowCount: 46}
      - {'@type': ValueCount, storedValue: na, valueRowCount: 32}
      - {'@type': ValueCount, storedValue: p, valueRowCount: 23}
      - {'@type': ValueCount, storedValue: f, valueRowCount: 10}
      frequentValuesComplete: false
    claim:
    - '@id': tables/atom#col-element-description
      '@type': Claim
      statement: the element of the toxicology
      about: tables/atom#col-element
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#atom-element]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [atom_id]
foreignKey: [mappings/atom-molecule-id-to-molecule]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 9111
claim:
- '@id': tables/atom#row-meaning
  '@type': Claim
  statement: A row represents one atom of a molecule, identified by a unique atom ID and associated with a molecule ID.
  about: tables/atom
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#atom, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/atom#table-description
  '@type': Claim
  statement: The atom table stores individual atoms that belong to molecules, with each atom having an element type. It links to the molecule table via the molecule_id foreign key, and the atom_id is a unique identifier for each atom.
  about: tables/atom
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#atom, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `atom`

- **row meaning** (candidate, hypothesized, model-proposal): A row represents one atom of a molecule, identified by a unique atom ID and associated with a molecule ID.
- **table description** (candidate, hypothesized, model-proposal): The atom table stores individual atoms that belong to molecules, with each atom having an element type. It links to the molecule table via the molecule_id foreign key, and the atom_id is a unique identifier for each atom.

Each row is one [atom](../concepts/atom.md) (candidate): An atom of a molecule, identified by a unique atom ID and associated with a molecule.

Rows: 9111.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `atom_id` | text | PK | 0 | 9111 | TR000_1 | TR501_9 |  | the unique id of atoms (accepted, documented, verbatim) |
| `molecule_id` | text | FK | 0 | 343 | TR000 | TR501 |  | identifying the molecule to which the atom belongs (accepted, documented, verbatim) <br> Format: TRXXX_i (candidate, documented, model-extraction, data check not-possible) Quote: “TRXXX_i represents ith atom of molecule TRXXX” Note: Critic: The format 'TRXXX_i' describes atom_id, not molecule_id; the passage's value description refers to the atom identifier, while the target column is molecule_id. <br> refers to concept [molecule](../concepts/molecule.md): molecule to which the atom belongs (candidate) |
| `element` | text |  | 0 | 18 | br | zn | 10 most frequent of 18 values, 99% of the non-NULL rows: `h` (4034), `c` (3433), `o` (737), `n` (373), `cl` (317), `s` (94), `br` (46), `na` (32), `p` (23), `f` (10) | the element of the toxicology (accepted, documented, verbatim) <br> documented codes: `cl` = chlorine; `c` = carbon; `h` = hydrogen; `o` = oxygen; `s` = sulfur; `n` = nitrogen; `p` = phosphorus; `na` = sodium; `br` = bromine; `f` = fluorine; `i` = iodine; `sn` = Tin; … 3 more ([all 15 codes](../values/atom-col-element.md)) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [atom.molecule_id → molecule.molecule_id](../mappings/atom-molecule-id-to-molecule.md) (accepted, declared): *molecule* (inverse *atoms*), the `molecule` row is the molecule to which the atom belongs ([molecule](../concepts/molecule.md))
- [connected.atom_id → atom.atom_id](../mappings/connected-atom-id-to-atom.md) (accepted, declared): *first atom* (inverse *connections as first atom*), the `atom` row is the first atom of the connection ([atom](../concepts/atom.md))
- [connected.atom_id2 → atom.atom_id](../mappings/connected-atom-id2-to-atom.md) (accepted, declared): *second atom* (inverse *connections as second atom*), the `atom` row is the second atom of the connection ([atom](../concepts/atom.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`connected`](../tables/connected.md) to [`bond`](../tables/bond.md); `connected` rows per `atom` row that has any (`connected.atom_id`: 2.0 on average; `connected.atom_id2`: 2.0 on average).

## Values and rules

- Values: [Codes of atom.element](../values/atom-col-element.md)
