---
type: concept
title: office
description: An office location of the car retail company, identified by a unique office code.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/car-retails/
'@id': concepts/office
'@type': Concept
isPartOf: ./
page: concepts/office.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/offices]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/employees#col-officecode
  scopeTable: tables/employees
  role: reference
  description: office where the employee works
  label: employees.officecode
claim:
- '@id': concepts/office#definition
  '@type': Claim
  statement: An office location of the car retail company, identified by a unique office code.
  about: concepts/office
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#offices-officecode]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: unique ID of the office
  assessment: {'@type': Assessment, supportState: supported}
---

# office

An office location of the car retail company, identified by a unique office code.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#offices-officecode`](../references/database-description.md#offices-officecode): “unique ID of the office”

Instances: rows of [`offices`](../tables/offices.md); its other columns are on the table page.

## Columns

- [`employees.officecode`](../tables/employees.md) (reference): office where the employee works. Refers to `offices` through [mappings/employees-officecode-to-offices](../mappings/employees-officecode-to-offices.md) (accepted).

## Relationships of its table

- [employees.officecode → offices.officecode](../mappings/employees-officecode-to-offices.md) (accepted)

## Open questions about its table

- What do the values in `offices.country` represent? Are they country names, ISO codes, or other identifiers? ([table page](../tables/offices.md))
- What do the values in `offices.territory` represent? Are they sales regions, geographic areas, or other categories? ([table page](../tables/offices.md))
