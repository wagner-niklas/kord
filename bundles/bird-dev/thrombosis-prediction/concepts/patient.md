---
type: concept
title: patient
description: A patient identified by a unique ID, with demographic and clinical information such as sex, birth date, and diagnosis.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/thrombosis-prediction/
'@id': concepts/patient
'@type': Concept
isPartOf: ./
page: concepts/patient.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/patient]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/examination#col-id
  scopeTable: tables/examination
  role: reference
  description: patient who underwent the examination
  label: Examination.ID
- '@type': Mapping
  mapsColumn: tables/laboratory#col-id
  scopeTable: tables/laboratory
  role: reference
  description: patient whose laboratory results are recorded
  label: Laboratory.ID
claim:
- '@id': concepts/patient#definition
  '@type': Claim
  statement: A patient identified by a unique ID, with demographic and clinical information such as sex, birth date, and diagnosis.
  about: concepts/patient
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#patient-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: identification of the patient
  assessment: {'@type': Assessment, supportState: supported}
---

# patient

A patient identified by a unique ID, with demographic and clinical information such as sex, birth date, and diagnosis.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#patient-id`](../references/database-description.md#patient-id): “identification of the patient”

Instances: rows of [`Patient`](../tables/patient.md); its other columns are on the table page.

## Columns

- [`Examination.ID`](../tables/examination.md) (reference): patient who underwent the examination. Refers to `Patient` through [mappings/examination-id-to-patient](../mappings/examination-id-to-patient.md) (accepted).
- [`Laboratory.ID`](../tables/laboratory.md) (reference): patient whose laboratory results are recorded. Refers to `Patient` through [mappings/laboratory-id-to-patient](../mappings/laboratory-id-to-patient.md) (accepted).

## Relationships of its table

- [Examination.ID → Patient.ID](../mappings/examination-id-to-patient.md) (accepted)
- [Laboratory.ID → Patient.ID](../mappings/laboratory-id-to-patient.md) (accepted)

## Code lists of its columns

- [`Patient.Admission`](../values/patient-col-admission.md)
- [`Patient.SEX`](../values/patient-col-sex.md)

## Open questions about its table

- Which of `Patient.Birthday`, `Patient.Description`, and `Patient.First Date` is the relevant date for a patient's record, and what does `Patient.Description` actually represent? ([table page](../tables/patient.md))
