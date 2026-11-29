---
type: value_dictionary
title: Codes of cards.availability
description: Documented stored codes of cards.availability.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/card-games/
'@id': values/cards-col-availability
'@type': ValueDictionary
isPartOf: ./
page: values/cards-col-availability.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/cards#col-availability
valuesComplete: false
entry:
- '@id': values/cards-col-availability#code-arena-entry
  '@type': ValueEntry
  code: arena
  prefLabel: arena
  inScheme: values/cards-col-availability
  claim:
  - '@id': values/cards-col-availability#code-arena
    '@type': Claim
    statement: arena is a documented value of cards.availability; the documentation gives no separate meaning.
    about: values/cards-col-availability#code-arena-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#cards-availability]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"arena", "dreamcast", "mtgo", "paper", "shandalar"'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/cards-col-availability#code-dreamcast-entry
  '@type': ValueEntry
  code: dreamcast
  prefLabel: dreamcast
  inScheme: values/cards-col-availability
  claim:
  - '@id': values/cards-col-availability#code-dreamcast
    '@type': Claim
    statement: dreamcast is a documented value of cards.availability; the documentation gives no separate meaning.
    about: values/cards-col-availability#code-dreamcast-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#cards-availability]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"arena", "dreamcast", "mtgo", "paper", "shandalar"'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/cards-col-availability#code-mtgo-entry
  '@type': ValueEntry
  code: mtgo
  prefLabel: mtgo
  inScheme: values/cards-col-availability
  claim:
  - '@id': values/cards-col-availability#code-mtgo
    '@type': Claim
    statement: mtgo is a documented value of cards.availability; the documentation gives no separate meaning.
    about: values/cards-col-availability#code-mtgo-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#cards-availability]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"arena", "dreamcast", "mtgo", "paper", "shandalar"'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/cards-col-availability#code-paper-entry
  '@type': ValueEntry
  code: paper
  prefLabel: paper
  inScheme: values/cards-col-availability
  claim:
  - '@id': values/cards-col-availability#code-paper
    '@type': Claim
    statement: paper is a documented value of cards.availability; the documentation gives no separate meaning.
    about: values/cards-col-availability#code-paper-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#cards-availability]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"arena", "dreamcast", "mtgo", "paper", "shandalar"'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/cards-col-availability#code-shandalar-entry
  '@type': ValueEntry
  code: shandalar
  prefLabel: shandalar
  inScheme: values/cards-col-availability
  claim:
  - '@id': values/cards-col-availability#code-shandalar
    '@type': Claim
    statement: shandalar is a documented value of cards.availability; the documentation gives no separate meaning.
    about: values/cards-col-availability#code-shandalar-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#cards-availability]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"arena", "dreamcast", "mtgo", "paper", "shandalar"'
    assessment: {'@type': Assessment, supportState: supported}
---

# Codes of `cards.availability`

Source passage: `references/database-description#cards-availability`. The column stores 9 distinct values; 4 of them have no documented code here: `mtgo,paper` (25459 rows), `arena,mtgo,paper` (4609 rows), `arena,paper` (490 rows), `arena,mtgo` (14 rows). Each of them lists documented codes separated by commas (`mtgo,paper` is `mtgo` and `paper`), so a code may be one item of the stored value rather than the whole value. Each row states that the stored code has this meaning in `cards.availability`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `arena` | (value only) | accepted, documented, model-extraction, data check passed | “"arena", "dreamcast", "mtgo", "paper", "shandalar"” |
| `dreamcast` | (value only) | accepted, documented, model-extraction, data check passed | “"arena", "dreamcast", "mtgo", "paper", "shandalar"” |
| `mtgo` | (value only) | accepted, documented, model-extraction, data check passed | “"arena", "dreamcast", "mtgo", "paper", "shandalar"” |
| `paper` | (value only) | accepted, documented, model-extraction, data check passed | “"arena", "dreamcast", "mtgo", "paper", "shandalar"” |
| `shandalar` | (value only) | accepted, documented, model-extraction, data check passed | “"arena", "dreamcast", "mtgo", "paper", "shandalar"” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
