---
type: value_dictionary
title: Codes of cards.hasalternativedecklimit
description: Documented stored codes of cards.hasalternativedecklimit.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/card-games/
'@id': values/cards-col-hasalternativedecklimit
'@type': ValueDictionary
isPartOf: ./
page: values/cards-col-hasalternativedecklimit.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/cards#col-hasalternativedecklimit
valuesComplete: true
entry:
- '@id': values/cards-col-hasalternativedecklimit#code-0-entry
  '@type': ValueEntry
  code: '0'
  prefLabel: disallow
  inScheme: values/cards-col-hasalternativedecklimit
  claim:
  - '@id': values/cards-col-hasalternativedecklimit#code-0
    '@type': Claim
    statement: Stored code 0 means disallow in cards.hasalternativedecklimit.
    about: values/cards-col-hasalternativedecklimit#code-0-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#cards-hasalternativedecklimit]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '0: disallow 1: allow'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/cards-col-hasalternativedecklimit#code-1-entry
  '@type': ValueEntry
  code: '1'
  prefLabel: allow
  inScheme: values/cards-col-hasalternativedecklimit
  claim:
  - '@id': values/cards-col-hasalternativedecklimit#code-1
    '@type': Claim
    statement: Stored code 1 means allow in cards.hasalternativedecklimit.
    about: values/cards-col-hasalternativedecklimit#code-1-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#cards-hasalternativedecklimit]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '0: disallow 1: allow'
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `cards.hasalternativedecklimit`

Source passage: `references/database-description#cards-hasalternativedecklimit`. All 2 distinct values stored in `cards.hasalternativedecklimit` are documented here. Each row states that the stored code has this meaning in `cards.hasalternativedecklimit`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `0` | disallow | accepted, documented, model-extraction, data check passed | “0: disallow 1: allow” |
| `1` | allow | accepted, documented, model-extraction, data check passed | “0: disallow 1: allow” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
