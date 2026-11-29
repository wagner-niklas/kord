---
type: value_dictionary
title: Codes of account.frequency
description: Documented stored codes of account.frequency.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/financial/
'@id': values/account-col-frequency
'@type': ValueDictionary
isPartOf: ./
page: values/account-col-frequency.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/account#col-frequency
valuesComplete: true
entry:
- '@id': values/account-col-frequency#code-poplatek-mesicne-entry
  '@type': ValueEntry
  code: POPLATEK MESICNE
  prefLabel: monthly issuance
  inScheme: values/account-col-frequency
  claim:
  - '@id': values/account-col-frequency#code-poplatek-mesicne
    '@type': Claim
    statement: Stored code POPLATEK MESICNE means monthly issuance in account.frequency.
    about: values/account-col-frequency#code-poplatek-mesicne-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#account-frequency]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"POPLATEK MESICNE" stands for monthly issuance'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/account-col-frequency#code-poplatek-tydne-entry
  '@type': ValueEntry
  code: POPLATEK TYDNE
  prefLabel: weekly issuance
  inScheme: values/account-col-frequency
  claim:
  - '@id': values/account-col-frequency#code-poplatek-tydne
    '@type': Claim
    statement: Stored code POPLATEK TYDNE means weekly issuance in account.frequency.
    about: values/account-col-frequency#code-poplatek-tydne-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#account-frequency]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"POPLATEK TYDNE" stands for weekly issuance'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/account-col-frequency#code-poplatek-po-obratu-entry
  '@type': ValueEntry
  code: POPLATEK PO OBRATU
  prefLabel: issuance after transaction
  inScheme: values/account-col-frequency
  claim:
  - '@id': values/account-col-frequency#code-poplatek-po-obratu
    '@type': Claim
    statement: Stored code POPLATEK PO OBRATU means issuance after transaction in account.frequency.
    about: values/account-col-frequency#code-poplatek-po-obratu-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#account-frequency]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"POPLATEK PO OBRATU" stands for issuance after transaction'
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `account.frequency`

Source passage: `references/database-description#account-frequency`. All 3 distinct values stored in `account.frequency` are documented here. Each row states that the stored code has this meaning in `account.frequency`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `POPLATEK MESICNE` | monthly issuance | accepted, documented, model-extraction, data check passed | “"POPLATEK MESICNE" stands for monthly issuance” |
| `POPLATEK TYDNE` | weekly issuance | accepted, documented, model-extraction, data check passed | “"POPLATEK TYDNE" stands for weekly issuance” |
| `POPLATEK PO OBRATU` | issuance after transaction | accepted, documented, model-extraction, data check passed | “"POPLATEK PO OBRATU" stands for issuance after transaction” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
