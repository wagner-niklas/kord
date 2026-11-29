---
type: value_dictionary
title: Codes of Team_Attributes.chanceCreationPassingClass
description: Documented stored codes of Team_Attributes.chanceCreationPassingClass.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/european-football-2/
'@id': values/team-attributes-col-chancecreationpassingclass
'@type': ValueDictionary
isPartOf: ./
page: values/team-attributes-col-chancecreationpassingclass.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/team-attributes#col-chancecreationpassingclass
valuesComplete: true
entry:
- '@id': values/team-attributes-col-chancecreationpassingclass#code-safe-entry
  '@type': ValueEntry
  code: Safe
  prefLabel: 1-33
  inScheme: values/team-attributes-col-chancecreationpassingclass
  claim:
  - '@id': values/team-attributes-col-chancecreationpassingclass#code-safe
    '@type': Claim
    statement: Stored code Safe means 1-33 in Team_Attributes.chanceCreationPassingClass.
    about: values/team-attributes-col-chancecreationpassingclass#code-safe-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#team-attributes-chancecreationpassingclass]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• Safe: 1-33'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/team-attributes-col-chancecreationpassingclass#code-normal-entry
  '@type': ValueEntry
  code: Normal
  prefLabel: 34-66
  inScheme: values/team-attributes-col-chancecreationpassingclass
  claim:
  - '@id': values/team-attributes-col-chancecreationpassingclass#code-normal
    '@type': Claim
    statement: Stored code Normal means 34-66 in Team_Attributes.chanceCreationPassingClass.
    about: values/team-attributes-col-chancecreationpassingclass#code-normal-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#team-attributes-chancecreationpassingclass]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• Normal: 34-66'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/team-attributes-col-chancecreationpassingclass#code-risky-entry
  '@type': ValueEntry
  code: Risky
  prefLabel: 66-100
  inScheme: values/team-attributes-col-chancecreationpassingclass
  claim:
  - '@id': values/team-attributes-col-chancecreationpassingclass#code-risky
    '@type': Claim
    statement: Stored code Risky means 66-100 in Team_Attributes.chanceCreationPassingClass.
    about: values/team-attributes-col-chancecreationpassingclass#code-risky-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#team-attributes-chancecreationpassingclass]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• Risky: 66-100'
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `Team_Attributes.chanceCreationPassingClass`

Source passage: `references/database-description#team-attributes-chancecreationpassingclass`. All 3 distinct values stored in `Team_Attributes.chanceCreationPassingClass` are documented here. Each row states that the stored code has this meaning in `Team_Attributes.chanceCreationPassingClass`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `Safe` | 1-33 | accepted, documented, model-extraction, data check passed | “• Safe: 1-33” |
| `Normal` | 34-66 | accepted, documented, model-extraction, data check passed | “• Normal: 34-66” |
| `Risky` | 66-100 | accepted, documented, model-extraction, data check passed | “• Risky: 66-100” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
