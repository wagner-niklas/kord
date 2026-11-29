---
type: value_dictionary
title: Codes of ra.salary
description: Documented stored codes of ra.salary.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cs-semester/
'@id': values/ra-col-salary
'@type': ValueDictionary
isPartOf: ./
page: values/ra-col-salary.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/ra#col-salary
valuesComplete: true
entry:
- '@id': values/ra-col-salary#code-med-entry
  '@type': ValueEntry
  code: med
  prefLabel: average salary
  inScheme: values/ra-col-salary
  claim:
  - '@id': values/ra-col-salary#code-med
    '@type': Claim
    statement: Stored code med means average salary in ra.salary.
    about: values/ra-col-salary#code-med-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#ra-salary]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'med: average salary'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/ra-col-salary#code-high-entry
  '@type': ValueEntry
  code: high
  prefLabel: higher salary than others
  inScheme: values/ra-col-salary
  claim:
  - '@id': values/ra-col-salary#code-high
    '@type': Claim
    statement: Stored code high means higher salary than others in ra.salary.
    about: values/ra-col-salary#code-high-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#ra-salary]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'high: higher salary than others'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/ra-col-salary#code-low-entry
  '@type': ValueEntry
  code: low
  prefLabel: lower salary
  inScheme: values/ra-col-salary
  claim:
  - '@id': values/ra-col-salary#code-low
    '@type': Claim
    statement: Stored code low means lower salary in ra.salary.
    about: values/ra-col-salary#code-low-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#ra-salary]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'low: lower salary'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/ra-col-salary#code-free-entry
  '@type': ValueEntry
  code: free
  prefLabel: unpaid RA
  inScheme: values/ra-col-salary
  claim:
  - '@id': values/ra-col-salary#code-free
    '@type': Claim
    statement: Stored code free means unpaid RA in ra.salary.
    about: values/ra-col-salary#code-free-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#ra-salary]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'free: unpaid RA'
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `ra.salary`

Source passage: `references/database-description#ra-salary`. All 4 distinct values stored in `ra.salary` are documented here. Each row states that the stored code has this meaning in `ra.salary`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `med` | average salary | accepted, documented, model-extraction, data check passed | “med: average salary” |
| `high` | higher salary than others | accepted, documented, model-extraction, data check passed | “high: higher salary than others” |
| `low` | lower salary | accepted, documented, model-extraction, data check passed | “low: lower salary” |
| `free` | unpaid RA | accepted, documented, model-extraction, data check passed | “free: unpaid RA” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
