---
type: concept
title: chemical element
description: A chemical element is a substance identified by a unique element identifier and a name.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-sqlite/toxicology/
'@id': concepts/chemical-element
'@type': Concept
isPartOf: ./
page: concepts/chemical-element.md
generated: {'@id': activities/build-bird-mini-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/element]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/chemical-element#definition
  '@type': Claim
  statement: A chemical element is a substance identified by a unique element identifier and a name.
  about: concepts/chemical-element
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown, rationale: 'Critic: The concept ''chemical element'' proposes a table ''element'' with columns element_id and element_name, but no such table or columns exist in the declared schema; the passage only documents atom.element values.'}
---

# chemical element

A chemical element is a substance identified by a unique element identifier and a name.

Note: Critic: The concept 'chemical element' proposes a table 'element' with columns element_id and element_name, but no such table or columns exist in the declared schema; the passage only documents atom.element values.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`element`](../tables/element.md); its other columns are on the table page.
