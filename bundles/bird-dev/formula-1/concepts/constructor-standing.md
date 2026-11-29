---
type: concept
title: constructor standing
description: A constructor standing is the accumulated points, position, and wins of a constructor at a specific race.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/formula-1/
'@id': concepts/constructor-standing
'@type': Concept
isPartOf: ./
page: concepts/constructor-standing.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/constructorstandings]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/constructor-standing#definition
  '@type': Claim
  statement: A constructor standing is the accumulated points, position, and wins of a constructor at a specific race.
  about: concepts/constructor-standing
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# constructor standing

A constructor standing is the accumulated points, position, and wins of a constructor at a specific race.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`constructorStandings`](../tables/constructorstandings.md); its other columns are on the table page.

## Relationships of its table

- [constructorStandings.constructorId → constructors.constructorId](../mappings/constructorstandings-constructorid-to-constructors.md) (accepted)
- [constructorStandings.raceId → races.raceId](../mappings/constructorstandings-raceid-to-races.md) (accepted)

## Open questions about its table

- What exactly do the `wins` columns count? ([table page](../tables/constructorstandings.md))
