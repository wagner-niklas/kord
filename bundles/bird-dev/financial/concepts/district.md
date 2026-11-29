---
type: concept
title: district
description: A district identified by district_id, with name, region, and demographic and economic statistics.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/financial/
'@id': concepts/district
'@type': Concept
isPartOf: ./
page: concepts/district.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/district]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/account#col-district-id
  scopeTable: tables/account
  role: reference
  description: district where the account's branch is located
  label: account.district_id
- '@type': Mapping
  mapsColumn: tables/client#col-district-id
  scopeTable: tables/client
  role: reference
  description: district where the client is located
  label: client.district_id
claim:
- '@id': concepts/district#definition
  '@type': Claim
  statement: A district identified by district_id, with name, region, and demographic and economic statistics.
  about: concepts/district
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# district

A district identified by district_id, with name, region, and demographic and economic statistics.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`district`](../tables/district.md); its other columns are on the table page.

## Columns

- [`account.district_id`](../tables/account.md) (reference): district where the account's branch is located. Refers to `district` through [mappings/account-district-id-to-district](../mappings/account-district-id-to-district.md) (accepted).
- [`client.district_id`](../tables/client.md) (reference): district where the client is located. Refers to `district` through [mappings/client-district-id-to-district](../mappings/client-district-id-to-district.md) (accepted).

## Relationships of its table

- [account.district_id → district.district_id](../mappings/account-district-id-to-district.md) (accepted)
- [client.district_id → district.district_id](../mappings/client-district-id-to-district.md) (accepted)

## Open questions about its table

- Which unit does `district.A10` use? ([table page](../tables/district.md))
- Which units do `district.A12` and `district.A13` use? ([table page](../tables/district.md))
- What do the values of `district.A7` and `district.A8` represent? ([table page](../tables/district.md))
- What do the values of `district.A9` represent? ([table page](../tables/district.md))
