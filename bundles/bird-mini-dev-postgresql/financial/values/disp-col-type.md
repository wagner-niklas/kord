---
type: value_dictionary
title: Codes of disp.type
description: Documented stored codes of disp.type.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/financial/
'@id': values/disp-col-type
'@type': ValueDictionary
isPartOf: ./
page: values/disp-col-type.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/disp#col-type
valuesComplete: true
entry:
- '@id': values/disp-col-type#code-owner-entry
  '@type': ValueEntry
  code: OWNER
  prefLabel: OWNER
  inScheme: values/disp-col-type
  claim:
  - '@id': values/disp-col-type#code-owner
    '@type': Claim
    statement: OWNER is a documented value of disp.type; the documentation gives no separate meaning.
    about: values/disp-col-type#code-owner-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#disp-type]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"OWNER" : "USER" : "DISPONENT"'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/disp-col-type#code-user-entry
  '@type': ValueEntry
  code: USER
  prefLabel: USER
  inScheme: values/disp-col-type
  claim:
  - '@id': values/disp-col-type#code-user
    '@type': Claim
    statement: USER is a documented value of disp.type; the documentation gives no separate meaning.
    about: values/disp-col-type#code-user-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#disp-type]
    lifecycle: candidate
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: not-possible
    quote: '"OWNER" : "USER" : "DISPONENT"'
    assessment: {'@type': Assessment, supportState: supported, rationale: The documented value does not occur among the stored values.}
- '@id': values/disp-col-type#code-disponent-entry
  '@type': ValueEntry
  code: DISPONENT
  prefLabel: DISPONENT
  inScheme: values/disp-col-type
  claim:
  - '@id': values/disp-col-type#code-disponent
    '@type': Claim
    statement: DISPONENT is a documented value of disp.type; the documentation gives no separate meaning.
    about: values/disp-col-type#code-disponent-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#disp-type]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"OWNER" : "USER" : "DISPONENT"'
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `disp.type`

Source passage: `references/database-description#disp-type`. All 2 distinct values stored in `disp.type` are documented here. Each row states that the stored code has this meaning in `disp.type`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `OWNER` | (value only) | accepted, documented, model-extraction, data check passed | “"OWNER" : "USER" : "DISPONENT"” |
| `USER` | (value only) | candidate, documented, model-extraction, data check not-possible | “"OWNER" : "USER" : "DISPONENT"” Note: The documented value does not occur among the stored values. |
| `DISPONENT` | (value only) | accepted, documented, model-extraction, data check passed | “"OWNER" : "USER" : "DISPONENT"” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
