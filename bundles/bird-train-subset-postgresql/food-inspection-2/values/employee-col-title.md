---
type: value_dictionary
title: Codes of employee.title
description: Documented stored codes of employee.title.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/food-inspection-2/
'@id': values/employee-col-title
'@type': ValueDictionary
isPartOf: ./
page: values/employee-col-title.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/employee#col-title
valuesComplete: true
entry:
- '@id': values/employee-col-title#code-sanitarian-entry
  '@type': ValueEntry
  code: Sanitarian
  prefLabel: Sanitarian
  inScheme: values/employee-col-title
  claim:
  - '@id': values/employee-col-title#code-sanitarian
    '@type': Claim
    statement: Sanitarian is a documented value of employee.title; the documentation gives no separate meaning.
    about: values/employee-col-title#code-sanitarian-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#employee-title]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: "• Sanitarian \n• Supervisor \n• Division Manager"
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/employee-col-title#code-supervisor-entry
  '@type': ValueEntry
  code: Supervisor
  prefLabel: Supervisor
  inScheme: values/employee-col-title
  claim:
  - '@id': values/employee-col-title#code-supervisor
    '@type': Claim
    statement: Supervisor is a documented value of employee.title; the documentation gives no separate meaning.
    about: values/employee-col-title#code-supervisor-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#employee-title]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: "• Sanitarian \n• Supervisor \n• Division Manager"
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/employee-col-title#code-division-manager-entry
  '@type': ValueEntry
  code: Division Manager
  prefLabel: Division Manager
  inScheme: values/employee-col-title
  claim:
  - '@id': values/employee-col-title#code-division-manager
    '@type': Claim
    statement: Division Manager is a documented value of employee.title; the documentation gives no separate meaning.
    about: values/employee-col-title#code-division-manager-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#employee-title]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: "• Sanitarian \n• Supervisor \n• Division Manager"
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `employee.title`

Source passage: `references/database-description#employee-title`. All 3 distinct values stored in `employee.title` are documented here. Each row states that the stored code has this meaning in `employee.title`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `Sanitarian` | (value only) | accepted, documented, model-extraction, data check passed | “• Sanitarian  • Supervisor  • Division Manager” |
| `Supervisor` | (value only) | accepted, documented, model-extraction, data check passed | “• Sanitarian  • Supervisor  • Division Manager” |
| `Division Manager` | (value only) | accepted, documented, model-extraction, data check passed | “• Sanitarian  • Supervisor  • Division Manager” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
