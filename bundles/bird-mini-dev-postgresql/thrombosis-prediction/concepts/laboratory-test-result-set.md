---
type: concept
title: laboratory test result set
description: A laboratory test result set is the collection of laboratory test values for a specific patient on a specific date.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': concepts/laboratory-test-result-set
'@type': Concept
isPartOf: ./
page: concepts/laboratory-test-result-set.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/laboratory]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/laboratory-test-result-set#definition
  '@type': Claim
  statement: A laboratory test result set is the collection of laboratory test values for a specific patient on a specific date.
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

A laboratory test result set is the collection of laboratory test values for a specific patient on a specific date.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`laboratory`](../tables/laboratory.md); its other columns are on the table page.

## Rules computed per laboratory test result set

- [Normal range for GOT](../rules/normal-range-for-got.md) (candidate): Normal range: N < 60
- [Normal range for GPT](../rules/normal-range-for-gpt.md) (candidate): Normal range: N < 60
- [LDH normal range](../rules/ldh-normal-range.md) (candidate): Normal range: N < 500
- [ALP normal range](../rules/alp-normal-range.md) (candidate): N < 300
- [normal range for total protein](../rules/normal-range-for-total-protein.md) (candidate): Normal range: 6.0 < N < 8.5
- [albumin normal range](../rules/albumin-normal-range.md) (candidate): Normal range: 3.5 < N < 5.5
- [normal range for urea nitrogen](../rules/normal-range-for-urea-nitrogen.md) (candidate): N < 30
- [creatinine normal range](../rules/creatinine-normal-range.md) (candidate): Normal range: N < 1.5
- [Normal range for total bilirubin](../rules/normal-range-for-total-bilirubin.md) (candidate): Normal range: N < 2.0
- [normal range for total cholesterol](../rules/normal-range-for-total-cholesterol.md) (candidate): Normal range: N < 250
- [Normal range for triglyceride](../rules/normal-range-for-triglyceride.md) (candidate): Normal range: N < 200
- [CPK normal range](../rules/cpk-normal-range.md) (candidate): Normal range: N < 250
- [blood glucose normal range](../rules/blood-glucose-normal-range.md) (candidate): Normal range: N < 180
- [Normal range for WBC](../rules/normal-range-for-wbc.md) (candidate): Normal range: 3.5 < N < 9.0
- [Normal range for RBC](../rules/normal-range-for-rbc.md) (candidate): Normal range: 3.5 < N < 6.0
- [Normal range for Hemoglobin](../rules/normal-range-for-hemoglobin.md) (candidate): 10 < N < 17
- [HCT normal range](../rules/hct-normal-range.md) (candidate): Normal range: 29 < N < 52
- [normal platelet range](../rules/normal-platelet-range.md) (candidate): Normal range: 100 < N < 400
- [normal range for prothrombin time](../rules/normal-range-for-prothrombin-time.md) (candidate): Normal range: N < 14
- [APTT normal range](../rules/aptt-normal-range.md) (candidate): Normal range: N < 45
- [Normal range for fibrinogen](../rules/normal-range-for-fibrinogen.md) (candidate): Normal range: 150 < N < 450
- [Normal range for proteinuria](../rules/normal-range-for-proteinuria.md) (candidate): 0 < N < 30
- [Normal range for IGG](../rules/normal-range-for-igg.md) (candidate): Normal range: 900 < N < 2000
- [Normal range for IGA](../rules/normal-range-for-iga.md) (candidate): Normal range: 80 < N < 500
- [IGM normal range](../rules/igm-normal-range.md) (candidate): Normal range: 40 < N < 400
- [Normal range for RA](../rules/normal-range-for-ra.md) (candidate): Normal range: N= -, +-
- [Normal range for RF](../rules/normal-range-for-rf.md) (candidate): Normal range: N < 20
- [Normal range for complement 3](../rules/normal-range-for-complement-3.md) (candidate): Normal range: N > 35
- [Normal range for complement 4](../rules/normal-range-for-complement-4.md) (candidate): Normal range: N > 10
- [Normal range for anti-SM](../rules/normal-range-for-anti-sm.md) (candidate): Normal range: N= -, +-
- [anti-scl70 normal range](../rules/anti-scl70-normal-range.md) (candidate): Normal range: N= -, +-
- [SSA normal range](../rules/ssa-normal-range.md) (candidate): Normal range: N= -, +-
- [SSB normal range](../rules/ssb-normal-range.md) (candidate): Normal range: N= -, +-
- [normal range for anti-centromere](../rules/normal-range-for-anti-centromere.md) (candidate): Normal range: N= -, +-
- [Normal range for anti-DNA](../rules/normal-range-for-anti-dna.md) (candidate): N < 8
- [DNA-II normal range](../rules/dna-ii-normal-range.md) (candidate): Normal range: N < 8

## Relationships of its table

- [laboratory.id → patient.id](../mappings/laboratory-id-to-patient.md) (accepted)

## Open questions about its table

- Which units do the laboratory measurement columns `laboratory.tp`, `laboratory.alb`, `laboratory.ua`, `laboratory.cre`, `laboratory.T-BIL`, `laboratory.wbc`, `laboratory.rbc`, `laboratory.hgb`, `laboratory.hct`, `laboratory.pt`, and `laboratory.fg` use? ([table page](../tables/laboratory.md))
- What do the text values in `laboratory.U-PRO`, `laboratory.ra`, `laboratory.rnp`, `laboratory.sm`, `laboratory.sc170`, `laboratory.ssa`, `laboratory.ssb`, and `laboratory.centromea` represent (e.g., negative/positive scale, titer, or other codes)? ([table page](../tables/laboratory.md))
- What do the values in `laboratory.pic`, `laboratory.tat`, and `laboratory.tat2` measure, and in which units? ([table page](../tables/laboratory.md))
