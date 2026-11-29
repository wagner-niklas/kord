---
type: value_dictionary
title: Codes of Team_Attributes.chanceCreationPositioningClass
description: Documented stored codes of Team_Attributes.chanceCreationPositioningClass.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/european-football-2/
'@id': values/team-attributes-col-chancecreationpositioningclass
'@type': ValueDictionary
isPartOf: ./
page: values/team-attributes-col-chancecreationpositioningclass.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/team-attributes#col-chancecreationpositioningclass
valuesComplete: true
entry:
- '@id': values/team-attributes-col-chancecreationpositioningclass#code-organised-entry
  '@type': ValueEntry
  code: Organised
  prefLabel: Organised
  inScheme: values/team-attributes-col-chancecreationpositioningclass
  claim:
  - '@id': values/team-attributes-col-chancecreationpositioningclass#code-organised
    '@type': Claim
    statement: Organised is a documented value of Team_Attributes.chanceCreationPositioningClass; the documentation gives no separate meaning.
    about: values/team-attributes-col-chancecreationpositioningclass#code-organised-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#team-attributes-chancecreationpositioningclass]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: Organised / Free Form
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/team-attributes-col-chancecreationpositioningclass#code-free-form-entry
  '@type': ValueEntry
  code: Free Form
  prefLabel: Free Form
  inScheme: values/team-attributes-col-chancecreationpositioningclass
  claim:
  - '@id': values/team-attributes-col-chancecreationpositioningclass#code-free-form
    '@type': Claim
    statement: Free Form is a documented value of Team_Attributes.chanceCreationPositioningClass; the documentation gives no separate meaning.
    about: values/team-attributes-col-chancecreationpositioningclass#code-free-form-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#team-attributes-chancecreationpositioningclass]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: Organised / Free Form
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `Team_Attributes.chanceCreationPositioningClass`

Source passage: `references/database-description#team-attributes-chancecreationpositioningclass`. All 2 distinct values stored in `Team_Attributes.chanceCreationPositioningClass` are documented here. Each row states that the stored code has this meaning in `Team_Attributes.chanceCreationPositioningClass`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `Organised` | (value only) | accepted, documented, model-extraction, data check passed | “Organised / Free Form” |
| `Free Form` | (value only) | accepted, documented, model-extraction, data check passed | “Organised / Free Form” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
