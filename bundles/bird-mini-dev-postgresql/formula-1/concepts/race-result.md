---
type: concept
title: race result
description: A race result is the result of a driver in a race, including grid, finishing position, points, laps, and timing details.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/formula-1/
'@id': concepts/race-result
'@type': Concept
isPartOf: ./
page: concepts/race-result.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/results]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/race-result#definition
  '@type': Claim
  statement: A race result is the result of a driver in a race, including grid, finishing position, points, laps, and timing details.
  about: concepts/race-result
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# race result

A race result is the result of a driver in a race, including grid, finishing position, points, laps, and timing details.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`results`](../tables/results.md); its other columns are on the table page.

## Relationships of its table

- [results.constructorid → constructors.constructorid](../mappings/results-constructorid-to-constructors.md) (accepted)
- [results.driverid → drivers.driverid](../mappings/results-driverid-to-drivers.md) (accepted)
- [results.raceid → races.raceid](../mappings/results-raceid-to-races.md) (accepted)
- [results.statusid → status.statusid](../mappings/results-statusid-to-status.md) (accepted)
