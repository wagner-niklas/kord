---
type: rule
title: remaining
description: amount budgeted minus the amount spent
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/student-club/
'@id': rules/remaining
'@type': Rule
isPartOf: ./
page: rules/remaining.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/budget-entry
inputGrain: concepts/budget-entry
operator: row-difference
usesColumn: [tables/budget#col-amount, tables/budget#col-spent]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"amount" - "spent"'
executionCheck: Computed for 52 of 52 rows of `budget`, from -24.25 to 150
operand:
- '@id': rules/remaining#operand-1
  '@type': Operand
  position: 1
  role: minuend
  usesColumn: tables/budget#col-amount
- '@id': rules/remaining#operand-2
  '@type': Operand
  position: 2
  role: subtrahend
  usesColumn: tables/budget#col-spent
unitText: dollar
claim:
- '@id': rules/remaining#documented
  '@type': Claim
  statement: 'Documented rule: amount budgeted minus the amount spent'
  about: rules/remaining
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#budget-remaining]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: A value calculated as the amount budgeted minus the amount spent
  assessment: {'@type': Assessment, supportState: supported}
---

# remaining

Documented rule: amount budgeted minus the amount spent

Operator: `row-difference`. Columns: [`budget.amount`](../tables/budget.md), [`budget.spent`](../tables/budget.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the value for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"amount" - "spent"
```

Execution check: Computed for 52 of 52 rows of `budget`, from -24.25 to 150.

Operands: 1. minuend = [`budget.amount`](../tables/budget.md); 2. subtrahend = [`budget.spent`](../tables/budget.md).

Computed per instance of [budget entry](../concepts/budget-entry.md): one value per `budget` row.

Unit as written: dollar.

Documented in [`references/database-description#budget-remaining`](../references/database-description.md#budget-remaining): “A value calculated as the amount budgeted minus the amount spent”
