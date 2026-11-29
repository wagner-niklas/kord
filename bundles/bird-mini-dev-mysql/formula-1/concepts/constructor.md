---
type: concept
title: constructor
description: A Formula 1 constructor (team) identified by constructorId and described by its reference name, full name, nationality, and URL.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/formula-1/
'@id': concepts/constructor
'@type': Concept
isPartOf: ./
page: concepts/constructor.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/constructors]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/constructors#col-name
  scopeTable: tables/constructors
  role: label
  description: full name of the constructor
  label: constructors.name
- '@type': Mapping
  mapsColumn: tables/constructorresults#col-constructorid
  scopeTable: tables/constructorresults
  role: reference
  description: constructor that achieved the result
  label: constructorResults.constructorId
- '@type': Mapping
  mapsColumn: tables/constructorstandings#col-constructorid
  scopeTable: tables/constructorstandings
  role: reference
  description: constructor whose standing is recorded
  label: constructorStandings.constructorId
- '@type': Mapping
  mapsColumn: tables/qualifying#col-constructorid
  scopeTable: tables/qualifying
  role: reference
  description: constructor the driver drove for in qualifying
  label: qualifying.constructorId
- '@type': Mapping
  mapsColumn: tables/results#col-constructorid
  scopeTable: tables/results
  role: reference
  description: constructor that achieved the race result
  label: results.constructorId
claim:
- '@id': concepts/constructor#definition
  '@type': Claim
  statement: A Formula 1 constructor (team) identified by constructorId and described by its reference name, full name, nationality, and URL.
  about: concepts/constructor
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#constructors-constructorid]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the unique identification number identifying constructors
  assessment: {'@type': Assessment, supportState: supported}
---

# constructor

A Formula 1 constructor (team) identified by constructorId and described by its reference name, full name, nationality, and URL.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#constructors-constructorid`](../references/database-description.md#constructors-constructorid): “the unique identification number identifying constructors”

Instances: rows of [`constructors`](../tables/constructors.md), named by `name`; its other columns are on the table page.

## Columns

- [`constructors.name`](../tables/constructors.md) (label): full name of the constructor. Reached from `constructorResults` via `constructorId` ([mappings/constructorresults-constructorid-to-constructors](../mappings/constructorresults-constructorid-to-constructors.md), accepted); `constructorStandings` via `constructorId` ([mappings/constructorstandings-constructorid-to-constructors](../mappings/constructorstandings-constructorid-to-constructors.md), accepted); `qualifying` via `constructorId` ([mappings/qualifying-constructorid-to-constructors](../mappings/qualifying-constructorid-to-constructors.md), accepted); `results` via `constructorId` ([mappings/results-constructorid-to-constructors](../mappings/results-constructorid-to-constructors.md), accepted).
- [`constructorResults.constructorId`](../tables/constructorresults.md) (reference): constructor that achieved the result. Refers to `constructors` through [mappings/constructorresults-constructorid-to-constructors](../mappings/constructorresults-constructorid-to-constructors.md) (accepted).
- [`constructorStandings.constructorId`](../tables/constructorstandings.md) (reference): constructor whose standing is recorded. Refers to `constructors` through [mappings/constructorstandings-constructorid-to-constructors](../mappings/constructorstandings-constructorid-to-constructors.md) (accepted).
- [`qualifying.constructorId`](../tables/qualifying.md) (reference): constructor the driver drove for in qualifying. Refers to `constructors` through [mappings/qualifying-constructorid-to-constructors](../mappings/qualifying-constructorid-to-constructors.md) (accepted).
- [`results.constructorId`](../tables/results.md) (reference): constructor that achieved the race result. Refers to `constructors` through [mappings/results-constructorid-to-constructors](../mappings/results-constructorid-to-constructors.md) (accepted).

## Relationships of its table

- [constructorResults.constructorId → constructors.constructorId](../mappings/constructorresults-constructorid-to-constructors.md) (accepted)
- [constructorStandings.constructorId → constructors.constructorId](../mappings/constructorstandings-constructorid-to-constructors.md) (accepted)
- [qualifying.constructorId → constructors.constructorId](../mappings/qualifying-constructorid-to-constructors.md) (accepted)
- [results.constructorId → constructors.constructorId](../mappings/results-constructorid-to-constructors.md) (accepted)
