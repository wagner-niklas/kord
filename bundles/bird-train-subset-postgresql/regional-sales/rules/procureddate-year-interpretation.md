---
type: rule
title: ProcuredDate year interpretation
description: 17--> 2017
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/regional-sales/
'@id': rules/procureddate-year-interpretation
'@type': Rule
isPartOf: ./
page: rules/procureddate-year-interpretation.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/sales-order
inputGrain: concepts/sales-order
operator: documented-only
usesColumn: [tables/sales-orders#col-procureddate]
executionState: not-supported
lifecycle: candidate
scope: scopes/snapshot-v1
executionLimit: Documented text only; no structured computation
claim:
- '@id': rules/procureddate-year-interpretation#documented
  '@type': Claim
  statement: 'Documented rule: 17--> 2017'
  about: rules/procureddate-year-interpretation
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#sales-orders-procureddate]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'date: month/date/year, 17--> 2017'
  assessment: {'@type': Assessment, supportState: supported}
---

# ProcuredDate year interpretation

Documented rule: 17--> 2017

Operator: `documented-only`. Columns: [`sales orders.procureddate`](../tables/sales-orders.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: not-supported. Documented text only; no structured computation.

Computed per instance of [sales order](../concepts/sales-order.md): one value per `sales orders` row.

Documented in [`references/database-description#sales-orders-procureddate`](../references/database-description.md#sales-orders-procureddate): “date: month/date/year, 17--> 2017”
