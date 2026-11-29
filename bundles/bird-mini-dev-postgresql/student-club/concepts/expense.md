---
type: concept
title: expense
description: An expense is a cost incurred by a member on a date, with a description and approval status, linked to a budget.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/student-club/
'@id': concepts/expense
'@type': Concept
isPartOf: ./
page: concepts/expense.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/expense]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/expense#definition
  '@type': Claim
  statement: An expense is a cost incurred by a member on a date, with a description and approval status, linked to a budget.
  about: concepts/expense
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# expense

An expense is a cost incurred by a member on a date, with a description and approval status, linked to a budget.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`expense`](../tables/expense.md); its other columns are on the table page.

## Relationships of its table

- [expense.link_to_budget → budget.budget_id](../mappings/expense-link-to-budget-to-budget.md) (accepted)
- [expense.link_to_member → member.member_id](../mappings/expense-link-to-member-to-member.md) (accepted)

## Code lists of its columns

- [`expense.approved`](../values/expense-col-approved.md)
