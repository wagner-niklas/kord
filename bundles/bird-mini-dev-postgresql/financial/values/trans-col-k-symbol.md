---
type: value_dictionary
title: Codes of trans.k_symbol
description: Documented stored codes of trans.k_symbol.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/financial/
'@id': values/trans-col-k-symbol
'@type': ValueDictionary
isPartOf: ./
page: values/trans-col-k-symbol.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/trans#col-k-symbol
valuesComplete: false
entry:
- '@id': values/trans-col-k-symbol#code-pojistne-entry
  '@type': ValueEntry
  code: POJISTNE
  prefLabel: insurrance payment
  inScheme: values/trans-col-k-symbol
  claim:
  - '@id': values/trans-col-k-symbol#code-pojistne
    '@type': Claim
    statement: Stored code POJISTNE means insurrance payment in trans.k_symbol.
    about: values/trans-col-k-symbol#code-pojistne-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#trans-k-symbol]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"POJISTNE": stands for insurrance payment'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/trans-col-k-symbol#code-sluzby-entry
  '@type': ValueEntry
  code: SLUZBY
  prefLabel: payment for statement
  inScheme: values/trans-col-k-symbol
  claim:
  - '@id': values/trans-col-k-symbol#code-sluzby
    '@type': Claim
    statement: Stored code SLUZBY means payment for statement in trans.k_symbol.
    about: values/trans-col-k-symbol#code-sluzby-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#trans-k-symbol]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"SLUZBY": stands for payment for statement'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/trans-col-k-symbol#code-urok-entry
  '@type': ValueEntry
  code: UROK
  prefLabel: interest credited
  inScheme: values/trans-col-k-symbol
  claim:
  - '@id': values/trans-col-k-symbol#code-urok
    '@type': Claim
    statement: Stored code UROK means interest credited in trans.k_symbol.
    about: values/trans-col-k-symbol#code-urok-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#trans-k-symbol]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"UROK": stands for interest credited'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/trans-col-k-symbol#code-sankc-urok-entry
  '@type': ValueEntry
  code: SANKC. UROK
  prefLabel: sanction interest if negative balance
  inScheme: values/trans-col-k-symbol
  claim:
  - '@id': values/trans-col-k-symbol#code-sankc-urok
    '@type': Claim
    statement: Stored code SANKC. UROK means sanction interest if negative balance in trans.k_symbol.
    about: values/trans-col-k-symbol#code-sankc-urok-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#trans-k-symbol]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"SANKC. UROK": sanction interest if negative balance'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/trans-col-k-symbol#code-sipo-entry
  '@type': ValueEntry
  code: SIPO
  prefLabel: household
  inScheme: values/trans-col-k-symbol
  claim:
  - '@id': values/trans-col-k-symbol#code-sipo
    '@type': Claim
    statement: Stored code SIPO means household in trans.k_symbol.
    about: values/trans-col-k-symbol#code-sipo-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#trans-k-symbol]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"SIPO": stands for household'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/trans-col-k-symbol#code-duchod-entry
  '@type': ValueEntry
  code: DUCHOD
  prefLabel: old-age pension
  inScheme: values/trans-col-k-symbol
  claim:
  - '@id': values/trans-col-k-symbol#code-duchod
    '@type': Claim
    statement: Stored code DUCHOD means old-age pension in trans.k_symbol.
    about: values/trans-col-k-symbol#code-duchod-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#trans-k-symbol]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"DUCHOD": stands for old-age pension'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/trans-col-k-symbol#code-uver-entry
  '@type': ValueEntry
  code: UVER
  prefLabel: loan payment
  inScheme: values/trans-col-k-symbol
  claim:
  - '@id': values/trans-col-k-symbol#code-uver
    '@type': Claim
    statement: Stored code UVER means loan payment in trans.k_symbol.
    about: values/trans-col-k-symbol#code-uver-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#trans-k-symbol]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"UVER": stands for loan payment'
    assessment: {'@type': Assessment, supportState: supported}
---

# Codes of `trans.k_symbol`

Source passage: `references/database-description#trans-k-symbol`. The column stores 8 distinct values; 1 of them has no documented code here: ` ` (53433 rows). Each row states that the stored code has this meaning in `trans.k_symbol`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `POJISTNE` | insurrance payment | accepted, documented, model-extraction, data check passed | “"POJISTNE": stands for insurrance payment” |
| `SLUZBY` | payment for statement | accepted, documented, model-extraction, data check passed | “"SLUZBY": stands for payment for statement” |
| `UROK` | interest credited | accepted, documented, model-extraction, data check passed | “"UROK": stands for interest credited” |
| `SANKC. UROK` | sanction interest if negative balance | accepted, documented, model-extraction, data check passed | “"SANKC. UROK": sanction interest if negative balance” |
| `SIPO` | household | accepted, documented, model-extraction, data check passed | “"SIPO": stands for household” |
| `DUCHOD` | old-age pension | accepted, documented, model-extraction, data check passed | “"DUCHOD": stands for old-age pension” |
| `UVER` | loan payment | accepted, documented, model-extraction, data check passed | “"UVER": stands for loan payment” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
