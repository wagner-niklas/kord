---
type: value_dictionary
title: Codes of legalities.status
description: Documented stored codes of legalities.status.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/card-games/
'@id': values/legalities-col-status
'@type': ValueDictionary
isPartOf: ./
page: values/legalities-col-status.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/legalities#col-status
valuesComplete: true
entry:
- '@id': values/legalities-col-status#code-legal-entry
  '@type': ValueEntry
  code: Legal
  prefLabel: Legal
  inScheme: values/legalities-col-status
  claim:
  - '@id': values/legalities-col-status#code-legal
    '@type': Claim
    statement: Legal is a documented value of legalities.status; the documentation gives no separate meaning.
    about: values/legalities-col-status#code-legal-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#legalities-status]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• legal

      • banned

      • restricted'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/legalities-col-status#code-banned-entry
  '@type': ValueEntry
  code: Banned
  prefLabel: Banned
  inScheme: values/legalities-col-status
  claim:
  - '@id': values/legalities-col-status#code-banned
    '@type': Claim
    statement: Banned is a documented value of legalities.status; the documentation gives no separate meaning.
    about: values/legalities-col-status#code-banned-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#legalities-status]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• legal

      • banned

      • restricted'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/legalities-col-status#code-restricted-entry
  '@type': ValueEntry
  code: Restricted
  prefLabel: Restricted
  inScheme: values/legalities-col-status
  claim:
  - '@id': values/legalities-col-status#code-restricted
    '@type': Claim
    statement: Restricted is a documented value of legalities.status; the documentation gives no separate meaning.
    about: values/legalities-col-status#code-restricted-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#legalities-status]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• legal

      • banned

      • restricted'
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `legalities.status`

Source passage: `references/database-description#legalities-status`. All 3 distinct values stored in `legalities.status` are documented here. Each row states that the stored code has this meaning in `legalities.status`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `Legal` | (value only) | accepted, documented, model-extraction, data check passed | “• legal • banned • restricted” |
| `Banned` | (value only) | accepted, documented, model-extraction, data check passed | “• legal • banned • restricted” |
| `Restricted` | (value only) | accepted, documented, model-extraction, data check passed | “• legal • banned • restricted” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
