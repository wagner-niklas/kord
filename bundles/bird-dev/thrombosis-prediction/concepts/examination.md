---
type: concept
title: examination
description: An examination is a patient's set of laboratory test results and clinical observations recorded on a specific date.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/thrombosis-prediction/
'@id': concepts/examination
'@type': Concept
isPartOf: ./
page: concepts/examination.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/examination]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/examination#definition
  '@type': Claim
  statement: An examination is a patient's set of laboratory test results and clinical observations recorded on a specific date.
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

An examination is a patient's set of laboratory test results and clinical observations recorded on a specific date.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`Examination`](../tables/examination.md); its other columns are on the table page.

## Relationships of its table

- [Examination.ID → Patient.ID](../mappings/examination-id-to-patient.md) (accepted)

## Code lists of its columns

- [`Examination.KCT`](../values/examination-col-kct.md)
- [`Examination.LAC`](../values/examination-col-lac.md)
- [`Examination.RVVT`](../values/examination-col-rvvt.md)
- [`Examination.Thrombosis`](../values/examination-col-thrombosis.md)

## Open questions about its table

- Which units do the laboratory measurement columns `Examination.aCL IgG`, `Examination.aCL IgM`, `Laboratory.TP`, `Laboratory.ALB`, `Laboratory.UA`, `Laboratory.CRE`, `Laboratory.T-BIL`, `Laboratory.WBC`, `Laboratory.RBC`, `Laboratory.HGB`, `Laboratory.HCT`, `Laboratory.PT`, and `Laboratory.FG` use? ([table page](../tables/examination.md))
- What do the coded or scaled values in `Examination.ANA`, `Examination.ANA Pattern`, `Laboratory.U-PRO`, `Laboratory.RA`, `Laboratory.RNP`, `Laboratory.SM`, `Laboratory.SC170`, `Laboratory.SSA`, `Laboratory.SSB`, and `Laboratory.CENTROMEA` mean? ([table page](../tables/examination.md))
