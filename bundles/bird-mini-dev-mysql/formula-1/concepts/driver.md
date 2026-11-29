---
type: concept
title: driver
description: A Formula 1 driver identified by driverId and described by personal details such as name, date of birth, nationality, and URL.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/formula-1/
'@id': concepts/driver
'@type': Concept
isPartOf: ./
page: concepts/driver.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/drivers]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/drivers#col-forename
  scopeTable: tables/drivers
  role: label
  description: first name of the driver
  label: drivers.forename
- '@type': Mapping
  mapsColumn: tables/drivers#col-surname
  scopeTable: tables/drivers
  role: label
  description: last name of the driver
  label: drivers.surname
- '@type': Mapping
  mapsColumn: tables/driverstandings#col-driverid
  scopeTable: tables/driverstandings
  role: reference
  description: driver whose standing is recorded
  label: driverStandings.driverId
- '@type': Mapping
  mapsColumn: tables/laptimes#col-driverid
  scopeTable: tables/laptimes
  role: reference
  description: driver who set the lap time
  label: lapTimes.driverId
- '@type': Mapping
  mapsColumn: tables/pitstops#col-driverid
  scopeTable: tables/pitstops
  role: reference
  description: driver who made the pit stop
  label: pitStops.driverId
- '@type': Mapping
  mapsColumn: tables/qualifying#col-driverid
  scopeTable: tables/qualifying
  role: reference
  description: driver who participated in qualifying
  label: qualifying.driverId
- '@type': Mapping
  mapsColumn: tables/results#col-driverid
  scopeTable: tables/results
  role: reference
  description: driver who achieved the race result
  label: results.driverId
claim:
- '@id': concepts/driver#definition
  '@type': Claim
  statement: A Formula 1 driver identified by driverId and described by personal details such as name, date of birth, nationality, and URL.
  about: concepts/driver
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#drivers-driverid]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the unique identification number identifying each driver
  assessment: {'@type': Assessment, supportState: supported}
---

# driver

A Formula 1 driver identified by driverId and described by personal details such as name, date of birth, nationality, and URL.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#drivers-driverid`](../references/database-description.md#drivers-driverid): “the unique identification number identifying each driver”

Instances: rows of [`drivers`](../tables/drivers.md), named by `forename`, `surname`; its other columns are on the table page.

## Columns

- [`drivers.forename`](../tables/drivers.md) (label): first name of the driver. Reached from `driverStandings` via `driverId` ([mappings/driverstandings-driverid-to-drivers](../mappings/driverstandings-driverid-to-drivers.md), accepted); `lapTimes` via `driverId` ([mappings/laptimes-driverid-to-drivers](../mappings/laptimes-driverid-to-drivers.md), accepted); `pitStops` via `driverId` ([mappings/pitstops-driverid-to-drivers](../mappings/pitstops-driverid-to-drivers.md), accepted); `qualifying` via `driverId` ([mappings/qualifying-driverid-to-drivers](../mappings/qualifying-driverid-to-drivers.md), accepted); `results` via `driverId` ([mappings/results-driverid-to-drivers](../mappings/results-driverid-to-drivers.md), accepted).
- [`drivers.surname`](../tables/drivers.md) (label): last name of the driver. Reached from `driverStandings` via `driverId` ([mappings/driverstandings-driverid-to-drivers](../mappings/driverstandings-driverid-to-drivers.md), accepted); `lapTimes` via `driverId` ([mappings/laptimes-driverid-to-drivers](../mappings/laptimes-driverid-to-drivers.md), accepted); `pitStops` via `driverId` ([mappings/pitstops-driverid-to-drivers](../mappings/pitstops-driverid-to-drivers.md), accepted); `qualifying` via `driverId` ([mappings/qualifying-driverid-to-drivers](../mappings/qualifying-driverid-to-drivers.md), accepted); `results` via `driverId` ([mappings/results-driverid-to-drivers](../mappings/results-driverid-to-drivers.md), accepted).
- [`driverStandings.driverId`](../tables/driverstandings.md) (reference): driver whose standing is recorded. Refers to `drivers` through [mappings/driverstandings-driverid-to-drivers](../mappings/driverstandings-driverid-to-drivers.md) (accepted).
- [`lapTimes.driverId`](../tables/laptimes.md) (reference): driver who set the lap time. Refers to `drivers` through [mappings/laptimes-driverid-to-drivers](../mappings/laptimes-driverid-to-drivers.md) (accepted).
- [`pitStops.driverId`](../tables/pitstops.md) (reference): driver who made the pit stop. Refers to `drivers` through [mappings/pitstops-driverid-to-drivers](../mappings/pitstops-driverid-to-drivers.md) (accepted).
- [`qualifying.driverId`](../tables/qualifying.md) (reference): driver who participated in qualifying. Refers to `drivers` through [mappings/qualifying-driverid-to-drivers](../mappings/qualifying-driverid-to-drivers.md) (accepted).
- [`results.driverId`](../tables/results.md) (reference): driver who achieved the race result. Refers to `drivers` through [mappings/results-driverid-to-drivers](../mappings/results-driverid-to-drivers.md) (accepted).

## Relationships of its table

- [driverStandings.driverId → drivers.driverId](../mappings/driverstandings-driverid-to-drivers.md) (accepted)
- [lapTimes.driverId → drivers.driverId](../mappings/laptimes-driverid-to-drivers.md) (accepted)
- [pitStops.driverId → drivers.driverId](../mappings/pitstops-driverid-to-drivers.md) (accepted)
- [qualifying.driverId → drivers.driverId](../mappings/qualifying-driverid-to-drivers.md) (accepted)
- [results.driverId → drivers.driverId](../mappings/results-driverid-to-drivers.md) (accepted)
