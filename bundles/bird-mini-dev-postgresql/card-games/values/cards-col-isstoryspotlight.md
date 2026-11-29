---
type: value_dictionary
title: Codes of cards.isstoryspotlight
description: Documented stored codes of cards.isstoryspotlight.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/card-games/
'@id': values/cards-col-isstoryspotlight
'@type': ValueDictionary
isPartOf: ./
page: values/cards-col-isstoryspotlight.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/cards#col-isstoryspotlight
valuesComplete: true
entry:
- '@id': values/cards-col-isstoryspotlight#code-0-entry
  '@type': ValueEntry
  code: '0'
  prefLabel: is not
  inScheme: values/cards-col-isstoryspotlight
  claim:
  - '@id': values/cards-col-isstoryspotlight#code-0
    '@type': Claim
    statement: Stored code 0 means is not in cards.isstoryspotlight.
    about: values/cards-col-isstoryspotlight#code-0-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#cards-isstoryspotlight]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '0: is not 1: is'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/cards-col-isstoryspotlight#code-1-entry
  '@type': ValueEntry
  code: '1'
  prefLabel: is
  inScheme: values/cards-col-isstoryspotlight
  claim:
  - '@id': values/cards-col-isstoryspotlight#code-1
    '@type': Claim
    statement: Stored code 1 means is in cards.isstoryspotlight.
    about: values/cards-col-isstoryspotlight#code-1-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#cards-isstoryspotlight]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '0: is not 1: is'
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `cards.isstoryspotlight`

Source passage: `references/database-description#cards-isstoryspotlight`. All 2 distinct values stored in `cards.isstoryspotlight` are documented here. Each row states that the stored code has this meaning in `cards.isstoryspotlight`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `0` | is not | accepted, documented, model-extraction, data check passed | “0: is not 1: is” |
| `1` | is | accepted, documented, model-extraction, data check passed | “0: is not 1: is” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
