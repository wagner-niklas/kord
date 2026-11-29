---
type: value_dictionary
title: Codes of cards.isstarter
description: Documented stored codes of cards.isstarter.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/card-games/
'@id': values/cards-col-isstarter
'@type': ValueDictionary
isPartOf: ./
page: values/cards-col-isstarter.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/cards#col-isstarter
valuesComplete: true
entry:
- '@id': values/cards-col-isstarter#code-0-entry
  '@type': ValueEntry
  code: '0'
  prefLabel: is not
  inScheme: values/cards-col-isstarter
  claim:
  - '@id': values/cards-col-isstarter#code-0
    '@type': Claim
    statement: Stored code 0 means is not in cards.isstarter.
    about: values/cards-col-isstarter#code-0-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#cards-isstarter]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '0: is not 1: is'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/cards-col-isstarter#code-1-entry
  '@type': ValueEntry
  code: '1'
  prefLabel: is
  inScheme: values/cards-col-isstarter
  claim:
  - '@id': values/cards-col-isstarter#code-1
    '@type': Claim
    statement: Stored code 1 means is in cards.isstarter.
    about: values/cards-col-isstarter#code-1-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#cards-isstarter]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '0: is not 1: is'
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `cards.isstarter`

Source passage: `references/database-description#cards-isstarter`. All 2 distinct values stored in `cards.isstarter` are documented here. Each row states that the stored code has this meaning in `cards.isstarter`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `0` | is not | accepted, documented, model-extraction, data check passed | “0: is not 1: is” |
| `1` | is | accepted, documented, model-extraction, data check passed | “0: is not 1: is” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
