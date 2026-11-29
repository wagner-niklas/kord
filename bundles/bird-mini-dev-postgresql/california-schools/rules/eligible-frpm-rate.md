---
type: rule
title: eligible FRPM rate
description: eligible FRPM rate = FRPM / Enrollment
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/california-schools/
'@id': rules/eligible-frpm-rate
'@type': Rule
isPartOf: ./
page: rules/eligible-frpm-rate.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/meal-statistics
inputGrain: concepts/meal-statistics
operator: row-quotient
usesColumn: [tables/frpm#col-enrollment-k-12, tables/frpm#col-frpm-count-k-12]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: CAST("FRPM Count (K-12)" AS DOUBLE PRECISION) / NULLIF(CAST("Enrollment (K-12)" AS DOUBLE PRECISION), 0)
executionCheck: Computed for 9936 of 9986 rows of `frpm`, from 0.00220507 to 1
operand:
- '@id': rules/eligible-frpm-rate#operand-1
  '@type': Operand
  position: 1
  role: numerator
  usesColumn: tables/frpm#col-frpm-count-k-12
- '@id': rules/eligible-frpm-rate#operand-2
  '@type': Operand
  position: 2
  role: denominator
  usesColumn: tables/frpm#col-enrollment-k-12
claim:
- '@id': rules/eligible-frpm-rate#documented
  '@type': Claim
  statement: 'Documented rule: eligible FRPM rate = FRPM / Enrollment'
  about: rules/eligible-frpm-rate
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#frpm-frpm-count-k-12]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: eligible FRPM rate = FRPM / Enrollment
  assessment: {'@type': Assessment, supportState: supported}
---

# eligible FRPM rate

Documented rule: eligible FRPM rate = FRPM / Enrollment

Operator: `row-quotient`. Columns: [`frpm.Enrollment (K-12)`](../tables/frpm.md), [`frpm.FRPM Count (K-12)`](../tables/frpm.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the value for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
CAST("FRPM Count (K-12)" AS DOUBLE PRECISION) / NULLIF(CAST("Enrollment (K-12)" AS DOUBLE PRECISION), 0)
```

Execution check: Computed for 9936 of 9986 rows of `frpm`, from 0.00220507 to 1.

Operands: 1. numerator = [`frpm.FRPM Count (K-12)`](../tables/frpm.md); 2. denominator = [`frpm.Enrollment (K-12)`](../tables/frpm.md).

Computed per instance of [meal statistics](../concepts/meal-statistics.md): one value per `frpm` row.

Documented in [`references/database-description#frpm-frpm-count-k-12`](../references/database-description.md#frpm-frpm-count-k-12): “eligible FRPM rate = FRPM / Enrollment”
