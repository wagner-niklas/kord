---
type: value_dictionary
title: Codes of Team_Attributes.chanceCreationCrossingClass
description: Documented stored codes of Team_Attributes.chanceCreationCrossingClass.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/european-football-2/
'@id': values/team-attributes-col-chancecreationcrossingclass
'@type': ValueDictionary
isPartOf: ./
page: values/team-attributes-col-chancecreationcrossingclass.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/team-attributes#col-chancecreationcrossingclass
valuesComplete: true
entry:
- '@id': values/team-attributes-col-chancecreationcrossingclass#code-little-entry
  '@type': ValueEntry
  code: Little
  prefLabel: 1-33
  inScheme: values/team-attributes-col-chancecreationcrossingclass
  claim:
  - '@id': values/team-attributes-col-chancecreationcrossingclass#code-little
    '@type': Claim
    statement: Stored code Little means 1-33 in Team_Attributes.chanceCreationCrossingClass.
    about: values/team-attributes-col-chancecreationcrossingclass#code-little-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#team-attributes-chancecreationcrossingclass]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• Little: 1-33'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/team-attributes-col-chancecreationcrossingclass#code-normal-entry
  '@type': ValueEntry
  code: Normal
  prefLabel: 34-66
  inScheme: values/team-attributes-col-chancecreationcrossingclass
  claim:
  - '@id': values/team-attributes-col-chancecreationcrossingclass#code-normal
    '@type': Claim
    statement: Stored code Normal means 34-66 in Team_Attributes.chanceCreationCrossingClass.
    about: values/team-attributes-col-chancecreationcrossingclass#code-normal-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#team-attributes-chancecreationcrossingclass]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• Normal: 34-66'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/team-attributes-col-chancecreationcrossingclass#code-lots-entry
  '@type': ValueEntry
  code: Lots
  prefLabel: 66-100
  inScheme: values/team-attributes-col-chancecreationcrossingclass
  claim:
  - '@id': values/team-attributes-col-chancecreationcrossingclass#code-lots
    '@type': Claim
    statement: Stored code Lots means 66-100 in Team_Attributes.chanceCreationCrossingClass.
    about: values/team-attributes-col-chancecreationcrossingclass#code-lots-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#team-attributes-chancecreationcrossingclass]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• Lots: 66-100'
    assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The passage assigns ''Lots'' the range 66-100, but the record''s meaning field says ''66-100'' while the quote is ''• Lots: 66-100''. The issue is that the range 66-100 overlaps with the ''Normal'' range 34-66 at 66, and the passage itself is internally inconsistent because it lists ''Normal: 34-66'' and ''Lots: 66-100'' with overlapping boundaries. The record faithfully reproduces the passage, so the problem is in the source, not the record.'}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `Team_Attributes.chanceCreationCrossingClass`

Source passage: `references/database-description#team-attributes-chancecreationcrossingclass`. All 3 distinct values stored in `Team_Attributes.chanceCreationCrossingClass` are documented here. Each row states that the stored code has this meaning in `Team_Attributes.chanceCreationCrossingClass`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `Little` | 1-33 | accepted, documented, model-extraction, data check passed | “• Little: 1-33” |
| `Normal` | 34-66 | accepted, documented, model-extraction, data check passed | “• Normal: 34-66” |
| `Lots` | 66-100 | accepted, documented, model-extraction, data check passed | “• Lots: 66-100” Note: Critic: The passage assigns 'Lots' the range 66-100, but the record's meaning field says '66-100' while the quote is '• Lots: 66-100'. The issue is that the range 66-100 overlaps with the 'Normal' range 34-66 at 66, and the passage itself is internally inconsistent because it lists 'Normal: 34-66' and 'Lots: 66-100' with overlapping boundaries. The record faithfully reproduces the passage, so the problem is in the source, not the record. |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
