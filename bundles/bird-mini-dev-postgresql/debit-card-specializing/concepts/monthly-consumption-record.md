---
type: concept
title: monthly consumption record
description: A monthly consumption record is the consumption value recorded for one customer in one year-month period.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/debit-card-specializing/
'@id': concepts/monthly-consumption-record
'@type': Concept
isPartOf: ./
page: concepts/monthly-consumption-record.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/yearmonth]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/monthly-consumption-record#definition
  '@type': Claim
  statement: A monthly consumption record is the consumption value recorded for one customer in one year-month period.
  about: concepts/monthly-consumption-record
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# monthly consumption record

A monthly consumption record is the consumption value recorded for one customer in one year-month period.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`yearmonth`](../tables/yearmonth.md); its other columns are on the table page.

## Relationships of its table

- [yearmonth.customerid → customers.customerid](../mappings/yearmonth-customerid-to-customers.md) (accepted)

## Open questions about its table

- Which unit does `yearmonth.consumption` use? ([table page](../tables/yearmonth.md))
