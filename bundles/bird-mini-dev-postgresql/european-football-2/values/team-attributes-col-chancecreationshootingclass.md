---
type: value_dictionary
title: Codes of team_attributes.chancecreationshootingclass
description: Documented stored codes of team_attributes.chancecreationshootingclass.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/european-football-2/
'@id': values/team-attributes-col-chancecreationshootingclass
'@type': ValueDictionary
isPartOf: ./
page: values/team-attributes-col-chancecreationshootingclass.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/team-attributes#col-chancecreationshootingclass
valuesComplete: true
entry:
- '@id': values/team-attributes-col-chancecreationshootingclass#code-little-entry
  '@type': ValueEntry
  code: Little
  prefLabel: 1-33
  inScheme: values/team-attributes-col-chancecreationshootingclass
  claim:
  - '@id': values/team-attributes-col-chancecreationshootingclass#code-little
    '@type': Claim
    statement: Stored code Little means 1-33 in team_attributes.chancecreationshootingclass.
    about: values/team-attributes-col-chancecreationshootingclass#code-little-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#team-attributes-chancecreationshootingclass]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• Little: 1-33'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/team-attributes-col-chancecreationshootingclass#code-normal-entry
  '@type': ValueEntry
  code: Normal
  prefLabel: 34-66
  inScheme: values/team-attributes-col-chancecreationshootingclass
  claim:
  - '@id': values/team-attributes-col-chancecreationshootingclass#code-normal
    '@type': Claim
    statement: Stored code Normal means 34-66 in team_attributes.chancecreationshootingclass.
    about: values/team-attributes-col-chancecreationshootingclass#code-normal-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#team-attributes-chancecreationshootingclass]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• Normal: 34-66'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/team-attributes-col-chancecreationshootingclass#code-lots-entry
  '@type': ValueEntry
  code: Lots
  prefLabel: 66-100
  inScheme: values/team-attributes-col-chancecreationshootingclass
  claim:
  - '@id': values/team-attributes-col-chancecreationshootingclass#code-lots
    '@type': Claim
    statement: Stored code Lots means 66-100 in team_attributes.chancecreationshootingclass.
    about: values/team-attributes-col-chancecreationshootingclass#code-lots-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#team-attributes-chancecreationshootingclass]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• Lots: 66-100'
    assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The passage assigns ''Lots'' the range 66-100, but the record''s meaning field says ''66-100'' while the passage also lists ''Normal'' as 34-66, creating an overlap at 66 that is not resolved by the source.'}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `team_attributes.chancecreationshootingclass`

Source passage: `references/database-description#team-attributes-chancecreationshootingclass`. All 3 distinct values stored in `team_attributes.chancecreationshootingclass` are documented here. Each row states that the stored code has this meaning in `team_attributes.chancecreationshootingclass`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `Little` | 1-33 | accepted, documented, model-extraction, data check passed | “• Little: 1-33” |
| `Normal` | 34-66 | accepted, documented, model-extraction, data check passed | “• Normal: 34-66” |
| `Lots` | 66-100 | accepted, documented, model-extraction, data check passed | “• Lots: 66-100” Note: Critic: The passage assigns 'Lots' the range 66-100, but the record's meaning field says '66-100' while the passage also lists 'Normal' as 34-66, creating an overlap at 66 that is not resolved by the source. |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
