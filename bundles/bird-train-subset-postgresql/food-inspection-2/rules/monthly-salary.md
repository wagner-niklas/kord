---
type: rule
title: monthly salary
description: salary / 12
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/food-inspection-2/
'@id': rules/monthly-salary
'@type': Rule
isPartOf: ./
page: rules/monthly-salary.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/employee
inputGrain: concepts/employee
operator: row-expression
usesColumn: [tables/employee#col-salary]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: CAST("salary" AS DOUBLE PRECISION) / 12
executionCheck: Computed for 75 of 75 rows of `employee`, from 5183.33 to 11266.7
operand:
- '@id': rules/monthly-salary#operand-1
  '@type': Operand
  position: 1
  role: dividend
  usesColumn: tables/employee#col-salary
unitText: us dollars / month
claim:
- '@id': rules/monthly-salary#documented
  '@type': Claim
  statement: 'Documented rule: salary / 12'
  about: rules/monthly-salary
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#employee-salary]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'monthly salary: salary / 12'
  assessment: {'@type': Assessment, supportState: supported}
---

# monthly salary

Documented rule: salary / 12

Operator: `row-expression`. Columns: [`employee.salary`](../tables/employee.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the value for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
CAST("salary" AS DOUBLE PRECISION) / 12
```

Execution check: Computed for 75 of 75 rows of `employee`, from 5183.33 to 11266.7.

Operands: 1. dividend = [`employee.salary`](../tables/employee.md).

Computed per instance of [employee](../concepts/employee.md): one value per `employee` row.

Unit as written: us dollars / month.

Documented in [`references/database-description#employee-salary`](../references/database-description.md#employee-salary): “monthly salary: salary / 12”
