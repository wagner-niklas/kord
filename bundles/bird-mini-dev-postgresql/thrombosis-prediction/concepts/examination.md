---
type: concept
title: examination
description: An examination is a patient's clinical assessment on a specific date that records laboratory test results, diagnosis, symptoms, and thrombosis status.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': concepts/examination
'@type': Concept
isPartOf: ./
page: concepts/examination.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/examination]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/examination#definition
  '@type': Claim
  statement: An examination is a patient's clinical assessment on a specific date that records laboratory test results, diagnosis, symptoms, and thrombosis status.
  about: concepts/examination
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# examination

An examination is a patient's clinical assessment on a specific date that records laboratory test results, diagnosis, symptoms, and thrombosis status.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`examination`](../tables/examination.md); its other columns are on the table page.

## Relationships of its table

- [examination.id → patient.id](../mappings/examination-id-to-patient.md) (accepted)

## Code lists of its columns

- [`examination.kct`](../values/examination-col-kct.md)
- [`examination.lac`](../values/examination-col-lac.md)
- [`examination.rvvt`](../values/examination-col-rvvt.md)
- [`examination.thrombosis`](../values/examination-col-thrombosis.md)

## Open questions about its table

- Which units do the antibody concentration columns `examination.aCL IgG` and `examination.aCL IgM` use? ([table page](../tables/examination.md))
- What do the integer values in `examination.ana` represent (e.g., titer steps, concentration, or a coded scale)? ([table page](../tables/examination.md))
- What do the text values in `examination.ANA Pattern` (e.g., 'S', 'P', 'P,S') stand for? ([table page](../tables/examination.md))
- What do the text values in `examination.symptoms` (e.g., 'Apo', 'CNS lupus', 'AMI') mean? ([table page](../tables/examination.md))
