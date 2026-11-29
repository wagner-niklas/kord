---
type: concept
title: professor
description: A professor identified by a unique professor ID, with personal details, contact email, popularity and teaching ability ratings, and the school from which they graduated.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cs-semester/
'@id': concepts/professor
'@type': Concept
isPartOf: ./
page: concepts/professor.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/prof]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/ra#col-prof-id
  scopeTable: tables/ra
  role: reference
  description: professor who advises the research assistant
  label: ra.prof_id
- '@type': Mapping
  mapsColumn: tables/prof#col-first-name
  scopeTable: tables/prof
  role: label
  description: first name of the professor
  label: prof.first_name
- '@type': Mapping
  mapsColumn: tables/prof#col-last-name
  scopeTable: tables/prof
  role: label
  description: last name of the professor
  label: prof.last_name
claim:
- '@id': concepts/professor#definition
  '@type': Claim
  statement: A professor identified by a unique professor ID, with personal details, contact email, popularity and teaching ability ratings, and the school from which they graduated.
  about: concepts/professor
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#prof-prof-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: unique id for professors
  assessment: {'@type': Assessment, supportState: supported}
---

# professor

A professor identified by a unique professor ID, with personal details, contact email, popularity and teaching ability ratings, and the school from which they graduated.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#prof-prof-id`](../references/database-description.md#prof-prof-id): “unique id for professors”

Instances: rows of [`prof`](../tables/prof.md), named by `first_name`, `last_name`; its other columns are on the table page.

## Columns

- [`ra.prof_id`](../tables/ra.md) (reference): professor who advises the research assistant. Refers to `prof` through [mappings/ra-prof-id-to-prof](../mappings/ra-prof-id-to-prof.md) (accepted).
- [`prof.first_name`](../tables/prof.md) (label): first name of the professor. Reached from `ra` via `prof_id` ([mappings/ra-prof-id-to-prof](../mappings/ra-prof-id-to-prof.md), accepted).
- [`prof.last_name`](../tables/prof.md) (label): last name of the professor. Reached from `ra` via `prof_id` ([mappings/ra-prof-id-to-prof](../mappings/ra-prof-id-to-prof.md), accepted).

## Relationships of its table

- [ra.prof_id → prof.prof_id](../mappings/ra-prof-id-to-prof.md) (accepted)
