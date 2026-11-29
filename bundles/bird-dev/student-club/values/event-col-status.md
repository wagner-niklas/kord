---
type: value_dictionary
title: Codes of event.status
description: Documented stored codes of event.status.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/student-club/
'@id': values/event-col-status
'@type': ValueDictionary
isPartOf: ./
page: values/event-col-status.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/event#col-status
valuesComplete: false
entry:
- '@id': values/event-col-status#code-closed-entry
  '@type': ValueEntry
  code: Closed
  prefLabel: the event is closed
  inScheme: values/event-col-status
  claim:
  - '@id': values/event-col-status#code-closed
    '@type': Claim
    statement: Stored code Closed means the event is closed in event.status.
    about: values/event-col-status#code-closed-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#event-status]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: is closed
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/event-col-status#code-planning-entry
  '@type': ValueEntry
  code: Planning
  prefLabel: the event is in planning
  inScheme: values/event-col-status
  claim:
  - '@id': values/event-col-status#code-planning
    '@type': Claim
    statement: Stored code Planning means the event is in planning in event.status.
    about: values/event-col-status#code-planning-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#event-status]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: is in planning
    assessment: {'@type': Assessment, supportState: supported}
---

# Codes of `event.status`

Source passage: `references/database-description#event-status`. The column stores 3 distinct values; 1 of them has no documented code here: `Open` (13 rows). Each row states that the stored code has this meaning in `event.status`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `Closed` | the event is closed | accepted, documented, model-extraction, data check passed | “is closed” |
| `Planning` | the event is in planning | accepted, documented, model-extraction, data check passed | “is in planning” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
