---
type: concept
title: player attribute snapshot
description: A player attribute snapshot is the FIFA attributes of a player recorded on a specific date.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/european-football-2/
'@id': concepts/player-attribute-snapshot
'@type': Concept
isPartOf: ./
page: concepts/player-attribute-snapshot.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/player-attributes]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/player-attribute-snapshot#definition
  '@type': Claim
  statement: A player attribute snapshot is the FIFA attributes of a player recorded on a specific date.
  about: concepts/player-attribute-snapshot
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# player attribute snapshot

A player attribute snapshot is the FIFA attributes of a player recorded on a specific date.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`Player_Attributes`](../tables/player-attributes.md); its other columns are on the table page.

## Rules computed per player attribute snapshot

- [overall rating range](../rules/overall-rating-range.md) (candidate): The rating is between 0-100
- [potential score range](../rules/potential-score-range.md) (candidate): The potential score is between 0-100
- [crossing score range](../rules/crossing-score-range.md) (candidate): The crossing score is between 0-100

## Relationships of its table

- [Player_Attributes.player_api_id → Player.player_api_id](../mappings/player-attributes-player-api-id-to-player.md) (accepted)
- [Player_Attributes.player_fifa_api_id → Player.player_fifa_api_id](../mappings/player-attributes-player-fifa-api-id-to-player.md) (accepted)

## Code lists of its columns

- [`Player_Attributes.attacking_work_rate`](../values/player-attributes-col-attacking-work-rate.md)
- [`Player_Attributes.defensive_work_rate`](../values/player-attributes-col-defensive-work-rate.md)
- [`Player_Attributes.preferred_foot`](../values/player-attributes-col-preferred-foot.md)
