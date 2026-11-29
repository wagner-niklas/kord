---
type: concept
title: major
description: A major offered by a department within a college, identified by major_id and having a name.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/student-club/
'@id': concepts/major
'@type': Concept
isPartOf: ./
page: concepts/major.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/major]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/major#col-major-name
  scopeTable: tables/major
  role: label
  description: name of the major
  label: major.major_name
- '@type': Mapping
  mapsColumn: tables/member#col-link-to-major
  scopeTable: tables/member
  role: reference
  description: major of the member
  label: member.link_to_major
claim:
- '@id': concepts/major#definition
  '@type': Claim
  statement: A major offered by a department within a college, identified by major_id and having a name.
  about: concepts/major
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#major-major-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: A unique identifier for each major
  assessment: {'@type': Assessment, supportState: supported}
---

# major

A major offered by a department within a college, identified by major_id and having a name.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#major-major-id`](../references/database-description.md#major-major-id): “A unique identifier for each major”

Instances: rows of [`major`](../tables/major.md), named by `major_name`; its other columns are on the table page.

## Columns

- [`major.major_name`](../tables/major.md) (label): name of the major. Reached from `member` via `link_to_major` ([mappings/member-link-to-major-to-major](../mappings/member-link-to-major-to-major.md), accepted).
- [`member.link_to_major`](../tables/member.md) (reference): major of the member. Refers to `major` through [mappings/member-link-to-major-to-major](../mappings/member-link-to-major-to-major.md) (accepted).

## Relationships of its table

- [member.link_to_major → major.major_id](../mappings/member-link-to-major-to-major.md) (accepted)
