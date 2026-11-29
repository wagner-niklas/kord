---
type: concept
title: establishment
description: A licensed food establishment that is subject to inspections, identified by its license number.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/food-inspection-2/
'@id': concepts/establishment
'@type': Concept
isPartOf: ./
page: concepts/establishment.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/establishment]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/inspection#col-license-no
  scopeTable: tables/inspection
  role: reference
  description: establishment that was inspected
  label: inspection.license_no
- '@type': Mapping
  mapsColumn: tables/establishment#col-dba-name
  scopeTable: tables/establishment
  role: label
  description: name of the establishment, derived from the column name and its distinct values, not stated by a document or the model
  label: establishment.dba_name
claim:
- '@id': concepts/establishment#definition
  '@type': Claim
  statement: A licensed food establishment that is subject to inspections, identified by its license number.
  about: concepts/establishment
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#establishment-license-no]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the license number of the facility
  assessment: {'@type': Assessment, supportState: supported}
---

# establishment

A licensed food establishment that is subject to inspections, identified by its license number.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#establishment-license-no`](../references/database-description.md#establishment-license-no): “the license number of the facility”

Instances: rows of [`establishment`](../tables/establishment.md), named by `dba_name`; its other columns are on the table page.

## Columns

- [`inspection.license_no`](../tables/inspection.md) (reference): establishment that was inspected. Refers to `establishment` through [mappings/inspection-license-no-to-establishment](../mappings/inspection-license-no-to-establishment.md) (accepted).
- [`establishment.dba_name`](../tables/establishment.md) (label): name of the establishment, derived from the column name and its distinct values, not stated by a document or the model. Reached from `inspection` via `license_no` ([mappings/inspection-license-no-to-establishment](../mappings/inspection-license-no-to-establishment.md), accepted).

## Relationships of its table

- [inspection.license_no → establishment.license_no](../mappings/inspection-license-no-to-establishment.md) (accepted)

## Code lists of its columns

- [`establishment.facility_type`](../values/establishment-col-facility-type.md)
