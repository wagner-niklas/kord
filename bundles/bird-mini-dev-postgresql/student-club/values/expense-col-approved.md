---
type: value_dictionary
title: Codes of expense.approved
description: Documented stored codes of expense.approved.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/student-club/
'@id': values/expense-col-approved
'@type': ValueDictionary
isPartOf: ./
page: values/expense-col-approved.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/expense#col-approved
valuesComplete: true
entry:
- '@id': values/expense-col-approved#code-true-entry
  '@type': ValueEntry
  code: 'true'
  prefLabel: 'true'
  inScheme: values/expense-col-approved
  claim:
  - '@id': values/expense-col-approved#code-true
    '@type': Claim
    statement: true is a documented value of expense.approved; the documentation gives no separate meaning.
    about: values/expense-col-approved#code-true-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#expense-approved]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: A true or false value indicating if the expense was approved
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/expense-col-approved#code-false-entry
  '@type': ValueEntry
  code: 'false'
  prefLabel: 'false'
  inScheme: values/expense-col-approved
  claim:
  - '@id': values/expense-col-approved#code-false
    '@type': Claim
    statement: false is a documented value of expense.approved; the documentation gives no separate meaning.
    about: values/expense-col-approved#code-false-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#expense-approved]
    lifecycle: candidate
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: not-possible
    quote: A true or false value indicating if the expense was approved
    assessment: {'@type': Assessment, supportState: supported, rationale: The documented value does not occur among the stored values.}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `expense.approved`

Source passage: `references/database-description#expense-approved`. All 1 distinct values stored in `expense.approved` are documented here. Each row states that the stored code has this meaning in `expense.approved`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `true` | (value only) | accepted, documented, model-extraction, data check passed | “A true or false value indicating if the expense was approved” |
| `false` | (value only) | candidate, documented, model-extraction, data check not-possible | “A true or false value indicating if the expense was approved” Note: The documented value does not occur among the stored values. |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
