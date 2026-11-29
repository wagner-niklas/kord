---
type: concept
title: school
description: A California public school, school district, or administrative authority, identified by a unique CDSCode, that is referenced by meal eligibility and SAT score records.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/california-schools/
'@id': concepts/school
'@type': Concept
isPartOf: ./
page: concepts/school.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/schools]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/frpm#col-cdscode
  scopeTable: tables/frpm
  role: reference
  description: The school or district office to which the meal eligibility data applies.
  label: frpm.CDSCode
- '@type': Mapping
  mapsColumn: tables/satscores#col-cds
  scopeTable: tables/satscores
  role: reference
  description: The school or district to which the SAT score results apply.
  label: satscores.cds
- '@type': Mapping
  mapsColumn: tables/schools#col-school
  scopeTable: tables/schools
  role: label
  description: The name of the school, if the record is for a school.
  label: schools.School
- '@type': Mapping
  mapsColumn: tables/frpm#col-school-name
  scopeTable: tables/frpm
  role: label
  description: The name of the school.
  label: frpm.School Name
- '@type': Mapping
  mapsColumn: tables/frpm#col-district-name
  scopeTable: tables/frpm
  role: label
  description: The name of the school district to which the school belongs.
  label: frpm.District Name
- '@type': Mapping
  mapsColumn: tables/frpm#col-county-name
  scopeTable: tables/frpm
  role: label
  description: County name of the school.
  label: frpm.County Name
- '@type': Mapping
  mapsColumn: tables/satscores#col-sname
  scopeTable: tables/satscores
  role: label
  description: The name of the school.
  label: satscores.sname
- '@type': Mapping
  mapsColumn: tables/satscores#col-dname
  scopeTable: tables/satscores
  role: label
  description: The name of the school district.
  label: satscores.dname
- '@type': Mapping
  mapsColumn: tables/satscores#col-cname
  scopeTable: tables/satscores
  role: label
  description: The name of the county.
  label: satscores.cname
claim:
- '@id': concepts/school#definition
  '@type': Claim
  statement: A California public school, school district, or administrative authority, identified by a unique CDSCode, that is referenced by meal eligibility and SAT score records.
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

A California public school, school district, or administrative authority, identified by a unique CDSCode, that is referenced by meal eligibility and SAT score records.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`schools`](../tables/schools.md), named by `School`; its other columns are on the table page.

## Columns

- [`frpm.CDSCode`](../tables/frpm.md) (reference): The school or district office to which the meal eligibility data applies. Refers to `schools` through [mappings/frpm-cdscode-to-schools](../mappings/frpm-cdscode-to-schools.md) (accepted).
- [`satscores.cds`](../tables/satscores.md) (reference): The school or district to which the SAT score results apply. Refers to `schools` through [mappings/satscores-cds-to-schools](../mappings/satscores-cds-to-schools.md) (accepted).
- [`schools.School`](../tables/schools.md) (label): The name of the school, if the record is for a school. Reached from `frpm` via `CDSCode` ([mappings/frpm-cdscode-to-schools](../mappings/frpm-cdscode-to-schools.md), accepted); `satscores` via `cds` ([mappings/satscores-cds-to-schools](../mappings/satscores-cds-to-schools.md), accepted).
- [`frpm.School Name`](../tables/frpm.md) (label): The name of the school.
- [`frpm.District Name`](../tables/frpm.md) (label): The name of the school district to which the school belongs.
- [`frpm.County Name`](../tables/frpm.md) (label): County name of the school.
- [`satscores.sname`](../tables/satscores.md) (label): The name of the school.
- [`satscores.dname`](../tables/satscores.md) (label): The name of the school district.
- [`satscores.cname`](../tables/satscores.md) (label): The name of the county.

The label, measurement and time columns of different tables are not interchangeable: each gives the value of its own table, reached through its own relationship path. The shared concept is no join condition.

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

- What do the values in `schools.State` and `schools.MailState` represent? ([table page](../tables/schools.md))
- What do the values of `schools.EdOpsName` mean? ([table page](../tables/schools.md))
- What do the values in `schools.AdmEmail2` and `schools.AdmLName2` represent? ([table page](../tables/schools.md))
- Which of `schools.OpenDate`, `schools.ClosedDate`, and `schools.LastUpdate` is the relevant date for a school's operational status? ([table page](../tables/schools.md))
