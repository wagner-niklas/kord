---
okf_version: '0.3'
title: bird-mini-dev-postgresql toxicology
description: Knowledge bundle for writing SQL against the PostgreSQL database toxicology (bird-mini-dev-postgresql), built automatically from its schema, data and documentation.
license: CC-BY-SA-4.0
---

# toxicology

Automatically built bundle for `toxicology` (bird-mini-dev-postgresql). SQL dialect: PostgreSQL. Model proposals are published as candidates with their status; there was no independent human review. The same records are an RDF graph (`graph/context.ttl`, written once the bundle is validated) and, as a conceptual model in RDF/OWL terms, with a class per table and a property per relationship and column ([graph/conceptual-model.ttl](graph/conceptual-model.ttl)).

## Tables

| Table | Rows | One row is |
|---|---|---|
| [`atom`](tables/atom.md) | 9111 | A row represents one atom of a molecule, identified by a unique atom ID and associated with a molecule ID. (candidate) |
| [`bond`](tables/bond.md) | 9156 | A row represents a chemical bond between two atoms within a molecule, identified by the bond_id and associated with a molecule via molecule_id. (candidate) |
| [`connected`](tables/connected.md) | 18312 | A row represents a connection between two atoms, identified by atom_id and atom_id2, and optionally the bond that connects them. (candidate) |
| [`molecule`](tables/molecule.md) | 343 | A row represents a unique molecule or compound identified by its molecule_id. (candidate) |

## Mappings

Relationships between tables: which column refers to which.

- [atom.molecule_id → molecule.molecule_id](mappings/atom-molecule-id-to-molecule.md) (accepted, declared)
- [bond.molecule_id → molecule.molecule_id](mappings/bond-molecule-id-to-molecule.md) (accepted, declared)
- [connected.atom_id → atom.atom_id](mappings/connected-atom-id-to-atom.md) (accepted, declared)
- [connected.atom_id2 → atom.atom_id](mappings/connected-atom-id2-to-atom.md) (accepted, declared)
- [connected.bond_id → bond.bond_id](mappings/connected-bond-id-to-bond.md) (accepted, declared)

## Concepts

- [atom](concepts/atom.md) (candidate): An atom of a molecule, identified by a unique atom ID and associated with a molecule.
- [atom connection](concepts/atom-connection.md) (candidate): A connection is a pair of atoms that are linked, optionally through a bond.
- [bond](concepts/bond.md) (candidate): A chemical bond between two atoms within a molecule, identified by a unique bond ID and associated with a molecule.
- [molecule](concepts/molecule.md) (candidate): A molecule or compound identified by a unique molecule ID, with a label indicating whether it is carcinogenic.

## Values

Documented codes of a column and their meaning.

- [`atom.element`](values/atom-col-element.md): `cl`, `c`, `h`, `o`, `s`, `n`, `p`, `na`, `br`, `f` and 5 more
- [`bond.bond_type`](values/bond-col-bond-type.md): `-`, `=`, `#`
- [`molecule.molecule_id`](values/molecule-col-molecule-id.md): `+`, `-`

## References

- [Database description files](references/database-description.md): The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
- [Declared PostgreSQL schema](references/database-schema.md): The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
- [Database snapshot](references/database-snapshot.md): Read-only PostgreSQL database public as inspected by this build.
- [Original SQLite schema](references/original-schema.md): The CREATE TABLE statements of the database's original SQLite file toxicology.sqlite, from which the PostgreSQL database was made, one passage per table; it declares foreign keys that the PostgreSQL catalog leaves out.

## Policies

A lookup policy is a measurable test of whether a column pair works as a lookup: each referring row finds exactly one row of the referenced table. A relationship page states for each policy whether its measured counts pass it. Passing means the counts fit; it does not show that the relationship is meant.

- [Pipeline optional lookup policy](policies/pipeline-optional-lookup-v1.md): passing means that a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
- [Pipeline required lookup policy](policies/pipeline-required-lookup-v1.md): passing means that every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.

