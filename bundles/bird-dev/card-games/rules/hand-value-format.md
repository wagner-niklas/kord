---
type: rule
title: hand value format
description: A + or - character precedes an integer.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/card-games/
'@id': rules/hand-value-format
'@type': Rule
isPartOf: ./
page: rules/hand-value-format.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/card
inputGrain: concepts/card
operator: documented-only
usesColumn: [tables/cards#col-hand]
executionState: not-supported
lifecycle: candidate
scope: scopes/snapshot-v1
executionLimit: Documented text only; no structured computation
claim:
- '@id': rules/hand-value-format#documented
  '@type': Claim
  statement: 'Documented rule: A + or - character precedes an integer.'
  about: rules/hand-value-format
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#cards-hand]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: A + or - character precedes an integer.
  assessment: {'@type': Assessment, supportState: supported}
---

# hand value format

Documented rule: A + or - character precedes an integer.

Operator: `documented-only`. Columns: [`cards.hand`](../tables/cards.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: not-supported. Documented text only; no structured computation.

Computed per instance of [card](../concepts/card.md): one value per `cards` row.

Documented in [`references/database-description#cards-hand`](../references/database-description.md#cards-hand): “A + or - character precedes an integer.”
