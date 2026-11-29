---
type: concept
title: finishing position
description: The position of a driver or constructor in a race or standings, recorded in several tables.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/formula-1/
'@id': concepts/finishing-position
'@type': Concept
isPartOf: ./
page: concepts/finishing-position.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/results#col-position
  scopeTable: tables/results
  role: measurement
  description: finishing position of the driver in the race
  label: results.position
- '@type': Mapping
  mapsColumn: tables/results#col-positiontext
  scopeTable: tables/results
  role: label
  description: text representation of the finishing position, may include codes like 'R'
  label: results.positionText
- '@type': Mapping
  mapsColumn: tables/results#col-positionorder
  scopeTable: tables/results
  role: measurement
  description: finishing order of positions
  label: results.positionOrder
- '@type': Mapping
  mapsColumn: tables/driverstandings#col-position
  scopeTable: tables/driverstandings
  role: measurement
  description: position of the driver in the standings
  label: driverStandings.position
- '@type': Mapping
  mapsColumn: tables/driverstandings#col-positiontext
  scopeTable: tables/driverstandings
  role: label
  description: text representation of the driver's standing position
  label: driverStandings.positionText
- '@type': Mapping
  mapsColumn: tables/constructorstandings#col-position
  scopeTable: tables/constructorstandings
  role: measurement
  description: position of the constructor in the standings
  label: constructorStandings.position
- '@type': Mapping
  mapsColumn: tables/constructorstandings#col-positiontext
  scopeTable: tables/constructorstandings
  role: label
  description: text representation of the constructor's standing position
  label: constructorStandings.positionText
- '@type': Mapping
  mapsColumn: tables/qualifying#col-position
  scopeTable: tables/qualifying
  role: measurement
  description: grid position of the driver in qualifying
  label: qualifying.position
- '@type': Mapping
  mapsColumn: tables/laptimes#col-position
  scopeTable: tables/laptimes
  role: measurement
  description: position of the driver during the lap
  label: lapTimes.position
claim:
- '@id': concepts/finishing-position#definition
  '@type': Claim
  statement: The position of a driver or constructor in a race or standings, recorded in several tables.
  about: concepts/finishing-position
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# finishing position

The position of a driver or constructor in a race or standings, recorded in several tables.

Status: candidate, hypothesized, model-proposal.

## Columns

- [`results.position`](../tables/results.md) (measurement): finishing position of the driver in the race.
- [`results.positionText`](../tables/results.md) (label): text representation of the finishing position, may include codes like 'R'.
- [`results.positionOrder`](../tables/results.md) (measurement): finishing order of positions.
- [`driverStandings.position`](../tables/driverstandings.md) (measurement): position of the driver in the standings.
- [`driverStandings.positionText`](../tables/driverstandings.md) (label): text representation of the driver's standing position.
- [`constructorStandings.position`](../tables/constructorstandings.md) (measurement): position of the constructor in the standings.
- [`constructorStandings.positionText`](../tables/constructorstandings.md) (label): text representation of the constructor's standing position.
- [`qualifying.position`](../tables/qualifying.md) (measurement): grid position of the driver in qualifying.
- [`lapTimes.position`](../tables/laptimes.md) (measurement): position of the driver during the lap.

The label, measurement and time columns of different tables are not interchangeable: each gives the value of its own table, reached through its own relationship path. The shared concept is no join condition.
