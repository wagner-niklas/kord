---
type: concept
title: race time
description: The time of a race event or the finish time of a driver in a race, recorded in races and results.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/formula-1/
'@id': concepts/race-time
'@type': Concept
isPartOf: ./
page: concepts/race-time.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/races#col-time
  scopeTable: tables/races
  role: time
  description: start time of the race
  label: races.time
- '@type': Mapping
  mapsColumn: tables/results#col-time
  scopeTable: tables/results
  role: time
  description: finish time of the driver in the race
  label: results.time
- '@type': Mapping
  mapsColumn: tables/results#col-milliseconds
  scopeTable: tables/results
  role: measurement
  description: finish time of the driver in milliseconds
  label: results.milliseconds
claim:
- '@id': concepts/race-time#definition
  '@type': Claim
  statement: The time of a race event or the finish time of a driver in a race, recorded in races and results.
  about: concepts/race-time
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# race time

The time of a race event or the finish time of a driver in a race, recorded in races and results.

Status: candidate, hypothesized, model-proposal.

## Columns

- [`races.time`](../tables/races.md) (time): start time of the race. Reached from `constructorResults` via `raceId` ([mappings/constructorresults-raceid-to-races](../mappings/constructorresults-raceid-to-races.md), accepted); `constructorStandings` via `raceId` ([mappings/constructorstandings-raceid-to-races](../mappings/constructorstandings-raceid-to-races.md), accepted); `driverStandings` via `raceId` ([mappings/driverstandings-raceid-to-races](../mappings/driverstandings-raceid-to-races.md), accepted); `lapTimes` via `raceId` ([mappings/laptimes-raceid-to-races](../mappings/laptimes-raceid-to-races.md), accepted); `pitStops` via `raceId` ([mappings/pitstops-raceid-to-races](../mappings/pitstops-raceid-to-races.md), accepted); `qualifying` via `raceId` ([mappings/qualifying-raceid-to-races](../mappings/qualifying-raceid-to-races.md), accepted); `results` via `raceId` ([mappings/results-raceid-to-races](../mappings/results-raceid-to-races.md), accepted).
- [`results.time`](../tables/results.md) (time): finish time of the driver in the race.
- [`results.milliseconds`](../tables/results.md) (measurement): finish time of the driver in milliseconds.

The label, measurement and time columns of different tables are not interchangeable: each gives the value of its own table, reached through its own relationship path. The shared concept is no join condition.
