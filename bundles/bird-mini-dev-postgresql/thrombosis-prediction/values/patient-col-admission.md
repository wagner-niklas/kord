---
type: value_dictionary
title: Codes of patient.admission
description: Documented stored codes of patient.admission.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': values/patient-col-admission
'@type': ValueDictionary
isPartOf: ./
page: values/patient-col-admission.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/patient#col-admission
valuesComplete: false
entry:
- '@id': values/patient-col-admission#code-x-entry
  '@type': ValueEntry
  code: +
  prefLabel: patient was admitted to the hospital
  inScheme: values/patient-col-admission
  claim:
  - '@id': values/patient-col-admission#code-x
    '@type': Claim
    statement: Stored code + means patient was admitted to the hospital in patient.admission.
    about: values/patient-col-admission#code-x-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#patient-admission]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: patient was admitted to the hospital (+) or followed at the outpatient clinic (-)
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/patient-col-admission#code-x-2-entry
  '@type': ValueEntry
  code: '-'
  prefLabel: patient was followed at the outpatient clinic
  inScheme: values/patient-col-admission
  claim:
  - '@id': values/patient-col-admission#code-x-2
    '@type': Claim
    statement: Stored code - means patient was followed at the outpatient clinic in patient.admission.
    about: values/patient-col-admission#code-x-2-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#patient-admission]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: patient was admitted to the hospital (+) or followed at the outpatient clinic (-)
    assessment: {'@type': Assessment, supportState: supported}
---

# Codes of `patient.admission`

Source passage: `references/database-description#patient-admission`. The column stores 4 distinct values; 2 of them have no documented code here: (empty string) (34 rows), `+(` (3 rows). Each row states that the stored code has this meaning in `patient.admission`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `+` | patient was admitted to the hospital | accepted, documented, model-extraction, data check passed | “patient was admitted to the hospital (+) or followed at the outpatient clinic (-)” |
| `-` | patient was followed at the outpatient clinic | accepted, documented, model-extraction, data check passed | “patient was admitted to the hospital (+) or followed at the outpatient clinic (-)” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
