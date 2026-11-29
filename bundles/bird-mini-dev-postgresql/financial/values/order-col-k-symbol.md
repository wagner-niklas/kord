---
type: value_dictionary
title: Codes of order.k_symbol
description: Documented stored codes of order.k_symbol.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/financial/
'@id': values/order-col-k-symbol
'@type': ValueDictionary
isPartOf: ./
page: values/order-col-k-symbol.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/order#col-k-symbol
valuesComplete: false
entry:
- '@id': values/order-col-k-symbol#code-pojistne-entry
  '@type': ValueEntry
  code: POJISTNE
  prefLabel: insurance payment
  inScheme: values/order-col-k-symbol
  claim:
  - '@id': values/order-col-k-symbol#code-pojistne
    '@type': Claim
    statement: Stored code POJISTNE means insurance payment in order.k_symbol.
    about: values/order-col-k-symbol#code-pojistne-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#order-k-symbol]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"POJISTNE" stands for insurance payment'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/order-col-k-symbol#code-sipo-entry
  '@type': ValueEntry
  code: SIPO
  prefLabel: household payment
  inScheme: values/order-col-k-symbol
  claim:
  - '@id': values/order-col-k-symbol#code-sipo
    '@type': Claim
    statement: Stored code SIPO means household payment in order.k_symbol.
    about: values/order-col-k-symbol#code-sipo-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#order-k-symbol]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"SIPO" stands for household payment'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/order-col-k-symbol#code-leasing-entry
  '@type': ValueEntry
  code: LEASING
  prefLabel: LEASING
  inScheme: values/order-col-k-symbol
  claim:
  - '@id': values/order-col-k-symbol#code-leasing
    '@type': Claim
    statement: LEASING is a documented value of order.k_symbol; the documentation gives no separate meaning.
    about: values/order-col-k-symbol#code-leasing-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#order-k-symbol]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"LEASING" stands for leasing'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/order-col-k-symbol#code-uver-entry
  '@type': ValueEntry
  code: UVER
  prefLabel: loan payment
  inScheme: values/order-col-k-symbol
  claim:
  - '@id': values/order-col-k-symbol#code-uver
    '@type': Claim
    statement: Stored code UVER means loan payment in order.k_symbol.
    about: values/order-col-k-symbol#code-uver-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#order-k-symbol]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"UVER" stands for loan payment'
    assessment: {'@type': Assessment, supportState: supported}
---

# Codes of `order.k_symbol`

Source passage: `references/database-description#order-k-symbol`. The column stores 5 distinct values; 1 of them has no documented code here: (empty string) (1379 rows). Each row states that the stored code has this meaning in `order.k_symbol`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `POJISTNE` | insurance payment | accepted, documented, model-extraction, data check passed | “"POJISTNE" stands for insurance payment” |
| `SIPO` | household payment | accepted, documented, model-extraction, data check passed | “"SIPO" stands for household payment” |
| `LEASING` | (value only) | accepted, documented, model-extraction, data check passed | “"LEASING" stands for leasing” |
| `UVER` | loan payment | accepted, documented, model-extraction, data check passed | “"UVER" stands for loan payment” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
