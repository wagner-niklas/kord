---
type: concept
title: tag
description: A tag is a label used in the community, with a name, usage count, and optional links to its excerpt and wiki posts.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/codebase-community/
'@id': concepts/tag
'@type': Concept
isPartOf: ./
page: concepts/tag.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/tags]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/tags#col-tagname
  scopeTable: tables/tags
  role: label
  description: name of the tag, derived from the column name and its distinct values, not stated by a document or the model
  label: tags.TagName
claim:
- '@id': concepts/tag#definition
  '@type': Claim
  statement: A tag is a label used in the community, with a name, usage count, and optional links to its excerpt and wiki posts.
  about: concepts/tag
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# tag

A tag is a label used in the community, with a name, usage count, and optional links to its excerpt and wiki posts.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`tags`](../tables/tags.md), named by `TagName`; its other columns are on the table page.

## Columns

- [`tags.TagName`](../tables/tags.md) (label): name of the tag, derived from the column name and its distinct values, not stated by a document or the model.

## Relationships of its table

- [tags.ExcerptPostId → posts.Id](../mappings/tags-excerptpostid-to-posts.md) (accepted)
- [tags.WikiPostId → posts.Id](../mappings/tags-wikipostid-to-posts.md) (candidate)
