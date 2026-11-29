---
type: concept
title: credit card
description: A credit card is a card issued to a client's disposition on a date.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/financial/
'@id': concepts/credit-card
'@type': Concept
isPartOf: ./
page: concepts/credit-card.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/card]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/credit-card#definition
  '@type': Claim
  statement: A credit card is a card issued to a client's disposition on a date.
  about: concepts/credit-card
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# credit card

A credit card is a card issued to a client's disposition on a date.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`card`](../tables/card.md); its other columns are on the table page.

## Relationships of its table

- [card.disp_id → disp.disp_id](../mappings/card-disp-id-to-disp.md) (accepted)

## Code lists of its columns

- [`card.type`](../values/card-col-type.md)
