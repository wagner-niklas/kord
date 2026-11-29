---
type: value_dictionary
title: Codes of cards.hascontentwarning
description: Documented stored codes of cards.hascontentwarning.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/card-games/
'@id': values/cards-col-hascontentwarning
'@type': ValueDictionary
isPartOf: ./
page: values/cards-col-hascontentwarning.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/cards#col-hascontentwarning
valuesComplete: true
entry:
- '@id': values/cards-col-hascontentwarning#code-0-entry
  '@type': ValueEntry
  code: '0'
  prefLabel: doesn't have
  inScheme: values/cards-col-hascontentwarning
  claim:
  - '@id': values/cards-col-hascontentwarning#code-0
    '@type': Claim
    statement: Stored code 0 means doesn't have in cards.hascontentwarning.
    about: values/cards-col-hascontentwarning#code-0-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#cards-hascontentwarning]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '0: doesn''t have 1: has sensitve content or Wizards of the Coast'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/cards-col-hascontentwarning#code-1-entry
  '@type': ValueEntry
  code: '1'
  prefLabel: has sensitve content or Wizards of the Coast
  inScheme: values/cards-col-hascontentwarning
  claim:
  - '@id': values/cards-col-hascontentwarning#code-1
    '@type': Claim
    statement: Stored code 1 means has sensitve content or Wizards of the Coast in cards.hascontentwarning.
    about: values/cards-col-hascontentwarning#code-1-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#cards-hascontentwarning]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '0: doesn''t have 1: has sensitve content or Wizards of the Coast'
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `cards.hascontentwarning`

Source passage: `references/database-description#cards-hascontentwarning`. All 2 distinct values stored in `cards.hascontentwarning` are documented here. Each row states that the stored code has this meaning in `cards.hascontentwarning`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `0` | doesn't have | accepted, documented, model-extraction, data check passed | “0: doesn't have 1: has sensitve content or Wizards of the Coast” |
| `1` | has sensitve content or Wizards of the Coast | accepted, documented, model-extraction, data check passed | “0: doesn't have 1: has sensitve content or Wizards of the Coast” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
