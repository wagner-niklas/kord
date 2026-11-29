---
type: concept
title: hero attribute value
description: A hero attribute value is the value of a specific attribute for a specific hero.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/superhero/
'@id': concepts/hero-attribute-value
'@type': Concept
isPartOf: ./
page: concepts/hero-attribute-value.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/hero-attribute]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/hero-attribute-value#definition
  '@type': Claim
  statement: A hero attribute value is the value of a specific attribute for a specific hero.
  about: concepts/hero-attribute-value
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# hero attribute value

A hero attribute value is the value of a specific attribute for a specific hero.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`hero_attribute`](../tables/hero-attribute.md); its other columns are on the table page.

## Relationships of its table

- [hero_attribute.attribute_id → attribute.id](../mappings/hero-attribute-attribute-id-to-attribute.md) (accepted)
- [hero_attribute.hero_id → superhero.id](../mappings/hero-attribute-hero-id-to-superhero.md) (accepted)

## Open questions about its table

- What is the scale and direction of `hero_attribute.attribute_value`? ([table page](../tables/hero-attribute.md))
