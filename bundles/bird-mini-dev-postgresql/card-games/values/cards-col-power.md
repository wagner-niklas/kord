---
type: value_dictionary
title: Codes of cards.power
description: Documented stored codes of cards.power.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/card-games/
'@id': values/cards-col-power
'@type': ValueDictionary
isPartOf: ./
page: values/cards-col-power.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/cards#col-power
valuesComplete: false
entry:
- '@id': values/cards-col-power#code-x-entry
  '@type': ValueEntry
  code: ∞
  prefLabel: infinite power
  inScheme: values/cards-col-power
  claim:
  - '@id': values/cards-col-power#code-x
    '@type': Claim
    statement: Stored code ∞ means infinite power in cards.power.
    about: values/cards-col-power#code-x-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#cards-power]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: ∞ means infinite power
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/cards-col-power#code-x-2-entry
  '@type': ValueEntry
  code: '*'
  prefLabel: unknown power
  inScheme: values/cards-col-power
  claim:
  - '@id': values/cards-col-power#code-x-2
    '@type': Claim
    statement: Stored code * means unknown power in cards.power.
    about: values/cards-col-power#code-x-2-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#cards-power]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: null or * refers to unknown power
    assessment: {'@type': Assessment, supportState: supported}
---

# Codes of `cards.power`

Source passage: `references/database-description#cards-power`. The column stores 28 distinct values; this list documents 2 codes, so further stored values may have no documented meaning. Each row states that the stored code has this meaning in `cards.power`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `∞` | infinite power | accepted, documented, model-extraction, data check passed | “∞ means infinite power” |
| `*` | unknown power | accepted, documented, model-extraction, data check passed | “null or * refers to unknown power” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
