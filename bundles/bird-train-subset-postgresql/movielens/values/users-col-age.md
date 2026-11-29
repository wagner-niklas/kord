---
type: value_dictionary
title: Codes of users.age
description: Documented stored codes of users.age.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/movielens/
'@id': values/users-col-age
'@type': ValueDictionary
isPartOf: ./
page: values/users-col-age.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/users#col-age
valuesComplete: true
entry:
- '@id': values/users-col-age#code-1-entry
  '@type': ValueEntry
  code: '1'
  prefLabel: 1-18 years old
  inScheme: values/users-col-age
  claim:
  - '@id': values/users-col-age#code-1
    '@type': Claim
    statement: Stored code 1 means 1-18 years old in users.age.
    about: values/users-col-age#code-1-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#users-age]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '1: 1-18 years old; '
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/users-col-age#code-18-entry
  '@type': ValueEntry
  code: '18'
  prefLabel: 18-25 years old
  inScheme: values/users-col-age
  claim:
  - '@id': values/users-col-age#code-18
    '@type': Claim
    statement: Stored code 18 means 18-25 years old in users.age.
    about: values/users-col-age#code-18-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#users-age]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '18: 18-25 years old; '
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/users-col-age#code-25-entry
  '@type': ValueEntry
  code: '25'
  prefLabel: 25-35 years old
  inScheme: values/users-col-age
  claim:
  - '@id': values/users-col-age#code-25
    '@type': Claim
    statement: Stored code 25 means 25-35 years old in users.age.
    about: values/users-col-age#code-25-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#users-age]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '25: 25-35 years old; '
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/users-col-age#code-35-entry
  '@type': ValueEntry
  code: '35'
  prefLabel: 35-45 years old
  inScheme: values/users-col-age
  claim:
  - '@id': values/users-col-age#code-35
    '@type': Claim
    statement: Stored code 35 means 35-45 years old in users.age.
    about: values/users-col-age#code-35-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#users-age]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '35: 35-45 years old; '
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/users-col-age#code-45-entry
  '@type': ValueEntry
  code: '45'
  prefLabel: 45-50 years old
  inScheme: values/users-col-age
  claim:
  - '@id': values/users-col-age#code-45
    '@type': Claim
    statement: Stored code 45 means 45-50 years old in users.age.
    about: values/users-col-age#code-45-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#users-age]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '45: 45-50 years old; '
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/users-col-age#code-50-entry
  '@type': ValueEntry
  code: '50'
  prefLabel: 50-56 years old
  inScheme: values/users-col-age
  claim:
  - '@id': values/users-col-age#code-50
    '@type': Claim
    statement: Stored code 50 means 50-56 years old in users.age.
    about: values/users-col-age#code-50-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#users-age]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '50: 50-56 years old; '
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/users-col-age#code-56-entry
  '@type': ValueEntry
  code: '56'
  prefLabel: over 56 years old
  inScheme: values/users-col-age
  claim:
  - '@id': values/users-col-age#code-56
    '@type': Claim
    statement: Stored code 56 means over 56 years old in users.age.
    about: values/users-col-age#code-56-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#users-age]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '56: over 56 years old'
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `users.age`

Source passage: `references/database-description#users-age`. All 7 distinct values stored in `users.age` are documented here. Each row states that the stored code has this meaning in `users.age`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `1` | 1-18 years old | accepted, documented, model-extraction, data check passed | “1: 1-18 years old; ” |
| `18` | 18-25 years old | accepted, documented, model-extraction, data check passed | “18: 18-25 years old; ” |
| `25` | 25-35 years old | accepted, documented, model-extraction, data check passed | “25: 25-35 years old; ” |
| `35` | 35-45 years old | accepted, documented, model-extraction, data check passed | “35: 35-45 years old; ” |
| `45` | 45-50 years old | accepted, documented, model-extraction, data check passed | “45: 45-50 years old; ” |
| `50` | 50-56 years old | accepted, documented, model-extraction, data check passed | “50: 50-56 years old; ” |
| `56` | over 56 years old | accepted, documented, model-extraction, data check passed | “56: over 56 years old” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
