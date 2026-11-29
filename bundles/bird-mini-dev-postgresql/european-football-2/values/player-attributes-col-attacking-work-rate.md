---
type: value_dictionary
title: Codes of player_attributes.attacking_work_rate
description: Documented stored codes of player_attributes.attacking_work_rate.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/european-football-2/
'@id': values/player-attributes-col-attacking-work-rate
'@type': ValueDictionary
isPartOf: ./
page: values/player-attributes-col-attacking-work-rate.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/player-attributes#col-attacking-work-rate
valuesComplete: false
entry:
- '@id': values/player-attributes-col-attacking-work-rate#code-high-entry
  '@type': ValueEntry
  code: high
  prefLabel: implies that the player is going to be in all of your attack moves
  inScheme: values/player-attributes-col-attacking-work-rate
  claim:
  - '@id': values/player-attributes-col-attacking-work-rate#code-high
    '@type': Claim
    statement: Stored code high means implies that the player is going to be in all of your attack moves in player_attributes.attacking_work_rate.
    about: values/player-attributes-col-attacking-work-rate#code-high-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#player-attributes-attacking-work-rate]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• high: implies that the player is going to be in all of your attack moves'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/player-attributes-col-attacking-work-rate#code-medium-entry
  '@type': ValueEntry
  code: medium
  prefLabel: implies that the player will select the attack actions he will join in
  inScheme: values/player-attributes-col-attacking-work-rate
  claim:
  - '@id': values/player-attributes-col-attacking-work-rate#code-medium
    '@type': Claim
    statement: Stored code medium means implies that the player will select the attack actions he will join in in player_attributes.attacking_work_rate.
    about: values/player-attributes-col-attacking-work-rate#code-medium-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#player-attributes-attacking-work-rate]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• medium: implies that the player will select the attack actions he will join in'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/player-attributes-col-attacking-work-rate#code-low-entry
  '@type': ValueEntry
  code: low
  prefLabel: remain in his position while the team attacks
  inScheme: values/player-attributes-col-attacking-work-rate
  claim:
  - '@id': values/player-attributes-col-attacking-work-rate#code-low
    '@type': Claim
    statement: Stored code low means remain in his position while the team attacks in player_attributes.attacking_work_rate.
    about: values/player-attributes-col-attacking-work-rate#code-low-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#player-attributes-attacking-work-rate]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• low: remain in his position while the team attacks'
    assessment: {'@type': Assessment, supportState: supported}
---

# Codes of `player_attributes.attacking_work_rate`

Source passage: `references/database-description#player-attributes-attacking-work-rate`. The column stores 8 distinct values; 5 of them have no documented code here: `None` (3639 rows), `norm` (348 rows), `y` (106 rows), `le` (104 rows), `stoc` (89 rows). Each row states that the stored code has this meaning in `player_attributes.attacking_work_rate`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `high` | implies that the player is going to be in all of your attack moves | accepted, documented, model-extraction, data check passed | “• high: implies that the player is going to be in all of your attack moves” |
| `medium` | implies that the player will select the attack actions he will join in | accepted, documented, model-extraction, data check passed | “• medium: implies that the player will select the attack actions he will join in” |
| `low` | remain in his position while the team attacks | accepted, documented, model-extraction, data check passed | “• low: remain in his position while the team attacks” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
