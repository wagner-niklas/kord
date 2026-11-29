---
type: rule
title: amount equals spent plus remaining
description: amount = spent + remaining
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/student-club/
'@id': rules/amount-equals-spent-plus-remaining
'@type': Rule
isPartOf: ./
page: rules/amount-equals-spent-plus-remaining.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/budget
inputGrain: concepts/budget
operator: row-sum
usesColumn: [tables/budget#col-remaining, tables/budget#col-spent]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"spent" + "remaining"'
executionCheck: Computed for 52 of 52 rows of `budget`, from 10 to 350
operand:
- '@id': rules/amount-equals-spent-plus-remaining#operand-1
  '@type': Operand
  position: 1
  role: addend
  usesColumn: tables/budget#col-spent
- '@id': rules/amount-equals-spent-plus-remaining#operand-2
  '@type': Operand
  position: 2
  role: addend
  usesColumn: tables/budget#col-remaining
unitText: dollar
claim:
- '@id': rules/amount-equals-spent-plus-remaining#documented
  '@type': Claim
  statement: 'Documented rule: amount = spent + remaining'
  about: rules/amount-equals-spent-plus-remaining
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#budget-amount]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'some computation like: amount = spent + remaining'
  assessment: {'@type': Assessment, supportState: supported}
---

# amount equals spent plus remaining

Documented rule: amount = spent + remaining

Operator: `row-sum`. Columns: [`budget.remaining`](../tables/budget.md), [`budget.spent`](../tables/budget.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This SQLite SQL computes the value for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"spent" + "remaining"
```

Execution check: Computed for 52 of 52 rows of `budget`, from 10 to 350.

Operands: 1. addend = [`budget.spent`](../tables/budget.md); 2. addend = [`budget.remaining`](../tables/budget.md).

Computed per instance of [budget](../concepts/budget.md): one value per `budget` row.

Unit as written: dollar.

Documented in [`references/database-description#budget-amount`](../references/database-description.md#budget-amount): “some computation like: amount = spent + remaining”
