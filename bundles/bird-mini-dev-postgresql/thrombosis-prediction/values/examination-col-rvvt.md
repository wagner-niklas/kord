---
type: value_dictionary
title: Codes of examination.rvvt
description: Documented stored codes of examination.rvvt.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': values/examination-col-rvvt
'@type': ValueDictionary
isPartOf: ./
page: values/examination-col-rvvt.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/examination#col-rvvt
valuesComplete: true
entry:
- '@id': values/examination-col-rvvt#code-x-entry
  '@type': ValueEntry
  code: +
  prefLabel: positive
  inScheme: values/examination-col-rvvt
  claim:
  - '@id': values/examination-col-rvvt#code-x
    '@type': Claim
    statement: Stored code + means positive in examination.rvvt.
    about: values/examination-col-rvvt#code-x-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#examination-rvvt]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '+: positive'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/examination-col-rvvt#code-x-2-entry
  '@type': ValueEntry
  code: '-'
  prefLabel: negative
  inScheme: values/examination-col-rvvt
  claim:
  - '@id': values/examination-col-rvvt#code-x-2
    '@type': Claim
    statement: Stored code - means negative in examination.rvvt.
    about: values/examination-col-rvvt#code-x-2-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#examination-rvvt]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '-: negative'
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `examination.rvvt`

Source passage: `references/database-description#examination-rvvt`. All 2 distinct values stored in `examination.rvvt` are documented here. Each row states that the stored code has this meaning in `examination.rvvt`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `+` | positive | accepted, documented, model-extraction, data check passed | “+: positive” |
| `-` | negative | accepted, documented, model-extraction, data check passed | “-: negative” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
