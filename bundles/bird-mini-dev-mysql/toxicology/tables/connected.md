---
type: table
title: connected
description: MySQL table connected with 3 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/toxicology/
'@id': tables/connected
'@type': Table
isPartOf: ./
page: tables/connected.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: mysql://toxicology/connected
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/connected#col-atom-id
    '@type': Column
    name: atom_id
    belongsToTable: tables/connected
    sqlType: varchar(256)
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: connected.atom_id
    evidence: [references/database-schema#connected]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 18312
      nullCount: 0
      distinctCount: 9073
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: TR000_1
      maxValue: TR501_9
    claim:
    - '@id': tables/connected#col-atom-id-description
      '@type': Claim
      statement: id of the first atom
      about: tables/connected#col-atom-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#connected-atom-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/connected#col-atom-id2
    '@type': Column
    name: atom_id2
    belongsToTable: tables/connected
    sqlType: varchar(256)
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: connected.atom_id2
    evidence: [references/database-schema#connected]
    primaryKeyPosition: 2
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 18312
      nullCount: 0
      distinctCount: 9073
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: TR000_1
      maxValue: TR501_9
    claim:
    - '@id': tables/connected#col-atom-id2-description
      '@type': Claim
      statement: id of the second atom
      about: tables/connected#col-atom-id2
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#connected-atom-id2]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/connected#col-bond-id
    '@type': Column
    name: bond_id
    belongsToTable: tables/connected
    sqlType: varchar(256)
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: connected.bond_id
    evidence: [references/database-schema#connected]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 18312
      nullCount: 0
      distinctCount: 9156
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: TR000_1_2
      maxValue: TR501_9_21
    claim:
    - '@id': tables/connected#col-bond-id-description
      '@type': Claim
      statement: bond id representing bond between two atoms
      about: tables/connected#col-bond-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#connected-bond-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [atom_id, atom_id2]
foreignKey: [mappings/connected-atom-id-to-atom, mappings/connected-atom-id2-to-atom, mappings/connected-bond-id-to-bond]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 18312
claim:
- '@id': tables/connected#row-meaning
  '@type': Claim
  statement: A row represents a connection between two atoms, identified by atom_id and atom_id2, and optionally the bond that connects them.
  about: tables/connected
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#connected, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/connected#table-description
  '@type': Claim
  statement: The table stores pairs of atoms that are connected, with each pair appearing twice (once in each direction) and sharing the same bond_id. The bond_id references a bond record that represents the bond between the two atoms.
  about: tables/connected
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#connected, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `connected`

- **row meaning** (candidate, hypothesized, model-proposal): A row represents a connection between two atoms, identified by atom_id and atom_id2, and optionally the bond that connects them.
- **table description** (candidate, hypothesized, model-proposal): The table stores pairs of atoms that are connected, with each pair appearing twice (once in each direction) and sharing the same bond_id. The bond_id references a bond record that represents the bond between the two atoms.

Each row is one [atom connection](../concepts/atom-connection.md) (candidate): A connection is a pair of atoms that are linked, optionally through a bond.

Rows: 18312.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `atom_id` | varchar(256) | PK, FK | 0 | 9073 | TR000_1 | TR501_9 |  | id of the first atom (accepted, documented, verbatim) <br> refers to concept [atom](../concepts/atom.md): first atom of the connection (candidate) |
| `atom_id2` | varchar(256) | PK, FK | 0 | 9073 | TR000_1 | TR501_9 |  | id of the second atom (accepted, documented, verbatim) <br> refers to concept [atom](../concepts/atom.md): second atom of the connection (candidate) |
| `bond_id` | varchar(256) | FK | 0 | 9156 | TR000_1_2 | TR501_9_21 |  | bond id representing bond between two atoms (accepted, documented, verbatim) <br> refers to concept [bond](../concepts/bond.md): bond that connects the two atoms (candidate) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [connected.atom_id → atom.atom_id](../mappings/connected-atom-id-to-atom.md) (accepted, declared): *first atom* (inverse *connections as first atom*), the `atom` row is the first atom of the connection ([atom](../concepts/atom.md))
- [connected.atom_id2 → atom.atom_id](../mappings/connected-atom-id2-to-atom.md) (accepted, declared): *second atom* (inverse *connections as second atom*), the `atom` row is the second atom of the connection ([atom](../concepts/atom.md))
- [connected.bond_id → bond.bond_id](../mappings/connected-bond-id-to-bond.md) (accepted, declared): *bond* (inverse *connections*), the `bond` row is the bond that connects the two atoms ([bond](../concepts/bond.md))
