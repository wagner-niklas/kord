---
type: concept
title: race
description: A Formula 1 race event held at a specific circuit on a specific date, identified by raceId and described by year, round, name, date, time, and URL.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/formula-1/
'@id': concepts/race
'@type': Concept
isPartOf: ./
page: concepts/race.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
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
  label: constructorresults.raceid
- '@type': Mapping
  mapsColumn: tables/constructorstandings#col-raceid
  scopeTable: tables/constructorstandings
  role: reference
  description: race for which the constructor standing is recorded
  label: constructorstandings.raceid
- '@type': Mapping
  mapsColumn: tables/driverstandings#col-raceid
  scopeTable: tables/driverstandings
  role: reference
  description: race for which the driver standing is recorded
  label: driverstandings.raceid
- '@type': Mapping
  mapsColumn: tables/laptimes#col-raceid
  scopeTable: tables/laptimes
  role: reference
  description: race in which the lap time was recorded
  label: laptimes.raceid
- '@type': Mapping
  mapsColumn: tables/pitstops#col-raceid
  scopeTable: tables/pitstops
  role: reference
  description: race in which the pit stop occurred
  label: pitstops.raceid
- '@type': Mapping
  mapsColumn: tables/qualifying#col-raceid
  scopeTable: tables/qualifying
  role: reference
  description: race for which the qualifying result is recorded
  label: qualifying.raceid
- '@type': Mapping
  mapsColumn: tables/results#col-raceid
  scopeTable: tables/results
  role: reference
  description: race for which the result is recorded
  label: results.raceid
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

- [`races.name`](../tables/races.md) (label): name of the race. Reached from `constructorresults` via `raceid` ([mappings/constructorresults-raceid-to-races](../mappings/constructorresults-raceid-to-races.md), accepted); `constructorstandings` via `raceid` ([mappings/constructorstandings-raceid-to-races](../mappings/constructorstandings-raceid-to-races.md), accepted); `driverstandings` via `raceid` ([mappings/driverstandings-raceid-to-races](../mappings/driverstandings-raceid-to-races.md), accepted); `laptimes` via `raceid` ([mappings/laptimes-raceid-to-races](../mappings/laptimes-raceid-to-races.md), accepted); `pitstops` via `raceid` ([mappings/pitstops-raceid-to-races](../mappings/pitstops-raceid-to-races.md), accepted); `qualifying` via `raceid` ([mappings/qualifying-raceid-to-races](../mappings/qualifying-raceid-to-races.md), accepted); `results` via `raceid` ([mappings/results-raceid-to-races](../mappings/results-raceid-to-races.md), accepted).
- [`constructorresults.raceid`](../tables/constructorresults.md) (reference): race for which the constructor result is recorded. Refers to `races` through [mappings/constructorresults-raceid-to-races](../mappings/constructorresults-raceid-to-races.md) (accepted).
- [`constructorstandings.raceid`](../tables/constructorstandings.md) (reference): race for which the constructor standing is recorded. Refers to `races` through [mappings/constructorstandings-raceid-to-races](../mappings/constructorstandings-raceid-to-races.md) (accepted).
- [`driverstandings.raceid`](../tables/driverstandings.md) (reference): race for which the driver standing is recorded. Refers to `races` through [mappings/driverstandings-raceid-to-races](../mappings/driverstandings-raceid-to-races.md) (accepted).
- [`laptimes.raceid`](../tables/laptimes.md) (reference): race in which the lap time was recorded. Refers to `races` through [mappings/laptimes-raceid-to-races](../mappings/laptimes-raceid-to-races.md) (accepted).
- [`pitstops.raceid`](../tables/pitstops.md) (reference): race in which the pit stop occurred. Refers to `races` through [mappings/pitstops-raceid-to-races](../mappings/pitstops-raceid-to-races.md) (accepted).
- [`qualifying.raceid`](../tables/qualifying.md) (reference): race for which the qualifying result is recorded. Refers to `races` through [mappings/qualifying-raceid-to-races](../mappings/qualifying-raceid-to-races.md) (accepted).
- [`results.raceid`](../tables/results.md) (reference): race for which the result is recorded. Refers to `races` through [mappings/results-raceid-to-races](../mappings/results-raceid-to-races.md) (accepted).

## Relationships of its table

- [constructorresults.raceid → races.raceid](../mappings/constructorresults-raceid-to-races.md) (accepted)
- [constructorstandings.raceid → races.raceid](../mappings/constructorstandings-raceid-to-races.md) (accepted)
- [driverstandings.raceid → races.raceid](../mappings/driverstandings-raceid-to-races.md) (accepted)
- [laptimes.raceid → races.raceid](../mappings/laptimes-raceid-to-races.md) (accepted)
- [pitstops.raceid → races.raceid](../mappings/pitstops-raceid-to-races.md) (accepted)
- [qualifying.raceid → races.raceid](../mappings/qualifying-raceid-to-races.md) (accepted)
- [races.circuitid → circuits.circuitid](../mappings/races-circuitid-to-circuits.md) (accepted)
- [races.year → seasons.year](../mappings/races-year-to-seasons.md) (accepted)
- [results.raceid → races.raceid](../mappings/results-raceid-to-races.md) (accepted)

## Open questions about its table

- What does races.time represent? ([table page](../tables/races.md))
