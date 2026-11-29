---
type: concept
title: inspection point
description: A specific food safety requirement or condition that is checked during an inspection, identified by a unique point ID and having a category, code, fine, and severity level.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/food-inspection-2/
'@id': concepts/inspection-point
'@type': Concept
isPartOf: ./
page: concepts/inspection-point.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/inspection-point]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/violation#col-point-id
  scopeTable: tables/violation
  role: reference
  description: inspection point that was violated
  label: violation.point_id
claim:
- '@id': concepts/inspection-point#definition
  '@type': Claim
  statement: A specific food safety requirement or condition that is checked during an inspection, identified by a unique point ID and having a category, code, fine, and severity level.
  about: concepts/inspection-point
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#inspection-point-point-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the unique id for the inspection point
  assessment: {'@type': Assessment, supportState: supported}
---

# inspection point

A specific food safety requirement or condition that is checked during an inspection, identified by a unique point ID and having a category, code, fine, and severity level.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#inspection-point-point-id`](../references/database-description.md#inspection-point-point-id): “the unique id for the inspection point”

Instances: rows of [`inspection_point`](../tables/inspection-point.md); its other columns are on the table page.

## Columns

- [`violation.point_id`](../tables/violation.md) (reference): inspection point that was violated. Refers to `inspection_point` through [mappings/violation-point-id-to-inspection-point](../mappings/violation-point-id-to-inspection-point.md) (accepted).

## Relationships of its table

- [violation.point_id → inspection_point.point_id](../mappings/violation-point-id-to-inspection-point.md) (accepted)

## Code lists of its columns

- [`inspection_point.fine`](../values/inspection-point-col-fine.md)
- [`inspection_point.point_level`](../values/inspection-point-col-point-level.md)

## Open questions about its table

- What does each value of `inspection_point.code` stand for? ([table page](../tables/inspection-point.md))
