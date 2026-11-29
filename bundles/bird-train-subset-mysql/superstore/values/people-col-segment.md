---
type: value_dictionary
title: Codes of people.Segment
description: Documented stored codes of people.Segment.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-mysql/superstore/
'@id': values/people-col-segment
'@type': ValueDictionary
isPartOf: ./
page: values/people-col-segment.md
generated: {'@id': activities/build-bird-train-subset-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/people#col-segment
valuesComplete: true
entry:
- '@id': values/people-col-segment#code-consumer-entry
  '@type': ValueEntry
  code: Consumer
  prefLabel: Consumer
  inScheme: values/people-col-segment
  claim:
  - '@id': values/people-col-segment#code-consumer
    '@type': Claim
    statement: Consumer is a documented value of people.Segment; the documentation gives no separate meaning.
    about: values/people-col-segment#code-consumer-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#people-segment]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: • consumer
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/people-col-segment#code-home-office-entry
  '@type': ValueEntry
  code: Home Office
  prefLabel: headquarter
  inScheme: values/people-col-segment
  claim:
  - '@id': values/people-col-segment#code-home-office
    '@type': Claim
    statement: Stored code Home Office means headquarter in people.Segment.
    about: values/people-col-segment#code-home-office-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#people-segment]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• home office: synonym: headquarter.'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/people-col-segment#code-corporate-entry
  '@type': ValueEntry
  code: Corporate
  prefLabel: Corporate
  inScheme: values/people-col-segment
  claim:
  - '@id': values/people-col-segment#code-corporate
    '@type': Claim
    statement: Corporate is a documented value of people.Segment; the documentation gives no separate meaning.
    about: values/people-col-segment#code-corporate-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#people-segment]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: • corporate
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `people.Segment`

Source passage: `references/database-description#people-segment`. All 3 distinct values stored in `people.Segment` are documented here. Each row states that the stored code has this meaning in `people.Segment`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `Consumer` | (value only) | accepted, documented, model-extraction, data check passed | “• consumer” |
| `Home Office` | headquarter | accepted, documented, model-extraction, data check passed | “• home office: synonym: headquarter.” |
| `Corporate` | (value only) | accepted, documented, model-extraction, data check passed | “• corporate” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
