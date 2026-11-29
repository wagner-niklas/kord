---
type: value_dictionary
title: Codes of Team_Attributes.defenceDefenderLineClass
description: Documented stored codes of Team_Attributes.defenceDefenderLineClass.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/european-football-2/
'@id': values/team-attributes-col-defencedefenderlineclass
'@type': ValueDictionary
isPartOf: ./
page: values/team-attributes-col-defencedefenderlineclass.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/team-attributes#col-defencedefenderlineclass
valuesComplete: true
entry:
- '@id': values/team-attributes-col-defencedefenderlineclass#code-cover-entry
  '@type': ValueEntry
  code: Cover
  prefLabel: Cover
  inScheme: values/team-attributes-col-defencedefenderlineclass
  claim:
  - '@id': values/team-attributes-col-defencedefenderlineclass#code-cover
    '@type': Claim
    statement: Cover is a documented value of Team_Attributes.defenceDefenderLineClass; the documentation gives no separate meaning.
    about: values/team-attributes-col-defencedefenderlineclass#code-cover-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#team-attributes-defencedefenderlineclass]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: Cover/ Offside Trap
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/team-attributes-col-defencedefenderlineclass#code-offside-trap-entry
  '@type': ValueEntry
  code: Offside Trap
  prefLabel: Offside Trap
  inScheme: values/team-attributes-col-defencedefenderlineclass
  claim:
  - '@id': values/team-attributes-col-defencedefenderlineclass#code-offside-trap
    '@type': Claim
    statement: Offside Trap is a documented value of Team_Attributes.defenceDefenderLineClass; the documentation gives no separate meaning.
    about: values/team-attributes-col-defencedefenderlineclass#code-offside-trap-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#team-attributes-defencedefenderlineclass]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: Cover/ Offside Trap
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `Team_Attributes.defenceDefenderLineClass`

Source passage: `references/database-description#team-attributes-defencedefenderlineclass`. All 2 distinct values stored in `Team_Attributes.defenceDefenderLineClass` are documented here. Each row states that the stored code has this meaning in `Team_Attributes.defenceDefenderLineClass`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `Cover` | (value only) | accepted, documented, model-extraction, data check passed | “Cover/ Offside Trap” |
| `Offside Trap` | (value only) | accepted, documented, model-extraction, data check passed | “Cover/ Offside Trap” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
