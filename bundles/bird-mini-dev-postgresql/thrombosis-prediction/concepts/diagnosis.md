---
type: concept
title: diagnosis
description: Disease names recorded for a patient in the Patient table and for an examination in the Examination table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': concepts/diagnosis
'@type': Concept
isPartOf: ./
page: concepts/diagnosis.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/patient#col-diagnosis
  scopeTable: tables/patient
  role: label
  description: disease names of the patient
  label: patient.diagnosis
- '@type': Mapping
  mapsColumn: tables/examination#col-diagnosis
  scopeTable: tables/examination
  role: label
  description: disease names recorded during the examination
  label: examination.diagnosis
claim:
- '@id': concepts/diagnosis#definition
  '@type': Claim
  statement: Disease names recorded for a patient in the Patient table and for an examination in the Examination table.
  about: concepts/diagnosis
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#patient-diagnosis]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: disease names
  assessment: {'@type': Assessment, supportState: supported}
---

# diagnosis

Disease names recorded for a patient in the Patient table and for an examination in the Examination table.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#patient-diagnosis`](../references/database-description.md#patient-diagnosis): “disease names”

## Columns

- [`patient.diagnosis`](../tables/patient.md) (label): disease names of the patient. Reached from `examination` via `id` ([mappings/examination-id-to-patient](../mappings/examination-id-to-patient.md), accepted); `laboratory` via `id` ([mappings/laboratory-id-to-patient](../mappings/laboratory-id-to-patient.md), accepted).
- [`examination.diagnosis`](../tables/examination.md) (label): disease names recorded during the examination.

The label, measurement and time columns of different tables are not interchangeable: each gives the value of its own table, reached through its own relationship path. The shared concept is no join condition.
