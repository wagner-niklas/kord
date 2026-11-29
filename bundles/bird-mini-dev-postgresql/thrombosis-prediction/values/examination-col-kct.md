---
type: value_dictionary
title: Codes of examination.kct
description: Documented stored codes of examination.kct.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': values/examination-col-kct
'@type': ValueDictionary
isPartOf: ./
page: values/examination-col-kct.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/examination#col-kct
valuesComplete: true
entry:
- '@id': values/examination-col-kct#code-x-entry
  '@type': ValueEntry
  code: +
  prefLabel: positive
  inScheme: values/examination-col-kct
  claim:
  - '@id': values/examination-col-kct#code-x
    '@type': Claim
    statement: Stored code + means positive in examination.kct.
    about: values/examination-col-kct#code-x-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#examination-kct]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '+: positive'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/examination-col-kct#code-x-2-entry
  '@type': ValueEntry
  code: '-'
  prefLabel: negative
  inScheme: values/examination-col-kct
  claim:
  - '@id': values/examination-col-kct#code-x-2
    '@type': Claim
    statement: Stored code - means negative in examination.kct.
    about: values/examination-col-kct#code-x-2-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#examination-kct]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '-: negative'
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `examination.kct`

Source passage: `references/database-description#examination-kct`. All 2 distinct values stored in `examination.kct` are documented here. Each row states that the stored code has this meaning in `examination.kct`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `+` | positive | accepted, documented, model-extraction, data check passed | “+: positive” |
| `-` | negative | accepted, documented, model-extraction, data check passed | “-: negative” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
