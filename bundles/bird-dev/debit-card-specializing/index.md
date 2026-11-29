---
okf_version: '0.3'
title: bird-dev debit_card_specializing
description: Knowledge bundle for writing SQL against the SQLite database debit_card_specializing (bird-dev), built automatically from its schema, data and documentation.
license: CC-BY-SA-4.0
---

# debit_card_specializing

Automatically built bundle for `debit_card_specializing` (bird-dev). SQL dialect: SQLite. Model proposals are published as candidates with their status; there was no independent human review. The same records are an RDF graph (`graph/context.ttl`, written once the bundle is validated) and, as a conceptual model in RDF/OWL terms, with a class per table and a property per relationship and column ([graph/conceptual-model.ttl](graph/conceptual-model.ttl)).

## Tables

| Table | Rows | One row is |
|---|---|---|
| [`customers`](tables/customers.md) | 32461 | A single row represents one customer identified by a unique CustomerID. (candidate) |
| [`gasstations`](tables/gasstations.md) | 5716 | Each row represents a single gas station identified by a unique GasStationID. (candidate) |
| [`products`](tables/products.md) | 591 | A single row represents one product identified by a unique ProductID and described by a text Description. (candidate) |
| [`transactions_1k`](tables/transactions-1k.md) | 1000 | A single row records one transaction at a gas station, identified by a unique transaction ID, with the date and time, the customer, card, gas station, product, amount, and price. (candidate) |
| [`yearmonth`](tables/yearmonth.md) | 383282 | A row represents the consumption value recorded for a specific customer in a specific year-month period. (candidate) |

## Mappings

Relationships between tables: which column refers to which.

- [transactions_1k.CustomerID → customers.CustomerID](mappings/transactions-1k-customerid-to-customers.md) (candidate, data-proposal)
- [transactions_1k.GasStationID → gasstations.GasStationID](mappings/transactions-1k-gasstationid-to-gasstations.md) (candidate, data-proposal)
- [transactions_1k.ProductID → products.ProductID](mappings/transactions-1k-productid-to-products.md) (candidate, data-proposal)
- [yearmonth.CustomerID → customers.CustomerID](mappings/yearmonth-customerid-to-customers.md) (accepted, declared)

## Concepts

- [customer](concepts/customer.md) (candidate): A customer identified by a unique CustomerID, with segment and currency properties, referenced by transactions and yearmonth records.
- [gas station](concepts/gas-station.md) (candidate): A gas station identified by a unique GasStationID, with chain, country, and segment properties, referenced by transactions.
- [gas station transaction](concepts/gas-station-transaction.md) (candidate): A gas station transaction is a purchase of a product at a gas station by a customer using a card, recorded with an amount and price at a date and time.
- [monthly consumption record](concepts/monthly-consumption-record.md) (candidate): A monthly consumption record is the consumption value recorded for a customer in a specific year-month period.
- [product](concepts/product.md) (candidate): A product identified by a unique ProductID and described by a text Description, referenced by transactions.

## Rules

Documented calculations, categories and thresholds.

- [total price](rules/total-price.md) (candidate): total price = Amount x Price

## References

- [Database description files](references/database-description.md): The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
- [Declared SQLite schema](references/database-schema.md): The CREATE statements of the database as stored in its SQLite catalog, one passage per table.
- [Database snapshot](references/database-snapshot.md): Read-only SQLite file debit_card_specializing.sqlite as inspected by this build.

## Policies

A lookup policy is a measurable test of whether a column pair works as a lookup: each referring row finds exactly one row of the referenced table. A relationship page states for each policy whether its measured counts pass it. Passing means the counts fit; it does not show that the relationship is meant.

- [Pipeline optional lookup policy](policies/pipeline-optional-lookup-v1.md): passing means that a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
- [Pipeline required lookup policy](policies/pipeline-required-lookup-v1.md): passing means that every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.

