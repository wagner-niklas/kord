---
okf_version: '0.3'
title: bird-mini-dev-postgresql formula_1
description: Knowledge bundle for writing SQL against the PostgreSQL database formula_1 (bird-mini-dev-postgresql), built automatically from its schema, data and documentation.
license: CC-BY-SA-4.0
---

# formula_1

Automatically built bundle for `formula_1` (bird-mini-dev-postgresql). SQL dialect: PostgreSQL. Model proposals are published as candidates with their status; there was no independent human review. The same records are an RDF graph (`graph/context.ttl`, written once the bundle is validated) and, as a conceptual model in RDF/OWL terms, with a class per table and a property per relationship and column ([graph/conceptual-model.ttl](graph/conceptual-model.ttl)).

## Tables

| Table | Rows | One row is |
|---|---|---|
| [`circuits`](tables/circuits.md) | 72 | Each row represents one racing circuit, identified by a unique circuitId, with its reference name, full name, location, country, coordinates, and a Wikipedia URL. (candidate) |
| [`constructorresults`](tables/constructorresults.md) | 11082 | A row represents the points awarded to a particular constructor for a particular race. (candidate) |
| [`constructors`](tables/constructors.md) | 208 | A single row represents one Formula 1 constructor (team) with its unique identifier, reference name, full name, nationality, and a URL to its introduction page. (candidate) |
| [`constructorstandings`](tables/constructorstandings.md) | 11836 | A single row records the cumulative or race-specific standing of one constructor in one race, including its points, position, and number of wins. (candidate) |
| [`drivers`](tables/drivers.md) | 840 | Each row represents one Formula 1 driver, identified by a unique driverId and described by personal details such as name, date of birth, nationality, and a reference URL. (candidate) |
| [`driverstandings`](tables/driverstandings.md) | 31578 | A single row records the championship standing of one driver after one race, including their accumulated points, position, and number of wins. (candidate) |
| [`laptimes`](tables/laptimes.md) | 400524 | One row records the lap time and position of a specific driver in a specific lap of a specific race. (candidate) |
| [`pitstops`](tables/pitstops.md) | 5815 | A row records one pit stop made by a driver during a race, identified by race, driver, and stop number. (candidate) |
| [`qualifying`](tables/qualifying.md) | 6967 | A row records one driver's qualifying session result for a specific race, including their car number, final grid position, and lap times from each qualifying segment. (candidate) |
| [`races`](tables/races.md) | 954 | A single row represents one Formula 1 race event held at a specific circuit on a specific date. (candidate) |
| [`results`](tables/results.md) | 23179 | A single row records the result of one driver in one race, including their grid position, finishing position, points, laps, and timing details. (candidate) |
| [`seasons`](tables/seasons.md) | 68 | A row represents a Formula One season, identified by its year and a link to its Wikipedia introduction page. (candidate) |
| [`status`](tables/status.md) | 134 | A single row represents a distinct status that can be assigned to a race result or event. (candidate) |

## Mappings

Relationships between tables: which column refers to which.

- [constructorresults.constructorid → constructors.constructorid](mappings/constructorresults-constructorid-to-constructors.md) (accepted, declared)
- [constructorresults.raceid → races.raceid](mappings/constructorresults-raceid-to-races.md) (accepted, original-schema)
- [constructorstandings.constructorid → constructors.constructorid](mappings/constructorstandings-constructorid-to-constructors.md) (accepted, declared)
- [constructorstandings.raceid → races.raceid](mappings/constructorstandings-raceid-to-races.md) (accepted, original-schema)
- [driverstandings.driverid → drivers.driverid](mappings/driverstandings-driverid-to-drivers.md) (accepted, declared)
- [driverstandings.raceid → races.raceid](mappings/driverstandings-raceid-to-races.md) (accepted, original-schema)
- [laptimes.driverid → drivers.driverid](mappings/laptimes-driverid-to-drivers.md) (accepted, declared)
- [laptimes.raceid → races.raceid](mappings/laptimes-raceid-to-races.md) (accepted, declared)
- [pitstops.driverid → drivers.driverid](mappings/pitstops-driverid-to-drivers.md) (accepted, declared)
- [pitstops.raceid → races.raceid](mappings/pitstops-raceid-to-races.md) (accepted, declared)
- [qualifying.constructorid → constructors.constructorid](mappings/qualifying-constructorid-to-constructors.md) (accepted, declared)
- [qualifying.driverid → drivers.driverid](mappings/qualifying-driverid-to-drivers.md) (accepted, declared)
- [qualifying.raceid → races.raceid](mappings/qualifying-raceid-to-races.md) (accepted, declared)
- [races.circuitid → circuits.circuitid](mappings/races-circuitid-to-circuits.md) (accepted, declared)
- [races.year → seasons.year](mappings/races-year-to-seasons.md) (accepted, declared)
- [results.constructorid → constructors.constructorid](mappings/results-constructorid-to-constructors.md) (accepted, declared)
- [results.driverid → drivers.driverid](mappings/results-driverid-to-drivers.md) (accepted, declared)
- [results.raceid → races.raceid](mappings/results-raceid-to-races.md) (accepted, declared)
- [results.statusid → status.statusid](mappings/results-statusid-to-status.md) (accepted, declared)

## Concepts

- [circuit](concepts/circuit.md) (candidate): A racing circuit where Formula 1 races are held, identified by circuitId and described by its reference name, full name, location, country, coordinates, and URL.
- [constructor](concepts/constructor.md) (candidate): A Formula 1 constructor (team) identified by constructorId and described by its reference name, full name, nationality, and URL.
- [constructor race result](concepts/constructor-race-result.md) (candidate): A constructor race result is the points awarded to a constructor for a race, with an optional status.
- [constructor standing](concepts/constructor-standing.md) (candidate): A constructor standing is the cumulative or race-specific standing of a constructor in a race, including points, position, and wins.
- [driver](concepts/driver.md) (candidate): A Formula 1 driver identified by driverId and described by personal details such as name, date of birth, nationality, and URL.
- [driver standing](concepts/driver-standing.md) (candidate): A driver standing is the championship standing of a driver after a race, including points, position, and wins.
- [finishing position](concepts/finishing-position.md) (candidate): The position of a driver or constructor in a race or standings, recorded in several tables.
- [lap time (laptimes, results)](concepts/lap-time.md) (candidate): The time a driver takes to complete a lap, recorded in lapTimes and also as the fastest lap time in results.
- [lap time (laptimes)](concepts/lap-time-2.md) (candidate): A lap time is the time and position of a driver in a specific lap of a race.
- [pit stop](concepts/pit-stop.md) (candidate): A pit stop is a stop made by a driver during a race, identified by race, driver, and stop number, with lap, time, and duration.
- [points](concepts/points.md) (candidate): Championship points awarded to a driver or constructor for a race or accumulated in standings.
- [qualifying result](concepts/qualifying-result.md) (candidate): A qualifying result is a driver's qualifying session result for a race, including car number, grid position, and segment lap times.
- [race](concepts/race.md) (candidate): A Formula 1 race event held at a specific circuit on a specific date, identified by raceId and described by year, round, name, date, time, and URL.
- [race result](concepts/race-result.md) (candidate): A race result is the result of a driver in a race, including grid, finishing position, points, laps, and timing details.
- [race time](concepts/race-time.md) (candidate): The time of a race event or the finish time of a driver in a race.
- [season](concepts/season.md) (candidate): A Formula One season identified by its year and a link to its Wikipedia introduction page.
- [status](concepts/status.md) (candidate): A distinct status that can be assigned to a race result or event, identified by statusId and described by its full name.
- [wins](concepts/wins.md) (candidate): The number of race wins accumulated by a driver or constructor up to a race.

## References

- [Database description files](references/database-description.md): The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
- [Declared PostgreSQL schema](references/database-schema.md): The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
- [Database snapshot](references/database-snapshot.md): Read-only PostgreSQL database public as inspected by this build.
- [Original SQLite schema](references/original-schema.md): The CREATE TABLE statements of the database's original SQLite file formula_1.sqlite, from which the PostgreSQL database was made, one passage per table; it declares foreign keys that the PostgreSQL catalog leaves out.

## Policies

A lookup policy is a measurable test of whether a column pair works as a lookup: each referring row finds exactly one row of the referenced table. A relationship page states for each policy whether its measured counts pass it. Passing means the counts fit; it does not show that the relationship is meant.

- [Pipeline optional lookup policy](policies/pipeline-optional-lookup-v1.md): passing means that a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
- [Pipeline required lookup policy](policies/pipeline-required-lookup-v1.md): passing means that every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.

