---
okf_version: '0.3'
title: bird-train-subset-postgresql superstore
description: Knowledge bundle for writing SQL against the PostgreSQL database superstore (bird-train-subset-postgresql), built automatically from its schema, data and documentation.
license: CC-BY-SA-4.0
---

# superstore

Automatically built bundle for `superstore` (bird-train-subset-postgresql). SQL dialect: PostgreSQL. Model proposals are published as candidates with their status; there was no independent human review. The same records are an RDF graph (`graph/context.ttl`, written once the bundle is validated) and, as a conceptual model in RDF/OWL terms, with a class per table and a property per relationship and column ([graph/conceptual-model.ttl](graph/conceptual-model.ttl)).

## Tables

| Table | Rows | One row is |
|---|---|---|
| [`central_superstore`](tables/central-superstore.md) | 4646 | A single row represents one line item of an order placed by a customer in the Central region, including the product sold, its sales, quantity, discount, and profit. (candidate) |
| [`east_superstore`](tables/east-superstore.md) | 5696 | Each row represents one line item of an order placed by a customer in the East region, specifying the product, quantities, sales, discount, and profit for that item. (candidate) |
| [`people`](tables/people.md) | 2501 | A row represents a person (customer) identified by a customer ID and located in a specific region, with their name, segment, and address details. (candidate) |
| [`product`](tables/product.md) | 5298 | A row represents a product available in a specific region, identified by the combination of Product ID and Region. (candidate) |
| [`south_superstore`](tables/south-superstore.md) | 3240 | Each row represents a line item of an order placed by a customer in the South region, specifying the product, quantity, sales, discount, and profit for that item. (candidate) |
| [`west_superstore`](tables/west-superstore.md) | 6406 | Each row represents a line item of an order placed by a customer in the West region, specifying the product, quantities, sales, discount, and profit for that item. (candidate) |

## Mappings

Relationships between tables: which column refers to which.

- [central_superstore (Customer ID, region) → people (Customer ID, region)](mappings/central-superstore-customer-id-region-to-people.md) (accepted, declared)
- [central_superstore (Product ID, region) → product (Product ID, region)](mappings/central-superstore-product-id-region-to-product.md) (accepted, declared)
- [east_superstore (Customer ID, region) → people (Customer ID, region)](mappings/east-superstore-customer-id-region-to-people.md) (accepted, declared)
- [east_superstore (Product ID, region) → product (Product ID, region)](mappings/east-superstore-product-id-region-to-product.md) (accepted, declared)
- [south_superstore (Customer ID, region) → people (Customer ID, region)](mappings/south-superstore-customer-id-region-to-people.md) (accepted, declared)
- [south_superstore (Product ID, region) → product (Product ID, region)](mappings/south-superstore-product-id-region-to-product.md) (accepted, declared)
- [west_superstore (Customer ID, region) → people (Customer ID, region)](mappings/west-superstore-customer-id-region-to-people.md) (accepted, declared)
- [west_superstore (Product ID, region) → product (Product ID, region)](mappings/west-superstore-product-id-region-to-product.md) (accepted, declared)

## Concepts

- [customer](concepts/customer.md) (candidate): A person who places orders, identified by Customer ID and located in a region, with name, segment, and address details.
- [order line](concepts/order-line.md) (candidate): An order line is a line item of an order placed by a customer in a specific region, specifying the product, quantities, sales, discount, and profit for that item.
- [product](concepts/product.md) (candidate): A product available in a specific region, identified by the combination of Product ID and Region, with name, category, and sub-category.

## Values

Documented codes of a column and their meaning.

- [`central_superstore.Ship Mode`](values/central-superstore-col-ship-mode.md): `First Class`, `Second Class`, `Standard Class`
- [`east_superstore.Ship Mode`](values/east-superstore-col-ship-mode.md): `First Class`, `Second Class`, `Standard Class`
- [`people.region`](values/people-col-region.md): `Central`, `East`, `West`, `South`
- [`people.segment`](values/people-col-segment.md): `Consumer`, `Home Office`, `Corporate`
- [`product.category`](values/product-col-category.md): `Furniture`, `Office Supplies`, `Technology`
- [`product.region`](values/product-col-region.md): `Central`, `East`, `West`, `South`
- [`product.Sub-Category`](values/product-col-sub-category.md): `Bookcases`, `Chairs`, `Furnishings`, `Tables`, `Appliances`, `Art`, `Binders`, `Envelopes`, `Fasteners`, `Labels` and 7 more
- [`south_superstore.Ship Mode`](values/south-superstore-col-ship-mode.md): `First Class`, `Second Class`, `Standard Class`
- [`west_superstore.Ship Mode`](values/west-superstore-col-ship-mode.md): `First Class`, `Second Class`, `Standard Class`

## Rules

Documented calculations, categories and thresholds.

- [negative profit deficiency](rules/negative-profit-deficiency.md) (candidate): if the value is negative
- [original price from sales and discount](rules/original-price-from-sales-and-discount.md) (candidate): original price = sales / (1- discount)
- [total cost of products](rules/total-cost-of-products.md) (candidate): total cost of products =  sales / (1- discount) * quantity - profit

## References

- [Database description files](references/database-description.md): The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
- [Declared PostgreSQL schema](references/database-schema.md): The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
- [Database snapshot](references/database-snapshot.md): Read-only PostgreSQL database superstore as inspected by this build.
- [Original SQLite schema](references/original-schema.md): The CREATE TABLE statements of the database's original SQLite file superstore.sqlite, from which the PostgreSQL database was made, one passage per table; it declares foreign keys that the PostgreSQL catalog leaves out.

## Policies

A lookup policy is a measurable test of whether a column pair works as a lookup: each referring row finds exactly one row of the referenced table. A relationship page states for each policy whether its measured counts pass it. Passing means the counts fit; it does not show that the relationship is meant.

- [Pipeline optional lookup policy](policies/pipeline-optional-lookup-v1.md): passing means that a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
- [Pipeline required lookup policy](policies/pipeline-required-lookup-v1.md): passing means that every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.

