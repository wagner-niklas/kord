---
type: concept
title: pit stop
description: A pit stop is a stop made by a driver during a race, identified by race, driver, and stop number, with lap, time, and duration.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/formula-1/
'@id': concepts/pit-stop
'@type': Concept
isPartOf: ./
page: concepts/pit-stop.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/pitstops]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/pit-stop#definition
  '@type': Claim
  statement: A pit stop is a stop made by a driver during a race, identified by race, driver, and stop number, with lap, time, and duration.
  about: concepts/pit-stop
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# pit stop

A pit stop is a stop made by a driver during a race, identified by race, driver, and stop number, with lap, time, and duration.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`pitStops`](../tables/pitstops.md); its other columns are on the table page.

## Relationships of its table

- [pitStops.driverId → drivers.driverId](../mappings/pitstops-driverid-to-drivers.md) (accepted)
- [pitStops.raceId → races.raceId](../mappings/pitstops-raceid-to-races.md) (accepted)
