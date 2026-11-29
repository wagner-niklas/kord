---
type: value_dictionary
title: Codes of inspection_point.point_level
description: Documented stored codes of inspection_point.point_level.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/food-inspection-2/
'@id': values/inspection-point-col-point-level
'@type': ValueDictionary
isPartOf: ./
page: values/inspection-point-col-point-level.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/inspection-point#col-point-level
valuesComplete: true
entry:
- '@id': values/inspection-point-col-point-level#code-critical-entry
  '@type': ValueEntry
  code: Critical
  prefLabel: Critical
  inScheme: values/inspection-point-col-point-level
  claim:
  - '@id': values/inspection-point-col-point-level#code-critical
    '@type': Claim
    statement: Critical is a documented value of inspection_point.point_level; the documentation gives no separate meaning.
    about: values/inspection-point-col-point-level#code-critical-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#inspection-point-point-level]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: Critical / Serious/ Minor
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/inspection-point-col-point-level#code-serious-entry
  '@type': ValueEntry
  code: 'Serious '
  prefLabel: 'Serious '
  inScheme: values/inspection-point-col-point-level
  claim:
  - '@id': values/inspection-point-col-point-level#code-serious
    '@type': Claim
    statement: Serious  is a documented value of inspection_point.point_level; the documentation gives no separate meaning.
    about: values/inspection-point-col-point-level#code-serious-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#inspection-point-point-level]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: Critical / Serious/ Minor
    assessment: {'@type': Assessment, supportState: supported, rationale: Stored with surrounding spaces as 'Serious ' (8 characters); the documentation writes 'Serious'.}
- '@id': values/inspection-point-col-point-level#code-minor-entry
  '@type': ValueEntry
  code: 'Minor   '
  prefLabel: 'Minor   '
  inScheme: values/inspection-point-col-point-level
  claim:
  - '@id': values/inspection-point-col-point-level#code-minor
    '@type': Claim
    statement: Minor    is a documented value of inspection_point.point_level; the documentation gives no separate meaning.
    about: values/inspection-point-col-point-level#code-minor-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#inspection-point-point-level]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: Critical / Serious/ Minor
    assessment: {'@type': Assessment, supportState: supported, rationale: Stored with surrounding spaces as 'Minor   ' (8 characters); the documentation writes 'Minor'.}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `inspection_point.point_level`

Source passage: `references/database-description#inspection-point-point-level`. All 3 distinct values stored in `inspection_point.point_level` are documented here. Each row states that the stored code has this meaning in `inspection_point.point_level`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `Critical` | (value only) | accepted, documented, model-extraction, data check passed | “Critical / Serious/ Minor” |
| `Serious ` | (value only) | accepted, documented, model-extraction, data check passed | “Critical / Serious/ Minor” Note: Stored with surrounding spaces as 'Serious ' (8 characters); the documentation writes 'Serious'. |
| `Minor   ` | (value only) | accepted, documented, model-extraction, data check passed | “Critical / Serious/ Minor” Note: Stored with surrounding spaces as 'Minor   ' (8 characters); the documentation writes 'Minor'. |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
