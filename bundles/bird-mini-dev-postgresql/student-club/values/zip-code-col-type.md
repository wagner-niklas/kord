---
type: value_dictionary
title: Codes of zip_code.type
description: Documented stored codes of zip_code.type.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/student-club/
'@id': values/zip-code-col-type
'@type': ValueDictionary
isPartOf: ./
page: values/zip-code-col-type.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/zip-code#col-type
valuesComplete: true
entry:
- '@id': values/zip-code-col-type#code-standard-entry
  '@type': ValueEntry
  code: Standard
  prefLabel: the normal codes with which most people are familiar
  inScheme: values/zip-code-col-type
  claim:
  - '@id': values/zip-code-col-type#code-standard
    '@type': Claim
    statement: Stored code Standard means the normal codes with which most people are familiar in zip_code.type.
    about: values/zip-code-col-type#code-standard-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#zip-code-type]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'Standard: the normal codes with which most people are familiar'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/zip-code-col-type#code-po-box-entry
  '@type': ValueEntry
  code: PO Box
  prefLabel: zip codes have post office boxes
  inScheme: values/zip-code-col-type
  claim:
  - '@id': values/zip-code-col-type#code-po-box
    '@type': Claim
    statement: Stored code PO Box means zip codes have post office boxes in zip_code.type.
    about: values/zip-code-col-type#code-po-box-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#zip-code-type]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'PO Box: zip codes have post office boxes'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/zip-code-col-type#code-unique-entry
  '@type': ValueEntry
  code: Unique
  prefLabel: zip codes that are assigned to individual organizations
  inScheme: values/zip-code-col-type
  claim:
  - '@id': values/zip-code-col-type#code-unique
    '@type': Claim
    statement: Stored code Unique means zip codes that are assigned to individual organizations in zip_code.type.
    about: values/zip-code-col-type#code-unique-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#zip-code-type]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'Unique: zip codes that are assigned to individual organizations.'
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `zip_code.type`

Source passage: `references/database-description#zip-code-type`. All 3 distinct values stored in `zip_code.type` are documented here. Each row states that the stored code has this meaning in `zip_code.type`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `Standard` | the normal codes with which most people are familiar | accepted, documented, model-extraction, data check passed | “Standard: the normal codes with which most people are familiar” |
| `PO Box` | zip codes have post office boxes | accepted, documented, model-extraction, data check passed | “PO Box: zip codes have post office boxes” |
| `Unique` | zip codes that are assigned to individual organizations | accepted, documented, model-extraction, data check passed | “Unique: zip codes that are assigned to individual organizations.” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
