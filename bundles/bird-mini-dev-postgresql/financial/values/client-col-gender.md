---
type: value_dictionary
title: Codes of client.gender
description: Documented stored codes of client.gender.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/financial/
'@id': values/client-col-gender
'@type': ValueDictionary
isPartOf: ./
page: values/client-col-gender.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/client#col-gender
valuesComplete: true
entry:
- '@id': values/client-col-gender#code-f-entry
  '@type': ValueEntry
  code: F
  prefLabel: female
  inScheme: values/client-col-gender
  claim:
  - '@id': values/client-col-gender#code-f
    '@type': Claim
    statement: Stored code F means female in client.gender.
    about: values/client-col-gender#code-f-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#client-gender]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: F：female
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/client-col-gender#code-m-entry
  '@type': ValueEntry
  code: M
  prefLabel: male
  inScheme: values/client-col-gender
  claim:
  - '@id': values/client-col-gender#code-m
    '@type': Claim
    statement: Stored code M means male in client.gender.
    about: values/client-col-gender#code-m-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#client-gender]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: M：male
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `client.gender`

Source passage: `references/database-description#client-gender`. All 2 distinct values stored in `client.gender` are documented here. Each row states that the stored code has this meaning in `client.gender`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `F` | female | accepted, documented, model-extraction, data check passed | “F：female” |
| `M` | male | accepted, documented, model-extraction, data check passed | “M：male” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
