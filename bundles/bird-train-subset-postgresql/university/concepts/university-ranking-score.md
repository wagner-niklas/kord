---
type: concept
title: university ranking score
description: A university ranking score is the score a university received for a particular ranking criterion in a given year.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/university/
'@id': concepts/university-ranking-score
'@type': Concept
isPartOf: ./
page: concepts/university-ranking-score.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/university-ranking-year]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/university-ranking-score#definition
  '@type': Claim
  statement: A university ranking score is the score a university received for a particular ranking criterion in a given year.
  about: concepts/university-ranking-score
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# university ranking score

A university ranking score is the score a university received for a particular ranking criterion in a given year.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`university_ranking_year`](../tables/university-ranking-year.md); its other columns are on the table page.

## Relationships of its table

- [university_ranking_year.ranking_criteria_id → ranking_criteria.id](../mappings/university-ranking-year-ranking-criteria-id-to-ranking-criteria.md) (accepted)
- [university_ranking_year.university_id → university.id](../mappings/university-ranking-year-university-id-to-university.md) (accepted)

## Open questions about its table

- What does the `year` column in `university_ranking_year` represent? Is it the calendar year in which the ranking was published, the year the ranking data was collected, or some other period? ([table page](../tables/university-ranking-year.md))
