---
okf_version: '0.3'
title: bird-mini-dev-postgresql thrombosis_prediction
description: Knowledge bundle for writing SQL against the PostgreSQL database thrombosis_prediction (bird-mini-dev-postgresql), built automatically from its schema, data and documentation.
license: CC-BY-SA-4.0
---

# thrombosis_prediction

Automatically built bundle for `thrombosis_prediction` (bird-mini-dev-postgresql). SQL dialect: PostgreSQL. Model proposals are published as candidates with their status; there was no independent human review. The same records are an RDF graph (`graph/context.ttl`, written once the bundle is validated) and, as a conceptual model in RDF/OWL terms, with a class per table and a property per relationship and column ([graph/conceptual-model.ttl](graph/conceptual-model.ttl)).

## Tables

| Table | Rows | One row is |
|---|---|---|
| [`examination`](tables/examination.md) | 106 | A single row represents one examination of a patient, recording laboratory test results, diagnosis, symptoms, and thrombosis status on a specific date. (candidate) |
| [`laboratory`](tables/laboratory.md) | 13908 | Each row represents the laboratory test results for a specific patient on a specific date. (candidate) |
| [`patient`](tables/patient.md) | 1238 | Each row represents one patient identified by a unique ID, with demographic and clinical information such as sex, birth date, and diagnosis. (candidate) |

## Mappings

Relationships between tables: which column refers to which.

- [examination.id → patient.id](mappings/examination-id-to-patient.md) (accepted, declared)
- [laboratory.id → patient.id](mappings/laboratory-id-to-patient.md) (accepted, declared)

## Concepts

- [diagnosis](concepts/diagnosis.md) (candidate): Disease names recorded for a patient in the Patient table and for an examination in the Examination table.
- [examination](concepts/examination.md) (candidate): An examination is a patient's clinical assessment on a specific date that records laboratory test results, diagnosis, symptoms, and thrombosis status.
- [laboratory test result set](concepts/laboratory-test-result-set.md) (candidate): A laboratory test result set is the collection of laboratory test values for a specific patient on a specific date.
- [patient](concepts/patient.md) (candidate): A patient identified by a unique ID, with demographic and clinical information such as sex, birth date, and diagnosis.

## Values

Documented codes of a column and their meaning.

- [`examination.kct`](values/examination-col-kct.md): `+`, `-`
- [`examination.lac`](values/examination-col-lac.md): `+`, `-`
- [`examination.rvvt`](values/examination-col-rvvt.md): `+`, `-`
- [`examination.thrombosis`](values/examination-col-thrombosis.md): `0`, `1`, `2`, `3`
- [`patient.admission`](values/patient-col-admission.md): `+`, `-`
- [`patient.sex`](values/patient-col-sex.md): `F`, `M`

## Rules

Documented calculations, categories and thresholds.

- [albumin normal range](rules/albumin-normal-range.md) (candidate): Normal range: 3.5 < N < 5.5
- [ALP normal range](rules/alp-normal-range.md) (candidate): N < 300
- [anti-scl70 normal range](rules/anti-scl70-normal-range.md) (candidate): Normal range: N= -, +-
- [APTT normal range](rules/aptt-normal-range.md) (candidate): Normal range: N < 45
- [blood glucose normal range](rules/blood-glucose-normal-range.md) (candidate): Normal range: N < 180
- [CPK normal range](rules/cpk-normal-range.md) (candidate): Normal range: N < 250
- [creatinine normal range](rules/creatinine-normal-range.md) (candidate): Normal range: N < 1.5
- [DNA-II normal range](rules/dna-ii-normal-range.md) (candidate): Normal range: N < 8
- [HCT normal range](rules/hct-normal-range.md) (candidate): Normal range: 29 < N < 52
- [IGM normal range](rules/igm-normal-range.md) (candidate): Normal range: 40 < N < 400
- [LDH normal range](rules/ldh-normal-range.md) (candidate): Normal range: N < 500
- [normal platelet range](rules/normal-platelet-range.md) (candidate): Normal range: 100 < N < 400
- [normal range for anti-centromere](rules/normal-range-for-anti-centromere.md) (candidate): Normal range: N= -, +-
- [Normal range for anti-DNA](rules/normal-range-for-anti-dna.md) (candidate): N < 8
- [Normal range for anti-SM](rules/normal-range-for-anti-sm.md) (candidate): Normal range: N= -, +-
- [Normal range for complement 3](rules/normal-range-for-complement-3.md) (candidate): Normal range: N > 35
- [Normal range for complement 4](rules/normal-range-for-complement-4.md) (candidate): Normal range: N > 10
- [Normal range for fibrinogen](rules/normal-range-for-fibrinogen.md) (candidate): Normal range: 150 < N < 450
- [Normal range for GOT](rules/normal-range-for-got.md) (candidate): Normal range: N < 60
- [Normal range for GPT](rules/normal-range-for-gpt.md) (candidate): Normal range: N < 60
- [Normal range for Hemoglobin](rules/normal-range-for-hemoglobin.md) (candidate): 10 < N < 17
- [Normal range for IGA](rules/normal-range-for-iga.md) (candidate): Normal range: 80 < N < 500
- [Normal range for IGG](rules/normal-range-for-igg.md) (candidate): Normal range: 900 < N < 2000
- [Normal range for proteinuria](rules/normal-range-for-proteinuria.md) (candidate): 0 < N < 30
- [normal range for prothrombin time](rules/normal-range-for-prothrombin-time.md) (candidate): Normal range: N < 14
- [Normal range for RA](rules/normal-range-for-ra.md) (candidate): Normal range: N= -, +-
- [Normal range for RBC](rules/normal-range-for-rbc.md) (candidate): Normal range: 3.5 < N < 6.0
- [Normal range for RF](rules/normal-range-for-rf.md) (candidate): Normal range: N < 20
- [Normal range for total bilirubin](rules/normal-range-for-total-bilirubin.md) (candidate): Normal range: N < 2.0
- [normal range for total cholesterol](rules/normal-range-for-total-cholesterol.md) (candidate): Normal range: N < 250
- [normal range for total protein](rules/normal-range-for-total-protein.md) (candidate): Normal range: 6.0 < N < 8.5
- [Normal range for triglyceride](rules/normal-range-for-triglyceride.md) (candidate): Normal range: N < 200
- [normal range for urea nitrogen](rules/normal-range-for-urea-nitrogen.md) (candidate): N < 30
- [normal range for uric acid](rules/normal-range-for-uric-acid.md) (candidate): Normal range: N > 8.0 (Male)N > 6.5 (Female)
- [Normal range for WBC](rules/normal-range-for-wbc.md) (candidate): Normal range: 3.5 < N < 9.0
- [SSA normal range](rules/ssa-normal-range.md) (candidate): Normal range: N= -, +-
- [SSB normal range](rules/ssb-normal-range.md) (candidate): Normal range: N= -, +-

## References

- [Database description files](references/database-description.md): The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
- [Declared PostgreSQL schema](references/database-schema.md): The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
- [Database snapshot](references/database-snapshot.md): Read-only PostgreSQL database public as inspected by this build.
- [Original SQLite schema](references/original-schema.md): The CREATE TABLE statements of the database's original SQLite file thrombosis_prediction.sqlite, from which the PostgreSQL database was made, one passage per table; it declares foreign keys that the PostgreSQL catalog leaves out.

## Policies

A lookup policy is a measurable test of whether a column pair works as a lookup: each referring row finds exactly one row of the referenced table. A relationship page states for each policy whether its measured counts pass it. Passing means the counts fit; it does not show that the relationship is meant.

- [Pipeline optional lookup policy](policies/pipeline-optional-lookup-v1.md): passing means that a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
- [Pipeline required lookup policy](policies/pipeline-required-lookup-v1.md): passing means that every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.

