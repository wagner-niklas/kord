---
type: rule
title: list of all types is union of subtypes and supertypes
description: list of all types should be the union of subtypes and supertypes
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/card-games/
'@id': rules/list-of-all-types-is-union-of-subtypes-and-supertypes
'@type': Rule
isPartOf: ./
page: rules/list-of-all-types-is-union-of-subtypes-and-supertypes.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/card
inputGrain: concepts/card
operator: documented-only
usesColumn: [tables/cards#col-supertypes, tables/cards#col-subtypes, tables/cards#col-types]
executionState: not-supported
lifecycle: candidate
scope: scopes/snapshot-v1
executionLimit: Documented text only; no structured computation
claim:
- '@id': rules/list-of-all-types-is-union-of-subtypes-and-supertypes#documented
  '@type': Claim
  statement: 'Documented rule: list of all types should be the union of subtypes and supertypes'
  about: rules/list-of-all-types-is-union-of-subtypes-and-supertypes
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#cards-supertypes]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: list of all types should be the union of subtypes and supertypes
  assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The passage only describes the supertypes column and mentions a commonsense evidence note; it does not state that the list of all types is the union of subtypes and supertypes, nor does it reference the types or subtypes columns.'}
---

# list of all types is union of subtypes and supertypes

Documented rule: list of all types should be the union of subtypes and supertypes

Note: Critic: The passage only describes the supertypes column and mentions a commonsense evidence note; it does not state that the list of all types is the union of subtypes and supertypes, nor does it reference the types or subtypes columns.

Operator: `documented-only`. Columns: [`cards.supertypes`](../tables/cards.md), [`cards.subtypes`](../tables/cards.md), [`cards.types`](../tables/cards.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: not-supported. Documented text only; no structured computation.

Computed per instance of [card](../concepts/card.md): one value per `cards` row.

Documented in [`references/database-description#cards-supertypes`](../references/database-description.md#cards-supertypes): “list of all types should be the union of subtypes and supertypes”
