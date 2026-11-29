---
type: value_dictionary
title: Codes of product.category
description: Documented stored codes of product.category.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/superstore/
'@id': values/product-col-category
'@type': ValueDictionary
isPartOf: ./
page: values/product-col-category.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/product#col-category
valuesComplete: true
entry:
- '@id': values/product-col-category#code-furniture-entry
  '@type': ValueEntry
  code: Furniture
  prefLabel: Furniture
  inScheme: values/product-col-category
  claim:
  - '@id': values/product-col-category#code-furniture
    '@type': Claim
    statement: Furniture is a documented value of product.category; the documentation gives no separate meaning.
    about: values/product-col-category#code-furniture-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#product-category]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: • Furniture
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/product-col-category#code-office-supplies-entry
  '@type': ValueEntry
  code: Office Supplies
  prefLabel: Office Supplies
  inScheme: values/product-col-category
  claim:
  - '@id': values/product-col-category#code-office-supplies
    '@type': Claim
    statement: Office Supplies is a documented value of product.category; the documentation gives no separate meaning.
    about: values/product-col-category#code-office-supplies-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#product-category]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: • Office Supplies
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/product-col-category#code-technology-entry
  '@type': ValueEntry
  code: Technology
  prefLabel: Technology
  inScheme: values/product-col-category
  claim:
  - '@id': values/product-col-category#code-technology
    '@type': Claim
    statement: Technology is a documented value of product.category; the documentation gives no separate meaning.
    about: values/product-col-category#code-technology-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#product-category]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: • Technology
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `product.category`

Source passage: `references/database-description#product-category`. All 3 distinct values stored in `product.category` are documented here. Each row states that the stored code has this meaning in `product.category`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `Furniture` | (value only) | accepted, documented, model-extraction, data check passed | “• Furniture” |
| `Office Supplies` | (value only) | accepted, documented, model-extraction, data check passed | “• Office Supplies” |
| `Technology` | (value only) | accepted, documented, model-extraction, data check passed | “• Technology” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
