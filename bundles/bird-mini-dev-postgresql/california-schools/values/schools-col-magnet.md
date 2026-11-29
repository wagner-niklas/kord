---
type: value_dictionary
title: Codes of schools.magnet
description: Documented stored codes of schools.magnet.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/california-schools/
'@id': values/schools-col-magnet
'@type': ValueDictionary
isPartOf: ./
page: values/schools-col-magnet.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/schools#col-magnet
valuesComplete: true
entry:
- '@id': values/schools-col-magnet#code-1-entry
  '@type': ValueEntry
  code: '1'
  prefLabel: '1'
  inScheme: values/schools-col-magnet
  claim:
  - '@id': values/schools-col-magnet#code-1
    '@type': Claim
    statement: 1 is a documented value of schools.magnet; the documentation gives no separate meaning.
    about: values/schools-col-magnet#code-1-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#schools-magnet]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 1 = Magnet - The school is a magnet school and/or offers a magnet program.
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/schools-col-magnet#code-0-entry
  '@type': ValueEntry
  code: '0'
  prefLabel: Not Magnet
  inScheme: values/schools-col-magnet
  claim:
  - '@id': values/schools-col-magnet#code-0
    '@type': Claim
    statement: Stored code 0 means Not Magnet in schools.magnet.
    about: values/schools-col-magnet#code-0-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#schools-magnet]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 0 = Not Magnet - The school is not a magnet school and/or does not offer a magnet program.
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `schools.magnet`

Source passage: `references/database-description#schools-magnet`. All 2 distinct values stored in `schools.magnet` are documented here. Each row states that the stored code has this meaning in `schools.magnet`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `1` | (value only) | accepted, documented, model-extraction, data check passed | “1 = Magnet - The school is a magnet school and/or offers a magnet program.” |
| `0` | Not Magnet | accepted, documented, model-extraction, data check passed | “0 = Not Magnet - The school is not a magnet school and/or does not offer a magnet program.” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
