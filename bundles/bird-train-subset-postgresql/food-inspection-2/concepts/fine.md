---
type: concept
title: fine
description: A monetary fine associated with an inspection point or a specific violation.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/food-inspection-2/
'@id': concepts/fine
'@type': Concept
isPartOf: ./
page: concepts/fine.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/inspection-point#col-fine
  scopeTable: tables/inspection-point
  role: measurement
  description: fine amount for the inspection point
  label: inspection_point.fine
- '@type': Mapping
  mapsColumn: tables/violation#col-fine
  scopeTable: tables/violation
  role: measurement
  description: fine amount for the violation
  label: violation.fine
claim:
- '@id': concepts/fine#definition
  '@type': Claim
  statement: A monetary fine associated with an inspection point or a specific violation.
  about: concepts/fine
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# fine

A monetary fine associated with an inspection point or a specific violation.

Status: candidate, hypothesized, model-proposal.

## Columns

- [`inspection_point.fine`](../tables/inspection-point.md) (measurement): fine amount for the inspection point. Reached from `violation` via `point_id` ([mappings/violation-point-id-to-inspection-point](../mappings/violation-point-id-to-inspection-point.md), accepted).
- [`violation.fine`](../tables/violation.md) (measurement): fine amount for the violation.

The label, measurement and time columns of different tables are not interchangeable: each gives the value of its own table, reached through its own relationship path. The shared concept is no join condition.
