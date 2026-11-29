---
type: value_dictionary
title: Codes of player_attributes.preferred_foot
description: Documented stored codes of player_attributes.preferred_foot.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/european-football-2/
'@id': values/player-attributes-col-preferred-foot
'@type': ValueDictionary
isPartOf: ./
page: values/player-attributes-col-preferred-foot.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/player-attributes#col-preferred-foot
valuesComplete: true
entry:
- '@id': values/player-attributes-col-preferred-foot#code-right-entry
  '@type': ValueEntry
  code: right
  prefLabel: right
  inScheme: values/player-attributes-col-preferred-foot
  claim:
  - '@id': values/player-attributes-col-preferred-foot#code-right
    '@type': Claim
    statement: right is a documented value of player_attributes.preferred_foot; the documentation gives no separate meaning.
    about: values/player-attributes-col-preferred-foot#code-right-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#player-attributes-preferred-foot]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'value description: right/ left'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/player-attributes-col-preferred-foot#code-left-entry
  '@type': ValueEntry
  code: left
  prefLabel: left
  inScheme: values/player-attributes-col-preferred-foot
  claim:
  - '@id': values/player-attributes-col-preferred-foot#code-left
    '@type': Claim
    statement: left is a documented value of player_attributes.preferred_foot; the documentation gives no separate meaning.
    about: values/player-attributes-col-preferred-foot#code-left-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#player-attributes-preferred-foot]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'value description: right/ left'
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `player_attributes.preferred_foot`

Source passage: `references/database-description#player-attributes-preferred-foot`. All 2 distinct values stored in `player_attributes.preferred_foot` are documented here. Each row states that the stored code has this meaning in `player_attributes.preferred_foot`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `right` | (value only) | accepted, documented, model-extraction, data check passed | “value description: right/ left” |
| `left` | (value only) | accepted, documented, model-extraction, data check passed | “value description: right/ left” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
