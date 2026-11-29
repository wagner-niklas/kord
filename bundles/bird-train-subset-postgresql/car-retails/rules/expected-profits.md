---
type: rule
title: expected profits
description: msrp - buyPrice
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/car-retails/
'@id': rules/expected-profits
'@type': Rule
isPartOf: ./
page: rules/expected-profits.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/product
inputGrain: concepts/product
operator: row-difference
usesColumn: [tables/products#col-buyprice, tables/products#col-msrp]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"msrp" - "buyprice"'
executionCheck: Computed for 110 of 110 rows of `products`, from 10.62 to 115.72
operand:
- '@id': rules/expected-profits#operand-1
  '@type': Operand
  position: 1
  role: minuend
  usesColumn: tables/products#col-msrp
- '@id': rules/expected-profits#operand-2
  '@type': Operand
  position: 2
  role: subtrahend
  usesColumn: tables/products#col-buyprice
claim:
- '@id': rules/expected-profits#documented
  '@type': Claim
  statement: 'Documented rule: msrp - buyPrice'
  about: rules/expected-profits
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#products-msrp]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'expected profits: msrp - buyPrice'
  assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The passage states ''expected profits: msrp - buyPrice'' as a value description for the MSRP column, but the record interprets this as a business rule for expected profits computed as MSRP minus buyPrice. The passage does not explicitly define a rule or formula for expected profits; it merely mentions the expression in the context of the column description, so the rule binding is not supported.'}
---

# expected profits

Documented rule: msrp - buyPrice

Note: Critic: The passage states 'expected profits: msrp - buyPrice' as a value description for the MSRP column, but the record interprets this as a business rule for expected profits computed as MSRP minus buyPrice. The passage does not explicitly define a rule or formula for expected profits; it merely mentions the expression in the context of the column description, so the rule binding is not supported.

Operator: `row-difference`. Columns: [`products.buyprice`](../tables/products.md), [`products.msrp`](../tables/products.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the value for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"msrp" - "buyprice"
```

Execution check: Computed for 110 of 110 rows of `products`, from 10.62 to 115.72. The Critic disputes this rule (see the note above); the SQL implements the rule as it is structured here.

Operands: 1. minuend = [`products.msrp`](../tables/products.md); 2. subtrahend = [`products.buyprice`](../tables/products.md).

Computed per instance of [product](../concepts/product.md): one value per `products` row.

Documented in [`references/database-description#products-msrp`](../references/database-description.md#products-msrp): “expected profits: msrp - buyPrice”
