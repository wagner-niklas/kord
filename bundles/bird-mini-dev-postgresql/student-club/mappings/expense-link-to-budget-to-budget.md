---
type: relationship
title: expense.link_to_budget → budget.budget_id
description: Rows of expense refer to rows of budget, the budget entry that indicates expected total expenditure for a category and event; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/student-club/
'@id': mappings/expense-link-to-budget-to-budget
'@type': Relationship
isPartOf: ./
page: mappings/expense-link-to-budget-to-budget.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/expense
referencedTable: tables/budget
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/expense#col-link-to-budget
  rightColumn: tables/budget#col-budget-id
profile:
  '@id': mappings/expense-link-to-budget-to-budget#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 32
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 24
  matchedSourceRowCount: 32
  matchedDistinctKeyCount: 24
  orphanRowCount: 0
  targetRowCount: 52
  targetDistinctKeyCount: 52
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/expense-link-to-budget-to-budget#predicate
  '@type': ObjectProperty
  label: budget entry
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/expense-link-to-budget-to-budget#inverse
    '@type': ObjectProperty
    label: expenses
    namingBasis: concept-binding
  subjectConcept: concepts/expense
  objectConcept: concepts/budget-entry
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/expense-link-to-budget-to-budget
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/expense-link-to-budget-to-budget#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/expense-link-to-budget-to-budget
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/expense-link-to-budget-to-budget#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/expense-link-to-budget-to-budget#membership
  '@type': Claim
  statement: expense rows refer to budget rows through expense.link_to_budget = budget.budget_id.
  about: mappings/expense-link-to-budget-to-budget
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#expense]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship expense.link_to_budget → budget.budget_id

expense rows refer to budget rows through expense.link_to_budget = budget.budget_id.

Predicate *budget entry* (`expense` → `budget`), inverse *expenses* (`budget` → `expense`); named in the concept [budget entry](../concepts/budget-entry.md). Measured: each `expense` row has exactly one budget entry; 24 of 52 `budget` keys have expenses, 1.3 on average.

Meaning: for a `expense` row, the referenced `budget` row is the budget entry that indicates expected total expenditure for a category and event, as the concept [budget entry](../concepts/budget-entry.md) (candidate) states for `expense.link_to_budget`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `expense` row refers to 0 or 1 `budget` row; each `budget` row is referred to by any number of `expense` rows.

## What the data shows

- `expense` has 32 rows; all have a value in `link_to_budget`.
- 32 of the 32 rows with a value match a row in `budget`; none is unmatched.
- `budget_id` is unique in `budget` (52 rows, 52 distinct values): the join returns at most one `budget` row for each `expense` row.
- The rows of `expense` use 24 of these 52 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
