---
type: reference
title: Declared MySQL schema
description: The CREATE TABLE statements of the database, read from its MySQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/toxicology/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#atom
  '@type': Passage
  locator: SHOW CREATE TABLE#atom
  text: "CREATE TABLE `atom` (\n  `atom_id` varchar(256) NOT NULL,\n  `molecule_id` varchar(256) DEFAULT NULL,\n  `element` text,\n  PRIMARY KEY (`atom_id`),\n  KEY `molecule_id` (`molecule_id`),\n  CONSTRAINT `atom_ibfk_1` FOREIGN KEY (`molecule_id`) REFERENCES `molecule` (`molecule_id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 90fc9e8c0a91023f9488640266118b77d6de64e1d54aa04479b73bca213cd284
  passageSha256: 04ce4ffa5974ce6149a7ab96e5d5d1ad43fcd60de1326838bba29a4e80485cff
  label: 'Declared MySQL schema: atom'
- '@id': references/database-schema#bond
  '@type': Passage
  locator: SHOW CREATE TABLE#bond
  text: "CREATE TABLE `bond` (\n  `bond_id` varchar(256) NOT NULL,\n  `molecule_id` varchar(256) DEFAULT NULL,\n  `bond_type` text,\n  PRIMARY KEY (`bond_id`),\n  KEY `molecule_id` (`molecule_id`),\n  CONSTRAINT `bond_ibfk_1` FOREIGN KEY (`molecule_id`) REFERENCES `molecule` (`molecule_id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 90fc9e8c0a91023f9488640266118b77d6de64e1d54aa04479b73bca213cd284
  passageSha256: 23741d2c5480b1ffbd2badcedbf64c3be0bb5e119cb60f32a03285aeb8d85f01
  label: 'Declared MySQL schema: bond'
- '@id': references/database-schema#connected
  '@type': Passage
  locator: SHOW CREATE TABLE#connected
  text: "CREATE TABLE `connected` (\n  `atom_id` varchar(256) NOT NULL,\n  `atom_id2` varchar(256) NOT NULL,\n  `bond_id` varchar(256) DEFAULT NULL,\n  PRIMARY KEY (`atom_id`,`atom_id2`),\n  KEY `atom_id2` (`atom_id2`),\n  KEY `bond_id` (`bond_id`),\n  CONSTRAINT `connected_ibfk_1` FOREIGN KEY (`atom_id`) REFERENCES `atom` (`atom_id`) ON DELETE CASCADE ON UPDATE CASCADE,\n  CONSTRAINT `connected_ibfk_2` FOREIGN KEY (`atom_id2`) REFERENCES `atom` (`atom_id`) ON DELETE CASCADE ON UPDATE CASCADE,\n  CONSTRAINT `connected_ibfk_3` FOREIGN KEY (`bond_id`) REFERENCES `bond` (`bond_id`) ON DELETE CASCADE ON UPDATE CASCADE\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 90fc9e8c0a91023f9488640266118b77d6de64e1d54aa04479b73bca213cd284
  passageSha256: 043dffb79a2c5adc43363d9da32262bcfa41dbdea39ed7c888f4010e3bd66bc6
  label: 'Declared MySQL schema: connected'
- '@id': references/database-schema#molecule
  '@type': Passage
  locator: SHOW CREATE TABLE#molecule
  text: "CREATE TABLE `molecule` (\n  `molecule_id` varchar(256) NOT NULL,\n  `label` text,\n  PRIMARY KEY (`molecule_id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 90fc9e8c0a91023f9488640266118b77d6de64e1d54aa04479b73bca213cd284
  passageSha256: ac70afd729c0c0ae915b72171e96ec0804cd76ab09c87e4ff1668dc8a1808b7e
  label: 'Declared MySQL schema: molecule'
---

# Declared MySQL schema

## atom

Locator: `SHOW CREATE TABLE#atom`

```text
CREATE TABLE `atom` (
  `atom_id` varchar(256) NOT NULL,
  `molecule_id` varchar(256) DEFAULT NULL,
  `element` text,
  PRIMARY KEY (`atom_id`),
  KEY `molecule_id` (`molecule_id`),
  CONSTRAINT `atom_ibfk_1` FOREIGN KEY (`molecule_id`) REFERENCES `molecule` (`molecule_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## bond

Locator: `SHOW CREATE TABLE#bond`

```text
CREATE TABLE `bond` (
  `bond_id` varchar(256) NOT NULL,
  `molecule_id` varchar(256) DEFAULT NULL,
  `bond_type` text,
  PRIMARY KEY (`bond_id`),
  KEY `molecule_id` (`molecule_id`),
  CONSTRAINT `bond_ibfk_1` FOREIGN KEY (`molecule_id`) REFERENCES `molecule` (`molecule_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## connected

Locator: `SHOW CREATE TABLE#connected`

```text
CREATE TABLE `connected` (
  `atom_id` varchar(256) NOT NULL,
  `atom_id2` varchar(256) NOT NULL,
  `bond_id` varchar(256) DEFAULT NULL,
  PRIMARY KEY (`atom_id`,`atom_id2`),
  KEY `atom_id2` (`atom_id2`),
  KEY `bond_id` (`bond_id`),
  CONSTRAINT `connected_ibfk_1` FOREIGN KEY (`atom_id`) REFERENCES `atom` (`atom_id`) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT `connected_ibfk_2` FOREIGN KEY (`atom_id2`) REFERENCES `atom` (`atom_id`) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT `connected_ibfk_3` FOREIGN KEY (`bond_id`) REFERENCES `bond` (`bond_id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## molecule

Locator: `SHOW CREATE TABLE#molecule`

```text
CREATE TABLE `molecule` (
  `molecule_id` varchar(256) NOT NULL,
  `label` text,
  PRIMARY KEY (`molecule_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```
