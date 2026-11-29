---
type: value_dictionary
title: Codes of cards.isReprint
description: Documented stored codes of cards.isReprint.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/card-games/
'@id': values/cards-col-isreprint
'@type': ValueDictionary
isPartOf: ./
page: values/cards-col-isreprint.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/cards#col-isreprint
valuesComplete: true
entry:
- '@id': values/cards-col-isreprint#code-0-entry
  '@type': ValueEntry
  code: '0'
  prefLabel: has not
  inScheme: values/cards-col-isreprint
  claim:
  - '@id': values/cards-col-isreprint#code-0
    '@type': Claim
    statement: Stored code 0 means has not in cards.isReprint.
    about: values/cards-col-isreprint#code-0-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#cards-isreprint]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '0: has not 1: has not been'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/cards-col-isreprint#code-1-entry
  '@type': ValueEntry
  code: '1'
  prefLabel: has not been
  inScheme: values/cards-col-isreprint
  claim:
  - '@id': values/cards-col-isreprint#code-1
    '@type': Claim
    statement: Stored code 1 means has not been in cards.isReprint.
    about: values/cards-col-isreprint#code-1-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#cards-isreprint]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '0: has not 1: has not been'
    assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The passage states ''1: has not been'', which is nonsensical for a reprint flag; the meaning should be ''has been'' but the record reproduces the passage''s error.'}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `cards.isReprint`

Source passage: `references/database-description#cards-isreprint`. All 2 distinct values stored in `cards.isReprint` are documented here. Each row states that the stored code has this meaning in `cards.isReprint`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `0` | has not | accepted, documented, model-extraction, data check passed | “0: has not 1: has not been” |
| `1` | has not been | accepted, documented, model-extraction, data check passed | “0: has not 1: has not been” Note: Critic: The passage states '1: has not been', which is nonsensical for a reprint flag; the meaning should be 'has been' but the record reproduces the passage's error. |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
