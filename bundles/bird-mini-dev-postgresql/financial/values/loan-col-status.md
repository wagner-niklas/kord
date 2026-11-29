---
type: value_dictionary
title: Codes of loan.status
description: Documented stored codes of loan.status.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/financial/
'@id': values/loan-col-status
'@type': ValueDictionary
isPartOf: ./
page: values/loan-col-status.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/loan#col-status
valuesComplete: true
entry:
- '@id': values/loan-col-status#code-a-entry
  '@type': ValueEntry
  code: A
  prefLabel: contract finished, no problems
  inScheme: values/loan-col-status
  claim:
  - '@id': values/loan-col-status#code-a
    '@type': Claim
    statement: Stored code A means contract finished, no problems in loan.status.
    about: values/loan-col-status#code-a-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#loan-status]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '''A'' stands for contract finished, no problems;'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/loan-col-status#code-b-entry
  '@type': ValueEntry
  code: B
  prefLabel: contract finished, loan not paid
  inScheme: values/loan-col-status
  claim:
  - '@id': values/loan-col-status#code-b
    '@type': Claim
    statement: Stored code B means contract finished, loan not paid in loan.status.
    about: values/loan-col-status#code-b-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#loan-status]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '''B'' stands for contract finished, loan not paid;'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/loan-col-status#code-c-entry
  '@type': ValueEntry
  code: C
  prefLabel: running contract, OK so far
  inScheme: values/loan-col-status
  claim:
  - '@id': values/loan-col-status#code-c
    '@type': Claim
    statement: Stored code C means running contract, OK so far in loan.status.
    about: values/loan-col-status#code-c-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#loan-status]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '''C'' stands for running contract, OK so far;'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/loan-col-status#code-d-entry
  '@type': ValueEntry
  code: D
  prefLabel: running contract, client in debt
  inScheme: values/loan-col-status
  claim:
  - '@id': values/loan-col-status#code-d
    '@type': Claim
    statement: Stored code D means running contract, client in debt in loan.status.
    about: values/loan-col-status#code-d-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#loan-status]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '''D'' stands for running contract, client in debt'
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `loan.status`

Source passage: `references/database-description#loan-status`. All 4 distinct values stored in `loan.status` are documented here. Each row states that the stored code has this meaning in `loan.status`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `A` | contract finished, no problems | accepted, documented, model-extraction, data check passed | “'A' stands for contract finished, no problems;” |
| `B` | contract finished, loan not paid | accepted, documented, model-extraction, data check passed | “'B' stands for contract finished, loan not paid;” |
| `C` | running contract, OK so far | accepted, documented, model-extraction, data check passed | “'C' stands for running contract, OK so far;” |
| `D` | running contract, client in debt | accepted, documented, model-extraction, data check passed | “'D' stands for running contract, client in debt” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
