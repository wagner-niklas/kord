---
type: value_dictionary
title: Codes of trans.operation
description: Documented stored codes of trans.operation.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/financial/
'@id': values/trans-col-operation
'@type': ValueDictionary
isPartOf: ./
page: values/trans-col-operation.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/trans#col-operation
valuesComplete: true
entry:
- '@id': values/trans-col-operation#code-vyber-kartou-entry
  '@type': ValueEntry
  code: VYBER KARTOU
  prefLabel: credit card withdrawal
  inScheme: values/trans-col-operation
  claim:
  - '@id': values/trans-col-operation#code-vyber-kartou
    '@type': Claim
    statement: Stored code VYBER KARTOU means credit card withdrawal in trans.operation.
    about: values/trans-col-operation#code-vyber-kartou-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#trans-operation]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"VYBER KARTOU": credit card withdrawal'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/trans-col-operation#code-vklad-entry
  '@type': ValueEntry
  code: VKLAD
  prefLabel: credit in cash
  inScheme: values/trans-col-operation
  claim:
  - '@id': values/trans-col-operation#code-vklad
    '@type': Claim
    statement: Stored code VKLAD means credit in cash in trans.operation.
    about: values/trans-col-operation#code-vklad-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#trans-operation]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"VKLAD": credit in cash'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/trans-col-operation#code-prevod-z-uctu-entry
  '@type': ValueEntry
  code: PREVOD Z UCTU
  prefLabel: collection from another bank
  inScheme: values/trans-col-operation
  claim:
  - '@id': values/trans-col-operation#code-prevod-z-uctu
    '@type': Claim
    statement: Stored code PREVOD Z UCTU means collection from another bank in trans.operation.
    about: values/trans-col-operation#code-prevod-z-uctu-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#trans-operation]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"PREVOD Z UCTU" :collection from another bank'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/trans-col-operation#code-vyber-entry
  '@type': ValueEntry
  code: VYBER
  prefLabel: withdrawal in cash
  inScheme: values/trans-col-operation
  claim:
  - '@id': values/trans-col-operation#code-vyber
    '@type': Claim
    statement: Stored code VYBER means withdrawal in cash in trans.operation.
    about: values/trans-col-operation#code-vyber-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#trans-operation]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"VYBER": withdrawal in cash'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/trans-col-operation#code-prevod-na-ucet-entry
  '@type': ValueEntry
  code: PREVOD NA UCET
  prefLabel: remittance to another bank
  inScheme: values/trans-col-operation
  claim:
  - '@id': values/trans-col-operation#code-prevod-na-ucet
    '@type': Claim
    statement: Stored code PREVOD NA UCET means remittance to another bank in trans.operation.
    about: values/trans-col-operation#code-prevod-na-ucet-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#trans-operation]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"PREVOD NA UCET": remittance to another bank'
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `trans.operation`

Source passage: `references/database-description#trans-operation`. All 5 distinct values stored in `trans.operation` are documented here. Each row states that the stored code has this meaning in `trans.operation`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `VYBER KARTOU` | credit card withdrawal | accepted, documented, model-extraction, data check passed | “"VYBER KARTOU": credit card withdrawal” |
| `VKLAD` | credit in cash | accepted, documented, model-extraction, data check passed | “"VKLAD": credit in cash” |
| `PREVOD Z UCTU` | collection from another bank | accepted, documented, model-extraction, data check passed | “"PREVOD Z UCTU" :collection from another bank” |
| `VYBER` | withdrawal in cash | accepted, documented, model-extraction, data check passed | “"VYBER": withdrawal in cash” |
| `PREVOD NA UCET` | remittance to another bank | accepted, documented, model-extraction, data check passed | “"PREVOD NA UCET": remittance to another bank” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
