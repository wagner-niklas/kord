---
type: reference
title: Database description files
description: The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/toxicology/
'@id': references/database-description
'@type': Reference
isPartOf: ./
page: references/database-description.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: benchmark-database-description
lifecycle: accepted
passage:
- '@id': references/database-description#atom-atom-id
  '@type': Passage
  locator: database_description/atom.csv#row=2
  text: 'column: atom_id

    expanded name: atom id

    description: the unique id of atoms

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 9de75492701c77c1229242e8c3b688ced9eb9095ac59d37361dfb0ec34300245
  passageSha256: e5c218e7a08c526c7d32da699f43ae5eb9140b8d135f06f7148614eebdc874ce
  label: 'Database description files: atom-atom-id'
- '@id': references/database-description#atom-molecule-id
  '@type': Passage
  locator: database_description/atom.csv#row=3
  text: 'column: molecule_id

    expanded name: molecule id

    description: identifying the molecule to which the atom belongs

    data format: text

    value description: commonsense evidence:

    TRXXX_i represents ith atom of molecule TRXXX'
  textKind: csv-row-fields
  sourceVersion: 9de75492701c77c1229242e8c3b688ced9eb9095ac59d37361dfb0ec34300245
  passageSha256: bffe6e716974a279b96c352b8ff89396d2ce411e7bd5650c330d987d42cdee63
  label: 'Database description files: atom-molecule-id'
- '@id': references/database-description#atom-element
  '@type': Passage
  locator: database_description/atom.csv#row=4
  text: 'column: element

    description: the element of the toxicology

    data format: text

    value description: • cl: chlorine

    • c: carbon

    • h: hydrogen

    • o: oxygen

    • s: sulfur

    • n: nitrogen

    • p: phosphorus

    • na: sodium

    • br: bromine

    • f: fluorine

    • i: iodine

    • sn: Tin

    • pb: lead

    • te: tellurium

    • ca: Calcium'
  textKind: csv-row-fields
  sourceVersion: 9de75492701c77c1229242e8c3b688ced9eb9095ac59d37361dfb0ec34300245
  passageSha256: 9fd93a1ef5e1e67ed24ec8868b38631fa17fecf424db89c560720fe1238f4737
  label: 'Database description files: atom-element'
- '@id': references/database-description#bond-bond-id
  '@type': Passage
  locator: database_description/bond.csv#row=2
  text: 'column: bond_id

    description: unique id representing bonds

    data format: text

    value description: TRxxx_A1_A2:

    TRXXX refers to which molecule

    A1 and A2 refers to which atom'
  textKind: csv-row-fields
  sourceVersion: 7d200d38b0dcc07e8fe22718bd6bdb1bdf4b6522b7a84a5d0c95340b6d8cb4bc
  passageSha256: b93548dc6a93277a6f576a5e75c1c31b56a02179fc91a7cda65a84eee0e29194
  label: 'Database description files: bond-bond-id'
- '@id': references/database-description#bond-molecule-id
  '@type': Passage
  locator: database_description/bond.csv#row=3
  text: 'column: molecule_id

    description: identifying the molecule in which the bond appears

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 7d200d38b0dcc07e8fe22718bd6bdb1bdf4b6522b7a84a5d0c95340b6d8cb4bc
  passageSha256: e1544b82e579d42ad7b05dc82d63523c64f0441862c866facedca03c3e9e0ae9
  label: 'Database description files: bond-molecule-id'
- '@id': references/database-description#bond-bond-type
  '@type': Passage
  locator: database_description/bond.csv#row=4
  text: 'column: bond_type

    description: type of the bond

    data format: text

    value description: commonsense evidence:

    “-”: single bond

    ''='': double bond

    ''#'': triple bond'
  textKind: csv-row-fields
  sourceVersion: 7d200d38b0dcc07e8fe22718bd6bdb1bdf4b6522b7a84a5d0c95340b6d8cb4bc
  passageSha256: a8e1d5c1cfd743dead8299f28107e0794b5de8a9d4dc0f2279233a3d57e1ffb1
  label: 'Database description files: bond-bond-type'
- '@id': references/database-description#connected-atom-id
  '@type': Passage
  locator: database_description/connected.csv#row=2
  text: 'column: atom_id

    expanded name: atom id

    description: id of the first atom

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 589b24206b9f884863ca57f3e339abcb2409a15feeaff0b08afcd955cd211036
  passageSha256: b6131bd6b09170a6461f1a52193455907dac37a1336ce727942a814134908063
  label: 'Database description files: connected-atom-id'
- '@id': references/database-description#connected-atom-id2
  '@type': Passage
  locator: database_description/connected.csv#row=3
  text: 'column: atom_id2

    expanded name: atom id 2

    description: id of the second atom

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 589b24206b9f884863ca57f3e339abcb2409a15feeaff0b08afcd955cd211036
  passageSha256: 2f5ec0582c2c67dee108a351ad048640f3167058faf9eab853592760317ba98b
  label: 'Database description files: connected-atom-id2'
- '@id': references/database-description#connected-bond-id
  '@type': Passage
  locator: database_description/connected.csv#row=4
  text: 'column: bond_id

    expanded name: bond id

    description: bond id representing bond between two atoms

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 589b24206b9f884863ca57f3e339abcb2409a15feeaff0b08afcd955cd211036
  passageSha256: d9dcbb609d7d42c03cd1f0e5023c870d2c77f73334e8ed5c493bfffbffa1e495
  label: 'Database description files: connected-bond-id'
- '@id': references/database-description#molecule-molecule-id
  '@type': Passage
  locator: database_description/molecule.csv#row=2
  text: 'column: molecule_id

    expanded name: molecule id

    description: unique id of molecule

    data format: text

    value description: "+" --> this molecule / compound is carcinogenic

    ''-'' this molecule is not / compound carcinogenic'
  textKind: csv-row-fields
  sourceVersion: a6ff2966916d03b07fd3ce275823d9ec65abb0b55158e871b07c40972b292d70
  passageSha256: 1c2ebbc140bca30f5bc8ea10c3718ed7a0f1c59694fb27b3ae02f37e925be311
  label: 'Database description files: molecule-molecule-id'
- '@id': references/database-description#molecule-label
  '@type': Passage
  locator: database_description/molecule.csv#row=3
  text: 'column: label

    description: whether this molecule is carcinogenic or not

    data format: text'
  textKind: csv-row-fields
  sourceVersion: a6ff2966916d03b07fd3ce275823d9ec65abb0b55158e871b07c40972b292d70
  passageSha256: ab12c635a2dfca8fd48192fd2108d6817f0a9bcbd11074402827c8740f332b58
  label: 'Database description files: molecule-label'
prov:wasDerivedFrom:
  '@id': https://drive.google.com/file/d/13VLWIwpw5E3d5DUkMvzw7hvHE67a4XkG/view
  label: BIRD Mini-Dev complete package minidev_0703.zip (2025-07-03)
  sourceFileSha256: aeb211c0e39010bbdae3838bb5e8bd27dc446ed77495b1709f85ccc9bf67f2be
  resource: minidev/MINIDEV/dev_databases/toxicology/database_description
snapshot: references/database-snapshot
scopeNote: Description files taken unchanged from BIRD Mini-Dev complete package minidev_0703.zip (2025-07-03) (minidev/MINIDEV/dev_databases/toxicology/database_description, archive SHA-256 aeb211c0e39010bbdae3838bb5e8bd27dc446ed77495b1709f85ccc9bf67f2be) and used with BIRD Mini-Dev 2026 SQLite snapshot (Mini-Dev 1024) (snapshot SHA-256 4df4094208e0799d5e5f0e2b5bc5c415cf87b1208ebaf8f4c14c7af445b682c5).
---

# Database description files

## Provenance

Description files taken unchanged from BIRD Mini-Dev complete package minidev_0703.zip (2025-07-03) (minidev/MINIDEV/dev_databases/toxicology/database_description, archive SHA-256 aeb211c0e39010bbdae3838bb5e8bd27dc446ed77495b1709f85ccc9bf67f2be) and used with BIRD Mini-Dev 2026 SQLite snapshot (Mini-Dev 1024) (snapshot SHA-256 4df4094208e0799d5e5f0e2b5bc5c415cf87b1208ebaf8f4c14c7af445b682c5). Source: <https://drive.google.com/file/d/13VLWIwpw5E3d5DUkMvzw7hvHE67a4XkG/view>.

| File | SHA-256 |
|---|---|
| `atom.csv` | `9de75492701c77c1229242e8c3b688ced9eb9095ac59d37361dfb0ec34300245` |
| `bond.csv` | `7d200d38b0dcc07e8fe22718bd6bdb1bdf4b6522b7a84a5d0c95340b6d8cb4bc` |
| `connected.csv` | `589b24206b9f884863ca57f3e339abcb2409a15feeaff0b08afcd955cd211036` |
| `molecule.csv` | `a6ff2966916d03b07fd3ce275823d9ec65abb0b55158e871b07c40972b292d70` |

## atom-atom-id

Locator: `database_description/atom.csv#row=2`

```text
column: atom_id
expanded name: atom id
description: the unique id of atoms
data format: text
```

## atom-molecule-id

Locator: `database_description/atom.csv#row=3`

```text
column: molecule_id
expanded name: molecule id
description: identifying the molecule to which the atom belongs
data format: text
value description: commonsense evidence:
TRXXX_i represents ith atom of molecule TRXXX
```

## atom-element

Locator: `database_description/atom.csv#row=4`

```text
column: element
description: the element of the toxicology
data format: text
value description: • cl: chlorine
• c: carbon
• h: hydrogen
• o: oxygen
• s: sulfur
• n: nitrogen
• p: phosphorus
• na: sodium
• br: bromine
• f: fluorine
• i: iodine
• sn: Tin
• pb: lead
• te: tellurium
• ca: Calcium
```

## bond-bond-id

Locator: `database_description/bond.csv#row=2`

```text
column: bond_id
description: unique id representing bonds
data format: text
value description: TRxxx_A1_A2:
TRXXX refers to which molecule
A1 and A2 refers to which atom
```

## bond-molecule-id

Locator: `database_description/bond.csv#row=3`

```text
column: molecule_id
description: identifying the molecule in which the bond appears
data format: text
```

## bond-bond-type

Locator: `database_description/bond.csv#row=4`

```text
column: bond_type
description: type of the bond
data format: text
value description: commonsense evidence:
“-”: single bond
'=': double bond
'#': triple bond
```

## connected-atom-id

Locator: `database_description/connected.csv#row=2`

```text
column: atom_id
expanded name: atom id
description: id of the first atom
data format: text
```

## connected-atom-id2

Locator: `database_description/connected.csv#row=3`

```text
column: atom_id2
expanded name: atom id 2
description: id of the second atom
data format: text
```

## connected-bond-id

Locator: `database_description/connected.csv#row=4`

```text
column: bond_id
expanded name: bond id
description: bond id representing bond between two atoms
data format: text
```

## molecule-molecule-id

Locator: `database_description/molecule.csv#row=2`

```text
column: molecule_id
expanded name: molecule id
description: unique id of molecule
data format: text
value description: "+" --> this molecule / compound is carcinogenic
'-' this molecule is not / compound carcinogenic
```

## molecule-label

Locator: `database_description/molecule.csv#row=3`

```text
column: label
description: whether this molecule is carcinogenic or not
data format: text
```
