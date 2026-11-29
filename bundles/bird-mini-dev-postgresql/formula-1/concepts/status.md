---
type: concept
title: status
description: A distinct status that can be assigned to a race result or event, identified by statusId and described by its full name.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/formula-1/
'@id': concepts/status
'@type': Concept
isPartOf: ./
page: concepts/status.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/status]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/status#col-status
  scopeTable: tables/status
  role: label
  description: full name of the status
  label: status.status
- '@type': Mapping
  mapsColumn: tables/results#col-statusid
  scopeTable: tables/results
  role: reference
  description: status of the race result
  label: results.statusid
claim:
- '@id': concepts/status#definition
  '@type': Claim
  statement: A distinct status that can be assigned to a race result or event, identified by statusId and described by its full name.
  about: concepts/status
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#status-statusid]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the unique identification number identifying status
  assessment: {'@type': Assessment, supportState: supported}
---

# status

A distinct status that can be assigned to a race result or event, identified by statusId and described by its full name.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#status-statusid`](../references/database-description.md#status-statusid): “the unique identification number identifying status”

Instances: rows of [`status`](../tables/status.md), named by `status`; its other columns are on the table page.

## Columns

- [`status.status`](../tables/status.md) (label): full name of the status. Reached from `results` via `statusid` ([mappings/results-statusid-to-status](../mappings/results-statusid-to-status.md), accepted).
- [`results.statusid`](../tables/results.md) (reference): status of the race result. Refers to `status` through [mappings/results-statusid-to-status](../mappings/results-statusid-to-status.md) (accepted).

## Relationships of its table

- [results.statusid → status.statusid](../mappings/results-statusid-to-status.md) (accepted)
