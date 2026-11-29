---
okf_version: '0.3'
title: bird-mini-dev-postgresql debit_card_specializing
description: Knowledge bundle for writing SQL against the PostgreSQL database debit_card_specializing (bird-mini-dev-postgresql), built automatically from its schema, data and documentation.
license: CC-BY-SA-4.0
---

# debit_card_specializing

Automatically built bundle for `debit_card_specializing` (bird-mini-dev-postgresql). SQL dialect: PostgreSQL. Model proposals are published as candidates with their status; there was no independent human review. The same records are an RDF graph (`graph/context.ttl`, written once the bundle is validated) and, as a conceptual model in RDF/OWL terms, with a class per table and a property per relationship and column ([graph/conceptual-model.ttl](graph/conceptual-model.ttl)).

## Tables

| Table | Rows | One row is |
|---|---|---|
| [`customers`](tables/customers.md) | 32461 | A single row represents one customer identified by a unique CustomerID. (candidate) |
| [`gasstations`](tables/gasstations.md) | 5716 | A single row represents one gas station, identified by its unique GasStationID. (candidate) |
| [`products`](tables/products.md) | 591 | A row represents a single product identified by a unique ProductID and described by a text Description. (candidate) |
| [`transactions_1k`](tables/transactions-1k.md) | 1000 | A single row represents one debit card transaction at a gas station, recording the date, time, customer, card, station, product, amount, and total price. (candidate) |
| [`yearmonth`](tables/yearmonth.md) | 383282 | A row represents the consumption value recorded for one customer in one year-month period. (candidate) |

## Mappings

Relationships between tables: which column refers to which.

- [transactions_1k.customerid → customers.customerid](mappings/transactions-1k-customerid-to-customers.md) (candidate, data-proposal)
- [transactions_1k.gasstationid → gasstations.gasstationid](mappings/transactions-1k-gasstationid-to-gasstations.md) (candidate, data-proposal)
- [transactions_1k.productid → products.productid](mappings/transactions-1k-productid-to-products.md) (candidate, data-proposal)
- [yearmonth.customerid → customers.customerid](mappings/yearmonth-customerid-to-customers.md) (accepted, original-schema)

## Concepts

- [customer](concepts/customer.md) (candidate): A customer is identified by a unique CustomerID and is associated with a segment and a currency.
- [debit card transaction](concepts/debit-card-transaction.md) (candidate): A debit card transaction is a purchase at a gas station recorded with its date, time, customer, card, station, product, amount, and total price.
- [gas station](concepts/gas-station.md) (candidate): A gas station is identified by a unique GasStationID and is located in a country, belongs to a chain, and has a market segment.
- [monthly consumption record](concepts/monthly-consumption-record.md) (candidate): A monthly consumption record is the consumption value recorded for one customer in one year-month period.
- [product](concepts/product.md) (candidate): A product is identified by a unique ProductID and has a text description.

## Rules

Documented calculations, categories and thresholds.

- [total price](rules/total-price.md) (candidate): total price = Amount x Price

## References

- [Database description files](references/database-description.md): The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
- [Declared PostgreSQL schema](references/database-schema.md): The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
- [Database snapshot](references/database-snapshot.md): Read-only PostgreSQL database public as inspected by this build.
- [Original SQLite schema](references/original-schema.md): The CREATE TABLE statements of the database's original SQLite file debit_card_specializing.sqlite, from which the PostgreSQL database was made, one passage per table; it declares foreign keys that the PostgreSQL catalog leaves out.

## Policies

A lookup policy is a measurable test of whether a column pair works as a lookup: each referring row finds exactly one row of the referenced table. A relationship page states for each policy whether its measured counts pass it. Passing means the counts fit; it does not show that the relationship is meant.

- [Pipeline optional lookup policy](policies/pipeline-optional-lookup-v1.md): passing means that a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
- [Pipeline required lookup policy](policies/pipeline-required-lookup-v1.md): passing means that every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.

