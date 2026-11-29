---
type: concept
title: constructor race result
description: A constructor race result is the points awarded to a constructor for a race, with an optional status.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/formula-1/
'@id': concepts/constructor-race-result
'@type': Concept
isPartOf: ./
page: concepts/constructor-race-result.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/constructorresults]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/constructor-race-result#definition
  '@type': Claim
  statement: A constructor race result is the points awarded to a constructor for a race, with an optional status.
  about: concepts/constructor-race-result
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# constructor race result

A constructor race result is the points awarded to a constructor for a race, with an optional status.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`constructorresults`](../tables/constructorresults.md); its other columns are on the table page.

## Relationships of its table

- [constructorresults.constructorid → constructors.constructorid](../mappings/constructorresults-constructorid-to-constructors.md) (accepted)
- [constructorresults.raceid → races.raceid](../mappings/constructorresults-raceid-to-races.md) (accepted)

## Open questions about its table

- Which unit or scale do the points columns use? ([table page](../tables/constructorresults.md))
- What does the value 'D' in constructorResults.status mean? ([table page](../tables/constructorresults.md))
