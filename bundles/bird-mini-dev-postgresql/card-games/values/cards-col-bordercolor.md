---
type: value_dictionary
title: Codes of cards.bordercolor
description: Documented stored codes of cards.bordercolor.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/card-games/
'@id': values/cards-col-bordercolor
'@type': ValueDictionary
isPartOf: ./
page: values/cards-col-bordercolor.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/cards#col-bordercolor
valuesComplete: true
entry:
- '@id': values/cards-col-bordercolor#code-black-entry
  '@type': ValueEntry
  code: black
  prefLabel: black
  inScheme: values/cards-col-bordercolor
  claim:
  - '@id': values/cards-col-bordercolor#code-black
    '@type': Claim
    statement: black is a documented value of cards.bordercolor; the documentation gives no separate meaning.
    about: values/cards-col-bordercolor#code-black-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#cards-bordercolor]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"black", "borderless", "gold", "silver", "white"'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/cards-col-bordercolor#code-borderless-entry
  '@type': ValueEntry
  code: borderless
  prefLabel: borderless
  inScheme: values/cards-col-bordercolor
  claim:
  - '@id': values/cards-col-bordercolor#code-borderless
    '@type': Claim
    statement: borderless is a documented value of cards.bordercolor; the documentation gives no separate meaning.
    about: values/cards-col-bordercolor#code-borderless-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#cards-bordercolor]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"black", "borderless", "gold", "silver", "white"'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/cards-col-bordercolor#code-gold-entry
  '@type': ValueEntry
  code: gold
  prefLabel: gold
  inScheme: values/cards-col-bordercolor
  claim:
  - '@id': values/cards-col-bordercolor#code-gold
    '@type': Claim
    statement: gold is a documented value of cards.bordercolor; the documentation gives no separate meaning.
    about: values/cards-col-bordercolor#code-gold-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#cards-bordercolor]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"black", "borderless", "gold", "silver", "white"'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/cards-col-bordercolor#code-silver-entry
  '@type': ValueEntry
  code: silver
  prefLabel: silver
  inScheme: values/cards-col-bordercolor
  claim:
  - '@id': values/cards-col-bordercolor#code-silver
    '@type': Claim
    statement: silver is a documented value of cards.bordercolor; the documentation gives no separate meaning.
    about: values/cards-col-bordercolor#code-silver-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#cards-bordercolor]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"black", "borderless", "gold", "silver", "white"'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/cards-col-bordercolor#code-white-entry
  '@type': ValueEntry
  code: white
  prefLabel: white
  inScheme: values/cards-col-bordercolor
  claim:
  - '@id': values/cards-col-bordercolor#code-white
    '@type': Claim
    statement: white is a documented value of cards.bordercolor; the documentation gives no separate meaning.
    about: values/cards-col-bordercolor#code-white-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#cards-bordercolor]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"black", "borderless", "gold", "silver", "white"'
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `cards.bordercolor`

Source passage: `references/database-description#cards-bordercolor`. All 5 distinct values stored in `cards.bordercolor` are documented here. Each row states that the stored code has this meaning in `cards.bordercolor`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `black` | (value only) | accepted, documented, model-extraction, data check passed | “"black", "borderless", "gold", "silver", "white"” |
| `borderless` | (value only) | accepted, documented, model-extraction, data check passed | “"black", "borderless", "gold", "silver", "white"” |
| `gold` | (value only) | accepted, documented, model-extraction, data check passed | “"black", "borderless", "gold", "silver", "white"” |
| `silver` | (value only) | accepted, documented, model-extraction, data check passed | “"black", "borderless", "gold", "silver", "white"” |
| `white` | (value only) | accepted, documented, model-extraction, data check passed | “"black", "borderless", "gold", "silver", "white"” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
