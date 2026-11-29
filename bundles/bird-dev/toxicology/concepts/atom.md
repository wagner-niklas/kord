---
type: concept
title: atom
description: An atom is a unique atom of a molecule, identified by atom_id and associated with a molecule and an element.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/toxicology/
'@id': concepts/atom
'@type': Concept
isPartOf: ./
page: concepts/atom.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/atom]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/connected#col-atom-id
  scopeTable: tables/connected
  role: reference
  description: first atom in a connection
  label: connected.atom_id
- '@type': Mapping
  mapsColumn: tables/connected#col-atom-id2
  scopeTable: tables/connected
  role: reference
  description: second atom in a connection
  label: connected.atom_id2
claim:
- '@id': concepts/atom#definition
  '@type': Claim
  statement: An atom is a unique atom of a molecule, identified by atom_id and associated with a molecule and an element.
  about: concepts/atom
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#atom-atom-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the unique id of atoms
  assessment: {'@type': Assessment, supportState: supported}
---

# atom

An atom is a unique atom of a molecule, identified by atom_id and associated with a molecule and an element.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#atom-atom-id`](../references/database-description.md#atom-atom-id): “the unique id of atoms”

Instances: rows of [`atom`](../tables/atom.md); its other columns are on the table page.

## Columns

- [`connected.atom_id`](../tables/connected.md) (reference): first atom in a connection. Refers to `atom` through [mappings/connected-atom-id-to-atom](../mappings/connected-atom-id-to-atom.md) (accepted).
- [`connected.atom_id2`](../tables/connected.md) (reference): second atom in a connection. Refers to `atom` through [mappings/connected-atom-id2-to-atom](../mappings/connected-atom-id2-to-atom.md) (accepted).

## Relationships of its table

- [atom.molecule_id → molecule.molecule_id](../mappings/atom-molecule-id-to-molecule.md) (accepted)
- [connected.atom_id → atom.atom_id](../mappings/connected-atom-id-to-atom.md) (accepted)
- [connected.atom_id2 → atom.atom_id](../mappings/connected-atom-id2-to-atom.md) (accepted)

## Code lists of its columns

- [`atom.element`](../values/atom-col-element.md)
