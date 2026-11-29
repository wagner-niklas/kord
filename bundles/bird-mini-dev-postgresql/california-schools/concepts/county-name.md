---
type: concept
title: county name
description: The name of a county, recorded in the schools table and in the FRPM and SAT score tables for the county where the school is located.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/california-schools/
'@id': concepts/county-name
'@type': Concept
isPartOf: ./
page: concepts/county-name.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/schools#col-county
  scopeTable: tables/schools
  role: label
  description: county name of the school, district, or administrative authority
  label: schools.county
- '@type': Mapping
  mapsColumn: tables/frpm#col-county-name
  scopeTable: tables/frpm
  role: label
  description: county in which the school is located
  label: frpm.County Name
- '@type': Mapping
  mapsColumn: tables/satscores#col-cname
  scopeTable: tables/satscores
  role: label
  description: county name of the school or district
  label: satscores.cname
claim:
- '@id': concepts/county-name#definition
  '@type': Claim
  statement: The name of a county, recorded in the schools table and in the FRPM and SAT score tables for the county where the school is located.
  about: concepts/county-name
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# county name

The name of a county, recorded in the schools table and in the FRPM and SAT score tables for the county where the school is located.

Status: candidate, hypothesized, model-proposal.

## Columns

- [`schools.county`](../tables/schools.md) (label): county name of the school, district, or administrative authority. Reached from `frpm` via `cdscode` ([mappings/frpm-cdscode-to-schools](../mappings/frpm-cdscode-to-schools.md), accepted); `satscores` via `cds` ([mappings/satscores-cds-to-schools](../mappings/satscores-cds-to-schools.md), accepted).
- [`frpm.County Name`](../tables/frpm.md) (label): county in which the school is located.
- [`satscores.cname`](../tables/satscores.md) (label): county name of the school or district.

The label, measurement and time columns of different tables are not interchangeable: each gives the value of its own table, reached through its own relationship path. The shared concept is no join condition.
