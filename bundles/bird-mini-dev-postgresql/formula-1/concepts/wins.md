---
type: concept
title: wins
description: The number of race wins accumulated by a driver or constructor up to a race.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/formula-1/
'@id': concepts/wins
'@type': Concept
isPartOf: ./
page: concepts/wins.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/constructorstandings#col-wins
  scopeTable: tables/constructorstandings
  role: measurement
  description: wins accumulated by the constructor
  label: constructorstandings.wins
- '@type': Mapping
  mapsColumn: tables/driverstandings#col-wins
  scopeTable: tables/driverstandings
  role: measurement
  description: wins accumulated by the driver
  label: driverstandings.wins
claim:
- '@id': concepts/wins#definition
  '@type': Claim
  statement: The number of race wins accumulated by a driver or constructor up to a race.
  about: concepts/wins
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# wins

The number of race wins accumulated by a driver or constructor up to a race.

Status: candidate, hypothesized, model-proposal.

## Columns

- [`constructorstandings.wins`](../tables/constructorstandings.md) (measurement): wins accumulated by the constructor.
- [`driverstandings.wins`](../tables/driverstandings.md) (measurement): wins accumulated by the driver.

The label, measurement and time columns of different tables are not interchangeable: each gives the value of its own table, reached through its own relationship path. The shared concept is no join condition.
