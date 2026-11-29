---
type: value_dictionary
title: Codes of Team_Attributes.defencePressureClass
description: Documented stored codes of Team_Attributes.defencePressureClass.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/european-football-2/
'@id': values/team-attributes-col-defencepressureclass
'@type': ValueDictionary
isPartOf: ./
page: values/team-attributes-col-defencepressureclass.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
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
    statement: Stored code Deep means 1-33 in Team_Attributes.defencePressureClass.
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
    statement: Stored code Medium means 34-66 in Team_Attributes.defencePressureClass.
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
    statement: Stored code High means 66-100 in Team_Attributes.defencePressureClass.
    about: values/team-attributes-col-defencepressureclass#code-high-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#team-attributes-defencepressureclass]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '• High: 66-100'
    assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The passage assigns ''High'' the range 66-100, but the record''s meaning field says ''66-100'' while the quote is ''• High: 66-100''. The issue is that the range 66-100 overlaps with the ''Medium'' range 34-66 at 66, and the passage itself is internally inconsistent because it lists ''Medium: 34-66'' and ''High: 66-100'' with overlapping boundaries. The record faithfully reproduces the passage, so the problem is in the source, not the record.'}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `Team_Attributes.defencePressureClass`

Source passage: `references/database-description#team-attributes-defencepressureclass`. All 3 distinct values stored in `Team_Attributes.defencePressureClass` are documented here. Each row states that the stored code has this meaning in `Team_Attributes.defencePressureClass`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `Deep` | 1-33 | accepted, documented, model-extraction, data check passed | “• Deep: 1-33” |
| `Medium` | 34-66 | accepted, documented, model-extraction, data check passed | “• Medium: 34-66” |
| `High` | 66-100 | accepted, documented, model-extraction, data check passed | “• High: 66-100” Note: Critic: The passage assigns 'High' the range 66-100, but the record's meaning field says '66-100' while the quote is '• High: 66-100'. The issue is that the range 66-100 overlaps with the 'Medium' range 34-66 at 66, and the passage itself is internally inconsistent because it lists 'Medium: 34-66' and 'High: 66-100' with overlapping boundaries. The record faithfully reproduces the passage, so the problem is in the source, not the record. |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
