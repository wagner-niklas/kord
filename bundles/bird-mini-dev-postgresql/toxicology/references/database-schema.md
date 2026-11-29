---
type: reference
title: Declared PostgreSQL schema
description: The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/toxicology/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#atom
  '@type': Passage
  locator: information_schema.columns#atom
  text: "CREATE TABLE \"atom\" (\n    \"atom_id\" text NOT NULL,\n    \"molecule_id\" text,\n    \"element\" text,\n    PRIMARY KEY (\"atom_id\"),\n    FOREIGN KEY (\"molecule_id\") REFERENCES \"molecule\" (\"molecule_id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 60d2f61388c80a523504752464bfac539c91389d8857b6f330ad14602226413a
  passageSha256: cc00d8480e2a97a44523d75356af095ad9f50d8cd7c785cea343ab977dcd0d8b
  label: 'Declared PostgreSQL schema: atom'
- '@id': references/database-schema#bond
  '@type': Passage
  locator: information_schema.columns#bond
  text: "CREATE TABLE \"bond\" (\n    \"bond_id\" text NOT NULL,\n    \"molecule_id\" text,\n    \"bond_type\" text,\n    PRIMARY KEY (\"bond_id\"),\n    FOREIGN KEY (\"molecule_id\") REFERENCES \"molecule\" (\"molecule_id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 60d2f61388c80a523504752464bfac539c91389d8857b6f330ad14602226413a
  passageSha256: 1511f02e8786478ac13584ec20b6d1761f926387461ddcec670c96aa1cf87bc5
  label: 'Declared PostgreSQL schema: bond'
- '@id': references/database-schema#connected
  '@type': Passage
  locator: information_schema.columns#connected
  text: "CREATE TABLE \"connected\" (\n    \"atom_id\" text NOT NULL,\n    \"atom_id2\" text NOT NULL,\n    \"bond_id\" text,\n    PRIMARY KEY (\"atom_id\", \"atom_id2\"),\n    FOREIGN KEY (\"atom_id2\") REFERENCES \"atom\" (\"atom_id\"),\n    FOREIGN KEY (\"atom_id\") REFERENCES \"atom\" (\"atom_id\"),\n    FOREIGN KEY (\"bond_id\") REFERENCES \"bond\" (\"bond_id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 60d2f61388c80a523504752464bfac539c91389d8857b6f330ad14602226413a
  passageSha256: 119291cf94551ce4dbd4481084e3fc39bee6d7df487302091e8be251892e9edb
  label: 'Declared PostgreSQL schema: connected'
- '@id': references/database-schema#molecule
  '@type': Passage
  locator: information_schema.columns#molecule
  text: "CREATE TABLE \"molecule\" (\n    \"molecule_id\" text NOT NULL,\n    \"label\" text,\n    PRIMARY KEY (\"molecule_id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 60d2f61388c80a523504752464bfac539c91389d8857b6f330ad14602226413a
  passageSha256: 697107c1b8588d64d87411d6b5912bd3e773cb8daf0b1afa66e24c7ee5c65b95
  label: 'Declared PostgreSQL schema: molecule'
---

# Declared PostgreSQL schema

## atom

Locator: `information_schema.columns#atom`

```text
CREATE TABLE "atom" (
    "atom_id" text NOT NULL,
    "molecule_id" text,
    "element" text,
    PRIMARY KEY ("atom_id"),
    FOREIGN KEY ("molecule_id") REFERENCES "molecule" ("molecule_id")
)
```

## bond

Locator: `information_schema.columns#bond`

```text
CREATE TABLE "bond" (
    "bond_id" text NOT NULL,
    "molecule_id" text,
    "bond_type" text,
    PRIMARY KEY ("bond_id"),
    FOREIGN KEY ("molecule_id") REFERENCES "molecule" ("molecule_id")
)
```

## connected

Locator: `information_schema.columns#connected`

```text
CREATE TABLE "connected" (
    "atom_id" text NOT NULL,
    "atom_id2" text NOT NULL,
    "bond_id" text,
    PRIMARY KEY ("atom_id", "atom_id2"),
    FOREIGN KEY ("atom_id2") REFERENCES "atom" ("atom_id"),
    FOREIGN KEY ("atom_id") REFERENCES "atom" ("atom_id"),
    FOREIGN KEY ("bond_id") REFERENCES "bond" ("bond_id")
)
```

## molecule

Locator: `information_schema.columns#molecule`

```text
CREATE TABLE "molecule" (
    "molecule_id" text NOT NULL,
    "label" text,
    PRIMARY KEY ("molecule_id")
)
```
