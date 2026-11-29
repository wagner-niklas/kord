---
type: value_dictionary
title: Codes of schools.eilcode
description: Documented stored codes of schools.eilcode.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/california-schools/
'@id': values/schools-col-eilcode
'@type': ValueDictionary
isPartOf: ./
page: values/schools-col-eilcode.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/schools#col-eilcode
valuesComplete: true
entry:
- '@id': values/schools-col-eilcode#code-a-entry
  '@type': ValueEntry
  code: A
  prefLabel: Adult
  inScheme: values/schools-col-eilcode
  claim:
  - '@id': values/schools-col-eilcode#code-a
    '@type': Claim
    statement: Stored code A means Adult in schools.eilcode.
    about: values/schools-col-eilcode#code-a-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#schools-eilcode]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: A – Adult
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/schools-col-eilcode#code-elem-entry
  '@type': ValueEntry
  code: ELEM
  prefLabel: Elementary
  inScheme: values/schools-col-eilcode
  claim:
  - '@id': values/schools-col-eilcode#code-elem
    '@type': Claim
    statement: Stored code ELEM means Elementary in schools.eilcode.
    about: values/schools-col-eilcode#code-elem-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#schools-eilcode]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: ELEM – Elementary
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/schools-col-eilcode#code-elemhigh-entry
  '@type': ValueEntry
  code: ELEMHIGH
  prefLabel: Elementary-High Combination
  inScheme: values/schools-col-eilcode
  claim:
  - '@id': values/schools-col-eilcode#code-elemhigh
    '@type': Claim
    statement: Stored code ELEMHIGH means Elementary-High Combination in schools.eilcode.
    about: values/schools-col-eilcode#code-elemhigh-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#schools-eilcode]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: ELEMHIGH – Elementary-High Combination
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/schools-col-eilcode#code-hs-entry
  '@type': ValueEntry
  code: HS
  prefLabel: High School
  inScheme: values/schools-col-eilcode
  claim:
  - '@id': values/schools-col-eilcode#code-hs
    '@type': Claim
    statement: Stored code HS means High School in schools.eilcode.
    about: values/schools-col-eilcode#code-hs-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#schools-eilcode]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: HS – High School
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/schools-col-eilcode#code-intmidjr-entry
  '@type': ValueEntry
  code: INTMIDJR
  prefLabel: Intermediate/Middle/Junior High
  inScheme: values/schools-col-eilcode
  claim:
  - '@id': values/schools-col-eilcode#code-intmidjr
    '@type': Claim
    statement: Stored code INTMIDJR means Intermediate/Middle/Junior High in schools.eilcode.
    about: values/schools-col-eilcode#code-intmidjr-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#schools-eilcode]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: INTMIDJR – Intermediate/Middle/Junior High
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/schools-col-eilcode#code-ps-entry
  '@type': ValueEntry
  code: PS
  prefLabel: Preschool
  inScheme: values/schools-col-eilcode
  claim:
  - '@id': values/schools-col-eilcode#code-ps
    '@type': Claim
    statement: Stored code PS means Preschool in schools.eilcode.
    about: values/schools-col-eilcode#code-ps-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#schools-eilcode]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: PS – Preschool
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/schools-col-eilcode#code-ug-entry
  '@type': ValueEntry
  code: UG
  prefLabel: Ungraded
  inScheme: values/schools-col-eilcode
  claim:
  - '@id': values/schools-col-eilcode#code-ug
    '@type': Claim
    statement: Stored code UG means Ungraded in schools.eilcode.
    about: values/schools-col-eilcode#code-ug-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#schools-eilcode]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: UG – Ungraded
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `schools.eilcode`

Source passage: `references/database-description#schools-eilcode`. All 7 distinct values stored in `schools.eilcode` are documented here. Each row states that the stored code has this meaning in `schools.eilcode`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `A` | Adult | accepted, documented, model-extraction, data check passed | “A – Adult” |
| `ELEM` | Elementary | accepted, documented, model-extraction, data check passed | “ELEM – Elementary” |
| `ELEMHIGH` | Elementary-High Combination | accepted, documented, model-extraction, data check passed | “ELEMHIGH – Elementary-High Combination” |
| `HS` | High School | accepted, documented, model-extraction, data check passed | “HS – High School” |
| `INTMIDJR` | Intermediate/Middle/Junior High | accepted, documented, model-extraction, data check passed | “INTMIDJR – Intermediate/Middle/Junior High” |
| `PS` | Preschool | accepted, documented, model-extraction, data check passed | “PS – Preschool” |
| `UG` | Ungraded | accepted, documented, model-extraction, data check passed | “UG – Ungraded” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
