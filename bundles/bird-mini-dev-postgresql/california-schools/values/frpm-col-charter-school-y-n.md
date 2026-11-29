---
type: value_dictionary
title: Codes of frpm.Charter School (Y/N)
description: Documented stored codes of frpm.Charter School (Y/N).
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/california-schools/
'@id': values/frpm-col-charter-school-y-n
'@type': ValueDictionary
isPartOf: ./
page: values/frpm-col-charter-school-y-n.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/frpm#col-charter-school-y-n
valuesComplete: true
entry:
- '@id': values/frpm-col-charter-school-y-n#code-0-entry
  '@type': ValueEntry
  code: '0'
  prefLabel: N
  inScheme: values/frpm-col-charter-school-y-n
  claim:
  - '@id': values/frpm-col-charter-school-y-n#code-0
    '@type': Claim
    statement: Stored code 0 means N in frpm.Charter School (Y/N).
    about: values/frpm-col-charter-school-y-n#code-0-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#frpm-charter-school-y-n]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '0: N;'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/frpm-col-charter-school-y-n#code-1-entry
  '@type': ValueEntry
  code: '1'
  prefLabel: Y
  inScheme: values/frpm-col-charter-school-y-n
  claim:
  - '@id': values/frpm-col-charter-school-y-n#code-1
    '@type': Claim
    statement: Stored code 1 means Y in frpm.Charter School (Y/N).
    about: values/frpm-col-charter-school-y-n#code-1-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#frpm-charter-school-y-n]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '1: Y'
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `frpm.Charter School (Y/N)`

Source passage: `references/database-description#frpm-charter-school-y-n`. All 2 distinct values stored in `frpm.Charter School (Y/N)` are documented here. Each row states that the stored code has this meaning in `frpm.Charter School (Y/N)`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `0` | N | accepted, documented, model-extraction, data check passed | “0: N;” |
| `1` | Y | accepted, documented, model-extraction, data check passed | “1: Y” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
