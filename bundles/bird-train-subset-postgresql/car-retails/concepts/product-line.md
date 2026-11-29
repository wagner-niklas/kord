---
type: concept
title: product line
description: A product line category, identified by its unique product line name.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/car-retails/
'@id': concepts/product-line
'@type': Concept
isPartOf: ./
page: concepts/product-line.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/productlines]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/products#col-productline
  scopeTable: tables/products
  role: reference
  description: product line to which the product belongs
  label: products.productline
claim:
- '@id': concepts/product-line#definition
  '@type': Claim
  statement: A product line category, identified by its unique product line name.
  about: concepts/product-line
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#productlines-productline]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: unique product line name
  assessment: {'@type': Assessment, supportState: supported}
---

# product line

A product line category, identified by its unique product line name.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#productlines-productline`](../references/database-description.md#productlines-productline): “unique product line name”

Instances: rows of [`productlines`](../tables/productlines.md); its other columns are on the table page.

## Columns

- [`products.productline`](../tables/products.md) (reference): product line to which the product belongs. Refers to `productlines` through [mappings/products-productline-to-productlines](../mappings/products-productline-to-productlines.md) (accepted).

## Relationships of its table

- [products.productline → productlines.productline](../mappings/products-productline-to-productlines.md) (accepted)
