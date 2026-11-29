---
type: value_dictionary
title: Codes of schools.FundingType
description: Documented stored codes of schools.FundingType.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/california-schools/
'@id': values/schools-col-fundingtype
'@type': ValueDictionary
isPartOf: ./
page: values/schools-col-fundingtype.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/schools#col-fundingtype
valuesComplete: false
entry:
- '@id': values/schools-col-fundingtype#code-locally-funded-entry
  '@type': ValueEntry
  code: Locally funded
  prefLabel: Locally funded
  inScheme: values/schools-col-fundingtype
  claim:
  - '@id': values/schools-col-fundingtype#code-locally-funded
    '@type': Claim
    statement: Locally funded is a documented value of schools.FundingType; the documentation gives no separate meaning.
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
    statement: Directly funded is a documented value of schools.FundingType; the documentation gives no separate meaning.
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

# Codes of `schools.FundingType`

Source passage: `references/database-description#schools-fundingtype`. The column stores 3 distinct values; 1 of them has no documented code here: `Not in CS funding model` (6 rows). Each row states that the stored code has this meaning in `schools.FundingType`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `Locally funded` | (value only) | accepted, documented, model-extraction, data check passed | “Locally funded” |
| `Directly funded` | (value only) | accepted, documented, model-extraction, data check passed | “Directly funded” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
