---
type: concept
title: laboratory test result set
description: A laboratory test result set is the collection of laboratory test results for one patient on a specific date.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/thrombosis-prediction/
'@id': concepts/laboratory-test-result-set
'@type': Concept
isPartOf: ./
page: concepts/laboratory-test-result-set.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/laboratory]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/laboratory-test-result-set#definition
  '@type': Claim
  statement: A laboratory test result set is the collection of laboratory test results for one patient on a specific date.
  about: concepts/laboratory-test-result-set
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# laboratory test result set

A laboratory test result set is the collection of laboratory test results for one patient on a specific date.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`Laboratory`](../tables/laboratory.md); its other columns are on the table page.

## Rules computed per laboratory test result set

- [Normal range for GOT](../rules/normal-range-for-got.md) (candidate): Normal range: N < 60
- [Normal range for GPT](../rules/normal-range-for-gpt.md) (candidate): Normal range: N < 60
- [LDH normal range](../rules/ldh-normal-range.md) (candidate): N < 500
- [Normal range for ALP](../rules/normal-range-for-alp.md) (candidate): Normal range: N < 300
- [normal range for total protein](../rules/normal-range-for-total-protein.md) (candidate): 6.0 < N < 8.5
- [albumin normal range](../rules/albumin-normal-range.md) (candidate): 3.5 < N < 5.5
- [Normal range for urea nitrogen](../rules/normal-range-for-urea-nitrogen.md) (candidate): N < 30
- [Normal range for creatinine](../rules/normal-range-for-creatinine.md) (candidate): Normal range: N < 1.5
- [total bilirubin normal range](../rules/total-bilirubin-normal-range.md) (candidate): Normal range: N < 2.0
- [Normal range for total cholesterol](../rules/normal-range-for-total-cholesterol.md) (candidate): Normal range: N < 250
- [Normal range for triglyceride](../rules/normal-range-for-triglyceride.md) (candidate): Normal range: N < 200
- [CPK normal range](../rules/cpk-normal-range.md) (candidate): Normal range: N < 250
- [Normal range for blood glucose](../rules/normal-range-for-blood-glucose.md) (candidate): Normal range: N < 180
- [Normal range for WBC](../rules/normal-range-for-wbc.md) (candidate): Normal range: 3.5 < N < 9.0
- [Normal range for RBC](../rules/normal-range-for-rbc.md) (candidate): Normal range: 3.5 < N < 6.0
- [Normal range for Hemoglobin](../rules/normal-range-for-hemoglobin.md) (candidate): Normal range: 10 < N < 17
- [Normal range for HCT](../rules/normal-range-for-hct.md) (candidate): Normal range: 29 < N < 52
- [Normal range for platelet count](../rules/normal-range-for-platelet-count.md) (candidate): Normal range: 100 < N < 400
- [Normal range for prothrombin time](../rules/normal-range-for-prothrombin-time.md) (candidate): Normal range: N < 14
- [Normal range for APTT](../rules/normal-range-for-aptt.md) (candidate): N < 45
- [Normal range for fibrinogen](../rules/normal-range-for-fibrinogen.md) (candidate): Normal range: 150 < N < 450
- [Normal range for proteinuria](../rules/normal-range-for-proteinuria.md) (candidate): Normal range: 0 < N < 30
- [Normal range for IGG](../rules/normal-range-for-igg.md) (candidate): Normal range: 900 < N < 2000
- [Normal range for IGA](../rules/normal-range-for-iga.md) (candidate): Normal range: 80 < N < 500
- [Normal range for IGM](../rules/normal-range-for-igm.md) (candidate): Normal range: 40 < N < 400
- [CRP normal range](../rules/crp-normal-range.md) (candidate): N < 1.0
- [Normal range for RF](../rules/normal-range-for-rf.md) (candidate): Normal range: N < 20
- [Normal range for complement 3](../rules/normal-range-for-complement-3.md) (candidate): Normal range: N > 35
- [Normal range for complement 4](../rules/normal-range-for-complement-4.md) (candidate): N > 10
- [Normal range for anti-DNA](../rules/normal-range-for-anti-dna.md) (candidate): Normal range: N < 8
- [Normal range for DNA-II](../rules/normal-range-for-dna-ii.md) (candidate): Normal range: N < 8

## Relationships of its table

- [Laboratory.ID → Patient.ID](../mappings/laboratory-id-to-patient.md) (accepted)

## Open questions about its table

- What do the values in `Laboratory.PIC`, `Laboratory.TAT`, and `Laboratory.TAT2` represent? ([table page](../tables/laboratory.md))
