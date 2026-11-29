---
type: value_dictionary
title: Codes of Team_Attributes.defenceAggressionClass
description: Documented stored codes of Team_Attributes.defenceAggressionClass.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/european-football-2/
'@id': values/team-attributes-col-defenceaggressionclass
'@type': ValueDictionary
isPartOf: ./
page: values/team-attributes-col-defenceaggressionclass.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/team-attributes#col-defenceaggressionclass
valuesComplete: true
entry:
- '@id': values/team-attributes-col-defenceaggressionclass#code-contain-entry
  '@type': ValueEntry
  code: Contain
  prefLabel: 1-33
  inScheme: values/team-attributes-col-defenceaggressionclass
  claim:
  - '@id': values/team-attributes-col-defenceaggressionclass#code-contain
    '@type': Claim
    statement: Stored code Contain means 1-33 in Team_Attributes.defenceAggressionClass.
    about: values/team-attributes-col-defenceaggressionclass#code-contain-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#team-attributes-defenceaggressionclass]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• Contain: 1-33'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/team-attributes-col-defenceaggressionclass#code-press-entry
  '@type': ValueEntry
  code: Press
  prefLabel: 34-66
  inScheme: values/team-attributes-col-defenceaggressionclass
  claim:
  - '@id': values/team-attributes-col-defenceaggressionclass#code-press
    '@type': Claim
    statement: Stored code Press means 34-66 in Team_Attributes.defenceAggressionClass.
    about: values/team-attributes-col-defenceaggressionclass#code-press-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#team-attributes-defenceaggressionclass]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• Press: 34-66'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/team-attributes-col-defenceaggressionclass#code-double-entry
  '@type': ValueEntry
  code: Double
  prefLabel: 66-100
  inScheme: values/team-attributes-col-defenceaggressionclass
  claim:
  - '@id': values/team-attributes-col-defenceaggressionclass#code-double
    '@type': Claim
    statement: Stored code Double means 66-100 in Team_Attributes.defenceAggressionClass.
    about: values/team-attributes-col-defenceaggressionclass#code-double-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#team-attributes-defenceaggressionclass]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• Double: 66-100'
    assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The passage assigns ''Double'' the range 66-100, but the record''s meaning field says ''66-100'' while the quote is ''• Double: 66-100''. The issue is that the range 66-100 overlaps with the ''Press'' range 34-66 at 66, and the passage itself is internally inconsistent because it lists ''Press: 34-66'' and ''Double: 66-100'' with overlapping boundaries. The record faithfully reproduces the passage, so the problem is in the source, not the record.'}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `Team_Attributes.defenceAggressionClass`

Source passage: `references/database-description#team-attributes-defenceaggressionclass`. All 3 distinct values stored in `Team_Attributes.defenceAggressionClass` are documented here. Each row states that the stored code has this meaning in `Team_Attributes.defenceAggressionClass`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `Contain` | 1-33 | accepted, documented, model-extraction, data check passed | “• Contain: 1-33” |
| `Press` | 34-66 | accepted, documented, model-extraction, data check passed | “• Press: 34-66” |
| `Double` | 66-100 | accepted, documented, model-extraction, data check passed | “• Double: 66-100” Note: Critic: The passage assigns 'Double' the range 66-100, but the record's meaning field says '66-100' while the quote is '• Double: 66-100'. The issue is that the range 66-100 overlaps with the 'Press' range 34-66 at 66, and the passage itself is internally inconsistent because it lists 'Press: 34-66' and 'Double: 66-100' with overlapping boundaries. The record faithfully reproduces the passage, so the problem is in the source, not the record. |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
