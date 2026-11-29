---
type: value_dictionary
title: Codes of schools.charter
description: Documented stored codes of schools.charter.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/california-schools/
'@id': values/schools-col-charter
'@type': ValueDictionary
isPartOf: ./
page: values/schools-col-charter.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/schools#col-charter
valuesComplete: true
entry:
- '@id': values/schools-col-charter#code-1-entry
  '@type': ValueEntry
  code: '1'
  prefLabel: The school is a charter
  inScheme: values/schools-col-charter
  claim:
  - '@id': values/schools-col-charter#code-1
    '@type': Claim
    statement: Stored code 1 means The school is a charter in schools.charter.
    about: values/schools-col-charter#code-1-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#schools-charter]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 1 = The school is a charter
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/schools-col-charter#code-0-entry
  '@type': ValueEntry
  code: '0'
  prefLabel: The school is not a charter
  inScheme: values/schools-col-charter
  claim:
  - '@id': values/schools-col-charter#code-0
    '@type': Claim
    statement: Stored code 0 means The school is not a charter in schools.charter.
    about: values/schools-col-charter#code-0-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#schools-charter]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 0 = The school is not a charter
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `schools.charter`

Source passage: `references/database-description#schools-charter`. All 2 distinct values stored in `schools.charter` are documented here. Each row states that the stored code has this meaning in `schools.charter`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `1` | The school is a charter | accepted, documented, model-extraction, data check passed | “1 = The school is a charter” |
| `0` | The school is not a charter | accepted, documented, model-extraction, data check passed | “0 = The school is not a charter” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
