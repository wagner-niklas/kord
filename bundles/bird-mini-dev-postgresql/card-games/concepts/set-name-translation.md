---
type: concept
title: set name translation
description: A set name translation is the translated name of a card set into a specific language.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/card-games/
'@id': concepts/set-name-translation
'@type': Concept
isPartOf: ./
page: concepts/set-name-translation.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/set-translations]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/set-name-translation#definition
  '@type': Claim
  statement: A set name translation is the translated name of a card set into a specific language.
  about: concepts/set-name-translation
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# set name translation

A set name translation is the translated name of a card set into a specific language.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`set_translations`](../tables/set-translations.md); its other columns are on the table page.

## Relationships of its table

- [set_translations.setcode → sets.code](../mappings/set-translations-setcode-to-sets.md) (accepted)
