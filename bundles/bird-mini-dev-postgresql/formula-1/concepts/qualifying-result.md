---
type: concept
title: qualifying result
description: A qualifying result is a driver's qualifying session result for a race, including car number, grid position, and segment lap times.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/formula-1/
'@id': concepts/qualifying-result
'@type': Concept
isPartOf: ./
page: concepts/qualifying-result.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/qualifying]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/qualifying-result#definition
  '@type': Claim
  statement: A qualifying result is a driver's qualifying session result for a race, including car number, grid position, and segment lap times.
  about: concepts/qualifying-result
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# qualifying result

A qualifying result is a driver's qualifying session result for a race, including car number, grid position, and segment lap times.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`qualifying`](../tables/qualifying.md); its other columns are on the table page.

## Relationships of its table

- [qualifying.constructorid → constructors.constructorid](../mappings/qualifying-constructorid-to-constructors.md) (accepted)
- [qualifying.driverid → drivers.driverid](../mappings/qualifying-driverid-to-drivers.md) (accepted)
- [qualifying.raceid → races.raceid](../mappings/qualifying-raceid-to-races.md) (accepted)
