---
type: value_dictionary
title: Codes of actors.a_gender
description: Documented stored codes of actors.a_gender.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/movielens/
'@id': values/actors-col-a-gender
'@type': ValueDictionary
isPartOf: ./
page: values/actors-col-a-gender.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/actors#col-a-gender
valuesComplete: true
entry:
- '@id': values/actors-col-a-gender#code-m-entry
  '@type': ValueEntry
  code: M
  prefLabel: male
  inScheme: values/actors-col-a-gender
  claim:
  - '@id': values/actors-col-a-gender#code-m
    '@type': Claim
    statement: Stored code M means male in actors.a_gender.
    about: values/actors-col-a-gender#code-m-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#actors-a-gender]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'M: male;'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/actors-col-a-gender#code-f-entry
  '@type': ValueEntry
  code: F
  prefLabel: female
  inScheme: values/actors-col-a-gender
  claim:
  - '@id': values/actors-col-a-gender#code-f
    '@type': Claim
    statement: Stored code F means female in actors.a_gender.
    about: values/actors-col-a-gender#code-f-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#actors-a-gender]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'F: female'
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `actors.a_gender`

Source passage: `references/database-description#actors-a-gender`. All 2 distinct values stored in `actors.a_gender` are documented here. Each row states that the stored code has this meaning in `actors.a_gender`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `M` | male | accepted, documented, model-extraction, data check passed | “M: male;” |
| `F` | female | accepted, documented, model-extraction, data check passed | “F: female” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
