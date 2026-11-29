---
type: concept
title: budget
description: A budget entry for a specific category and event, with the amount budgeted, spent, and remaining.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/student-club/
'@id': concepts/budget
'@type': Concept
isPartOf: ./
page: concepts/budget.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/budget]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/expense#col-link-to-budget
  scopeTable: tables/expense
  role: reference
  description: budget entry that indicates the expected total expenditure for a category and event
  label: expense.link_to_budget
claim:
- '@id': concepts/budget#definition
  '@type': Claim
  statement: A budget entry for a specific category and event, with the amount budgeted, spent, and remaining.
  about: concepts/budget
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#budget-budget-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: A unique identifier for the budget entry
  assessment: {'@type': Assessment, supportState: supported}
---

# budget

A budget entry for a specific category and event, with the amount budgeted, spent, and remaining.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#budget-budget-id`](../references/database-description.md#budget-budget-id): “A unique identifier for the budget entry”

Instances: rows of [`budget`](../tables/budget.md); its other columns are on the table page.

## Columns

- [`expense.link_to_budget`](../tables/expense.md) (reference): budget entry that indicates the expected total expenditure for a category and event. Refers to `budget` through [mappings/expense-link-to-budget-to-budget](../mappings/expense-link-to-budget-to-budget.md) (accepted).

## Rules computed per budget

- [remaining](../rules/remaining.md) (candidate): amount budgeted minus the amount spent
- [cost exceeded budget](../rules/cost-exceeded-budget.md) (candidate): remaining < 0
- [amount equals spent plus remaining](../rules/amount-equals-spent-plus-remaining.md) (candidate): amount = spent + remaining

## Relationships of its table

- [budget.link_to_event → event.event_id](../mappings/budget-link-to-event-to-event.md) (accepted)
- [expense.link_to_budget → budget.budget_id](../mappings/expense-link-to-budget-to-budget.md) (accepted)

## Code lists of its columns

- [`budget.event_status`](../values/budget-col-event-status.md)
