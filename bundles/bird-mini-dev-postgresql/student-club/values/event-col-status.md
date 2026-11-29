---
type: value_dictionary
title: Codes of event.status
description: Documented stored codes of event.status.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/student-club/
'@id': values/event-col-status
'@type': ValueDictionary
isPartOf: ./
page: values/event-col-status.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/event#col-status
valuesComplete: true
entry:
- '@id': values/event-col-status#code-open-entry
  '@type': ValueEntry
  code: Open
  prefLabel: Open
  inScheme: values/event-col-status
  claim:
  - '@id': values/event-col-status#code-open
    '@type': Claim
    statement: Open is a documented value of event.status; the documentation gives no separate meaning.
    about: values/event-col-status#code-open-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#event-status]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: Open/ Closed/ Planning
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/event-col-status#code-closed-entry
  '@type': ValueEntry
  code: Closed
  prefLabel: Closed
  inScheme: values/event-col-status
  claim:
  - '@id': values/event-col-status#code-closed
    '@type': Claim
    statement: Closed is a documented value of event.status; the documentation gives no separate meaning.
    about: values/event-col-status#code-closed-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#event-status]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: Open/ Closed/ Planning
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/event-col-status#code-planning-entry
  '@type': ValueEntry
  code: Planning
  prefLabel: Planning
  inScheme: values/event-col-status
  claim:
  - '@id': values/event-col-status#code-planning
    '@type': Claim
    statement: Planning is a documented value of event.status; the documentation gives no separate meaning.
    about: values/event-col-status#code-planning-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#event-status]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: Open/ Closed/ Planning
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `event.status`

Source passage: `references/database-description#event-status`. All 3 distinct values stored in `event.status` are documented here. Each row states that the stored code has this meaning in `event.status`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `Open` | (value only) | accepted, documented, model-extraction, data check passed | “Open/ Closed/ Planning” |
| `Closed` | (value only) | accepted, documented, model-extraction, data check passed | “Open/ Closed/ Planning” |
| `Planning` | (value only) | accepted, documented, model-extraction, data check passed | “Open/ Closed/ Planning” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
