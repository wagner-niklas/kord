---
type: value_dictionary
title: Codes of card.type
description: Documented stored codes of card.type.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/financial/
'@id': values/card-col-type
'@type': ValueDictionary
isPartOf: ./
page: values/card-col-type.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/card#col-type
valuesComplete: true
entry:
- '@id': values/card-col-type#code-junior-entry
  '@type': ValueEntry
  code: junior
  prefLabel: junior class of credit card
  inScheme: values/card-col-type
  claim:
  - '@id': values/card-col-type#code-junior
    '@type': Claim
    statement: Stored code junior means junior class of credit card in card.type.
    about: values/card-col-type#code-junior-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#card-type]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"junior": junior class of credit card;'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/card-col-type#code-classic-entry
  '@type': ValueEntry
  code: classic
  prefLabel: standard class of credit card
  inScheme: values/card-col-type
  claim:
  - '@id': values/card-col-type#code-classic
    '@type': Claim
    statement: Stored code classic means standard class of credit card in card.type.
    about: values/card-col-type#code-classic-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#card-type]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"classic": standard class of credit card;'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/card-col-type#code-gold-entry
  '@type': ValueEntry
  code: gold
  prefLabel: high-level credit card
  inScheme: values/card-col-type
  claim:
  - '@id': values/card-col-type#code-gold
    '@type': Claim
    statement: Stored code gold means high-level credit card in card.type.
    about: values/card-col-type#code-gold-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#card-type]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"gold": high-level credit card'
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `card.type`

Source passage: `references/database-description#card-type`. All 3 distinct values stored in `card.type` are documented here. Each row states that the stored code has this meaning in `card.type`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `junior` | junior class of credit card | accepted, documented, model-extraction, data check passed | “"junior": junior class of credit card;” |
| `classic` | standard class of credit card | accepted, documented, model-extraction, data check passed | “"classic": standard class of credit card;” |
| `gold` | high-level credit card | accepted, documented, model-extraction, data check passed | “"gold": high-level credit card” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
