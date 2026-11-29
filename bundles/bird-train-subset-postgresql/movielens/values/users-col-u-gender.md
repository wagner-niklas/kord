---
type: value_dictionary
title: Codes of users.u_gender
description: Documented stored codes of users.u_gender.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/movielens/
'@id': values/users-col-u-gender
'@type': ValueDictionary
isPartOf: ./
page: values/users-col-u-gender.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/users#col-u-gender
valuesComplete: true
entry:
- '@id': values/users-col-u-gender#code-m-entry
  '@type': ValueEntry
  code: M
  prefLabel: Male
  inScheme: values/users-col-u-gender
  claim:
  - '@id': values/users-col-u-gender#code-m
    '@type': Claim
    statement: Stored code M means Male in users.u_gender.
    about: values/users-col-u-gender#code-m-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#users-u-gender]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'M / F: Male / Female'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/users-col-u-gender#code-f-entry
  '@type': ValueEntry
  code: F
  prefLabel: Female
  inScheme: values/users-col-u-gender
  claim:
  - '@id': values/users-col-u-gender#code-f
    '@type': Claim
    statement: Stored code F means Female in users.u_gender.
    about: values/users-col-u-gender#code-f-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#users-u-gender]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'M / F: Male / Female'
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `users.u_gender`

Source passage: `references/database-description#users-u-gender`. All 2 distinct values stored in `users.u_gender` are documented here. Each row states that the stored code has this meaning in `users.u_gender`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `M` | Male | accepted, documented, model-extraction, data check passed | “M / F: Male / Female” |
| `F` | Female | accepted, documented, model-extraction, data check passed | “M / F: Male / Female” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
