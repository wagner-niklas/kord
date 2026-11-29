---
type: concept
title: lap time (lapTimes, results)
description: The time a driver takes to complete a lap, recorded in lapTimes and as fastest lap in results.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/formula-1/
'@id': concepts/lap-time
'@type': Concept
isPartOf: ./
page: concepts/lap-time.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/laptimes#col-time
  scopeTable: tables/laptimes
  role: time
  description: lap time of the driver for that lap
  label: lapTimes.time
- '@type': Mapping
  mapsColumn: tables/laptimes#col-milliseconds
  scopeTable: tables/laptimes
  role: measurement
  description: lap time expressed in milliseconds
  label: lapTimes.milliseconds
- '@type': Mapping
  mapsColumn: tables/results#col-fastestlaptime
  scopeTable: tables/results
  role: time
  description: time of the driver's fastest lap in the race
  label: results.fastestLapTime
- '@type': Mapping
  mapsColumn: tables/results#col-fastestlapspeed
  scopeTable: tables/results
  role: measurement
  description: speed of the driver's fastest lap in km/h
  label: results.fastestLapSpeed
claim:
- '@id': concepts/lap-time#definition
  '@type': Claim
  statement: The time a driver takes to complete a lap, recorded in lapTimes and as fastest lap in results.
  about: concepts/lap-time
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# lap time (lapTimes, results)

The time a driver takes to complete a lap, recorded in lapTimes and as fastest lap in results.

Status: candidate, hypothesized, model-proposal.

## Columns

- [`lapTimes.time`](../tables/laptimes.md) (time): lap time of the driver for that lap.
- [`lapTimes.milliseconds`](../tables/laptimes.md) (measurement): lap time expressed in milliseconds.
- [`results.fastestLapTime`](../tables/results.md) (time): time of the driver's fastest lap in the race.
- [`results.fastestLapSpeed`](../tables/results.md) (measurement): speed of the driver's fastest lap in km/h.

The label, measurement and time columns of different tables are not interchangeable: each gives the value of its own table, reached through its own relationship path. The shared concept is no join condition.
