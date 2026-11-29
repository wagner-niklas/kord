---
type: concept
title: member
description: A member of the student club, identified by member_id, with personal details, club position, t-shirt size, contact information, and optionally a major.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/student-club/
'@id': concepts/member
'@type': Concept
isPartOf: ./
page: concepts/member.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/member]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/member#col-first-name
  scopeTable: tables/member
  role: label
  description: member's first name
  label: member.first_name
- '@type': Mapping
  mapsColumn: tables/member#col-last-name
  scopeTable: tables/member
  role: label
  description: member's last name
  label: member.last_name
- '@type': Mapping
  mapsColumn: tables/attendance#col-link-to-member
  scopeTable: tables/attendance
  role: reference
  description: member who attended the event
  label: attendance.link_to_member
- '@type': Mapping
  mapsColumn: tables/expense#col-link-to-member
  scopeTable: tables/expense
  role: reference
  description: member who incurred the expense
  label: expense.link_to_member
- '@type': Mapping
  mapsColumn: tables/income#col-link-to-member
  scopeTable: tables/income
  role: reference
  description: member associated with the income record
  label: income.link_to_member
claim:
- '@id': concepts/member#definition
  '@type': Claim
  statement: A member of the student club, identified by member_id, with personal details, club position, t-shirt size, contact information, and optionally a major.
  about: concepts/member
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#member-member-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: unique id of member
  assessment: {'@type': Assessment, supportState: supported}
---

# member

A member of the student club, identified by member_id, with personal details, club position, t-shirt size, contact information, and optionally a major.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#member-member-id`](../references/database-description.md#member-member-id): “unique id of member”

Instances: rows of [`member`](../tables/member.md), named by `first_name`, `last_name`; its other columns are on the table page.

## Columns

- [`member.first_name`](../tables/member.md) (label): member's first name. Reached from `attendance` via `link_to_member` ([mappings/attendance-link-to-member-to-member](../mappings/attendance-link-to-member-to-member.md), accepted); `expense` via `link_to_member` ([mappings/expense-link-to-member-to-member](../mappings/expense-link-to-member-to-member.md), accepted); `income` via `link_to_member` ([mappings/income-link-to-member-to-member](../mappings/income-link-to-member-to-member.md), accepted).
- [`member.last_name`](../tables/member.md) (label): member's last name. Reached from `attendance` via `link_to_member` ([mappings/attendance-link-to-member-to-member](../mappings/attendance-link-to-member-to-member.md), accepted); `expense` via `link_to_member` ([mappings/expense-link-to-member-to-member](../mappings/expense-link-to-member-to-member.md), accepted); `income` via `link_to_member` ([mappings/income-link-to-member-to-member](../mappings/income-link-to-member-to-member.md), accepted).
- [`attendance.link_to_member`](../tables/attendance.md) (reference): member who attended the event. Refers to `member` through [mappings/attendance-link-to-member-to-member](../mappings/attendance-link-to-member-to-member.md) (accepted).
- [`expense.link_to_member`](../tables/expense.md) (reference): member who incurred the expense. Refers to `member` through [mappings/expense-link-to-member-to-member](../mappings/expense-link-to-member-to-member.md) (accepted).
- [`income.link_to_member`](../tables/income.md) (reference): member associated with the income record. Refers to `member` through [mappings/income-link-to-member-to-member](../mappings/income-link-to-member-to-member.md) (accepted).

## Relationships of its table

- [attendance.link_to_member → member.member_id](../mappings/attendance-link-to-member-to-member.md) (accepted)
- [expense.link_to_member → member.member_id](../mappings/expense-link-to-member-to-member.md) (accepted)
- [income.link_to_member → member.member_id](../mappings/income-link-to-member-to-member.md) (accepted)
- [member.link_to_major → major.major_id](../mappings/member-link-to-major-to-major.md) (accepted)
- [member.zip → zip_code.zip_code](../mappings/member-zip-to-zip-code.md) (accepted)
