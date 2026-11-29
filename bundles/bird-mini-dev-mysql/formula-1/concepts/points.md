---
type: concept
title: points
description: Championship points awarded to a driver or constructor for a race or accumulated in standings.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/formula-1/
'@id': concepts/points
'@type': Concept
isPartOf: ./
page: concepts/points.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/constructorresults#col-points
  scopeTable: tables/constructorresults
  role: measurement
  description: points awarded to the constructor for the race
  label: constructorResults.points
- '@type': Mapping
  mapsColumn: tables/constructorstandings#col-points
  scopeTable: tables/constructorstandings
  role: measurement
  description: points accumulated by the constructor in the standings
  label: constructorStandings.points
- '@type': Mapping
  mapsColumn: tables/driverstandings#col-points
  scopeTable: tables/driverstandings
  role: measurement
  description: points accumulated by the driver in the standings
  label: driverStandings.points
- '@type': Mapping
  mapsColumn: tables/results#col-points
  scopeTable: tables/results
  role: measurement
  description: points awarded to the driver for the race result
  label: results.points
claim:
- '@id': concepts/points#definition
  '@type': Claim
  statement: Championship points awarded to a driver or constructor for a race or accumulated in standings.
  about: concepts/points
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# points

Championship points awarded to a driver or constructor for a race or accumulated in standings.

Status: candidate, hypothesized, model-proposal.

## Columns

- [`constructorResults.points`](../tables/constructorresults.md) (measurement): points awarded to the constructor for the race.
- [`constructorStandings.points`](../tables/constructorstandings.md) (measurement): points accumulated by the constructor in the standings.
- [`driverStandings.points`](../tables/driverstandings.md) (measurement): points accumulated by the driver in the standings.
- [`results.points`](../tables/results.md) (measurement): points awarded to the driver for the race result.

The label, measurement and time columns of different tables are not interchangeable: each gives the value of its own table, reached through its own relationship path. The shared concept is no join condition.
