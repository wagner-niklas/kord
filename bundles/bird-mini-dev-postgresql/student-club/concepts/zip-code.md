---
type: concept
title: ZIP code
description: 'A ZIP code and its associated geographic attributes: type, city, county, state, and state abbreviation.'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/student-club/
'@id': concepts/zip-code
'@type': Concept
isPartOf: ./
page: concepts/zip-code.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/zip-code]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/member#col-zip
  scopeTable: tables/member
  role: reference
  description: ZIP code of the member's hometown
  label: member.zip
claim:
- '@id': concepts/zip-code#definition
  '@type': Claim
  statement: 'A ZIP code and its associated geographic attributes: type, city, county, state, and state abbreviation.'
  about: concepts/zip-code
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#zip-code-zip-code]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: The ZIP code itself. A five-digit number identifying a US post office.
  assessment: {'@type': Assessment, supportState: supported}
---

# ZIP code

A ZIP code and its associated geographic attributes: type, city, county, state, and state abbreviation.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#zip-code-zip-code`](../references/database-description.md#zip-code-zip-code): “The ZIP code itself. A five-digit number identifying a US post office.”

Instances: rows of [`zip_code`](../tables/zip-code.md); its other columns are on the table page.

## Columns

- [`member.zip`](../tables/member.md) (reference): ZIP code of the member's hometown. Refers to `zip_code` through [mappings/member-zip-to-zip-code](../mappings/member-zip-to-zip-code.md) (accepted).

## Relationships of its table

- [member.zip → zip_code.zip_code](../mappings/member-zip-to-zip-code.md) (accepted)

## Code lists of its columns

- [`zip_code.type`](../values/zip-code-col-type.md)
