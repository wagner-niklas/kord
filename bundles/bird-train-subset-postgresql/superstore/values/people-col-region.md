---
type: value_dictionary
title: Codes of people.region
description: Documented stored codes of people.region.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/superstore/
'@id': values/people-col-region
'@type': ValueDictionary
isPartOf: ./
page: values/people-col-region.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/people#col-region
valuesComplete: true
entry:
- '@id': values/people-col-region#code-central-entry
  '@type': ValueEntry
  code: Central
  prefLabel: Central
  inScheme: values/people-col-region
  claim:
  - '@id': values/people-col-region#code-central
    '@type': Claim
    statement: Central is a documented value of people.region; the documentation gives no separate meaning.
    about: values/people-col-region#code-central-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#people-region]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• Central:'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/people-col-region#code-east-entry
  '@type': ValueEntry
  code: East
  prefLabel: East
  inScheme: values/people-col-region
  claim:
  - '@id': values/people-col-region#code-east
    '@type': Claim
    statement: East is a documented value of people.region; the documentation gives no separate meaning.
    about: values/people-col-region#code-east-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#people-region]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• East:'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/people-col-region#code-west-entry
  '@type': ValueEntry
  code: West
  prefLabel: West
  inScheme: values/people-col-region
  claim:
  - '@id': values/people-col-region#code-west
    '@type': Claim
    statement: West is a documented value of people.region; the documentation gives no separate meaning.
    about: values/people-col-region#code-west-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#people-region]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• West:'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/people-col-region#code-south-entry
  '@type': ValueEntry
  code: South
  prefLabel: South
  inScheme: values/people-col-region
  claim:
  - '@id': values/people-col-region#code-south
    '@type': Claim
    statement: South is a documented value of people.region; the documentation gives no separate meaning.
    about: values/people-col-region#code-south-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#people-region]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• South:'
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `people.region`

Source passage: `references/database-description#people-region`. All 4 distinct values stored in `people.region` are documented here. Each row states that the stored code has this meaning in `people.region`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `Central` | (value only) | accepted, documented, model-extraction, data check passed | “• Central:” |
| `East` | (value only) | accepted, documented, model-extraction, data check passed | “• East:” |
| `West` | (value only) | accepted, documented, model-extraction, data check passed | “• West:” |
| `South` | (value only) | accepted, documented, model-extraction, data check passed | “• South:” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
