---
type: concept
title: team attribute snapshot
description: A team attribute snapshot is a set of tactical attribute settings recorded for a team on a specific date.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/european-football-2/
'@id': concepts/team-attribute-snapshot
'@type': Concept
isPartOf: ./
page: concepts/team-attribute-snapshot.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/team-attributes]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/team-attribute-snapshot#definition
  '@type': Claim
  statement: A team attribute snapshot is a set of tactical attribute settings recorded for a team on a specific date.
  about: concepts/team-attribute-snapshot
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# team attribute snapshot

A team attribute snapshot is a set of tactical attribute settings recorded for a team on a specific date.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`Team_Attributes`](../tables/team-attributes.md); its other columns are on the table page.

## Rules computed per team attribute snapshot

- [buildUpPlaySpeed range](../rules/buildupplayspeed-range.md) (candidate): the score which is between 1-00
- [buildUpPlaySpeedClass range classification](../rules/buildupplayspeedclass-range-classification.md) (candidate): Slow: 1-33, Balanced: 34-66, Fast: 66-100
- [buildUpPlayDribblingClass ranges](../rules/buildupplaydribblingclass-ranges.md) (candidate): Little: 1-33; Normal: 34-66; Lots: 66-100
- [buildUpPlayPassingClass ranges](../rules/buildupplaypassingclass-ranges.md) (candidate): Short: 1-33; Mixed: 34-66; Long: 66-100
- [chance creation passing class ranges](../rules/chance-creation-passing-class-ranges.md) (candidate): Safe: 1-33, Normal: 34-66, Risky: 66-100
- [chance creation crossing class ranges](../rules/chance-creation-crossing-class-ranges.md) (candidate): Little: 1-33, Normal: 34-66, Lots: 66-100
- [chance creation shooting class ranges](../rules/chance-creation-shooting-class-ranges.md) (candidate): Little: 1-33; Normal: 34-66; Lots: 66-100
- [defence pressure class ranges](../rules/defence-pressure-class-ranges.md) (candidate): Deep: 1-33; Medium: 34-66; High: 66-100
- [defence aggression class ranges](../rules/defence-aggression-class-ranges.md) (candidate): Contain: 1-33; Press: 34-66; Double: 66-100
- [defence team width class](../rules/defence-team-width-class.md) (candidate): Narrow: 1-33; Normal: 34-66; Wide: 66-100

## Relationships of its table

- [Team_Attributes.team_api_id → Team.team_api_id](../mappings/team-attributes-team-api-id-to-team.md) (accepted)
- [Team_Attributes.team_fifa_api_id → Team.team_fifa_api_id](../mappings/team-attributes-team-fifa-api-id-to-team.md) (accepted)

## Code lists of its columns

- [`Team_Attributes.buildUpPlayDribblingClass`](../values/team-attributes-col-buildupplaydribblingclass.md)
- [`Team_Attributes.buildUpPlayPassingClass`](../values/team-attributes-col-buildupplaypassingclass.md)
- [`Team_Attributes.buildUpPlayPositioningClass`](../values/team-attributes-col-buildupplaypositioningclass.md)
- [`Team_Attributes.buildUpPlaySpeedClass`](../values/team-attributes-col-buildupplayspeedclass.md)
- [`Team_Attributes.chanceCreationCrossingClass`](../values/team-attributes-col-chancecreationcrossingclass.md)
- [`Team_Attributes.chanceCreationPassingClass`](../values/team-attributes-col-chancecreationpassingclass.md)
- [`Team_Attributes.chanceCreationPositioningClass`](../values/team-attributes-col-chancecreationpositioningclass.md)
- [`Team_Attributes.chanceCreationShootingClass`](../values/team-attributes-col-chancecreationshootingclass.md)
- [`Team_Attributes.defenceAggressionClass`](../values/team-attributes-col-defenceaggressionclass.md)
- [`Team_Attributes.defenceDefenderLineClass`](../values/team-attributes-col-defencedefenderlineclass.md)
- [`Team_Attributes.defencePressureClass`](../values/team-attributes-col-defencepressureclass.md)
- [`Team_Attributes.defenceTeamWidthClass`](../values/team-attributes-col-defenceteamwidthclass.md)
