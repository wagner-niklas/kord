---
type: value_dictionary
title: Codes of sales orders.currencycode
description: Documented stored codes of sales orders.currencycode.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/regional-sales/
'@id': values/sales-orders-col-currencycode
'@type': ValueDictionary
isPartOf: ./
page: values/sales-orders-col-currencycode.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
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
    statement: USD is a documented value of sales orders.currencycode; the documentation gives no separate meaning.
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

# Codes of `sales orders.currencycode`

Source passage: `references/database-description#sales-orders-currencycode`. All 1 distinct values stored in `sales orders.currencycode` are documented here. Each row states that the stored code has this meaning in `sales orders.currencycode`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `USD` | (value only) | accepted, documented, model-extraction, data check passed | “USD” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
