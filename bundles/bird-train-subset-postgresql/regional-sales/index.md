---
okf_version: '0.3'
title: bird-train-subset-postgresql regional_sales
description: Knowledge bundle for writing SQL against the PostgreSQL database regional_sales (bird-train-subset-postgresql), built automatically from its schema, data and documentation.
license: CC-BY-SA-4.0
---

# regional_sales

Automatically built bundle for `regional_sales` (bird-train-subset-postgresql). SQL dialect: PostgreSQL. Model proposals are published as candidates with their status; there was no independent human review. The same records are an RDF graph (`graph/context.ttl`, written once the bundle is validated) and, as a conceptual model in RDF/OWL terms, with a class per table and a property per relationship and column ([graph/conceptual-model.ttl](graph/conceptual-model.ttl)).

## Tables

| Table | Rows | One row is |
|---|---|---|
| [`customers`](tables/customers.md) | 50 | A single row represents one customer, identified by a unique customer ID and the customer's name. (candidate) |
| [`products`](tables/products.md) | 47 | A single row represents one product with a unique identifier and a name. (candidate) |
| [`regions`](tables/regions.md) | 48 | A row represents a single U.S. state, identified by its two-letter state code, with its full name and the region it belongs to. (candidate) |
| [`sales orders`](tables/sales-orders.md) | 7991 | Each row represents a single sales order for a product, including the order number, sales channel, warehouse, dates, currency, and references to the sales team, customer, store, and product, along with quantity, discount, unit price, and unit cost. (candidate) |
| [`sales team`](tables/sales-team.md) | 28 | A row represents a sales team identified by a unique ID, with a team name and the region where the team operates. (candidate) |
| [`store locations`](tables/store-locations.md) | 367 | Each row represents a store location, identified by a unique StoreID, with its geographic, demographic, and administrative attributes. (candidate) |

## Mappings

Relationships between tables: which column refers to which.

- [sales orders._customerid → customers.customerid](mappings/sales-orders-customerid-to-customers.md) (accepted, declared)
- [sales orders._productid → products.productid](mappings/sales-orders-productid-to-products.md) (accepted, declared)
- [sales orders._salesteamid → sales team.salesteamid](mappings/sales-orders-salesteamid-to-sales-team.md) (accepted, declared)
- [sales orders._storeid → store locations.storeid](mappings/sales-orders-storeid-to-store-locations.md) (accepted, declared)
- [store locations.statecode → regions.statecode](mappings/store-locations-statecode-to-regions.md) (accepted, declared)

## Concepts

- [customer](concepts/customer.md) (candidate): A customer is identified by a unique customer ID and has a name.
- [product](concepts/product.md) (candidate): A product is identified by a unique product ID and has a name.
- [sales order](concepts/sales-order.md) (candidate): A sales order is a request to sell a product to a customer, recording the order number, dates, channel, warehouse, currency, references to sales team, customer, store, and product, and the quantity, discount, unit price, and unit cost.
- [sales team](concepts/sales-team.md) (candidate): A sales team is identified by a unique sales team ID and has a name and a region.
- [state](concepts/state.md) (candidate): A state is identified by a two-letter state code and has a full name and a region.
- [store location](concepts/store-location.md) (candidate): A store location is identified by a unique store ID and has geographic, demographic, and administrative attributes.

## Values

Documented codes of a column and their meaning.

- [`sales orders.currencycode`](values/sales-orders-col-currencycode.md): `USD`
- [`sales orders.Discount Applied`](values/sales-orders-col-discount-applied.md): `0.2`
- [`sales orders.Sales Channel`](values/sales-orders-col-sales-channel.md): `In-Store`, `Online`, `Distributor`, `Wholesale`
- [`store locations.type`](values/store-locations-col-type.md): `City`, `Town`, `CDP`, `Unified Government`, `Consolidated Government`, `Other`, `Township`, `Urban County `, `Borough`, `Metropolitan Government`

## Rules

Documented calculations, categories and thresholds.

- [net profit](rules/net-profit.md) (candidate): net profit = Unit Price - Unit Cost
- [Order quantity range 1-8](rules/order-quantity-range-1-8.md) (candidate): 1 - 8
- [ProcuredDate year interpretation](rules/procureddate-year-interpretation.md) (candidate): 17--> 2017

## References

- [Database description files](references/database-description.md): The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
- [Declared PostgreSQL schema](references/database-schema.md): The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
- [Database snapshot](references/database-snapshot.md): Read-only PostgreSQL database regional_sales as inspected by this build.
- [Original SQLite schema](references/original-schema.md): The CREATE TABLE statements of the database's original SQLite file regional_sales.sqlite, from which the PostgreSQL database was made, one passage per table; it declares foreign keys that the PostgreSQL catalog leaves out.

## Policies

A lookup policy is a measurable test of whether a column pair works as a lookup: each referring row finds exactly one row of the referenced table. A relationship page states for each policy whether its measured counts pass it. Passing means the counts fit; it does not show that the relationship is meant.

- [Pipeline optional lookup policy](policies/pipeline-optional-lookup-v1.md): passing means that a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
- [Pipeline required lookup policy](policies/pipeline-required-lookup-v1.md): passing means that every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.

