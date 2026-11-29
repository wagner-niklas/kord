---
okf_version: '0.3'
title: bird-dev formula_1
description: Knowledge bundle for writing SQL against the SQLite database formula_1 (bird-dev), built automatically from its schema, data and documentation.
license: CC-BY-SA-4.0
---

# formula_1

Automatically built bundle for `formula_1` (bird-dev). SQL dialect: SQLite. Model proposals are published as candidates with their status; there was no independent human review. The same records are an RDF graph (`graph/context.ttl`, written once the bundle is validated) and, as a conceptual model in RDF/OWL terms, with a class per table and a property per relationship and column ([graph/conceptual-model.ttl](graph/conceptual-model.ttl)).

## Tables

| Table | Rows | One row is |
|---|---|---|
| [`circuits`](tables/circuits.md) | 72 | Each row represents a single racing circuit, identified by a unique circuitId, with its reference name, full name, location, country, coordinates, and a Wikipedia URL. (candidate) |
| [`constructorResults`](tables/constructorresults.md) | 11082 | A row records the points awarded to a particular constructor for a particular race. (candidate) |
| [`constructors`](tables/constructors.md) | 208 | A single row represents one Formula 1 constructor (team) with its unique identifier, reference name, full name, nationality, and a URL to its introduction page. (candidate) |
| [`constructorStandings`](tables/constructorstandings.md) | 11836 | A single row records the standings of one constructor (team) in a specific race, including its accumulated points, position, and number of wins at that point. (candidate) |
| [`drivers`](tables/drivers.md) | 840 | Each row represents one racing driver, identified by a unique driverId, with personal details such as name, date of birth, nationality, and a reference URL. (candidate) |
| [`driverStandings`](tables/driverstandings.md) | 31578 | A single row records the standing of one driver in one race, including the points accumulated, the position, and the number of wins at that point. (candidate) |
| [`lapTimes`](tables/laptimes.md) | 420369 | Each row records the lap time and position of a specific driver in a specific lap of a specific race. (candidate) |
| [`pitStops`](tables/pitstops.md) | 6070 | A row records one pit stop made by a driver during a race, identified by race, driver, and stop number. (candidate) |
| [`qualifying`](tables/qualifying.md) | 7397 | A single row records one driver's qualifying session result for a specific race, including their car number, final grid position, and lap times from each qualifying segment. (candidate) |
| [`races`](tables/races.md) | 976 | A single row represents one Formula 1 race event held at a specific circuit on a specific date. (candidate) |
| [`results`](tables/results.md) | 23657 | A single row represents the result of one driver in one race, including their starting grid position, finishing position, points, laps, and race time. (candidate) |
| [`seasons`](tables/seasons.md) | 68 | A row represents a Formula One season identified by its year, with a link to its Wikipedia introduction page. (candidate) |
| [`status`](tables/status.md) | 134 | A single row represents a distinct race result status, identified by a unique status ID and described by its full name. (candidate) |

## Mappings

Relationships between tables: which column refers to which.

- [constructorResults.constructorId → constructors.constructorId](mappings/constructorresults-constructorid-to-constructors.md) (accepted, declared)
- [constructorResults.raceId → races.raceId](mappings/constructorresults-raceid-to-races.md) (accepted, declared)
- [constructorStandings.constructorId → constructors.constructorId](mappings/constructorstandings-constructorid-to-constructors.md) (accepted, declared)
- [constructorStandings.raceId → races.raceId](mappings/constructorstandings-raceid-to-races.md) (accepted, declared)
- [driverStandings.driverId → drivers.driverId](mappings/driverstandings-driverid-to-drivers.md) (accepted, declared)
- [driverStandings.raceId → races.raceId](mappings/driverstandings-raceid-to-races.md) (accepted, declared)
- [lapTimes.driverId → drivers.driverId](mappings/laptimes-driverid-to-drivers.md) (accepted, declared)
- [lapTimes.raceId → races.raceId](mappings/laptimes-raceid-to-races.md) (accepted, declared)
- [pitStops.driverId → drivers.driverId](mappings/pitstops-driverid-to-drivers.md) (accepted, declared)
- [pitStops.raceId → races.raceId](mappings/pitstops-raceid-to-races.md) (accepted, declared)
- [qualifying.constructorId → constructors.constructorId](mappings/qualifying-constructorid-to-constructors.md) (accepted, declared)
- [qualifying.driverId → drivers.driverId](mappings/qualifying-driverid-to-drivers.md) (accepted, declared)
- [qualifying.raceId → races.raceId](mappings/qualifying-raceid-to-races.md) (accepted, declared)
- [races.circuitId → circuits.circuitId](mappings/races-circuitid-to-circuits.md) (accepted, declared)
- [races.year → seasons.year](mappings/races-year-to-seasons.md) (accepted, declared)
- [results.constructorId → constructors.constructorId](mappings/results-constructorid-to-constructors.md) (accepted, declared)
- [results.driverId → drivers.driverId](mappings/results-driverid-to-drivers.md) (accepted, declared)
- [results.raceId → races.raceId](mappings/results-raceid-to-races.md) (accepted, declared)
- [results.statusId → status.statusId](mappings/results-statusid-to-status.md) (accepted, declared)

## Concepts

- [circuit](concepts/circuit.md) (candidate): A racing circuit where Formula 1 races are held, identified by circuitId and described by its name, location, country, coordinates, and URL.
- [constructor](concepts/constructor.md) (candidate): A Formula 1 constructor (team) identified by constructorId, with reference name, full name, nationality, and URL.
- [constructor race result](concepts/constructor-race-result.md) (candidate): A constructor race result is the points awarded to a constructor for a race, with an optional status.
- [constructor standing](concepts/constructor-standing.md) (candidate): A constructor standing is the accumulated points, position, and wins of a constructor at a specific race.
- [driver](concepts/driver.md) (candidate): A racing driver identified by driverId, with personal details such as name, date of birth, nationality, and URL.
- [driver standing](concepts/driver-standing.md) (candidate): A driver standing is the accumulated points, position, and wins of a driver at a specific race.
- [finishing position](concepts/finishing-position.md) (candidate): The position of a driver or constructor in a race or standings, recorded in several tables.
- [lap time (lapTimes, results)](concepts/lap-time.md) (candidate): The time a driver takes to complete a lap, recorded in lapTimes and as fastest lap in results.
- [lap time (lapTimes)](concepts/lap-time-2.md) (candidate): A lap time is the time and position of a driver in a specific lap of a race.
- [pit stop](concepts/pit-stop.md) (candidate): A pit stop is a stop made by a driver during a race, identified by race, driver, and stop number.
- [qualifying result](concepts/qualifying-result.md) (candidate): A qualifying result is a driver's qualifying session result for a race, including grid position and lap times.
- [race](concepts/race.md) (candidate): A Formula 1 race event held at a specific circuit on a specific date, identified by raceId.
- [race result](concepts/race-result.md) (candidate): A race result is the outcome of a driver in a race, including grid, finishing position, points, laps, and time.
- [race result status](concepts/race-result-status.md) (candidate): A distinct race result status identified by statusId and described by its full name.
- [race time](concepts/race-time.md) (candidate): The time of a race event or the finish time of a driver in a race, recorded in races and results.
- [season](concepts/season.md) (candidate): A Formula One season identified by its year, with a link to its Wikipedia introduction page.

## References

- [Database description files](references/database-description.md): The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
- [Declared SQLite schema](references/database-schema.md): The CREATE statements of the database as stored in its SQLite catalog, one passage per table.
- [Database snapshot](references/database-snapshot.md): Read-only SQLite file formula_1.sqlite as inspected by this build.

## Policies

A lookup policy is a measurable test of whether a column pair works as a lookup: each referring row finds exactly one row of the referenced table. A relationship page states for each policy whether its measured counts pass it. Passing means the counts fit; it does not show that the relationship is meant.

- [Pipeline optional lookup policy](policies/pipeline-optional-lookup-v1.md): passing means that a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
- [Pipeline required lookup policy](policies/pipeline-required-lookup-v1.md): passing means that every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.

