---
type: concept
title: inspection
description: An inspection of a food establishment performed by an employee on a specific date, with a type and result, and optionally linked to a prior inspection as a follow-up.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/food-inspection-2/
'@id': concepts/inspection
'@type': Concept
isPartOf: ./
page: concepts/inspection.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/inspection]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/violation#col-inspection-id
  scopeTable: tables/violation
  role: reference
  description: inspection in which the violation was found
  label: violation.inspection_id
claim:
- '@id': concepts/inspection#definition
  '@type': Claim
  statement: An inspection of a food establishment performed by an employee on a specific date, with a type and result, and optionally linked to a prior inspection as a follow-up.
  about: concepts/inspection
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#inspection-inspection-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the unique id for the inspection
  assessment: {'@type': Assessment, supportState: supported}
---

# inspection

An inspection of a food establishment performed by an employee on a specific date, with a type and result, and optionally linked to a prior inspection as a follow-up.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#inspection-inspection-id`](../references/database-description.md#inspection-inspection-id): “the unique id for the inspection”

Instances: rows of [`inspection`](../tables/inspection.md); its other columns are on the table page.

## Columns

- [`violation.inspection_id`](../tables/violation.md) (reference): inspection in which the violation was found. Refers to `inspection` through [mappings/violation-inspection-id-to-inspection](../mappings/violation-inspection-id-to-inspection.md) (accepted).

## Rules computed per inspection

- [Passing inspection results](../rules/passing-inspection-results.md) (candidate): Pass + Pass w/ Conditions
- [followup_to indicates parent inspection](../rules/followup-to-indicates-parent-inspection.md) (candidate): if followup_to has value: it's the parent inspection id, and this value represents child inspection id

## Relationships of its table

- [inspection.employee_id → employee.employee_id](../mappings/inspection-employee-id-to-employee.md) (accepted)
- [inspection.followup_to → inspection.inspection_id](../mappings/inspection-followup-to-to-inspection.md) (accepted)
- [inspection.license_no → establishment.license_no](../mappings/inspection-license-no-to-establishment.md) (accepted)
- [violation.inspection_id → inspection.inspection_id](../mappings/violation-inspection-id-to-inspection.md) (accepted)

## Code lists of its columns

- [`inspection.results`](../values/inspection-col-results.md)
