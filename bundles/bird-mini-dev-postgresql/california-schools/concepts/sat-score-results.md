---
type: concept
title: SAT score results
description: A SAT score result is the SAT score results for a single school or district in California, identified by its CDS code.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/california-schools/
'@id': concepts/sat-score-results
'@type': Concept
isPartOf: ./
page: concepts/sat-score-results.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/satscores]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/sat-score-results#definition
  '@type': Claim
  statement: A SAT score result is the SAT score results for a single school or district in California, identified by its CDS code.
  about: concepts/sat-score-results
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# SAT score results

A SAT score result is the SAT score results for a single school or district in California, identified by its CDS code.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`satscores`](../tables/satscores.md); its other columns are on the table page.

## Rules computed per SAT score results

- [Excellence Rate](../rules/excellence-rate.md) (candidate): Excellence Rate = NumGE1500 / NumTstTakr

## Relationships of its table

- [satscores.cds → schools.cdscode](../mappings/satscores-cds-to-schools.md) (accepted)

## Open questions about its table

- What do the values 'S' and 'D' in satscores.rtype represent? ([table page](../tables/satscores.md))
