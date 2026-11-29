---
okf_version: '0.3'
title: bird-mini-dev-postgresql student_club
description: Knowledge bundle for writing SQL against the PostgreSQL database student_club (bird-mini-dev-postgresql), built automatically from its schema, data and documentation.
license: CC-BY-SA-4.0
---

# student_club

Automatically built bundle for `student_club` (bird-mini-dev-postgresql). SQL dialect: PostgreSQL. Model proposals are published as candidates with their status; there was no independent human review. The same records are an RDF graph (`graph/context.ttl`, written once the bundle is validated) and, as a conceptual model in RDF/OWL terms, with a class per table and a property per relationship and column ([graph/conceptual-model.ttl](graph/conceptual-model.ttl)).

## Tables

| Table | Rows | One row is |
|---|---|---|
| [`attendance`](tables/attendance.md) | 326 | A row records that a specific member attended a specific event. (candidate) |
| [`budget`](tables/budget.md) | 52 | Each row represents a budget entry for a specific category and event, recording the budgeted amount, amount spent, and remaining balance. (candidate) |
| [`event`](tables/event.md) | 42 | A row represents a single event scheduled or held by the student club, with its name, date, type, notes, location, and status. (candidate) |
| [`expense`](tables/expense.md) | 32 | A single row represents one expense incurred by a member, with a description, date, cost, approval status, and links to the member and budget. (candidate) |
| [`income`](tables/income.md) | 36 | A single row records one instance of funds received by the club, including the date, amount, source, optional notes, and the member who is linked to that receipt. (candidate) |
| [`major`](tables/major.md) | 113 | A single row represents one major offered by a department within a college. (candidate) |
| [`member`](tables/member.md) | 33 | A row represents one member of the student club, including their personal details, club position, t-shirt size, contact information, and optionally their major. (candidate) |
| [`zip_code`](tables/zip-code.md) | 41877 | A single row represents one ZIP code and its associated geographic attributes (type, city, county, state, and state abbreviation). (candidate) |

## Mappings

Relationships between tables: which column refers to which.

- [attendance.link_to_event → event.event_id](mappings/attendance-link-to-event-to-event.md) (accepted, declared)
- [attendance.link_to_member → member.member_id](mappings/attendance-link-to-member-to-member.md) (accepted, declared)
- [budget.link_to_event → event.event_id](mappings/budget-link-to-event-to-event.md) (accepted, declared)
- [expense.link_to_budget → budget.budget_id](mappings/expense-link-to-budget-to-budget.md) (accepted, declared)
- [expense.link_to_member → member.member_id](mappings/expense-link-to-member-to-member.md) (accepted, declared)
- [income.link_to_member → member.member_id](mappings/income-link-to-member-to-member.md) (accepted, declared)
- [member.link_to_major → major.major_id](mappings/member-link-to-major-to-major.md) (accepted, declared)
- [member.zip → zip_code.zip_code](mappings/member-zip-to-zip-code.md) (accepted, declared)

## Concepts

- [budget entry](concepts/budget-entry.md) (candidate): A budget entry for a specific category and event, recording budgeted amount, spent amount, and remaining balance.
- [event](concepts/event.md) (candidate): An event scheduled or held by the student club, identified by event_id, with a name, date, type, notes, location, and status.
- [expense](concepts/expense.md) (candidate): An expense is a cost incurred by a member on a date, with a description and approval status, linked to a budget.
- [income receipt](concepts/income-receipt.md) (candidate): An income receipt is an amount of funds received by the club on a date from a source, with optional notes and a linked member.
- [major](concepts/major.md) (candidate): A major offered by a department within a college, identified by major_id and having a name.
- [member](concepts/member.md) (candidate): A member of the student club, identified by member_id, with personal details, club position, t-shirt size, contact information, and optionally a major.
- [ZIP code](concepts/zip-code.md) (candidate): A ZIP code and its associated geographic attributes: type, city, county, state, and state abbreviation.

## Values

Documented codes of a column and their meaning.

- [`budget.event_status`](values/budget-col-event-status.md): `Closed`, `Open`, `Planning`
- [`event.status`](values/event-col-status.md): `Open`, `Closed`, `Planning`
- [`expense.approved`](values/expense-col-approved.md): `true`, `false`
- [`zip_code.type`](values/zip-code-col-type.md): `Standard`, `PO Box`, `Unique`

## Rules

Documented calculations, categories and thresholds.

- [amount = spent + remaining](rules/amount-spent-remaining.md) (candidate): amount = spent + remaining
- [cost exceeds budget](rules/cost-exceeds-budget.md) (candidate): remaining < 0
- [remaining](rules/remaining.md) (candidate): amount budgeted minus the amount spent

## References

- [Database description files](references/database-description.md): The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
- [Declared PostgreSQL schema](references/database-schema.md): The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
- [Database snapshot](references/database-snapshot.md): Read-only PostgreSQL database public as inspected by this build.
- [Original SQLite schema](references/original-schema.md): The CREATE TABLE statements of the database's original SQLite file student_club.sqlite, from which the PostgreSQL database was made, one passage per table; it declares foreign keys that the PostgreSQL catalog leaves out.

## Policies

A lookup policy is a measurable test of whether a column pair works as a lookup: each referring row finds exactly one row of the referenced table. A relationship page states for each policy whether its measured counts pass it. Passing means the counts fit; it does not show that the relationship is meant.

- [Pipeline optional lookup policy](policies/pipeline-optional-lookup-v1.md): passing means that a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
- [Pipeline required lookup policy](policies/pipeline-required-lookup-v1.md): passing means that every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.

