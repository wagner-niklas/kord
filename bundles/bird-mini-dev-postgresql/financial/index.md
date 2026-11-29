---
okf_version: '0.3'
title: bird-mini-dev-postgresql financial
description: Knowledge bundle for writing SQL against the PostgreSQL database financial (bird-mini-dev-postgresql), built automatically from its schema, data and documentation.
license: CC-BY-SA-4.0
---

# financial

Automatically built bundle for `financial` (bird-mini-dev-postgresql). SQL dialect: PostgreSQL. Model proposals are published as candidates with their status; there was no independent human review. The same records are an RDF graph (`graph/context.ttl`, written once the bundle is validated) and, as a conceptual model in RDF/OWL terms, with a class per table and a property per relationship and column ([graph/conceptual-model.ttl](graph/conceptual-model.ttl)).

## Tables

| Table | Rows | One row is |
|---|---|---|
| [`account`](tables/account.md) | 4500 | A row represents one bank account, identified by its account_id, with its associated district, issuance frequency, and creation date. (candidate) |
| [`card`](tables/card.md) | 892 | A single row represents one credit card issued to a client's disposition. (candidate) |
| [`client`](tables/client.md) | 5369 | A single row represents one client of the financial institution, identified by a unique client_id and characterized by gender, birth date, and the district where the client is located. (candidate) |
| [`disp`](tables/disp.md) | 5369 | A row represents a disposition, i.e., a relationship between a client and an account, indicating the client's role (owner or disponent) for that account. (candidate) |
| [`district`](tables/district.md) | 77 | Each row represents one district, identified by district_id, with its name, region, and various demographic and socioeconomic statistics. (candidate) |
| [`loan`](tables/loan.md) | 682 | Each row represents a single loan granted to an account, identified by loan_id and linked to account_id. (candidate) |
| [`order`](tables/order.md) | 6471 | A single row represents one payment order issued from an account to a recipient at another bank. (candidate) |
| [`trans`](tables/trans.md) | 1056320 | A single row represents one transaction on a bank account, recording the date, type, operation, amount, balance, and optionally the partner bank and account. (candidate) |

## Mappings

Relationships between tables: which column refers to which.

- [account.district_id → district.district_id](mappings/account-district-id-to-district.md) (accepted, declared)
- [card.disp_id → disp.disp_id](mappings/card-disp-id-to-disp.md) (accepted, declared)
- [client.district_id → district.district_id](mappings/client-district-id-to-district.md) (accepted, declared)
- [disp.account_id → account.account_id](mappings/disp-account-id-to-account.md) (accepted, declared)
- [disp.client_id → client.client_id](mappings/disp-client-id-to-client.md) (accepted, declared)
- [loan.account_id → account.account_id](mappings/loan-account-id-to-account.md) (accepted, declared)
- [order.account_id → account.account_id](mappings/order-account-id-to-account.md) (accepted, declared)
- [trans.account_id → account.account_id](mappings/trans-account-id-to-account.md) (accepted, declared)

## Concepts

- [account](concepts/account.md) (candidate): A bank account identified by account_id, with its associated district, issuance frequency, and creation date.
- [client](concepts/client.md) (candidate): A client of the financial institution, identified by client_id, with gender, birth date, and district.
- [credit card](concepts/credit-card.md) (candidate): A credit card is a card issued to a client's disposition, identified by card_id and linked to disp_id, with a type and an issue date.
- [disposition](concepts/disposition.md) (candidate): A relationship between a client and an account, indicating the client's role (owner or disponent) for that account.
- [district](concepts/district.md) (candidate): A district identified by district_id, with its name, region, and various demographic and socioeconomic statistics.
- [loan](concepts/loan.md) (candidate): A loan is a loan granted to an account, identified by loan_id and linked to account_id, with a date, amount, duration, payments, and status.
- [payment order](concepts/payment-order.md) (candidate): A payment order is an order issued from an account to a recipient at another bank, identified by order_id and linked to account_id, with a bank_to, account_to, amount, and k_symbol.
- [transaction](concepts/transaction.md) (candidate): A transaction is a transaction on a bank account, identified by trans_id and linked to account_id, recording the date, type, operation, amount, balance, and optionally the partner bank and account.

## Values

Documented codes of a column and their meaning.

- [`account.frequency`](values/account-col-frequency.md): `POPLATEK MESICNE`, `POPLATEK TYDNE`, `POPLATEK PO OBRATU`
- [`card.type`](values/card-col-type.md): `junior`, `classic`, `gold`
- [`client.gender`](values/client-col-gender.md): `F`, `M`
- [`disp.type`](values/disp-col-type.md): `OWNER`, `USER`, `DISPONENT`
- [`loan.status`](values/loan-col-status.md): `A`, `B`, `C`, `D`
- [`order.k_symbol`](values/order-col-k-symbol.md): `POJISTNE`, `SIPO`, `LEASING`, `UVER`
- [`trans.k_symbol`](values/trans-col-k-symbol.md): `POJISTNE`, `SLUZBY`, `UROK`, `SANKC. UROK`, `SIPO`, `DUCHOD`, `UVER`
- [`trans.operation`](values/trans-col-operation.md): `VYBER KARTOU`, `VKLAD`, `PREVOD Z UCTU`, `VYBER`, `PREVOD NA UCET`
- [`trans.type`](values/trans-col-type.md): `PRIJEM`, `VYDAJ`

## References

- [Database description files](references/database-description.md): The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
- [Declared PostgreSQL schema](references/database-schema.md): The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
- [Database snapshot](references/database-snapshot.md): Read-only PostgreSQL database public as inspected by this build.
- [Original SQLite schema](references/original-schema.md): The CREATE TABLE statements of the database's original SQLite file financial.sqlite, from which the PostgreSQL database was made, one passage per table; it declares foreign keys that the PostgreSQL catalog leaves out.

## Policies

A lookup policy is a measurable test of whether a column pair works as a lookup: each referring row finds exactly one row of the referenced table. A relationship page states for each policy whether its measured counts pass it. Passing means the counts fit; it does not show that the relationship is meant.

- [Pipeline optional lookup policy](policies/pipeline-optional-lookup-v1.md): passing means that a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
- [Pipeline required lookup policy](policies/pipeline-required-lookup-v1.md): passing means that every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.

