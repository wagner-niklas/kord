---
type: concept
title: school
description: A school, school district, or administrative authority in California, identified by a unique CDSCode, that is referenced by FRPM and SAT score records.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/california-schools/
'@id': concepts/school
'@type': Concept
isPartOf: ./
page: concepts/school.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/schools]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/schools#col-school
  scopeTable: tables/schools
  role: label
  description: name of the school, if the record represents a school
  label: schools.School
- '@type': Mapping
  mapsColumn: tables/frpm#col-cdscode
  scopeTable: tables/frpm
  role: reference
  description: school whose FRPM data is recorded in this row
  label: frpm.CDSCode
- '@type': Mapping
  mapsColumn: tables/satscores#col-cds
  scopeTable: tables/satscores
  role: reference
  description: school or district whose SAT scores are recorded in this row
  label: satscores.cds
claim:
- '@id': concepts/school#definition
  '@type': Claim
  statement: A school, school district, or administrative authority in California, identified by a unique CDSCode, that is referenced by FRPM and SAT score records.
  about: concepts/school
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# school

A school, school district, or administrative authority in California, identified by a unique CDSCode, that is referenced by FRPM and SAT score records.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`schools`](../tables/schools.md), named by `School`; its other columns are on the table page.

## Columns

- [`schools.School`](../tables/schools.md) (label): name of the school, if the record represents a school. Reached from `frpm` via `CDSCode` ([mappings/frpm-cdscode-to-schools](../mappings/frpm-cdscode-to-schools.md), accepted); `satscores` via `cds` ([mappings/satscores-cds-to-schools](../mappings/satscores-cds-to-schools.md), accepted).
- [`frpm.CDSCode`](../tables/frpm.md) (reference): school whose FRPM data is recorded in this row. Refers to `schools` through [mappings/frpm-cdscode-to-schools](../mappings/frpm-cdscode-to-schools.md) (accepted).
- [`satscores.cds`](../tables/satscores.md) (reference): school or district whose SAT scores are recorded in this row. Refers to `schools` through [mappings/satscores-cds-to-schools](../mappings/satscores-cds-to-schools.md) (accepted).

## Relationships of its table

- [frpm.CDSCode → schools.CDSCode](../mappings/frpm-cdscode-to-schools.md) (accepted)
- [satscores.cds → schools.CDSCode](../mappings/satscores-cds-to-schools.md) (accepted)

## Code lists of its columns

- [`schools.Charter`](../values/schools-col-charter.md)
- [`schools.DOC`](../values/schools-col-doc.md)
- [`schools.EdOpsCode`](../values/schools-col-edopscode.md)
- [`schools.EILCode`](../values/schools-col-eilcode.md)
- [`schools.FundingType`](../values/schools-col-fundingtype.md)
- [`schools.Magnet`](../values/schools-col-magnet.md)
- [`schools.SOC`](../values/schools-col-soc.md)
- [`schools.StatusType`](../values/schools-col-statustype.md)
- [`schools.Virtual`](../values/schools-col-virtual.md)

## Open questions about its table

- What do the values in schools.State and schools.MailState represent? Are they state abbreviations, and what does the documentation's statement about filling MailState with State data imply? ([table page](../tables/schools.md))
- What do the values in schools.EdOpsName (e.g., 'Traditional', 'Continuation School') represent? Are they educational option categories? ([table page](../tables/schools.md))
- What do the values in schools.AdmEmail2 and schools.AdmLName2 represent? Are they the second administrator's email and last name? ([table page](../tables/schools.md))
- Which of schools.OpenDate, schools.ClosedDate, and schools.LastUpdate is the relevant date for determining a school's operational status or for time-based queries? ([table page](../tables/schools.md))
