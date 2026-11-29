---
type: concept
title: product
description: A product offered for sale, identified by a unique product code.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/car-retails/
'@id': concepts/product
'@type': Concept
isPartOf: ./
page: concepts/product.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/products]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/products#col-productname
  scopeTable: tables/products
  role: label
  description: name of the product as displayed in the catalog
  label: products.productname
- '@type': Mapping
  mapsColumn: tables/orderdetails#col-productcode
  scopeTable: tables/orderdetails
  role: reference
  description: product being ordered in the line item
  label: orderdetails.productcode
claim:
- '@id': concepts/product#definition
  '@type': Claim
  statement: A product offered for sale, identified by a unique product code.
  about: concepts/product
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#products-productcode]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: unique product code
  assessment: {'@type': Assessment, supportState: supported}
---

# product

A product offered for sale, identified by a unique product code.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#products-productcode`](../references/database-description.md#products-productcode): “unique product code”

Instances: rows of [`products`](../tables/products.md), named by `productname`; its other columns are on the table page.

## Columns

- [`products.productname`](../tables/products.md) (label): name of the product as displayed in the catalog. Reached from `orderdetails` via `productcode` ([mappings/orderdetails-productcode-to-products](../mappings/orderdetails-productcode-to-products.md), accepted).
- [`orderdetails.productcode`](../tables/orderdetails.md) (reference): product being ordered in the line item. Refers to `products` through [mappings/orderdetails-productcode-to-products](../mappings/orderdetails-productcode-to-products.md) (accepted).

## Rules computed per product

- [expected profits](../rules/expected-profits.md) (candidate): msrp - buyPrice

## Relationships of its table

- [orderdetails.productcode → products.productcode](../mappings/orderdetails-productcode-to-products.md) (accepted)
- [products.productline → productlines.productline](../mappings/products-productline-to-productlines.md) (accepted)

## Open questions about its table

- What does `products.productscale` represent? Are the values like '1:18' ratios, size categories, or something else? ([table page](../tables/products.md))
