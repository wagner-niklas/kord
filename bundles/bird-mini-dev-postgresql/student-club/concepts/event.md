---
type: concept
title: event
description: An event scheduled or held by the student club, identified by event_id, with a name, date, type, notes, location, and status.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/student-club/
'@id': concepts/event
'@type': Concept
isPartOf: ./
page: concepts/event.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/event]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/event#col-event-name
  scopeTable: tables/event
  role: label
  description: name of the event
  label: event.event_name
- '@type': Mapping
  mapsColumn: tables/attendance#col-link-to-event
  scopeTable: tables/attendance
  role: reference
  description: event that was attended
  label: attendance.link_to_event
- '@type': Mapping
  mapsColumn: tables/budget#col-link-to-event
  scopeTable: tables/budget
  role: reference
  description: event to which the budget line applies
  label: budget.link_to_event
claim:
- '@id': concepts/event#definition
  '@type': Claim
  statement: An event scheduled or held by the student club, identified by event_id, with a name, date, type, notes, location, and status.
  about: concepts/event
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#event-event-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: A unique identifier for the event
  assessment: {'@type': Assessment, supportState: supported}
---

# event

An event scheduled or held by the student club, identified by event_id, with a name, date, type, notes, location, and status.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#event-event-id`](../references/database-description.md#event-event-id): “A unique identifier for the event”

Instances: rows of [`event`](../tables/event.md), named by `event_name`; its other columns are on the table page.

## Columns

- [`event.event_name`](../tables/event.md) (label): name of the event. Reached from `attendance` via `link_to_event` ([mappings/attendance-link-to-event-to-event](../mappings/attendance-link-to-event-to-event.md), accepted); `budget` via `link_to_event` ([mappings/budget-link-to-event-to-event](../mappings/budget-link-to-event-to-event.md), accepted).
- [`attendance.link_to_event`](../tables/attendance.md) (reference): event that was attended. Refers to `event` through [mappings/attendance-link-to-event-to-event](../mappings/attendance-link-to-event-to-event.md) (accepted).
- [`budget.link_to_event`](../tables/budget.md) (reference): event to which the budget line applies. Refers to `event` through [mappings/budget-link-to-event-to-event](../mappings/budget-link-to-event-to-event.md) (accepted).

## Relationships of its table

- [attendance.link_to_event → event.event_id](../mappings/attendance-link-to-event-to-event.md) (accepted)
- [budget.link_to_event → event.event_id](../mappings/budget-link-to-event-to-event.md) (accepted)

## Code lists of its columns

- [`event.status`](../values/event-col-status.md)

## Open questions about its table

- What do the values in `event.location` represent: a physical address, a building/room code, a named venue, or a mix of these? ([table page](../tables/event.md))
