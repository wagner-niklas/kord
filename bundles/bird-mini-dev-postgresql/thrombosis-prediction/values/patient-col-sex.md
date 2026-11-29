---
type: value_dictionary
title: Codes of patient.sex
description: Documented stored codes of patient.sex.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': values/patient-col-sex
'@type': ValueDictionary
isPartOf: ./
page: values/patient-col-sex.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/patient#col-sex
valuesComplete: false
entry:
- '@id': values/patient-col-sex#code-f-entry
  '@type': ValueEntry
  code: F
  prefLabel: female
  inScheme: values/patient-col-sex
  claim:
  - '@id': values/patient-col-sex#code-f
    '@type': Claim
    statement: Stored code F means female in patient.sex.
    about: values/patient-col-sex#code-f-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#patient-sex]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'F: female; M: male'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/patient-col-sex#code-m-entry
  '@type': ValueEntry
  code: M
  prefLabel: male
  inScheme: values/patient-col-sex
  claim:
  - '@id': values/patient-col-sex#code-m
    '@type': Claim
    statement: Stored code M means male in patient.sex.
    about: values/patient-col-sex#code-m-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#patient-sex]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'F: female; M: male'
    assessment: {'@type': Assessment, supportState: supported}
---

# Codes of `patient.sex`

Source passage: `references/database-description#patient-sex`. The column stores 3 distinct values; 1 of them has no documented code here: (empty string) (13 rows). Each row states that the stored code has this meaning in `patient.sex`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `F` | female | accepted, documented, model-extraction, data check passed | “F: female; M: male” |
| `M` | male | accepted, documented, model-extraction, data check passed | “F: female; M: male” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
