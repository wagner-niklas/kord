---
type: value_dictionary
title: Codes of team_attributes.defencepressureclass
description: Documented stored codes of team_attributes.defencepressureclass.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/european-football-2/
'@id': values/team-attributes-col-defencepressureclass
'@type': ValueDictionary
isPartOf: ./
page: values/team-attributes-col-defencepressureclass.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/team-attributes#col-defencepressureclass
valuesComplete: true
entry:
- '@id': values/team-attributes-col-defencepressureclass#code-deep-entry
  '@type': ValueEntry
  code: Deep
  prefLabel: 1-33
  inScheme: values/team-attributes-col-defencepressureclass
  claim:
  - '@id': values/team-attributes-col-defencepressureclass#code-deep
    '@type': Claim
    statement: Stored code Deep means 1-33 in team_attributes.defencepressureclass.
    about: values/team-attributes-col-defencepressureclass#code-deep-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#team-attributes-defencepressureclass]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• Deep: 1-33'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/team-attributes-col-defencepressureclass#code-medium-entry
  '@type': ValueEntry
  code: Medium
  prefLabel: 34-66
  inScheme: values/team-attributes-col-defencepressureclass
  claim:
  - '@id': values/team-attributes-col-defencepressureclass#code-medium
    '@type': Claim
    statement: Stored code Medium means 34-66 in team_attributes.defencepressureclass.
    about: values/team-attributes-col-defencepressureclass#code-medium-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#team-attributes-defencepressureclass]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• Medium: 34-66'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/team-attributes-col-defencepressureclass#code-high-entry
  '@type': ValueEntry
  code: High
  prefLabel: 66-100
  inScheme: values/team-attributes-col-defencepressureclass
  claim:
  - '@id': values/team-attributes-col-defencepressureclass#code-high
    '@type': Claim
    statement: Stored code High means 66-100 in team_attributes.defencepressureclass.
    about: values/team-attributes-col-defencepressureclass#code-high-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#team-attributes-defencepressureclass]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• High: 66-100'
    assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The passage assigns ''High'' the range 66-100, but the record''s meaning field says ''66-100'' while the passage also lists ''Medium'' as 34-66, creating an overlap at 66 that is not resolved by the source.'}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `team_attributes.defencepressureclass`

Source passage: `references/database-description#team-attributes-defencepressureclass`. All 3 distinct values stored in `team_attributes.defencepressureclass` are documented here. Each row states that the stored code has this meaning in `team_attributes.defencepressureclass`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `Deep` | 1-33 | accepted, documented, model-extraction, data check passed | “• Deep: 1-33” |
| `Medium` | 34-66 | accepted, documented, model-extraction, data check passed | “• Medium: 34-66” |
| `High` | 66-100 | accepted, documented, model-extraction, data check passed | “• High: 66-100” Note: Critic: The passage assigns 'High' the range 66-100, but the record's meaning field says '66-100' while the passage also lists 'Medium' as 34-66, creating an overlap at 66 that is not resolved by the source. |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
