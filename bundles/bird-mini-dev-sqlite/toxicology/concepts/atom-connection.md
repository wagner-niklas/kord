---
type: concept
title: atom connection
description: An atom connection is a pair of atoms that are connected, optionally through a bond.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-sqlite/toxicology/
'@id': concepts/atom-connection
'@type': Concept
isPartOf: ./
page: concepts/atom-connection.md
generated: {'@id': activities/build-bird-mini-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/connected]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/atom-connection#definition
  '@type': Claim
  statement: An atom connection is a pair of atoms that are connected, optionally through a bond.
  about: concepts/atom-connection
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# atom connection

An atom connection is a pair of atoms that are connected, optionally through a bond.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`connected`](../tables/connected.md); its other columns are on the table page.

## Relationships of its table

- [connected.atom_id → atom.atom_id](../mappings/connected-atom-id-to-atom.md) (accepted)
- [connected.atom_id2 → atom.atom_id](../mappings/connected-atom-id2-to-atom.md) (accepted)
- [connected.bond_id → bond.bond_id](../mappings/connected-bond-id-to-bond.md) (accepted)
