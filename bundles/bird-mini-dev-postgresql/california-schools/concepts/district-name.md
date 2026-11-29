---
type: concept
title: district name
description: The name of a school district, recorded in the schools table and in the FRPM table for the district to which the school belongs.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/california-schools/
'@id': concepts/district-name
'@type': Concept
isPartOf: ./
page: concepts/district-name.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/schools#col-district
  scopeTable: tables/schools
  role: label
  description: name of the school district to which the school or administrative authority belongs
  label: schools.district
- '@type': Mapping
  mapsColumn: tables/frpm#col-district-name
  scopeTable: tables/frpm
  role: label
  description: name of the school district to which the school belongs
  label: frpm.District Name
claim:
- '@id': concepts/district-name#definition
  '@type': Claim
  statement: The name of a school district, recorded in the schools table and in the FRPM table for the district to which the school belongs.
  about: concepts/district-name
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# district name

The name of a school district, recorded in the schools table and in the FRPM table for the district to which the school belongs.

Status: candidate, hypothesized, model-proposal.

## Columns

- [`schools.district`](../tables/schools.md) (label): name of the school district to which the school or administrative authority belongs. Reached from `frpm` via `cdscode` ([mappings/frpm-cdscode-to-schools](../mappings/frpm-cdscode-to-schools.md), accepted); `satscores` via `cds` ([mappings/satscores-cds-to-schools](../mappings/satscores-cds-to-schools.md), accepted).
- [`frpm.District Name`](../tables/frpm.md) (label): name of the school district to which the school belongs.

The label, measurement and time columns of different tables are not interchangeable: each gives the value of its own table, reached through its own relationship path. The shared concept is no join condition.
