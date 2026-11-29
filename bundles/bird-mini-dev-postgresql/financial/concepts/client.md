---
type: concept
title: client
description: A client of the financial institution, identified by client_id, with gender, birth date, and district.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/financial/
'@id': concepts/client
'@type': Concept
isPartOf: ./
page: concepts/client.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/client]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/disp#col-client-id
  scopeTable: tables/disp
  role: reference
  description: client involved in the disposition
  label: disp.client_id
claim:
- '@id': concepts/client#definition
  '@type': Claim
  statement: A client of the financial institution, identified by client_id, with gender, birth date, and district.
  about: concepts/client
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#client-client-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the unique number
  assessment: {'@type': Assessment, supportState: supported}
---

# client

A client of the financial institution, identified by client_id, with gender, birth date, and district.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#client-client-id`](../references/database-description.md#client-client-id): “the unique number”

Instances: rows of [`client`](../tables/client.md); its other columns are on the table page.

## Columns

- [`disp.client_id`](../tables/disp.md) (reference): client involved in the disposition. Refers to `client` through [mappings/disp-client-id-to-client](../mappings/disp-client-id-to-client.md) (accepted).

## Relationships of its table

- [client.district_id → district.district_id](../mappings/client-district-id-to-district.md) (accepted)
- [disp.client_id → client.client_id](../mappings/disp-client-id-to-client.md) (accepted)

## Code lists of its columns

- [`client.gender`](../values/client-col-gender.md)
