---
type: value_dictionary
title: Codes of Sales Orders.CurrencyCode
description: Documented stored codes of Sales Orders.CurrencyCode.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-mysql/regional-sales/
'@id': values/sales-orders-col-currencycode
'@type': ValueDictionary
isPartOf: ./
page: values/sales-orders-col-currencycode.md
generated: {'@id': activities/build-bird-train-subset-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/sales-orders#col-currencycode
valuesComplete: true
entry:
- '@id': values/sales-orders-col-currencycode#code-usd-entry
  '@type': ValueEntry
  code: USD
  prefLabel: USD
  inScheme: values/sales-orders-col-currencycode
  claim:
  - '@id': values/sales-orders-col-currencycode#code-usd
    '@type': Claim
    statement: USD is a documented value of Sales Orders.CurrencyCode; the documentation gives no separate meaning.
    about: values/sales-orders-col-currencycode#code-usd-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#sales-orders-currencycode]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: USD
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `Sales Orders.CurrencyCode`

Source passage: `references/database-description#sales-orders-currencycode`. All 1 distinct values stored in `Sales Orders.CurrencyCode` are documented here. Each row states that the stored code has this meaning in `Sales Orders.CurrencyCode`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `USD` | (value only) | accepted, documented, model-extraction, data check passed | “USD” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
