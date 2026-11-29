---
type: reference
title: Declared SQLite schema
description: The CREATE statements of the database as stored in its SQLite catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-sqlite/toxicology/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-mini-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#atom
  '@type': Passage
  locator: sqlite_master#atom
  text: "CREATE TABLE `atom` (\n  `atom_id` TEXT NOT NULL,\n  `molecule_id` TEXT DEFAULT NULL,\n  `element` TEXT DEFAULT NULL,\n  PRIMARY KEY (`atom_id`),\n  FOREIGN KEY (`molecule_id`) REFERENCES `molecule` (`molecule_id`)\n)"
  textKind: verbatim-ddl
  sourceVersion: 4df4094208e0799d5e5f0e2b5bc5c415cf87b1208ebaf8f4c14c7af445b682c5
  passageSha256: 4b59022091ce44cb765e1b36facdd8f65c80bbda5562f84b8929e346d2892e24
  label: 'Declared SQLite schema: atom'
- '@id': references/database-schema#bond
  '@type': Passage
  locator: sqlite_master#bond
  text: "CREATE TABLE `bond` (\n  `bond_id` TEXT NOT NULL,\n  `molecule_id` TEXT DEFAULT NULL,\n  `bond_type` TEXT DEFAULT NULL,\n  PRIMARY KEY (`bond_id`),\n  FOREIGN KEY (`molecule_id`) REFERENCES `molecule` (`molecule_id`)\n)"
  textKind: verbatim-ddl
  sourceVersion: 4df4094208e0799d5e5f0e2b5bc5c415cf87b1208ebaf8f4c14c7af445b682c5
  passageSha256: d6958cb07e0a41335606939e4f89d0b283cc03d5b64f9cb9f3ee1432f814f44e
  label: 'Declared SQLite schema: bond'
- '@id': references/database-schema#connected
  '@type': Passage
  locator: sqlite_master#connected
  text: "CREATE TABLE `connected` (\n  `atom_id` TEXT NOT NULL,\n  `atom_id2` TEXT NOT NULL,\n  `bond_id` TEXT DEFAULT NULL,\n  PRIMARY KEY (`atom_id`,`atom_id2`),\n  FOREIGN KEY (`atom_id`) REFERENCES `atom` (`atom_id`) ON DELETE CASCADE ON UPDATE CASCADE,\n  FOREIGN KEY (`atom_id2`) REFERENCES `atom` (`atom_id`) ON DELETE CASCADE ON UPDATE CASCADE,\n  FOREIGN KEY (`bond_id`) REFERENCES `bond` (`bond_id`) ON DELETE CASCADE ON UPDATE CASCADE\n)"
  textKind: verbatim-ddl
  sourceVersion: 4df4094208e0799d5e5f0e2b5bc5c415cf87b1208ebaf8f4c14c7af445b682c5
  passageSha256: e5101b261260b09818d1c30c46e36649ae4e473695b132d948b991bf16886414
  label: 'Declared SQLite schema: connected'
- '@id': references/database-schema#element
  '@type': Passage
  locator: sqlite_master#element
  text: "CREATE TABLE `element` (\n  `element_id` TEXT NOT NULL,\n  `element_name` TEXT NOT NULL,\n  PRIMARY KEY (`element_id`)\n)"
  textKind: verbatim-ddl
  sourceVersion: 4df4094208e0799d5e5f0e2b5bc5c415cf87b1208ebaf8f4c14c7af445b682c5
  passageSha256: 0a097299b357651ab928db043b30a1ceaf9519fae854de26f0a2795a6fc5f6e1
  label: 'Declared SQLite schema: element'
- '@id': references/database-schema#molecule
  '@type': Passage
  locator: sqlite_master#molecule
  text: "CREATE TABLE `molecule` (\n  `molecule_id` TEXT NOT NULL,\n  `label` TEXT DEFAULT NULL,\n  PRIMARY KEY (`molecule_id`)\n)"
  textKind: verbatim-ddl
  sourceVersion: 4df4094208e0799d5e5f0e2b5bc5c415cf87b1208ebaf8f4c14c7af445b682c5
  passageSha256: 9465a3b920ff02925feb7f95aa8448d3d7868a011a2bbc8ab4c6e09c8caaf8ce
  label: 'Declared SQLite schema: molecule'
---

# Declared SQLite schema

## atom

Locator: `sqlite_master#atom`

```text
CREATE TABLE `atom` (
  `atom_id` TEXT NOT NULL,
  `molecule_id` TEXT DEFAULT NULL,
  `element` TEXT DEFAULT NULL,
  PRIMARY KEY (`atom_id`),
  FOREIGN KEY (`molecule_id`) REFERENCES `molecule` (`molecule_id`)
)
```

## bond

Locator: `sqlite_master#bond`

```text
CREATE TABLE `bond` (
  `bond_id` TEXT NOT NULL,
  `molecule_id` TEXT DEFAULT NULL,
  `bond_type` TEXT DEFAULT NULL,
  PRIMARY KEY (`bond_id`),
  FOREIGN KEY (`molecule_id`) REFERENCES `molecule` (`molecule_id`)
)
```

## connected

Locator: `sqlite_master#connected`

```text
CREATE TABLE `connected` (
  `atom_id` TEXT NOT NULL,
  `atom_id2` TEXT NOT NULL,
  `bond_id` TEXT DEFAULT NULL,
  PRIMARY KEY (`atom_id`,`atom_id2`),
  FOREIGN KEY (`atom_id`) REFERENCES `atom` (`atom_id`) ON DELETE CASCADE ON UPDATE CASCADE,
  FOREIGN KEY (`atom_id2`) REFERENCES `atom` (`atom_id`) ON DELETE CASCADE ON UPDATE CASCADE,
  FOREIGN KEY (`bond_id`) REFERENCES `bond` (`bond_id`) ON DELETE CASCADE ON UPDATE CASCADE
)
```

## element

Locator: `sqlite_master#element`

```text
CREATE TABLE `element` (
  `element_id` TEXT NOT NULL,
  `element_name` TEXT NOT NULL,
  PRIMARY KEY (`element_id`)
)
```

## molecule

Locator: `sqlite_master#molecule`

```text
CREATE TABLE `molecule` (
  `molecule_id` TEXT NOT NULL,
  `label` TEXT DEFAULT NULL,
  PRIMARY KEY (`molecule_id`)
)
```
