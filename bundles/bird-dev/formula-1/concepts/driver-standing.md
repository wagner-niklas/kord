---
type: concept
title: driver standing
description: A driver standing is the accumulated points, position, and wins of a driver at a specific race.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/formula-1/
'@id': concepts/driver-standing
'@type': Concept
isPartOf: ./
page: concepts/driver-standing.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/driverstandings]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/driver-standing#definition
  '@type': Claim
  statement: A driver standing is the accumulated points, position, and wins of a driver at a specific race.
  about: concepts/driver-standing
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# driver standing

A driver standing is the accumulated points, position, and wins of a driver at a specific race.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`driverStandings`](../tables/driverstandings.md); its other columns are on the table page.

## Relationships of its table

- [driverStandings.driverId → drivers.driverId](../mappings/driverstandings-driverid-to-drivers.md) (accepted)
- [driverStandings.raceId → races.raceId](../mappings/driverstandings-raceid-to-races.md) (accepted)
