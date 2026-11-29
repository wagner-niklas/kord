---
type: concept
title: disposition
description: A relationship between a client and an account, indicating the client's role (owner or disponent) for that account.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/financial/
'@id': concepts/disposition
'@type': Concept
isPartOf: ./
page: concepts/disposition.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/disp]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/card#col-disp-id
  scopeTable: tables/card
  role: reference
  description: disposition to which the credit card is issued
  label: card.disp_id
claim:
- '@id': concepts/disposition#definition
  '@type': Claim
  statement: A relationship between a client and an account, indicating the client's role (owner or disponent) for that account.
  about: concepts/disposition
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#disp-disp-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: unique number of identifying this row of record
  assessment: {'@type': Assessment, supportState: supported}
---

# disposition

A relationship between a client and an account, indicating the client's role (owner or disponent) for that account.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#disp-disp-id`](../references/database-description.md#disp-disp-id): “unique number of identifying this row of record”

Instances: rows of [`disp`](../tables/disp.md); its other columns are on the table page.

## Columns

- [`card.disp_id`](../tables/card.md) (reference): disposition to which the credit card is issued. Refers to `disp` through [mappings/card-disp-id-to-disp](../mappings/card-disp-id-to-disp.md) (accepted).

## Relationships of its table

- [card.disp_id → disp.disp_id](../mappings/card-disp-id-to-disp.md) (accepted)
- [disp.account_id → account.account_id](../mappings/disp-account-id-to-account.md) (accepted)
- [disp.client_id → client.client_id](../mappings/disp-client-id-to-client.md) (accepted)

## Code lists of its columns

- [`disp.type`](../values/disp-col-type.md)
