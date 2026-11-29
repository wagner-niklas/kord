---
type: concept
title: gas station
description: A gas station is identified by a unique GasStationID and is located in a country, belongs to a chain, and has a market segment.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/debit-card-specializing/
'@id': concepts/gas-station
'@type': Concept
isPartOf: ./
page: concepts/gas-station.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/gasstations]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/transactions-1k#col-gasstationid
  scopeTable: tables/transactions-1k
  role: reference
  description: gas station where the transaction took place
  label: transactions_1k.gasstationid
claim:
- '@id': concepts/gas-station#definition
  '@type': Claim
  statement: A gas station is identified by a unique GasStationID and is located in a country, belongs to a chain, and has a market segment.
  about: concepts/gas-station
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# gas station

A gas station is identified by a unique GasStationID and is located in a country, belongs to a chain, and has a market segment.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`gasstations`](../tables/gasstations.md); its other columns are on the table page.

## Columns

- [`transactions_1k.gasstationid`](../tables/transactions-1k.md) (reference): gas station where the transaction took place. Refers to `gasstations` through [mappings/transactions-1k-gasstationid-to-gasstations](../mappings/transactions-1k-gasstationid-to-gasstations.md) (candidate).

## Relationships of its table

- [transactions_1k.gasstationid → gasstations.gasstationid](../mappings/transactions-1k-gasstationid-to-gasstations.md) (candidate)

## Open questions about its table

- What do the codes 'CZE' and 'SVK' in `gasstations.country` stand for? ([table page](../tables/gasstations.md))
