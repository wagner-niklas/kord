---
type: value_dictionary
title: Codes of schools.fundingtype
description: Documented stored codes of schools.fundingtype.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/california-schools/
'@id': values/schools-col-fundingtype
'@type': ValueDictionary
isPartOf: ./
page: values/schools-col-fundingtype.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/schools#col-fundingtype
valuesComplete: false
entry:
- '@id': values/schools-col-fundingtype#code-not-in-cs-california-school-funding-model-entry
  '@type': ValueEntry
  code: Not in CS (California School) funding model
  prefLabel: Not in CS (California School) funding model
  inScheme: values/schools-col-fundingtype
  claim:
  - '@id': values/schools-col-fundingtype#code-not-in-cs-california-school-funding-model
    '@type': Claim
    statement: Not in CS (California School) funding model is a documented value of schools.fundingtype; the documentation gives no separate meaning.
    about: values/schools-col-fundingtype#code-not-in-cs-california-school-funding-model-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#schools-fundingtype]
    lifecycle: candidate
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: not-possible
    quote: Not in CS (California School) funding model
    assessment: {'@type': Assessment, supportState: supported, rationale: The documented value does not occur among the stored values.}
- '@id': values/schools-col-fundingtype#code-locally-funded-entry
  '@type': ValueEntry
  code: Locally funded
  prefLabel: Locally funded
  inScheme: values/schools-col-fundingtype
  claim:
  - '@id': values/schools-col-fundingtype#code-locally-funded
    '@type': Claim
    statement: Locally funded is a documented value of schools.fundingtype; the documentation gives no separate meaning.
    about: values/schools-col-fundingtype#code-locally-funded-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#schools-fundingtype]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: Locally funded
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/schools-col-fundingtype#code-directly-funded-entry
  '@type': ValueEntry
  code: Directly funded
  prefLabel: Directly funded
  inScheme: values/schools-col-fundingtype
  claim:
  - '@id': values/schools-col-fundingtype#code-directly-funded
    '@type': Claim
    statement: Directly funded is a documented value of schools.fundingtype; the documentation gives no separate meaning.
    about: values/schools-col-fundingtype#code-directly-funded-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#schools-fundingtype]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: Directly funded
    assessment: {'@type': Assessment, supportState: supported}
---

# Codes of `schools.fundingtype`

Source passage: `references/database-description#schools-fundingtype`. The column stores 3 distinct values; 1 of them has no documented code here: `Not in CS funding model` (6 rows). Each row states that the stored code has this meaning in `schools.fundingtype`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `Not in CS (California School) funding model` | (value only) | candidate, documented, model-extraction, data check not-possible | “Not in CS (California School) funding model” Note: The documented value does not occur among the stored values. |
| `Locally funded` | (value only) | accepted, documented, model-extraction, data check passed | “Locally funded” |
| `Directly funded` | (value only) | accepted, documented, model-extraction, data check passed | “Directly funded” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
