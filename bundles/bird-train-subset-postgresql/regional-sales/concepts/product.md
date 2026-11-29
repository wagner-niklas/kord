---
type: concept
title: product
description: A product is identified by a unique product ID and has a name.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/regional-sales/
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
  mapsColumn: tables/products#col-product-name
  scopeTable: tables/products
  role: label
  description: name of the product
  label: products.Product Name
- '@type': Mapping
  mapsColumn: tables/sales-orders#col-productid
  scopeTable: tables/sales-orders
  role: reference
  description: product ordered in the sales order
  label: sales orders._productid
claim:
- '@id': concepts/product#definition
  '@type': Claim
  statement: A product is identified by a unique product ID and has a name.
  about: concepts/product
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#products-productid]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: unique id number representing each product
  assessment: {'@type': Assessment, supportState: supported}
---

# product

A product is identified by a unique product ID and has a name.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#products-productid`](../references/database-description.md#products-productid): “unique id number representing each product”

Instances: rows of [`products`](../tables/products.md), named by `Product Name`; its other columns are on the table page.

## Columns

- [`products.Product Name`](../tables/products.md) (label): name of the product. Reached from `sales orders` via `_productid` ([mappings/sales-orders-productid-to-products](../mappings/sales-orders-productid-to-products.md), accepted).
- [`sales orders._productid`](../tables/sales-orders.md) (reference): product ordered in the sales order. Refers to `products` through [mappings/sales-orders-productid-to-products](../mappings/sales-orders-productid-to-products.md) (accepted).

## Relationships of its table

- [sales orders._productid → products.productid](../mappings/sales-orders-productid-to-products.md) (accepted)
