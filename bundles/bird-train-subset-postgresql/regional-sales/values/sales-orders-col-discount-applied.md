---
type: value_dictionary
title: Codes of sales orders.Discount Applied
description: Documented stored codes of sales orders.Discount Applied.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/regional-sales/
'@id': values/sales-orders-col-discount-applied
'@type': ValueDictionary
isPartOf: ./
page: values/sales-orders-col-discount-applied.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/sales-orders#col-discount-applied
valuesComplete: false
entry:
- '@id': values/sales-orders-col-discount-applied#code-0-2-entry
  '@type': ValueEntry
  code: '0.2'
  prefLabel: 20% discount
  inScheme: values/sales-orders-col-discount-applied
  claim:
  - '@id': values/sales-orders-col-discount-applied#code-0-2
    '@type': Claim
    statement: Stored code 0.2 means 20% discount in sales orders.Discount Applied.
    about: values/sales-orders-col-discount-applied#code-0-2-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#sales-orders-discount-applied]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '0.2: 20% discount'
    assessment: {'@type': Assessment, supportState: supported}
---

# Codes of `sales orders.Discount Applied`

Source passage: `references/database-description#sales-orders-discount-applied`. The column stores 7 distinct values; 6 of them have no documented code here: `0.05` (2348 rows), `0.075` (2005 rows), `0.1` (1346 rows), `0.15` (959 rows), `0.4` (346 rows), `0.3` (321 rows). Each row states that the stored code has this meaning in `sales orders.Discount Applied`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `0.2` | 20% discount | accepted, documented, model-extraction, data check passed | “0.2: 20% discount” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
