---
type: value_dictionary
title: Codes of genre.genre_name
description: Documented stored codes of genre.genre_name.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/video-games/
'@id': values/genre-col-genre-name
'@type': ValueDictionary
isPartOf: ./
page: values/genre-col-genre-name.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/genre#col-genre-name
valuesComplete: false
entry:
- '@id': values/genre-col-genre-name#code-action-entry
  '@type': ValueEntry
  code: Action
  prefLabel: Action
  inScheme: values/genre-col-genre-name
  claim:
  - '@id': values/genre-col-genre-name#code-action
    '@type': Claim
    statement: Action is a documented value of genre.genre_name; the documentation gives no separate meaning.
    about: values/genre-col-genre-name#code-action-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#genre-genre-name]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: such as action, adventure, strategy, or role-playing
    assessment: {'@type': Assessment, supportState: supported, rationale: Stored as 'Action'; the documentation writes 'action'.}
- '@id': values/genre-col-genre-name#code-adventure-entry
  '@type': ValueEntry
  code: Adventure
  prefLabel: Adventure
  inScheme: values/genre-col-genre-name
  claim:
  - '@id': values/genre-col-genre-name#code-adventure
    '@type': Claim
    statement: Adventure is a documented value of genre.genre_name; the documentation gives no separate meaning.
    about: values/genre-col-genre-name#code-adventure-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#genre-genre-name]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: such as action, adventure, strategy, or role-playing
    assessment: {'@type': Assessment, supportState: supported, rationale: Stored as 'Adventure'; the documentation writes 'adventure'.}
- '@id': values/genre-col-genre-name#code-strategy-entry
  '@type': ValueEntry
  code: Strategy
  prefLabel: Strategy
  inScheme: values/genre-col-genre-name
  claim:
  - '@id': values/genre-col-genre-name#code-strategy
    '@type': Claim
    statement: Strategy is a documented value of genre.genre_name; the documentation gives no separate meaning.
    about: values/genre-col-genre-name#code-strategy-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#genre-genre-name]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: such as action, adventure, strategy, or role-playing
    assessment: {'@type': Assessment, supportState: supported, rationale: Stored as 'Strategy'; the documentation writes 'strategy'.}
- '@id': values/genre-col-genre-name#code-role-playing-entry
  '@type': ValueEntry
  code: Role-Playing
  prefLabel: Role-Playing
  inScheme: values/genre-col-genre-name
  claim:
  - '@id': values/genre-col-genre-name#code-role-playing
    '@type': Claim
    statement: Role-Playing is a documented value of genre.genre_name; the documentation gives no separate meaning.
    about: values/genre-col-genre-name#code-role-playing-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#genre-genre-name]
    lifecycle: candidate
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: such as action, adventure, strategy, or role-playing
    assessment: {'@type': Assessment, supportState: supported, rationale: 'Stored as ''Role-Playing''; the documentation writes ''role-playing''. Critic: The passage lists ''role-playing'' as an example genre, but the stored value is ''Role-Playing'' with a hyphen and capital letters; the passage does not specify the exact code string, so attaching this exact value is unsupported.'}
---

# Codes of `genre.genre_name`

Source passage: `references/database-description#genre-genre-name`. The column stores 12 distinct values; this list documents 4 codes, so further stored values may have no documented meaning. Each row states that the stored code has this meaning in `genre.genre_name`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `Action` | (value only) | accepted, documented, model-extraction, data check passed | “such as action, adventure, strategy, or role-playing” Note: Stored as 'Action'; the documentation writes 'action'. |
| `Adventure` | (value only) | accepted, documented, model-extraction, data check passed | “such as action, adventure, strategy, or role-playing” Note: Stored as 'Adventure'; the documentation writes 'adventure'. |
| `Strategy` | (value only) | accepted, documented, model-extraction, data check passed | “such as action, adventure, strategy, or role-playing” Note: Stored as 'Strategy'; the documentation writes 'strategy'. |
| `Role-Playing` | (value only) | candidate, documented, model-extraction, data check passed | “such as action, adventure, strategy, or role-playing” Note: Stored as 'Role-Playing'; the documentation writes 'role-playing'. Critic: The passage lists 'role-playing' as an example genre, but the stored value is 'Role-Playing' with a hyphen and capital letters; the passage does not specify the exact code string, so attaching this exact value is unsupported. |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
