---
okf_version: '0.3'
title: bird-train-subset-postgresql car_retails
description: Knowledge bundle for writing SQL against the PostgreSQL database car_retails (bird-train-subset-postgresql), built automatically from its schema, data and documentation.
license: CC-BY-SA-4.0
---

# car_retails

Automatically built bundle for `car_retails` (bird-train-subset-postgresql). SQL dialect: PostgreSQL. Model proposals are published as candidates with their status; there was no independent human review. The same records are an RDF graph (`graph/context.ttl`, written once the bundle is validated) and, as a conceptual model in RDF/OWL terms, with a class per table and a property per relationship and column ([graph/conceptual-model.ttl](graph/conceptual-model.ttl)).

## Tables

| Table | Rows | One row is |
|---|---|---|
| [`customers`](tables/customers.md) | 122 | A single row represents one customer of the car retail business, identified by a unique customer number and including contact, address, sales representative, and credit limit information. (candidate) |
| [`employees`](tables/employees.md) | 23 | A single row represents one employee of the car retail company, identified by a unique employee number. (candidate) |
| [`offices`](tables/offices.md) | 7 | A single row represents one office location of the car retail company, identified by a unique office code. (candidate) |
| [`orderdetails`](tables/orderdetails.md) | 2996 | A single row represents one product line item within a customer order, specifying the product, quantity ordered, unit price, and line number. (candidate) |
| [`orders`](tables/orders.md) | 326 | A single row represents one customer order, identified by a unique order number. (candidate) |
| [`payments`](tables/payments.md) | 273 | A single row records one payment made by a customer, identified by the customer number and a check number. (candidate) |
| [`productlines`](tables/productlines.md) | 7 | A single row represents one product line category, identified by its unique product line name. (candidate) |
| [`products`](tables/products.md) | 110 | A single row represents one product offered for sale, identified by a unique product code. (candidate) |

## Mappings

Relationships between tables: which column refers to which.

- [customers.salesrepemployeenumber → employees.employeenumber](mappings/customers-salesrepemployeenumber-to-employees.md) (accepted, declared)
- [employees.officecode → offices.officecode](mappings/employees-officecode-to-offices.md) (accepted, declared)
- [employees.reportsto → employees.employeenumber](mappings/employees-reportsto-to-employees.md) (accepted, declared)
- [orderdetails.ordernumber → orders.ordernumber](mappings/orderdetails-ordernumber-to-orders.md) (accepted, declared)
- [orderdetails.productcode → products.productcode](mappings/orderdetails-productcode-to-products.md) (accepted, declared)
- [orders.customernumber → customers.customernumber](mappings/orders-customernumber-to-customers.md) (accepted, declared)
- [payments.customernumber → customers.customernumber](mappings/payments-customernumber-to-customers.md) (accepted, declared)
- [products.productline → productlines.productline](mappings/products-productline-to-productlines.md) (accepted, declared)

## Concepts

- [customer](concepts/customer.md) (candidate): A customer of the car retail business, identified by a unique customer number.
- [employee](concepts/employee.md) (candidate): An employee of the car retail company, identified by a unique employee number.
- [office](concepts/office.md) (candidate): An office location of the car retail company, identified by a unique office code.
- [order](concepts/order.md) (candidate): A customer order, identified by a unique order number.
- [order line item](concepts/order-line-item.md) (candidate): An order line item is a product with a quantity and unit price that is part of a customer order.
- [payment](concepts/payment.md) (candidate): A payment is an amount that a customer paid on a date, identified by a check number.
- [product](concepts/product.md) (candidate): A product offered for sale, identified by a unique product code.
- [product line](concepts/product-line.md) (candidate): A product line category, identified by its unique product line name.

## Rules

Documented calculations, categories and thresholds.

- [expected profits](rules/expected-profits.md) (candidate): msrp - buyPrice
- [total price](rules/total-price.md) (candidate): total price = quantityOrdered x priceEach

## References

- [Database description files](references/database-description.md): The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
- [Declared PostgreSQL schema](references/database-schema.md): The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
- [Database snapshot](references/database-snapshot.md): Read-only PostgreSQL database car_retails as inspected by this build.
- [Original SQLite schema](references/original-schema.md): The CREATE TABLE statements of the database's original SQLite file car_retails.sqlite, from which the PostgreSQL database was made, one passage per table; it declares foreign keys that the PostgreSQL catalog leaves out.

## Policies

A lookup policy is a measurable test of whether a column pair works as a lookup: each referring row finds exactly one row of the referenced table. A relationship page states for each policy whether its measured counts pass it. Passing means the counts fit; it does not show that the relationship is meant.

- [Pipeline optional lookup policy](policies/pipeline-optional-lookup-v1.md): passing means that a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
- [Pipeline required lookup policy](policies/pipeline-required-lookup-v1.md): passing means that every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.

