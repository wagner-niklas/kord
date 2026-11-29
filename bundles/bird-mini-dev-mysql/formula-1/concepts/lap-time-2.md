---
type: concept
title: lap time (lapTimes)
description: A lap time is the time and position of a driver in a specific lap of a race.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/formula-1/
'@id': concepts/lap-time-2
'@type': Concept
isPartOf: ./
page: concepts/lap-time-2.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/laptimes]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/lap-time-2#definition
  '@type': Claim
  statement: A lap time is the time and position of a driver in a specific lap of a race.
  about: concepts/lap-time-2
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# lap time (lapTimes)

A lap time is the time and position of a driver in a specific lap of a race.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`lapTimes`](../tables/laptimes.md); its other columns are on the table page.

## Relationships of its table

- [lapTimes.driverId → drivers.driverId](../mappings/laptimes-driverid-to-drivers.md) (accepted)
- [lapTimes.raceId → races.raceId](../mappings/laptimes-raceid-to-races.md) (accepted)
