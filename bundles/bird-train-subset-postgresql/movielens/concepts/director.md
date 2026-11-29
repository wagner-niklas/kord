---
type: concept
title: director
description: A director identified by a unique director ID, with quality rating and average revenue.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/movielens/
'@id': concepts/director
'@type': Concept
isPartOf: ./
page: concepts/director.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/directors]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/movies2directors#col-directorid
  scopeTable: tables/movies2directors
  role: reference
  description: director assigned to the movie
  label: movies2directors.directorid
claim:
- '@id': concepts/director#definition
  '@type': Claim
  statement: A director identified by a unique director ID, with quality rating and average revenue.
  about: concepts/director
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#directors-directorid]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: unique identification number of actors directors
  assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The concept definition and row meaning describe a director, but the quoted passage says ''unique identification number of actors directors'', which is ambiguous and mentions actors; the quote does not cleanly support the director-only concept.'}
---

# director

A director identified by a unique director ID, with quality rating and average revenue.

Note: Critic: The concept definition and row meaning describe a director, but the quoted passage says 'unique identification number of actors directors', which is ambiguous and mentions actors; the quote does not cleanly support the director-only concept.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#directors-directorid`](../references/database-description.md#directors-directorid): “unique identification number of actors directors”

Instances: rows of [`directors`](../tables/directors.md); its other columns are on the table page.

## Columns

- [`movies2directors.directorid`](../tables/movies2directors.md) (reference): director assigned to the movie. Refers to `directors` through [mappings/movies2directors-directorid-to-directors](../mappings/movies2directors-directorid-to-directors.md) (accepted).

## Relationships of its table

- [movies2directors.directorid → directors.directorid](../mappings/movies2directors-directorid-to-directors.md) (accepted)
