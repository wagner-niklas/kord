---
type: concept
title: enrollment
description: The number of students enrolled, recorded in the FRPM table for different grade and age ranges and in the SAT scores table for grades 1-12.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/california-schools/
'@id': concepts/enrollment
'@type': Concept
isPartOf: ./
page: concepts/enrollment.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/frpm#col-enrollment-k-12
  scopeTable: tables/frpm
  role: measurement
  description: number of students enrolled in grades K-12
  label: frpm.Enrollment (K-12)
- '@type': Mapping
  mapsColumn: tables/frpm#col-enrollment-ages-5-17
  scopeTable: tables/frpm
  role: measurement
  description: number of students enrolled who are between the ages of 5 and 17
  label: frpm.Enrollment (Ages 5-17)
- '@type': Mapping
  mapsColumn: tables/satscores#col-enroll12
  scopeTable: tables/satscores
  role: measurement
  description: enrollment count for grades 1 through 12
  label: satscores.enroll12
claim:
- '@id': concepts/enrollment#definition
  '@type': Claim
  statement: The number of students enrolled, recorded in the FRPM table for different grade and age ranges and in the SAT scores table for grades 1-12.
  about: concepts/enrollment
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# enrollment

The number of students enrolled, recorded in the FRPM table for different grade and age ranges and in the SAT scores table for grades 1-12.

Status: candidate, hypothesized, model-proposal.

## Columns

- [`frpm.Enrollment (K-12)`](../tables/frpm.md) (measurement): number of students enrolled in grades K-12.
- [`frpm.Enrollment (Ages 5-17)`](../tables/frpm.md) (measurement): number of students enrolled who are between the ages of 5 and 17.
- [`satscores.enroll12`](../tables/satscores.md) (measurement): enrollment count for grades 1 through 12.

The label, measurement and time columns of different tables are not interchangeable: each gives the value of its own table, reached through its own relationship path. The shared concept is no join condition.
