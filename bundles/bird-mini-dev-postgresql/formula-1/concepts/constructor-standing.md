---
type: concept
title: constructor standing
description: A constructor standing is the cumulative or race-specific standing of a constructor in a race, including points, position, and wins.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/formula-1/
'@id': concepts/constructor-standing
'@type': Concept
isPartOf: ./
page: concepts/constructor-standing.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/constructorstandings]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/constructor-standing#definition
  '@type': Claim
  statement: A constructor standing is the cumulative or race-specific standing of a constructor in a race, including points, position, and wins.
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

A constructor standing is the cumulative or race-specific standing of a constructor in a race, including points, position, and wins.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`constructorstandings`](../tables/constructorstandings.md); its other columns are on the table page.

## Relationships of its table

- [constructorstandings.constructorid → constructors.constructorid](../mappings/constructorstandings-constructorid-to-constructors.md) (accepted)
- [constructorstandings.raceid → races.raceid](../mappings/constructorstandings-raceid-to-races.md) (accepted)

## Open questions about its table

- What do the wins columns count? ([table page](../tables/constructorstandings.md))
