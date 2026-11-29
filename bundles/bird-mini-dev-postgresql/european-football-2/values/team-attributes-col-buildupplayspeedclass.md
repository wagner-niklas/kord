---
type: value_dictionary
title: Codes of team_attributes.buildupplayspeedclass
description: Documented stored codes of team_attributes.buildupplayspeedclass.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/european-football-2/
'@id': values/team-attributes-col-buildupplayspeedclass
'@type': ValueDictionary
isPartOf: ./
page: values/team-attributes-col-buildupplayspeedclass.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/team-attributes#col-buildupplayspeedclass
valuesComplete: true
entry:
- '@id': values/team-attributes-col-buildupplayspeedclass#code-slow-entry
  '@type': ValueEntry
  code: Slow
  prefLabel: 1-33
  inScheme: values/team-attributes-col-buildupplayspeedclass
  claim:
  - '@id': values/team-attributes-col-buildupplayspeedclass#code-slow
    '@type': Claim
    statement: Stored code Slow means 1-33 in team_attributes.buildupplayspeedclass.
    about: values/team-attributes-col-buildupplayspeedclass#code-slow-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#team-attributes-buildupplayspeedclass]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• Slow: 1-33'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/team-attributes-col-buildupplayspeedclass#code-balanced-entry
  '@type': ValueEntry
  code: Balanced
  prefLabel: 34-66
  inScheme: values/team-attributes-col-buildupplayspeedclass
  claim:
  - '@id': values/team-attributes-col-buildupplayspeedclass#code-balanced
    '@type': Claim
    statement: Stored code Balanced means 34-66 in team_attributes.buildupplayspeedclass.
    about: values/team-attributes-col-buildupplayspeedclass#code-balanced-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#team-attributes-buildupplayspeedclass]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• Balanced: 34-66'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/team-attributes-col-buildupplayspeedclass#code-fast-entry
  '@type': ValueEntry
  code: Fast
  prefLabel: 66-100
  inScheme: values/team-attributes-col-buildupplayspeedclass
  claim:
  - '@id': values/team-attributes-col-buildupplayspeedclass#code-fast
    '@type': Claim
    statement: Stored code Fast means 66-100 in team_attributes.buildupplayspeedclass.
    about: values/team-attributes-col-buildupplayspeedclass#code-fast-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#team-attributes-buildupplayspeedclass]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• Fast: 66-100'
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `team_attributes.buildupplayspeedclass`

Source passage: `references/database-description#team-attributes-buildupplayspeedclass`. All 3 distinct values stored in `team_attributes.buildupplayspeedclass` are documented here. Each row states that the stored code has this meaning in `team_attributes.buildupplayspeedclass`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `Slow` | 1-33 | accepted, documented, model-extraction, data check passed | “• Slow: 1-33” |
| `Balanced` | 34-66 | accepted, documented, model-extraction, data check passed | “• Balanced: 34-66” |
| `Fast` | 66-100 | accepted, documented, model-extraction, data check passed | “• Fast: 66-100” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
