---
type: concept
title: molecule
description: A molecule or compound identified by a unique molecule ID, with a label indicating whether it is carcinogenic.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/toxicology/
'@id': concepts/molecule
'@type': Concept
isPartOf: ./
page: concepts/molecule.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/molecule]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/atom#col-molecule-id
  scopeTable: tables/atom
  role: reference
  description: molecule to which the atom belongs
  label: atom.molecule_id
- '@type': Mapping
  mapsColumn: tables/bond#col-molecule-id
  scopeTable: tables/bond
  role: reference
  description: molecule in which the bond appears
  label: bond.molecule_id
claim:
- '@id': concepts/molecule#definition
  '@type': Claim
  statement: A molecule or compound identified by a unique molecule ID, with a label indicating whether it is carcinogenic.
  about: concepts/molecule
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#molecule-molecule-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: unique id of molecule
  assessment: {'@type': Assessment, supportState: supported}
---

# molecule

A molecule or compound identified by a unique molecule ID, with a label indicating whether it is carcinogenic.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#molecule-molecule-id`](../references/database-description.md#molecule-molecule-id): “unique id of molecule”

Instances: rows of [`molecule`](../tables/molecule.md); its other columns are on the table page.

## Columns

- [`atom.molecule_id`](../tables/atom.md) (reference): molecule to which the atom belongs. Refers to `molecule` through [mappings/atom-molecule-id-to-molecule](../mappings/atom-molecule-id-to-molecule.md) (accepted).
- [`bond.molecule_id`](../tables/bond.md) (reference): molecule in which the bond appears. Refers to `molecule` through [mappings/bond-molecule-id-to-molecule](../mappings/bond-molecule-id-to-molecule.md) (accepted).

## Relationships of its table

- [atom.molecule_id → molecule.molecule_id](../mappings/atom-molecule-id-to-molecule.md) (accepted)
- [bond.molecule_id → molecule.molecule_id](../mappings/bond-molecule-id-to-molecule.md) (accepted)

## Code lists of its columns

- [`molecule.molecule_id`](../values/molecule-col-molecule-id.md)

## Open questions about its table

- What do the values '-' and '+' in `molecule.label` mean, and which value indicates carcinogenic versus non-carcinogenic? ([table page](../tables/molecule.md))
