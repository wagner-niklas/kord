---
type: value_dictionary
title: Codes of violation.fine
description: Documented stored codes of violation.fine.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/food-inspection-2/
'@id': values/violation-col-fine
'@type': ValueDictionary
isPartOf: ./
page: values/violation-col-fine.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/violation#col-fine
valuesComplete: false
entry:
- '@id': values/violation-col-fine#code-100-entry
  '@type': ValueEntry
  code: '100'
  prefLabel: Minor
  inScheme: values/violation-col-fine
  claim:
  - '@id': values/violation-col-fine#code-100
    '@type': Claim
    statement: Stored code 100 means Minor in violation.fine.
    about: values/violation-col-fine#code-100-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#violation-fine]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• Minor: 100'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/violation-col-fine#code-250-entry
  '@type': ValueEntry
  code: '250'
  prefLabel: Serious
  inScheme: values/violation-col-fine
  claim:
  - '@id': values/violation-col-fine#code-250
    '@type': Claim
    statement: Stored code 250 means Serious in violation.fine.
    about: values/violation-col-fine#code-250-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#violation-fine]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• Serious: 250'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/violation-col-fine#code-500-entry
  '@type': ValueEntry
  code: '500'
  prefLabel: Critical
  inScheme: values/violation-col-fine
  claim:
  - '@id': values/violation-col-fine#code-500
    '@type': Claim
    statement: Stored code 500 means Critical in violation.fine.
    about: values/violation-col-fine#code-500-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#violation-fine]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• Critical: 500'
    assessment: {'@type': Assessment, supportState: supported}
---

# Codes of `violation.fine`

Source passage: `references/database-description#violation-fine`. The column stores 4 distinct values; 1 of them has no documented code here: `0` (76873 rows). Each row states that the stored code has this meaning in `violation.fine`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `100` | Minor | accepted, documented, model-extraction, data check passed | “• Minor: 100” |
| `250` | Serious | accepted, documented, model-extraction, data check passed | “• Serious: 250” |
| `500` | Critical | accepted, documented, model-extraction, data check passed | “• Critical: 500” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
