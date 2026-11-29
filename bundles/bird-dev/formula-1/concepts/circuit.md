---
type: concept
title: circuit
description: A racing circuit where Formula 1 races are held, identified by circuitId and described by its name, location, country, coordinates, and URL.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/formula-1/
'@id': concepts/circuit
'@type': Concept
isPartOf: ./
page: concepts/circuit.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/circuits]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/circuits#col-name
  scopeTable: tables/circuits
  role: label
  description: full name of the circuit
  label: circuits.name
- '@type': Mapping
  mapsColumn: tables/races#col-circuitid
  scopeTable: tables/races
  role: reference
  description: circuit where the race is held
  label: races.circuitId
claim:
- '@id': concepts/circuit#definition
  '@type': Claim
  statement: A racing circuit where Formula 1 races are held, identified by circuitId and described by its name, location, country, coordinates, and URL.
  about: concepts/circuit
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#circuits-circuitid]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: unique identification number of the circuit
  assessment: {'@type': Assessment, supportState: supported}
---

# circuit

A racing circuit where Formula 1 races are held, identified by circuitId and described by its name, location, country, coordinates, and URL.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#circuits-circuitid`](../references/database-description.md#circuits-circuitid): “unique identification number of the circuit”

Instances: rows of [`circuits`](../tables/circuits.md), named by `name`; its other columns are on the table page.

## Columns

- [`circuits.name`](../tables/circuits.md) (label): full name of the circuit. Reached from `races` via `circuitId` ([mappings/races-circuitid-to-circuits](../mappings/races-circuitid-to-circuits.md), accepted).
- [`races.circuitId`](../tables/races.md) (reference): circuit where the race is held. Refers to `circuits` through [mappings/races-circuitid-to-circuits](../mappings/races-circuitid-to-circuits.md) (accepted).

## Relationships of its table

- [races.circuitId → circuits.circuitId](../mappings/races-circuitid-to-circuits.md) (accepted)

## Open questions about its table

- Which unit do the coordinate values in `circuits.lat` and `circuits.lng` use? ([table page](../tables/circuits.md))
