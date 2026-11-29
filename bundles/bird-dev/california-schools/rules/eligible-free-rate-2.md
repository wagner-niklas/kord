---
type: rule
title: eligible free rate (Enrollment (Ages 5-17), Free Meal Count (Ages 5-17))
description: eligible free rate = Free Meal Count / Enrollment
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/california-schools/
'@id': rules/eligible-free-rate-2
'@type': Rule
isPartOf: ./
page: rules/eligible-free-rate-2.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/meal-eligibility-record
inputGrain: concepts/meal-eligibility-record
operator: row-quotient
usesColumn: [tables/frpm#col-enrollment-ages-5-17, tables/frpm#col-free-meal-count-ages-5-17]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: CAST("Free Meal Count (Ages 5-17)" AS REAL) / NULLIF(CAST("Enrollment (Ages 5-17)" AS REAL), 0)
executionCheck: Computed for 9908 of 9986 rows of `frpm`, from 0.00179856 to 1
operand:
- '@id': rules/eligible-free-rate-2#operand-1
  '@type': Operand
  position: 1
  role: numerator
  usesColumn: tables/frpm#col-free-meal-count-ages-5-17
- '@id': rules/eligible-free-rate-2#operand-2
  '@type': Operand
  position: 2
  role: denominator
  usesColumn: tables/frpm#col-enrollment-ages-5-17
claim:
- '@id': rules/eligible-free-rate-2#documented
  '@type': Claim
  statement: 'Documented rule: eligible free rate = Free Meal Count / Enrollment'
  about: rules/eligible-free-rate-2
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#frpm-free-meal-count-ages-5-17]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: eligible free rate = Free Meal Count / Enrollment
  assessment: {'@type': Assessment, supportState: supported}
---

# eligible free rate (Enrollment (Ages 5-17), Free Meal Count (Ages 5-17))

Documented rule: eligible free rate = Free Meal Count / Enrollment

Operator: `row-quotient`. Columns: [`frpm.Enrollment (Ages 5-17)`](../tables/frpm.md), [`frpm.Free Meal Count (Ages 5-17)`](../tables/frpm.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This SQLite SQL computes the value for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
CAST("Free Meal Count (Ages 5-17)" AS REAL) / NULLIF(CAST("Enrollment (Ages 5-17)" AS REAL), 0)
```

Execution check: Computed for 9908 of 9986 rows of `frpm`, from 0.00179856 to 1.

Operands: 1. numerator = [`frpm.Free Meal Count (Ages 5-17)`](../tables/frpm.md); 2. denominator = [`frpm.Enrollment (Ages 5-17)`](../tables/frpm.md).

Computed per instance of [meal eligibility record](../concepts/meal-eligibility-record.md): one value per `frpm` row.

Documented in [`references/database-description#frpm-free-meal-count-ages-5-17`](../references/database-description.md#frpm-free-meal-count-ages-5-17): “eligible free rate = Free Meal Count / Enrollment”
