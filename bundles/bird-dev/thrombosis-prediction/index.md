---
okf_version: '0.3'
title: bird-dev thrombosis_prediction
description: Knowledge bundle for writing SQL against the SQLite database thrombosis_prediction (bird-dev), built automatically from its schema, data and documentation.
license: CC-BY-SA-4.0
---

# thrombosis_prediction

Automatically built bundle for `thrombosis_prediction` (bird-dev). SQL dialect: SQLite. Model proposals are published as candidates with their status; there was no independent human review. The same records are an RDF graph (`graph/context.ttl`, written once the bundle is validated) and, as a conceptual model in RDF/OWL terms, with a class per table and a property per relationship and column ([graph/conceptual-model.ttl](graph/conceptual-model.ttl)).

## Tables

| Table | Rows | One row is |
|---|---|---|
| [`Examination`](tables/examination.md) | 806 | A single row represents one examination of a patient, recording laboratory test results and clinical observations at a specific date. (candidate) |
| [`Laboratory`](tables/laboratory.md) | 13908 | A row represents the laboratory test results for one patient on a specific date. (candidate) |
| [`Patient`](tables/patient.md) | 1238 | A single row represents one patient, identified by a unique ID, with demographic and clinical information such as sex, birth date, and diagnosis. (candidate) |

## Mappings

Relationships between tables: which column refers to which.

- [Examination.ID → Patient.ID](mappings/examination-id-to-patient.md) (accepted, declared)
- [Laboratory.ID → Patient.ID](mappings/laboratory-id-to-patient.md) (accepted, declared)

## Concepts

- [diagnosis](concepts/diagnosis.md) (candidate): Disease names recorded for a patient in both the Patient and Examination tables.
- [examination](concepts/examination.md) (candidate): An examination is a patient's set of laboratory test results and clinical observations recorded on a specific date.
- [laboratory test result set](concepts/laboratory-test-result-set.md) (candidate): A laboratory test result set is the collection of laboratory test results for one patient on a specific date.
- [patient](concepts/patient.md) (candidate): A patient identified by a unique ID, with demographic and clinical information such as sex, birth date, and diagnosis.

## Values

Documented codes of a column and their meaning.

- [`Examination.KCT`](values/examination-col-kct.md): `+`, `-`
- [`Examination.LAC`](values/examination-col-lac.md): `+`, `-`
- [`Examination.RVVT`](values/examination-col-rvvt.md): `+`, `-`
- [`Examination.Thrombosis`](values/examination-col-thrombosis.md): `0`, `1`, `2`, `3`
- [`Patient.Admission`](values/patient-col-admission.md): `+`, `-`
- [`Patient.SEX`](values/patient-col-sex.md): `F`, `M`

## Rules

Documented calculations, categories and thresholds.

- [albumin normal range](rules/albumin-normal-range.md) (candidate): 3.5 < N < 5.5
- [CPK normal range](rules/cpk-normal-range.md) (candidate): Normal range: N < 250
- [CRP normal range](rules/crp-normal-range.md) (candidate): N < 1.0
- [LDH normal range](rules/ldh-normal-range.md) (candidate): N < 500
- [Normal range for ALP](rules/normal-range-for-alp.md) (candidate): Normal range: N < 300
- [Normal range for anti-DNA](rules/normal-range-for-anti-dna.md) (candidate): Normal range: N < 8
- [Normal range for APTT](rules/normal-range-for-aptt.md) (candidate): N < 45
- [Normal range for blood glucose](rules/normal-range-for-blood-glucose.md) (candidate): Normal range: N < 180
- [Normal range for complement 3](rules/normal-range-for-complement-3.md) (candidate): Normal range: N > 35
- [Normal range for complement 4](rules/normal-range-for-complement-4.md) (candidate): N > 10
- [Normal range for creatinine](rules/normal-range-for-creatinine.md) (candidate): Normal range: N < 1.5
- [Normal range for DNA-II](rules/normal-range-for-dna-ii.md) (candidate): Normal range: N < 8
- [Normal range for fibrinogen](rules/normal-range-for-fibrinogen.md) (candidate): Normal range: 150 < N < 450
- [Normal range for GOT](rules/normal-range-for-got.md) (candidate): Normal range: N < 60
- [Normal range for GPT](rules/normal-range-for-gpt.md) (candidate): Normal range: N < 60
- [Normal range for HCT](rules/normal-range-for-hct.md) (candidate): Normal range: 29 < N < 52
- [Normal range for Hemoglobin](rules/normal-range-for-hemoglobin.md) (candidate): Normal range: 10 < N < 17
- [Normal range for IGA](rules/normal-range-for-iga.md) (candidate): Normal range: 80 < N < 500
- [Normal range for IGG](rules/normal-range-for-igg.md) (candidate): Normal range: 900 < N < 2000
- [Normal range for IGM](rules/normal-range-for-igm.md) (candidate): Normal range: 40 < N < 400
- [Normal range for platelet count](rules/normal-range-for-platelet-count.md) (candidate): Normal range: 100 < N < 400
- [Normal range for proteinuria](rules/normal-range-for-proteinuria.md) (candidate): Normal range: 0 < N < 30
- [Normal range for prothrombin time](rules/normal-range-for-prothrombin-time.md) (candidate): Normal range: N < 14
- [Normal range for RBC](rules/normal-range-for-rbc.md) (candidate): Normal range: 3.5 < N < 6.0
- [Normal range for RF](rules/normal-range-for-rf.md) (candidate): Normal range: N < 20
- [Normal range for total cholesterol](rules/normal-range-for-total-cholesterol.md) (candidate): Normal range: N < 250
- [normal range for total protein](rules/normal-range-for-total-protein.md) (candidate): 6.0 < N < 8.5
- [Normal range for triglyceride](rules/normal-range-for-triglyceride.md) (candidate): Normal range: N < 200
- [Normal range for urea nitrogen](rules/normal-range-for-urea-nitrogen.md) (candidate): N < 30
- [Normal range for uric acid](rules/normal-range-for-uric-acid.md) (candidate): Normal range: N > 8.0 (Male)N > 6.5 (Female)
- [Normal range for WBC](rules/normal-range-for-wbc.md) (candidate): Normal range: 3.5 < N < 9.0
- [total bilirubin normal range](rules/total-bilirubin-normal-range.md) (candidate): Normal range: N < 2.0

## References

- [Database description files](references/database-description.md): The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
- [Declared SQLite schema](references/database-schema.md): The CREATE statements of the database as stored in its SQLite catalog, one passage per table.
- [Database snapshot](references/database-snapshot.md): Read-only SQLite file thrombosis_prediction.sqlite as inspected by this build.

## Policies

A lookup policy is a measurable test of whether a column pair works as a lookup: each referring row finds exactly one row of the referenced table. A relationship page states for each policy whether its measured counts pass it. Passing means the counts fit; it does not show that the relationship is meant.

- [Pipeline optional lookup policy](policies/pipeline-optional-lookup-v1.md): passing means that a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
- [Pipeline required lookup policy](policies/pipeline-required-lookup-v1.md): passing means that every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.

