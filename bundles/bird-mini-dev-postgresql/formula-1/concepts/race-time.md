---
type: concept
title: race time
description: The time of a race event or the finish time of a driver in a race.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/formula-1/
'@id': concepts/race-time
'@type': Concept
isPartOf: ./
page: concepts/race-time.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/races#col-time
  scopeTable: tables/races
  role: time
  description: time of the race event
  label: races.time
- '@type': Mapping
  mapsColumn: tables/results#col-time
  scopeTable: tables/results
  role: time
  description: finish time of the driver in the race
  label: results.time
claim:
- '@id': concepts/race-time#definition
  '@type': Claim
  statement: The time of a race event or the finish time of a driver in a race.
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

The time of a race event or the finish time of a driver in a race.

Status: candidate, hypothesized, model-proposal.

## Columns

- [`races.time`](../tables/races.md) (time): time of the race event. Reached from `constructorresults` via `raceid` ([mappings/constructorresults-raceid-to-races](../mappings/constructorresults-raceid-to-races.md), accepted); `constructorstandings` via `raceid` ([mappings/constructorstandings-raceid-to-races](../mappings/constructorstandings-raceid-to-races.md), accepted); `driverstandings` via `raceid` ([mappings/driverstandings-raceid-to-races](../mappings/driverstandings-raceid-to-races.md), accepted); `laptimes` via `raceid` ([mappings/laptimes-raceid-to-races](../mappings/laptimes-raceid-to-races.md), accepted); `pitstops` via `raceid` ([mappings/pitstops-raceid-to-races](../mappings/pitstops-raceid-to-races.md), accepted); `qualifying` via `raceid` ([mappings/qualifying-raceid-to-races](../mappings/qualifying-raceid-to-races.md), accepted); `results` via `raceid` ([mappings/results-raceid-to-races](../mappings/results-raceid-to-races.md), accepted).
- [`results.time`](../tables/results.md) (time): finish time of the driver in the race.

The label, measurement and time columns of different tables are not interchangeable: each gives the value of its own table, reached through its own relationship path. The shared concept is no join condition.
