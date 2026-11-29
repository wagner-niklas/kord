---
type: rule
title: total price
description: total price = Amount x Price
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/debit-card-specializing/
'@id': rules/total-price
'@type': Rule
isPartOf: ./
page: rules/total-price.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/debit-card-transaction
inputGrain: concepts/debit-card-transaction
operator: row-product
usesColumn: [tables/transactions-1k#col-amount, tables/transactions-1k#col-price]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"amount" * "price"'
executionCheck: Computed for 1000 of 1000 rows of `transactions_1k`, from 0 to 1.5213e+06
operand:
- '@id': rules/total-price#operand-1
  '@type': Operand
  position: 1
  role: amount
  usesColumn: tables/transactions-1k#col-amount
- '@id': rules/total-price#operand-2
  '@type': Operand
  position: 2
  role: price
  usesColumn: tables/transactions-1k#col-price
claim:
- '@id': rules/total-price#documented
  '@type': Claim
  statement: 'Documented rule: total price = Amount x Price'
  about: rules/total-price
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#transactions-1k-price]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: total price = Amount x Price
  assessment: {'@type': Assessment, supportState: supported}
---

# total price

Documented rule: total price = Amount x Price

Operator: `row-product`. Columns: [`transactions_1k.amount`](../tables/transactions-1k.md), [`transactions_1k.price`](../tables/transactions-1k.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the value for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"amount" * "price"
```

Execution check: Computed for 1000 of 1000 rows of `transactions_1k`, from 0 to 1.5213e+06.

Operands: 1. amount = [`transactions_1k.amount`](../tables/transactions-1k.md); 2. price = [`transactions_1k.price`](../tables/transactions-1k.md).

Computed per instance of [debit card transaction](../concepts/debit-card-transaction.md): one value per `transactions_1k` row.

Documented in [`references/database-description#transactions-1k-price`](../references/database-description.md#transactions-1k-price): “total price = Amount x Price”
