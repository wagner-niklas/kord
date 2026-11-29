---
type: rule
title: cost exceeds budget
description: remaining < 0
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/student-club/
'@id': rules/cost-exceeds-budget
'@type': Rule
isPartOf: ./
page: rules/cost-exceeds-budget.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/budget-entry
inputGrain: concepts/budget-entry
operator: comparison
usesColumn: [tables/budget#col-remaining]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"remaining" < 0'
executionCheck: Holds for 5 of 52 non-NULL rows of `budget`
operand:
- '@id': rules/cost-exceeds-budget#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/budget#col-remaining
bound:
- '@id': rules/cost-exceeds-budget#bound-1
  comparison: <
  threshold: '0.0'
  inclusive: false
claim:
- '@id': rules/cost-exceeds-budget#documented
  '@type': Claim
  statement: 'Documented rule: remaining < 0'
  about: rules/cost-exceeds-budget
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#budget-remaining]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: If the remaining < 0, it means that the cost has exceeded the budget.
  assessment: {'@type': Assessment, supportState: supported}
---

# cost exceeds budget

Documented rule: remaining < 0

Operator: `comparison`. Columns: [`budget.remaining`](../tables/budget.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"remaining" < 0
```

Execution check: Holds for 5 of 52 non-NULL rows of `budget`.

Operands: 1. value = [`budget.remaining`](../tables/budget.md).

Computed per instance of [budget entry](../concepts/budget-entry.md): one value per `budget` row.

Bounds: value < 0 (exclusive).

Documented in [`references/database-description#budget-remaining`](../references/database-description.md#budget-remaining): “If the remaining < 0, it means that the cost has exceeded the budget.”
