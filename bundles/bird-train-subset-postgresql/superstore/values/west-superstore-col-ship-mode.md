---
type: value_dictionary
title: Codes of west_superstore.Ship Mode
description: Documented stored codes of west_superstore.Ship Mode.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/superstore/
'@id': values/west-superstore-col-ship-mode
'@type': ValueDictionary
isPartOf: ./
page: values/west-superstore-col-ship-mode.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/west-superstore#col-ship-mode
valuesComplete: false
entry:
- '@id': values/west-superstore-col-ship-mode#code-first-class-entry
  '@type': ValueEntry
  code: First Class
  prefLabel: First Class
  inScheme: values/west-superstore-col-ship-mode
  claim:
  - '@id': values/west-superstore-col-ship-mode#code-first-class
    '@type': Claim
    statement: First Class is a documented value of west_superstore.Ship Mode; the documentation gives no separate meaning.
    about: values/west-superstore-col-ship-mode#code-first-class-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#west-superstore-ship-mode]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'value description: First Class / Second Class / Standard Class'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/west-superstore-col-ship-mode#code-second-class-entry
  '@type': ValueEntry
  code: Second Class
  prefLabel: Second Class
  inScheme: values/west-superstore-col-ship-mode
  claim:
  - '@id': values/west-superstore-col-ship-mode#code-second-class
    '@type': Claim
    statement: Second Class is a documented value of west_superstore.Ship Mode; the documentation gives no separate meaning.
    about: values/west-superstore-col-ship-mode#code-second-class-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#west-superstore-ship-mode]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'value description: First Class / Second Class / Standard Class'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/west-superstore-col-ship-mode#code-standard-class-entry
  '@type': ValueEntry
  code: Standard Class
  prefLabel: Standard Class
  inScheme: values/west-superstore-col-ship-mode
  claim:
  - '@id': values/west-superstore-col-ship-mode#code-standard-class
    '@type': Claim
    statement: Standard Class is a documented value of west_superstore.Ship Mode; the documentation gives no separate meaning.
    about: values/west-superstore-col-ship-mode#code-standard-class-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#west-superstore-ship-mode]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'value description: First Class / Second Class / Standard Class'
    assessment: {'@type': Assessment, supportState: supported}
---

# Codes of `west_superstore.Ship Mode`

Source passage: `references/database-description#west-superstore-ship-mode`. The column stores 4 distinct values; 1 of them has no documented code here: `Same Day` (370 rows). Each row states that the stored code has this meaning in `west_superstore.Ship Mode`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `First Class` | (value only) | accepted, documented, model-extraction, data check passed | “value description: First Class / Second Class / Standard Class” |
| `Second Class` | (value only) | accepted, documented, model-extraction, data check passed | “value description: First Class / Second Class / Standard Class” |
| `Standard Class` | (value only) | accepted, documented, model-extraction, data check passed | “value description: First Class / Second Class / Standard Class” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
