---
type: concept
title: product
description: A product available in a specific region, identified by the combination of Product ID and Region, with name, category, and sub-category.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/superstore/
'@id': concepts/product
'@type': Concept
isPartOf: ./
page: concepts/product.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/product]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/product#col-product-name
  scopeTable: tables/product
  role: label
  description: the name of the product
  label: product.Product Name
- '@type': Mapping
  mapsColumn: tables/central-superstore#col-product-id
  scopeTable: tables/central-superstore
  role: reference
  description: product sold in the order line item
  label: central_superstore.Product ID
- '@type': Mapping
  mapsColumn: tables/east-superstore#col-product-id
  scopeTable: tables/east-superstore
  role: reference
  description: product sold in the order line item
  label: east_superstore.Product ID
- '@type': Mapping
  mapsColumn: tables/south-superstore#col-product-id
  scopeTable: tables/south-superstore
  role: reference
  description: product sold in the order line item
  label: south_superstore.Product ID
- '@type': Mapping
  mapsColumn: tables/west-superstore#col-product-id
  scopeTable: tables/west-superstore
  role: reference
  description: product sold in the order line item
  label: west_superstore.Product ID
claim:
- '@id': concepts/product#definition
  '@type': Claim
  statement: A product available in a specific region, identified by the combination of Product ID and Region, with name, category, and sub-category.
  about: concepts/product
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#product-product-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the id of products
  assessment: {'@type': Assessment, supportState: supported}
---

# product

A product available in a specific region, identified by the combination of Product ID and Region, with name, category, and sub-category.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#product-product-id`](../references/database-description.md#product-product-id): “the id of products”

Instances: rows of [`product`](../tables/product.md), named by `Product Name`; its other columns are on the table page.

## Columns

- [`product.Product Name`](../tables/product.md) (label): the name of the product. Reached from `central_superstore` via `Product ID`, `region` ([mappings/central-superstore-product-id-region-to-product](../mappings/central-superstore-product-id-region-to-product.md), accepted); `east_superstore` via `Product ID`, `region` ([mappings/east-superstore-product-id-region-to-product](../mappings/east-superstore-product-id-region-to-product.md), accepted); `south_superstore` via `Product ID`, `region` ([mappings/south-superstore-product-id-region-to-product](../mappings/south-superstore-product-id-region-to-product.md), accepted); `west_superstore` via `Product ID`, `region` ([mappings/west-superstore-product-id-region-to-product](../mappings/west-superstore-product-id-region-to-product.md), accepted).
- [`central_superstore.Product ID`](../tables/central-superstore.md) (reference): product sold in the order line item. Refers to `product` through [mappings/central-superstore-product-id-region-to-product](../mappings/central-superstore-product-id-region-to-product.md) (accepted).
- [`east_superstore.Product ID`](../tables/east-superstore.md) (reference): product sold in the order line item. Refers to `product` through [mappings/east-superstore-product-id-region-to-product](../mappings/east-superstore-product-id-region-to-product.md) (accepted).
- [`south_superstore.Product ID`](../tables/south-superstore.md) (reference): product sold in the order line item. Refers to `product` through [mappings/south-superstore-product-id-region-to-product](../mappings/south-superstore-product-id-region-to-product.md) (accepted).
- [`west_superstore.Product ID`](../tables/west-superstore.md) (reference): product sold in the order line item. Refers to `product` through [mappings/west-superstore-product-id-region-to-product](../mappings/west-superstore-product-id-region-to-product.md) (accepted).

## Relationships of its table

- [central_superstore (Product ID, region) → product (Product ID, region)](../mappings/central-superstore-product-id-region-to-product.md) (accepted)
- [east_superstore (Product ID, region) → product (Product ID, region)](../mappings/east-superstore-product-id-region-to-product.md) (accepted)
- [south_superstore (Product ID, region) → product (Product ID, region)](../mappings/south-superstore-product-id-region-to-product.md) (accepted)
- [west_superstore (Product ID, region) → product (Product ID, region)](../mappings/west-superstore-product-id-region-to-product.md) (accepted)

## Code lists of its columns

- [`product.category`](../values/product-col-category.md)
- [`product.region`](../values/product-col-region.md)
- [`product.Sub-Category`](../values/product-col-sub-category.md)
