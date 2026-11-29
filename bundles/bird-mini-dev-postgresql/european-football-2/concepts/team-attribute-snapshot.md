---
type: concept
title: team attribute snapshot
description: A team attribute snapshot is the tactical attributes of a team recorded on a specific date.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/european-football-2/
'@id': concepts/team-attribute-snapshot
'@type': Concept
isPartOf: ./
page: concepts/team-attribute-snapshot.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/team-attributes]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/team-attribute-snapshot#definition
  '@type': Claim
  statement: A team attribute snapshot is the tactical attributes of a team recorded on a specific date.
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

A team attribute snapshot is the tactical attributes of a team recorded on a specific date.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`team_attributes`](../tables/team-attributes.md); its other columns are on the table page.

## Rules computed per team attribute snapshot

- [buildUpPlaySpeedClass range classification](../rules/buildupplayspeedclass-range-classification.md) (candidate): Slow: 1-33, Balanced: 34-66, Fast: 66-100
- [buildUpPlayDribblingClass range classification](../rules/buildupplaydribblingclass-range-classification.md) (candidate): Little: 1-33; Normal: 34-66; Lots: 66-100
- [buildUpPlayPassingClass range classification](../rules/buildupplaypassingclass-range-classification.md) (candidate): Short: 1-33; Mixed: 34-66; Long: 66-100
- [chance creation passing class ranges](../rules/chance-creation-passing-class-ranges.md) (candidate): Safe: 1-33; Normal: 34-66; Risky: 66-100
- [chance creation crossing class](../rules/chance-creation-crossing-class.md) (candidate): Little: 1-33; Normal: 34-66; Lots: 66-100
- [chance creation shooting class ranges](../rules/chance-creation-shooting-class-ranges.md) (candidate): Little: 1-33; Normal: 34-66; Lots: 66-100
- [defence pressure class ranges](../rules/defence-pressure-class-ranges.md) (candidate): Deep: 1-33; Medium: 34-66; High: 66-100
- [defence aggression class](../rules/defence-aggression-class.md) (candidate): Contain: 1-33; Press: 34-66; Double: 66-100
- [defence team width class](../rules/defence-team-width-class.md) (candidate): Narrow: 1-33; Normal: 34-66; Wide: 66-100

## Relationships of its table

- [team_attributes.team_api_id → team.team_api_id](../mappings/team-attributes-team-api-id-to-team.md) (accepted)
- [team_attributes.team_fifa_api_id → team.team_fifa_api_id](../mappings/team-attributes-team-fifa-api-id-to-team.md) (accepted)

## Code lists of its columns

- [`team_attributes.buildupplaydribblingclass`](../values/team-attributes-col-buildupplaydribblingclass.md)
- [`team_attributes.buildupplaypassingclass`](../values/team-attributes-col-buildupplaypassingclass.md)
- [`team_attributes.buildupplaypositioningclass`](../values/team-attributes-col-buildupplaypositioningclass.md)
- [`team_attributes.buildupplayspeedclass`](../values/team-attributes-col-buildupplayspeedclass.md)
- [`team_attributes.chancecreationcrossingclass`](../values/team-attributes-col-chancecreationcrossingclass.md)
- [`team_attributes.chancecreationpassingclass`](../values/team-attributes-col-chancecreationpassingclass.md)
- [`team_attributes.chancecreationpositioningclass`](../values/team-attributes-col-chancecreationpositioningclass.md)
- [`team_attributes.chancecreationshootingclass`](../values/team-attributes-col-chancecreationshootingclass.md)
- [`team_attributes.defenceaggressionclass`](../values/team-attributes-col-defenceaggressionclass.md)
- [`team_attributes.defencedefenderlineclass`](../values/team-attributes-col-defencedefenderlineclass.md)
- [`team_attributes.defencepressureclass`](../values/team-attributes-col-defencepressureclass.md)
- [`team_attributes.defenceteamwidthclass`](../values/team-attributes-col-defenceteamwidthclass.md)
