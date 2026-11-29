---
type: value_dictionary
title: Codes of registration.grade
description: Documented stored codes of registration.grade.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cs-semester/
'@id': values/registration-col-grade
'@type': ValueDictionary
isPartOf: ./
page: values/registration-col-grade.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/registration#col-grade
valuesComplete: true
entry:
- '@id': values/registration-col-grade#code-a-entry
  '@type': ValueEntry
  code: A
  prefLabel: excellent -- 4
  inScheme: values/registration-col-grade
  claim:
  - '@id': values/registration-col-grade#code-a
    '@type': Claim
    statement: Stored code A means excellent -- 4 in registration.grade.
    about: values/registration-col-grade#code-a-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#registration-grade]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'A: excellent -- 4'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/registration-col-grade#code-b-entry
  '@type': ValueEntry
  code: B
  prefLabel: good -- 3
  inScheme: values/registration-col-grade
  claim:
  - '@id': values/registration-col-grade#code-b
    '@type': Claim
    statement: Stored code B means good -- 3 in registration.grade.
    about: values/registration-col-grade#code-b-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#registration-grade]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'B: good -- 3'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/registration-col-grade#code-c-entry
  '@type': ValueEntry
  code: C
  prefLabel: fair -- 2
  inScheme: values/registration-col-grade
  claim:
  - '@id': values/registration-col-grade#code-c
    '@type': Claim
    statement: Stored code C means fair -- 2 in registration.grade.
    about: values/registration-col-grade#code-c-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#registration-grade]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'C: fair -- 2'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/registration-col-grade#code-d-entry
  '@type': ValueEntry
  code: D
  prefLabel: poorly pass -- 1
  inScheme: values/registration-col-grade
  claim:
  - '@id': values/registration-col-grade#code-d
    '@type': Claim
    statement: Stored code D means poorly pass -- 1 in registration.grade.
    about: values/registration-col-grade#code-d-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#registration-grade]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'D: poorly pass -- 1'
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `registration.grade`

Source passage: `references/database-description#registration-grade`. All 4 distinct values stored in `registration.grade` are documented here. Each row states that the stored code has this meaning in `registration.grade`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `A` | excellent -- 4 | accepted, documented, model-extraction, data check passed | “A: excellent -- 4” |
| `B` | good -- 3 | accepted, documented, model-extraction, data check passed | “B: good -- 3” |
| `C` | fair -- 2 | accepted, documented, model-extraction, data check passed | “C: fair -- 2” |
| `D` | poorly pass -- 1 | accepted, documented, model-extraction, data check passed | “D: poorly pass -- 1” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
