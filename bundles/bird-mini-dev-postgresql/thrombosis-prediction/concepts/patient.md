---
type: concept
title: patient
description: A patient identified by a unique ID, with demographic and clinical information such as sex, birth date, and diagnosis.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': concepts/patient
'@type': Concept
isPartOf: ./
page: concepts/patient.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/patient]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/examination#col-id
  scopeTable: tables/examination
  role: reference
  description: patient who underwent the examination
  label: examination.id
- '@type': Mapping
  mapsColumn: tables/laboratory#col-id
  scopeTable: tables/laboratory
  role: reference
  description: patient whose laboratory tests were performed
  label: laboratory.id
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

Instances: rows of [`patient`](../tables/patient.md); its other columns are on the table page.

## Columns

- [`examination.id`](../tables/examination.md) (reference): patient who underwent the examination. Refers to `patient` through [mappings/examination-id-to-patient](../mappings/examination-id-to-patient.md) (accepted).
- [`laboratory.id`](../tables/laboratory.md) (reference): patient whose laboratory tests were performed. Refers to `patient` through [mappings/laboratory-id-to-patient](../mappings/laboratory-id-to-patient.md) (accepted).

## Relationships of its table

- [examination.id → patient.id](../mappings/examination-id-to-patient.md) (accepted)
- [laboratory.id → patient.id](../mappings/laboratory-id-to-patient.md) (accepted)

## Code lists of its columns

- [`patient.admission`](../values/patient-col-admission.md)
- [`patient.sex`](../values/patient-col-sex.md)

## Open questions about its table

- Which of `patient.birthday`, `patient.description`, and `patient.First Date` is the date a patient first came to the hospital? ([table page](../tables/patient.md))
