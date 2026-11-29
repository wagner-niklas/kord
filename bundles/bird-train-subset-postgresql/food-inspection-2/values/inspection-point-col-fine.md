---
type: value_dictionary
title: Codes of inspection_point.fine
description: Documented stored codes of inspection_point.fine.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/food-inspection-2/
'@id': values/inspection-point-col-fine
'@type': ValueDictionary
isPartOf: ./
page: values/inspection-point-col-fine.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/inspection-point#col-fine
valuesComplete: true
entry:
- '@id': values/inspection-point-col-fine#code-100-entry
  '@type': ValueEntry
  code: '100'
  prefLabel: Minor
  inScheme: values/inspection-point-col-fine
  claim:
  - '@id': values/inspection-point-col-fine#code-100
    '@type': Claim
    statement: Stored code 100 means Minor in inspection_point.fine.
    about: values/inspection-point-col-fine#code-100-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#inspection-point-fine]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• Minor: 100'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/inspection-point-col-fine#code-250-entry
  '@type': ValueEntry
  code: '250'
  prefLabel: Serious
  inScheme: values/inspection-point-col-fine
  claim:
  - '@id': values/inspection-point-col-fine#code-250
    '@type': Claim
    statement: Stored code 250 means Serious in inspection_point.fine.
    about: values/inspection-point-col-fine#code-250-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#inspection-point-fine]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• Serious: 250'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/inspection-point-col-fine#code-500-entry
  '@type': ValueEntry
  code: '500'
  prefLabel: Critical
  inScheme: values/inspection-point-col-fine
  claim:
  - '@id': values/inspection-point-col-fine#code-500
    '@type': Claim
    statement: Stored code 500 means Critical in inspection_point.fine.
    about: values/inspection-point-col-fine#code-500-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#inspection-point-fine]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• Critical: 500'
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `inspection_point.fine`

Source passage: `references/database-description#inspection-point-fine`. All 3 distinct values stored in `inspection_point.fine` are documented here. Each row states that the stored code has this meaning in `inspection_point.fine`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `100` | Minor | accepted, documented, model-extraction, data check passed | “• Minor: 100” |
| `250` | Serious | accepted, documented, model-extraction, data check passed | “• Serious: 250” |
| `500` | Critical | accepted, documented, model-extraction, data check passed | “• Critical: 500” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
