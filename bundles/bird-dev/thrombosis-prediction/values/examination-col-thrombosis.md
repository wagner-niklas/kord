---
type: value_dictionary
title: Codes of Examination.Thrombosis
description: Documented stored codes of Examination.Thrombosis.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/thrombosis-prediction/
'@id': values/examination-col-thrombosis
'@type': ValueDictionary
isPartOf: ./
page: values/examination-col-thrombosis.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/examination#col-thrombosis
valuesComplete: true
entry:
- '@id': values/examination-col-thrombosis#code-0-entry
  '@type': ValueEntry
  code: '0'
  prefLabel: negative (no thrombosis)
  inScheme: values/examination-col-thrombosis
  claim:
  - '@id': values/examination-col-thrombosis#code-0
    '@type': Claim
    statement: Stored code 0 means negative (no thrombosis) in Examination.Thrombosis.
    about: values/examination-col-thrombosis#code-0-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#examination-thrombosis]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '0: negative (no thrombosis)'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/examination-col-thrombosis#code-1-entry
  '@type': ValueEntry
  code: '1'
  prefLabel: positive (the most serious)
  inScheme: values/examination-col-thrombosis
  claim:
  - '@id': values/examination-col-thrombosis#code-1
    '@type': Claim
    statement: Stored code 1 means positive (the most serious) in Examination.Thrombosis.
    about: values/examination-col-thrombosis#code-1-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#examination-thrombosis]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '1: positive (the most serious)'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/examination-col-thrombosis#code-2-entry
  '@type': ValueEntry
  code: '2'
  prefLabel: positive (severe)
  inScheme: values/examination-col-thrombosis
  claim:
  - '@id': values/examination-col-thrombosis#code-2
    '@type': Claim
    statement: Stored code 2 means positive (severe) in Examination.Thrombosis.
    about: values/examination-col-thrombosis#code-2-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#examination-thrombosis]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '2: positive (severe)3: positive (mild)'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/examination-col-thrombosis#code-3-entry
  '@type': ValueEntry
  code: '3'
  prefLabel: positive (mild)
  inScheme: values/examination-col-thrombosis
  claim:
  - '@id': values/examination-col-thrombosis#code-3
    '@type': Claim
    statement: Stored code 3 means positive (mild) in Examination.Thrombosis.
    about: values/examination-col-thrombosis#code-3-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#examination-thrombosis]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '2: positive (severe)3: positive (mild)'
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `Examination.Thrombosis`

Source passage: `references/database-description#examination-thrombosis`. All 4 distinct values stored in `Examination.Thrombosis` are documented here. Each row states that the stored code has this meaning in `Examination.Thrombosis`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `0` | negative (no thrombosis) | accepted, documented, model-extraction, data check passed | “0: negative (no thrombosis)” |
| `1` | positive (the most serious) | accepted, documented, model-extraction, data check passed | “1: positive (the most serious)” |
| `2` | positive (severe) | accepted, documented, model-extraction, data check passed | “2: positive (severe)3: positive (mild)” |
| `3` | positive (mild) | accepted, documented, model-extraction, data check passed | “2: positive (severe)3: positive (mild)” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
