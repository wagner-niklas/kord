---
type: concept
title: race
description: A Formula 1 race event held at a specific circuit on a specific date, identified by raceId and described by year, round, name, date, time, and URL.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/formula-1/
'@id': concepts/race
'@type': Concept
isPartOf: ./
page: concepts/race.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/races]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/races#col-name
  scopeTable: tables/races
  role: label
  description: name of the race
  label: races.name
- '@type': Mapping
  mapsColumn: tables/constructorresults#col-raceid
  scopeTable: tables/constructorresults
  role: reference
  description: race for which the constructor result is recorded
  label: constructorResults.raceId
- '@type': Mapping
  mapsColumn: tables/constructorstandings#col-raceid
  scopeTable: tables/constructorstandings
  role: reference
  description: race for which the constructor standing is recorded
  label: constructorStandings.raceId
- '@type': Mapping
  mapsColumn: tables/driverstandings#col-raceid
  scopeTable: tables/driverstandings
  role: reference
  description: race for which the driver standing is recorded
  label: driverStandings.raceId
- '@type': Mapping
  mapsColumn: tables/laptimes#col-raceid
  scopeTable: tables/laptimes
  role: reference
  description: race in which the lap time was recorded
  label: lapTimes.raceId
- '@type': Mapping
  mapsColumn: tables/pitstops#col-raceid
  scopeTable: tables/pitstops
  role: reference
  description: race in which the pit stop occurred
  label: pitStops.raceId
- '@type': Mapping
  mapsColumn: tables/qualifying#col-raceid
  scopeTable: tables/qualifying
  role: reference
  description: race for which the qualifying result is recorded
  label: qualifying.raceId
- '@type': Mapping
  mapsColumn: tables/results#col-raceid
  scopeTable: tables/results
  role: reference
  description: race for which the result is recorded
  label: results.raceId
claim:
- '@id': concepts/race#definition
  '@type': Claim
  statement: A Formula 1 race event held at a specific circuit on a specific date, identified by raceId and described by year, round, name, date, time, and URL.
  about: concepts/race
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#races-raceid]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the unique identification number identifying the race
  assessment: {'@type': Assessment, supportState: supported}
---

# race

A Formula 1 race event held at a specific circuit on a specific date, identified by raceId and described by year, round, name, date, time, and URL.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#races-raceid`](../references/database-description.md#races-raceid): “the unique identification number identifying the race”

Instances: rows of [`races`](../tables/races.md), named by `name`; its other columns are on the table page.

## Columns

- [`races.name`](../tables/races.md) (label): name of the race. Reached from `constructorResults` via `raceId` ([mappings/constructorresults-raceid-to-races](../mappings/constructorresults-raceid-to-races.md), accepted); `constructorStandings` via `raceId` ([mappings/constructorstandings-raceid-to-races](../mappings/constructorstandings-raceid-to-races.md), accepted); `driverStandings` via `raceId` ([mappings/driverstandings-raceid-to-races](../mappings/driverstandings-raceid-to-races.md), accepted); `lapTimes` via `raceId` ([mappings/laptimes-raceid-to-races](../mappings/laptimes-raceid-to-races.md), accepted); `pitStops` via `raceId` ([mappings/pitstops-raceid-to-races](../mappings/pitstops-raceid-to-races.md), accepted); `qualifying` via `raceId` ([mappings/qualifying-raceid-to-races](../mappings/qualifying-raceid-to-races.md), accepted); `results` via `raceId` ([mappings/results-raceid-to-races](../mappings/results-raceid-to-races.md), accepted).
- [`constructorResults.raceId`](../tables/constructorresults.md) (reference): race for which the constructor result is recorded. Refers to `races` through [mappings/constructorresults-raceid-to-races](../mappings/constructorresults-raceid-to-races.md) (accepted).
- [`constructorStandings.raceId`](../tables/constructorstandings.md) (reference): race for which the constructor standing is recorded. Refers to `races` through [mappings/constructorstandings-raceid-to-races](../mappings/constructorstandings-raceid-to-races.md) (accepted).
- [`driverStandings.raceId`](../tables/driverstandings.md) (reference): race for which the driver standing is recorded. Refers to `races` through [mappings/driverstandings-raceid-to-races](../mappings/driverstandings-raceid-to-races.md) (accepted).
- [`lapTimes.raceId`](../tables/laptimes.md) (reference): race in which the lap time was recorded. Refers to `races` through [mappings/laptimes-raceid-to-races](../mappings/laptimes-raceid-to-races.md) (accepted).
- [`pitStops.raceId`](../tables/pitstops.md) (reference): race in which the pit stop occurred. Refers to `races` through [mappings/pitstops-raceid-to-races](../mappings/pitstops-raceid-to-races.md) (accepted).
- [`qualifying.raceId`](../tables/qualifying.md) (reference): race for which the qualifying result is recorded. Refers to `races` through [mappings/qualifying-raceid-to-races](../mappings/qualifying-raceid-to-races.md) (accepted).
- [`results.raceId`](../tables/results.md) (reference): race for which the result is recorded. Refers to `races` through [mappings/results-raceid-to-races](../mappings/results-raceid-to-races.md) (accepted).

## Relationships of its table

- [constructorResults.raceId → races.raceId](../mappings/constructorresults-raceid-to-races.md) (accepted)
- [constructorStandings.raceId → races.raceId](../mappings/constructorstandings-raceid-to-races.md) (accepted)
- [driverStandings.raceId → races.raceId](../mappings/driverstandings-raceid-to-races.md) (accepted)
- [lapTimes.raceId → races.raceId](../mappings/laptimes-raceid-to-races.md) (accepted)
- [pitStops.raceId → races.raceId](../mappings/pitstops-raceid-to-races.md) (accepted)
- [qualifying.raceId → races.raceId](../mappings/qualifying-raceid-to-races.md) (accepted)
- [races.circuitId → circuits.circuitId](../mappings/races-circuitid-to-circuits.md) (accepted)
- [races.year → seasons.year](../mappings/races-year-to-seasons.md) (accepted)
- [results.raceId → races.raceId](../mappings/results-raceid-to-races.md) (accepted)

## Open questions about its table

- What does races.time represent? ([table page](../tables/races.md))
