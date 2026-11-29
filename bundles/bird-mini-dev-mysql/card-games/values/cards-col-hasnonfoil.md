---
type: value_dictionary
title: Codes of cards.hasNonFoil
description: Documented stored codes of cards.hasNonFoil.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/card-games/
'@id': values/cards-col-hasnonfoil
'@type': ValueDictionary
isPartOf: ./
page: values/cards-col-hasnonfoil.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/cards#col-hasnonfoil
valuesComplete: true
entry:
- '@id': values/cards-col-hasnonfoil#code-0-entry
  '@type': ValueEntry
  code: '0'
  prefLabel: cannot be found
  inScheme: values/cards-col-hasnonfoil
  claim:
  - '@id': values/cards-col-hasnonfoil#code-0
    '@type': Claim
    statement: Stored code 0 means cannot be found in cards.hasNonFoil.
    about: values/cards-col-hasnonfoil#code-0-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#cards-hasnonfoil]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '0: cannot be found 1: can be found'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/cards-col-hasnonfoil#code-1-entry
  '@type': ValueEntry
  code: '1'
  prefLabel: can be found
  inScheme: values/cards-col-hasnonfoil
  claim:
  - '@id': values/cards-col-hasnonfoil#code-1
    '@type': Claim
    statement: Stored code 1 means can be found in cards.hasNonFoil.
    about: values/cards-col-hasnonfoil#code-1-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#cards-hasnonfoil]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '0: cannot be found 1: can be found'
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `cards.hasNonFoil`

Source passage: `references/database-description#cards-hasnonfoil`. All 2 distinct values stored in `cards.hasNonFoil` are documented here. Each row states that the stored code has this meaning in `cards.hasNonFoil`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `0` | cannot be found | accepted, documented, model-extraction, data check passed | “0: cannot be found 1: can be found” |
| `1` | can be found | accepted, documented, model-extraction, data check passed | “0: cannot be found 1: can be found” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
