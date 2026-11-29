---
type: concept
title: bond
description: A bond is a chemical bond between two atoms within a molecule, identified by bond_id and associated with a molecule and a bond type.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/toxicology/
'@id': concepts/bond
'@type': Concept
isPartOf: ./
page: concepts/bond.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/bond]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/connected#col-bond-id
  scopeTable: tables/connected
  role: reference
  description: bond that connects the two atoms
  label: connected.bond_id
claim:
- '@id': concepts/bond#definition
  '@type': Claim
  statement: A bond is a chemical bond between two atoms within a molecule, identified by bond_id and associated with a molecule and a bond type.
  about: concepts/bond
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#bond-bond-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: unique id representing bonds
  assessment: {'@type': Assessment, supportState: supported}
---

# bond

A bond is a chemical bond between two atoms within a molecule, identified by bond_id and associated with a molecule and a bond type.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#bond-bond-id`](../references/database-description.md#bond-bond-id): “unique id representing bonds”

Instances: rows of [`bond`](../tables/bond.md); its other columns are on the table page.

## Columns

- [`connected.bond_id`](../tables/connected.md) (reference): bond that connects the two atoms. Refers to `bond` through [mappings/connected-bond-id-to-bond](../mappings/connected-bond-id-to-bond.md) (accepted).

## Relationships of its table

- [bond.molecule_id → molecule.molecule_id](../mappings/bond-molecule-id-to-molecule.md) (accepted)
- [connected.bond_id → bond.bond_id](../mappings/connected-bond-id-to-bond.md) (accepted)

## Code lists of its columns

- [`bond.bond_type`](../values/bond-col-bond-type.md)
