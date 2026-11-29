---
type: concept
title: school name
description: The name of a school, recorded in the schools table and in the FRPM and SAT score tables for the school they describe.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/california-schools/
'@id': concepts/school-name
'@type': Concept
isPartOf: ./
page: concepts/school-name.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/schools#col-school
  scopeTable: tables/schools
  role: label
  description: name of the school, if the record represents a school
  label: schools.school
- '@type': Mapping
  mapsColumn: tables/frpm#col-school-name
  scopeTable: tables/frpm
  role: label
  description: name of the school whose FRPM data is recorded
  label: frpm.School Name
- '@type': Mapping
  mapsColumn: tables/satscores#col-sname
  scopeTable: tables/satscores
  role: label
  description: name of the school whose SAT scores are recorded
  label: satscores.sname
claim:
- '@id': concepts/school-name#definition
  '@type': Claim
  statement: The name of a school, recorded in the schools table and in the FRPM and SAT score tables for the school they describe.
  about: concepts/school-name
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# school name

The name of a school, recorded in the schools table and in the FRPM and SAT score tables for the school they describe.

Status: candidate, hypothesized, model-proposal.

## Columns

- [`schools.school`](../tables/schools.md) (label): name of the school, if the record represents a school. Reached from `frpm` via `cdscode` ([mappings/frpm-cdscode-to-schools](../mappings/frpm-cdscode-to-schools.md), accepted); `satscores` via `cds` ([mappings/satscores-cds-to-schools](../mappings/satscores-cds-to-schools.md), accepted).
- [`frpm.School Name`](../tables/frpm.md) (label): name of the school whose FRPM data is recorded.
- [`satscores.sname`](../tables/satscores.md) (label): name of the school whose SAT scores are recorded.

The label, measurement and time columns of different tables are not interchangeable: each gives the value of its own table, reached through its own relationship path. The shared concept is no join condition.
