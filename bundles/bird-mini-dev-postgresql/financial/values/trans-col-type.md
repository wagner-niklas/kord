---
type: value_dictionary
title: Codes of trans.type
description: Documented stored codes of trans.type.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/financial/
'@id': values/trans-col-type
'@type': ValueDictionary
isPartOf: ./
page: values/trans-col-type.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/trans#col-type
valuesComplete: false
entry:
- '@id': values/trans-col-type#code-prijem-entry
  '@type': ValueEntry
  code: PRIJEM
  prefLabel: credit
  inScheme: values/trans-col-type
  claim:
  - '@id': values/trans-col-type#code-prijem
    '@type': Claim
    statement: Stored code PRIJEM means credit in trans.type.
    about: values/trans-col-type#code-prijem-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#trans-type]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"PRIJEM" stands for credit'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/trans-col-type#code-vydaj-entry
  '@type': ValueEntry
  code: VYDAJ
  prefLabel: withdrawal
  inScheme: values/trans-col-type
  claim:
  - '@id': values/trans-col-type#code-vydaj
    '@type': Claim
    statement: Stored code VYDAJ means withdrawal in trans.type.
    about: values/trans-col-type#code-vydaj-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#trans-type]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"VYDAJ" stands for withdrawal'
    assessment: {'@type': Assessment, supportState: supported}
---

# Codes of `trans.type`

Source passage: `references/database-description#trans-type`. The column stores 3 distinct values; 1 of them has no documented code here: `VYBER` (16666 rows). Each row states that the stored code has this meaning in `trans.type`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `PRIJEM` | credit | accepted, documented, model-extraction, data check passed | “"PRIJEM" stands for credit” |
| `VYDAJ` | withdrawal | accepted, documented, model-extraction, data check passed | “"VYDAJ" stands for withdrawal” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
