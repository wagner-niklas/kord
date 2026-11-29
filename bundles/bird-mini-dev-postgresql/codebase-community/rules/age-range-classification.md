---
type: rule
title: age range classification
description: 'teenager: 13-18; adult: 19-65; elder: > 65'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/codebase-community/
'@id': rules/age-range-classification
'@type': Rule
isPartOf: ./
page: rules/age-range-classification.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/user
inputGrain: concepts/user
operator: range-classification
usesColumn: [tables/users#col-age]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: CASE WHEN "age" >= 13 AND "age" <= 18 THEN 'teenager' WHEN "age" >= 19 AND "age" <= 65 THEN 'adult' WHEN "age" > 65 THEN 'elder' END
executionCheck: 'Classes over the rows of `users`: no class 32007, adult 8168, elder 87, teenager 63'
operand:
- '@id': rules/age-range-classification#operand-1
  '@type': Operand
  position: 1
  role: age value
  usesColumn: tables/users#col-age
bound:
- '@id': rules/age-range-classification#bound-1
  comparison: from
  threshold: '13.0'
  inclusive: true
  label: teenager
- '@id': rules/age-range-classification#bound-2
  comparison: to
  threshold: '18.0'
  inclusive: true
  label: teenager
- '@id': rules/age-range-classification#bound-3
  comparison: from
  threshold: '19.0'
  inclusive: true
  label: adult
- '@id': rules/age-range-classification#bound-4
  comparison: to
  threshold: '65.0'
  inclusive: true
  label: adult
- '@id': rules/age-range-classification#bound-5
  comparison: '>'
  threshold: '65.0'
  inclusive: false
  label: elder
claim:
- '@id': rules/age-range-classification#documented
  '@type': Claim
  statement: 'Documented rule: teenager: 13-18; adult: 19-65; elder: > 65'
  about: rules/age-range-classification
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#users-age]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: '• teenager: 13-18

    • adult: 19-65

    • elder: > 65'
  assessment: {'@type': Assessment, supportState: supported}
---

# age range classification

Documented rule: teenager: 13-18; adult: 19-65; elder: > 65

Operator: `range-classification`. Columns: [`users.age`](../tables/users.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the class of one row of its table, derived from the rule's structure and run on this snapshot:

```sql
CASE WHEN "age" >= 13 AND "age" <= 18 THEN 'teenager' WHEN "age" >= 19 AND "age" <= 65 THEN 'adult' WHEN "age" > 65 THEN 'elder' END
```

Execution check: Classes over the rows of `users`: no class 32007, adult 8168, elder 87, teenager 63.

Operands: 1. age value = [`users.age`](../tables/users.md).

Computed per instance of [user](../concepts/user.md): one value per `users` row.

Bounds: teenager from 13 (inclusive); teenager to 18 (inclusive); adult from 19 (inclusive); adult to 65 (inclusive); elder > 65 (exclusive).

Documented in [`references/database-description#users-age`](../references/database-description.md#users-age): “• teenager: 13-18
• adult: 19-65
• elder: > 65”
