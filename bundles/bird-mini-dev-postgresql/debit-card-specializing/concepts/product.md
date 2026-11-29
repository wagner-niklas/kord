---
type: concept
title: product
description: A product is identified by a unique ProductID and has a text description.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/debit-card-specializing/
'@id': concepts/product
'@type': Concept
isPartOf: ./
page: concepts/product.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/products]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/transactions-1k#col-productid
  scopeTable: tables/transactions-1k
  role: reference
  description: product purchased in the transaction
  label: transactions_1k.productid
claim:
- '@id': concepts/product#definition
  '@type': Claim
  statement: A product is identified by a unique ProductID and has a text description.
  about: concepts/product
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# product

A product is identified by a unique ProductID and has a text description.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`products`](../tables/products.md); its other columns are on the table page.

## Columns

- [`transactions_1k.productid`](../tables/transactions-1k.md) (reference): product purchased in the transaction. Refers to `products` through [mappings/transactions-1k-productid-to-products](../mappings/transactions-1k-productid-to-products.md) (candidate).

## Relationships of its table

- [transactions_1k.productid → products.productid](../mappings/transactions-1k-productid-to-products.md) (candidate)
