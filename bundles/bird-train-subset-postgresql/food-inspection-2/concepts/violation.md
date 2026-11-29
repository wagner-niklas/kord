---
type: concept
title: violation
description: A violation is a food safety infraction identified at an inspection point during a specific inspection, with an associated fine and inspector's comment.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/food-inspection-2/
'@id': concepts/violation
'@type': Concept
isPartOf: ./
page: concepts/violation.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/violation]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/violation#definition
  '@type': Claim
  statement: A violation is a food safety infraction identified at an inspection point during a specific inspection, with an associated fine and inspector's comment.
  about: concepts/violation
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# violation

A violation is a food safety infraction identified at an inspection point during a specific inspection, with an associated fine and inspector's comment.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`violation`](../tables/violation.md); its other columns are on the table page.

## Relationships of its table

- [violation.inspection_id → inspection.inspection_id](../mappings/violation-inspection-id-to-inspection.md) (accepted)
- [violation.point_id → inspection_point.point_id](../mappings/violation-point-id-to-inspection-point.md) (accepted)

## Code lists of its columns

- [`violation.fine`](../values/violation-col-fine.md)
