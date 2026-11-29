---
type: value_dictionary
title: Codes of sales orders.Sales Channel
description: Documented stored codes of sales orders.Sales Channel.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/regional-sales/
'@id': values/sales-orders-col-sales-channel
'@type': ValueDictionary
isPartOf: ./
page: values/sales-orders-col-sales-channel.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/sales-orders#col-sales-channel
valuesComplete: true
entry:
- '@id': values/sales-orders-col-sales-channel#code-in-store-entry
  '@type': ValueEntry
  code: In-Store
  prefLabel: In-Store
  inScheme: values/sales-orders-col-sales-channel
  claim:
  - '@id': values/sales-orders-col-sales-channel#code-in-store
    '@type': Claim
    statement: In-Store is a documented value of sales orders.Sales Channel; the documentation gives no separate meaning.
    about: values/sales-orders-col-sales-channel#code-in-store-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#sales-orders-sales-channel]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: • In-Store
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/sales-orders-col-sales-channel#code-online-entry
  '@type': ValueEntry
  code: Online
  prefLabel: Online
  inScheme: values/sales-orders-col-sales-channel
  claim:
  - '@id': values/sales-orders-col-sales-channel#code-online
    '@type': Claim
    statement: Online is a documented value of sales orders.Sales Channel; the documentation gives no separate meaning.
    about: values/sales-orders-col-sales-channel#code-online-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#sales-orders-sales-channel]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: • Online
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/sales-orders-col-sales-channel#code-distributor-entry
  '@type': ValueEntry
  code: Distributor
  prefLabel: Distributor
  inScheme: values/sales-orders-col-sales-channel
  claim:
  - '@id': values/sales-orders-col-sales-channel#code-distributor
    '@type': Claim
    statement: Distributor is a documented value of sales orders.Sales Channel; the documentation gives no separate meaning.
    about: values/sales-orders-col-sales-channel#code-distributor-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#sales-orders-sales-channel]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: • Distributor
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/sales-orders-col-sales-channel#code-wholesale-entry
  '@type': ValueEntry
  code: Wholesale
  prefLabel: Wholesale
  inScheme: values/sales-orders-col-sales-channel
  claim:
  - '@id': values/sales-orders-col-sales-channel#code-wholesale
    '@type': Claim
    statement: Wholesale is a documented value of sales orders.Sales Channel; the documentation gives no separate meaning.
    about: values/sales-orders-col-sales-channel#code-wholesale-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#sales-orders-sales-channel]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: • Wholesale
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `sales orders.Sales Channel`

Source passage: `references/database-description#sales-orders-sales-channel`. All 4 distinct values stored in `sales orders.Sales Channel` are documented here. Each row states that the stored code has this meaning in `sales orders.Sales Channel`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `In-Store` | (value only) | accepted, documented, model-extraction, data check passed | “• In-Store” |
| `Online` | (value only) | accepted, documented, model-extraction, data check passed | “• Online” |
| `Distributor` | (value only) | accepted, documented, model-extraction, data check passed | “• Distributor” |
| `Wholesale` | (value only) | accepted, documented, model-extraction, data check passed | “• Wholesale” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
