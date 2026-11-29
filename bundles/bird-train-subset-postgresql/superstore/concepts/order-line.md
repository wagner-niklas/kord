---
type: concept
title: order line
description: An order line is a line item of an order placed by a customer in a specific region, specifying the product, quantities, sales, discount, and profit for that item.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/superstore/
'@id': concepts/order-line
'@type': Concept
isPartOf: ./
page: concepts/order-line.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/central-superstore, tables/east-superstore, tables/south-superstore, tables/west-superstore]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/order-line#definition
  '@type': Claim
  statement: An order line is a line item of an order placed by a customer in a specific region, specifying the product, quantities, sales, discount, and profit for that item.
  about: concepts/order-line
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown, rationale: 'Critic: The rowMeaning and definition state that a row represents an order line ''placed by a customer in the Central region'', but the declared schema for central_superstore does not include a Customer Name or any column that records the customer''s identity beyond Customer ID, and the passage does not mention ''Central region'' or ''customer'' in the row meaning. The concept is attached to a table that has no column for customer name, so the claim that a row represents an order placed by a customer is not supported by the schema.'}
---

# order line

An order line is a line item of an order placed by a customer in a specific region, specifying the product, quantities, sales, discount, and profit for that item.

Note: Critic: The rowMeaning and definition state that a row represents an order line 'placed by a customer in the Central region', but the declared schema for central_superstore does not include a Customer Name or any column that records the customer's identity beyond Customer ID, and the passage does not mention 'Central region' or 'customer' in the row meaning. The concept is attached to a table that has no column for customer name, so the claim that a row represents an order placed by a customer is not supported by the schema.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`central_superstore`](../tables/central-superstore.md), [`east_superstore`](../tables/east-superstore.md), [`south_superstore`](../tables/south-superstore.md), [`west_superstore`](../tables/west-superstore.md), which have the same columns; a question about all of them reads each table.

## Rules computed per order line

- [original price from sales and discount](../rules/original-price-from-sales-and-discount.md) (candidate): original price = sales / (1- discount)
- [total cost of products](../rules/total-cost-of-products.md) (candidate): total cost of products =  sales / (1- discount) * quantity - profit
- [negative profit deficiency](../rules/negative-profit-deficiency.md) (candidate): if the value is negative

## Relationships of its tables

- [central_superstore (Customer ID, region) → people (Customer ID, region)](../mappings/central-superstore-customer-id-region-to-people.md) (accepted)
- [central_superstore (Product ID, region) → product (Product ID, region)](../mappings/central-superstore-product-id-region-to-product.md) (accepted)
- [east_superstore (Customer ID, region) → people (Customer ID, region)](../mappings/east-superstore-customer-id-region-to-people.md) (accepted)
- [east_superstore (Product ID, region) → product (Product ID, region)](../mappings/east-superstore-product-id-region-to-product.md) (accepted)
- [south_superstore (Customer ID, region) → people (Customer ID, region)](../mappings/south-superstore-customer-id-region-to-people.md) (accepted)
- [south_superstore (Product ID, region) → product (Product ID, region)](../mappings/south-superstore-product-id-region-to-product.md) (accepted)
- [west_superstore (Customer ID, region) → people (Customer ID, region)](../mappings/west-superstore-customer-id-region-to-people.md) (accepted)
- [west_superstore (Product ID, region) → product (Product ID, region)](../mappings/west-superstore-product-id-region-to-product.md) (accepted)

## Code lists of its columns

- [`central_superstore.Ship Mode`](../values/central-superstore-col-ship-mode.md)
- [`east_superstore.Ship Mode`](../values/east-superstore-col-ship-mode.md)
- [`south_superstore.Ship Mode`](../values/south-superstore-col-ship-mode.md)
- [`west_superstore.Ship Mode`](../values/west-superstore-col-ship-mode.md)

## Open questions about its tables

- Which unit does the `sales` column use in each of the four superstore tables? ([table page](../tables/central-superstore.md))
- Which unit does the `profit` column use in each of the four superstore tables? ([table page](../tables/central-superstore.md))
- What does the numeric value in the `discount` column represent in each of the four superstore tables: a percentage (e.g., 0.2 = 20%) or a fraction (e.g., 0.2 = 0.2%)? ([table page](../tables/central-superstore.md))
- What does the integer in the `quantity` column count in each of the four superstore tables: individual units, packages, or another unit? ([table page](../tables/central-superstore.md))
- Which of `Order Date` and `Ship Date` is the business date to use for reporting in each of the four superstore tables? ([table page](../tables/central-superstore.md))
