---
type: value_dictionary
title: Codes of team_attributes.defenceteamwidthclass
description: Documented stored codes of team_attributes.defenceteamwidthclass.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/european-football-2/
'@id': values/team-attributes-col-defenceteamwidthclass
'@type': ValueDictionary
isPartOf: ./
page: values/team-attributes-col-defenceteamwidthclass.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/team-attributes#col-defenceteamwidthclass
valuesComplete: true
entry:
- '@id': values/team-attributes-col-defenceteamwidthclass#code-narrow-entry
  '@type': ValueEntry
  code: Narrow
  prefLabel: 1-33
  inScheme: values/team-attributes-col-defenceteamwidthclass
  claim:
  - '@id': values/team-attributes-col-defenceteamwidthclass#code-narrow
    '@type': Claim
    statement: Stored code Narrow means 1-33 in team_attributes.defenceteamwidthclass.
    about: values/team-attributes-col-defenceteamwidthclass#code-narrow-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#team-attributes-defenceteamwidthclass]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• Narrow: 1-33'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/team-attributes-col-defenceteamwidthclass#code-normal-entry
  '@type': ValueEntry
  code: Normal
  prefLabel: 34-66
  inScheme: values/team-attributes-col-defenceteamwidthclass
  claim:
  - '@id': values/team-attributes-col-defenceteamwidthclass#code-normal
    '@type': Claim
    statement: Stored code Normal means 34-66 in team_attributes.defenceteamwidthclass.
    about: values/team-attributes-col-defenceteamwidthclass#code-normal-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#team-attributes-defenceteamwidthclass]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• Normal: 34-66'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/team-attributes-col-defenceteamwidthclass#code-wide-entry
  '@type': ValueEntry
  code: Wide
  prefLabel: 66-100
  inScheme: values/team-attributes-col-defenceteamwidthclass
  claim:
  - '@id': values/team-attributes-col-defenceteamwidthclass#code-wide
    '@type': Claim
    statement: Stored code Wide means 66-100 in team_attributes.defenceteamwidthclass.
    about: values/team-attributes-col-defenceteamwidthclass#code-wide-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#team-attributes-defenceteamwidthclass]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• Wide: 66-100'
    assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The passage assigns ''Wide'' the range 66-100, but the record''s meaning field says ''66-100'' while the passage also lists ''Normal'' as 34-66, creating an overlap at 66 that is not resolved by the source.'}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `team_attributes.defenceteamwidthclass`

Source passage: `references/database-description#team-attributes-defenceteamwidthclass`. All 3 distinct values stored in `team_attributes.defenceteamwidthclass` are documented here. Each row states that the stored code has this meaning in `team_attributes.defenceteamwidthclass`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `Narrow` | 1-33 | accepted, documented, model-extraction, data check passed | “• Narrow: 1-33” |
| `Normal` | 34-66 | accepted, documented, model-extraction, data check passed | “• Normal: 34-66” |
| `Wide` | 66-100 | accepted, documented, model-extraction, data check passed | “• Wide: 66-100” Note: Critic: The passage assigns 'Wide' the range 66-100, but the record's meaning field says '66-100' while the passage also lists 'Normal' as 34-66, creating an overlap at 66 that is not resolved by the source. |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
