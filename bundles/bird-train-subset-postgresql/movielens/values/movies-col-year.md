---
type: value_dictionary
title: Codes of movies.year
description: Documented stored codes of movies.year.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/movielens/
'@id': values/movies-col-year
'@type': ValueDictionary
isPartOf: ./
page: values/movies-col-year.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/movies#col-year
valuesComplete: false
entry:
- '@id': values/movies-col-year#code-4-entry
  '@type': ValueEntry
  code: '4'
  prefLabel: newest
  inScheme: values/movies-col-year
  claim:
  - '@id': values/movies-col-year#code-4
    '@type': Claim
    statement: Stored code 4 means newest in movies.year.
    about: values/movies-col-year#code-4-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#movies-year]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '4: newest;'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/movies-col-year#code-1-entry
  '@type': ValueEntry
  code: '1'
  prefLabel: oldest
  inScheme: values/movies-col-year
  claim:
  - '@id': values/movies-col-year#code-1
    '@type': Claim
    statement: Stored code 1 means oldest in movies.year.
    about: values/movies-col-year#code-1-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#movies-year]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '1: oldest'
    assessment: {'@type': Assessment, supportState: supported}
---

# Codes of `movies.year`

Source passage: `references/database-description#movies-year`. The column stores 4 distinct values; 2 of them have no documented code here: `3` (749 rows), `2` (310 rows). Each row states that the stored code has this meaning in `movies.year`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `4` | newest | accepted, documented, model-extraction, data check passed | “4: newest;” |
| `1` | oldest | accepted, documented, model-extraction, data check passed | “1: oldest” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
