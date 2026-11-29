---
type: concept
title: hero power assignment
description: A hero power assignment is the assignment of a power to a hero.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/superhero/
'@id': concepts/hero-power-assignment
'@type': Concept
isPartOf: ./
page: concepts/hero-power-assignment.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/hero-power]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/hero-power-assignment#definition
  '@type': Claim
  statement: A hero power assignment is the assignment of a power to a hero.
  about: concepts/hero-power-assignment
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# hero power assignment

A hero power assignment is the assignment of a power to a hero.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`hero_power`](../tables/hero-power.md); its other columns are on the table page.

## Relationships of its table

- [hero_power.hero_id → superhero.id](../mappings/hero-power-hero-id-to-superhero.md) (accepted)
- [hero_power.power_id → superpower.id](../mappings/hero-power-power-id-to-superpower.md) (accepted)
