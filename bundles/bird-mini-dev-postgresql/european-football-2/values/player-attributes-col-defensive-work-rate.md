---
type: value_dictionary
title: Codes of player_attributes.defensive_work_rate
description: Documented stored codes of player_attributes.defensive_work_rate.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/european-football-2/
'@id': values/player-attributes-col-defensive-work-rate
'@type': ValueDictionary
isPartOf: ./
page: values/player-attributes-col-defensive-work-rate.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/player-attributes#col-defensive-work-rate
valuesComplete: false
entry:
- '@id': values/player-attributes-col-defensive-work-rate#code-high-entry
  '@type': ValueEntry
  code: high
  prefLabel: remain in his position and defense while the team attacks
  inScheme: values/player-attributes-col-defensive-work-rate
  claim:
  - '@id': values/player-attributes-col-defensive-work-rate#code-high
    '@type': Claim
    statement: Stored code high means remain in his position and defense while the team attacks in player_attributes.defensive_work_rate.
    about: values/player-attributes-col-defensive-work-rate#code-high-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#player-attributes-defensive-work-rate]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• high: remain in his position and defense while the team attacks'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/player-attributes-col-defensive-work-rate#code-medium-entry
  '@type': ValueEntry
  code: medium
  prefLabel: implies that the player will select the defensive actions he will join in
  inScheme: values/player-attributes-col-defensive-work-rate
  claim:
  - '@id': values/player-attributes-col-defensive-work-rate#code-medium
    '@type': Claim
    statement: Stored code medium means implies that the player will select the defensive actions he will join in in player_attributes.defensive_work_rate.
    about: values/player-attributes-col-defensive-work-rate#code-medium-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#player-attributes-defensive-work-rate]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• medium: implies that the player will select the defensive actions he will join in'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/player-attributes-col-defensive-work-rate#code-low-entry
  '@type': ValueEntry
  code: low
  prefLabel: implies that the player is going to be in all of your attack moves instead of defensing
  inScheme: values/player-attributes-col-defensive-work-rate
  claim:
  - '@id': values/player-attributes-col-defensive-work-rate#code-low
    '@type': Claim
    statement: Stored code low means implies that the player is going to be in all of your attack moves instead of defensing in player_attributes.defensive_work_rate.
    about: values/player-attributes-col-defensive-work-rate#code-low-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#player-attributes-defensive-work-rate]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• low: implies that the player is going to be in all of your attack moves instead of defensing'
    assessment: {'@type': Assessment, supportState: supported}
---

# Codes of `player_attributes.defensive_work_rate`

Source passage: `references/database-description#player-attributes-defensive-work-rate`. The column stores 19 distinct values; this list documents 3 codes, so further stored values may have no documented meaning. Each row states that the stored code has this meaning in `player_attributes.defensive_work_rate`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `high` | remain in his position and defense while the team attacks | accepted, documented, model-extraction, data check passed | “• high: remain in his position and defense while the team attacks” |
| `medium` | implies that the player will select the defensive actions he will join in | accepted, documented, model-extraction, data check passed | “• medium: implies that the player will select the defensive actions he will join in” |
| `low` | implies that the player is going to be in all of your attack moves instead of defensing | accepted, documented, model-extraction, data check passed | “• low: implies that the player is going to be in all of your attack moves instead of defensing” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
