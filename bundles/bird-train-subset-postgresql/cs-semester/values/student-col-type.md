---
type: value_dictionary
title: Codes of student.type
description: Documented stored codes of student.type.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cs-semester/
'@id': values/student-col-type
'@type': ValueDictionary
isPartOf: ./
page: values/student-col-type.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/student#col-type
valuesComplete: true
entry:
- '@id': values/student-col-type#code-tpg-entry
  '@type': ValueEntry
  code: TPG
  prefLabel: taught postgraduate student(master)
  inScheme: values/student-col-type
  claim:
  - '@id': values/student-col-type#code-tpg
    '@type': Claim
    statement: Stored code TPG means taught postgraduate student(master) in student.type.
    about: values/student-col-type#code-tpg-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#student-type]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'TPG: taught postgraduate student(master)'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/student-col-type#code-rpg-entry
  '@type': ValueEntry
  code: RPG
  prefLabel: research postgraduate student (master)
  inScheme: values/student-col-type
  claim:
  - '@id': values/student-col-type#code-rpg
    '@type': Claim
    statement: Stored code RPG means research postgraduate student (master) in student.type.
    about: values/student-col-type#code-rpg-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#student-type]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'RPG: research postgraduate student (master)'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/student-col-type#code-ug-entry
  '@type': ValueEntry
  code: UG
  prefLabel: undergraduate student(bachelor)
  inScheme: values/student-col-type
  claim:
  - '@id': values/student-col-type#code-ug
    '@type': Claim
    statement: Stored code UG means undergraduate student(bachelor) in student.type.
    about: values/student-col-type#code-ug-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#student-type]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'UG: undergraduate student(bachelor)'
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `student.type`

Source passage: `references/database-description#student-type`. All 3 distinct values stored in `student.type` are documented here. Each row states that the stored code has this meaning in `student.type`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `TPG` | taught postgraduate student(master) | accepted, documented, model-extraction, data check passed | “TPG: taught postgraduate student(master)” |
| `RPG` | research postgraduate student (master) | accepted, documented, model-extraction, data check passed | “RPG: research postgraduate student (master)” |
| `UG` | undergraduate student(bachelor) | accepted, documented, model-extraction, data check passed | “UG: undergraduate student(bachelor)” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
