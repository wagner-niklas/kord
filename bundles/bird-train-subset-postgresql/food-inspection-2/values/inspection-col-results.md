---
type: value_dictionary
title: Codes of inspection.results
description: Documented stored codes of inspection.results.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/food-inspection-2/
'@id': values/inspection-col-results
'@type': ValueDictionary
isPartOf: ./
page: values/inspection-col-results.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/inspection#col-results
valuesComplete: true
entry:
- '@id': values/inspection-col-results#code-pass-entry
  '@type': ValueEntry
  code: Pass
  prefLabel: Pass
  inScheme: values/inspection-col-results
  claim:
  - '@id': values/inspection-col-results#code-pass
    '@type': Claim
    statement: Pass is a documented value of inspection.results; the documentation gives no separate meaning.
    about: values/inspection-col-results#code-pass-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#inspection-results]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: "value description: • Pass \n• Pass w/ Conditions \n• Fail \n• Out of Business \n• Business Not Located \n• No Entry \n• Not Ready"
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/inspection-col-results#code-pass-w-conditions-entry
  '@type': ValueEntry
  code: Pass w/ Conditions
  prefLabel: Pass w/ Conditions
  inScheme: values/inspection-col-results
  claim:
  - '@id': values/inspection-col-results#code-pass-w-conditions
    '@type': Claim
    statement: Pass w/ Conditions is a documented value of inspection.results; the documentation gives no separate meaning.
    about: values/inspection-col-results#code-pass-w-conditions-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#inspection-results]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: "value description: • Pass \n• Pass w/ Conditions \n• Fail \n• Out of Business \n• Business Not Located \n• No Entry \n• Not Ready"
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/inspection-col-results#code-fail-entry
  '@type': ValueEntry
  code: Fail
  prefLabel: Fail
  inScheme: values/inspection-col-results
  claim:
  - '@id': values/inspection-col-results#code-fail
    '@type': Claim
    statement: Fail is a documented value of inspection.results; the documentation gives no separate meaning.
    about: values/inspection-col-results#code-fail-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#inspection-results]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: "value description: • Pass \n• Pass w/ Conditions \n• Fail \n• Out of Business \n• Business Not Located \n• No Entry \n• Not Ready"
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/inspection-col-results#code-out-of-business-entry
  '@type': ValueEntry
  code: Out of Business
  prefLabel: Out of Business
  inScheme: values/inspection-col-results
  claim:
  - '@id': values/inspection-col-results#code-out-of-business
    '@type': Claim
    statement: Out of Business is a documented value of inspection.results; the documentation gives no separate meaning.
    about: values/inspection-col-results#code-out-of-business-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#inspection-results]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: "value description: • Pass \n• Pass w/ Conditions \n• Fail \n• Out of Business \n• Business Not Located \n• No Entry \n• Not Ready"
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/inspection-col-results#code-business-not-located-entry
  '@type': ValueEntry
  code: Business Not Located
  prefLabel: Business Not Located
  inScheme: values/inspection-col-results
  claim:
  - '@id': values/inspection-col-results#code-business-not-located
    '@type': Claim
    statement: Business Not Located is a documented value of inspection.results; the documentation gives no separate meaning.
    about: values/inspection-col-results#code-business-not-located-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#inspection-results]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: "value description: • Pass \n• Pass w/ Conditions \n• Fail \n• Out of Business \n• Business Not Located \n• No Entry \n• Not Ready"
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/inspection-col-results#code-no-entry-entry
  '@type': ValueEntry
  code: No Entry
  prefLabel: No Entry
  inScheme: values/inspection-col-results
  claim:
  - '@id': values/inspection-col-results#code-no-entry
    '@type': Claim
    statement: No Entry is a documented value of inspection.results; the documentation gives no separate meaning.
    about: values/inspection-col-results#code-no-entry-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#inspection-results]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: "value description: • Pass \n• Pass w/ Conditions \n• Fail \n• Out of Business \n• Business Not Located \n• No Entry \n• Not Ready"
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/inspection-col-results#code-not-ready-entry
  '@type': ValueEntry
  code: Not Ready
  prefLabel: Not Ready
  inScheme: values/inspection-col-results
  claim:
  - '@id': values/inspection-col-results#code-not-ready
    '@type': Claim
    statement: Not Ready is a documented value of inspection.results; the documentation gives no separate meaning.
    about: values/inspection-col-results#code-not-ready-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#inspection-results]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: "value description: • Pass \n• Pass w/ Conditions \n• Fail \n• Out of Business \n• Business Not Located \n• No Entry \n• Not Ready"
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `inspection.results`

Source passage: `references/database-description#inspection-results`. All 7 distinct values stored in `inspection.results` are documented here. Each row states that the stored code has this meaning in `inspection.results`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `Pass` | (value only) | accepted, documented, model-extraction, data check passed | “value description: • Pass  • Pass w/ Conditions  • Fail  • Out of Business  • Business Not Located  • No Entry  • Not Ready” |
| `Pass w/ Conditions` | (value only) | accepted, documented, model-extraction, data check passed | “value description: • Pass  • Pass w/ Conditions  • Fail  • Out of Business  • Business Not Located  • No Entry  • Not Ready” |
| `Fail` | (value only) | accepted, documented, model-extraction, data check passed | “value description: • Pass  • Pass w/ Conditions  • Fail  • Out of Business  • Business Not Located  • No Entry  • Not Ready” |
| `Out of Business` | (value only) | accepted, documented, model-extraction, data check passed | “value description: • Pass  • Pass w/ Conditions  • Fail  • Out of Business  • Business Not Located  • No Entry  • Not Ready” |
| `Business Not Located` | (value only) | accepted, documented, model-extraction, data check passed | “value description: • Pass  • Pass w/ Conditions  • Fail  • Out of Business  • Business Not Located  • No Entry  • Not Ready” |
| `No Entry` | (value only) | accepted, documented, model-extraction, data check passed | “value description: • Pass  • Pass w/ Conditions  • Fail  • Out of Business  • Business Not Located  • No Entry  • Not Ready” |
| `Not Ready` | (value only) | accepted, documented, model-extraction, data check passed | “value description: • Pass  • Pass w/ Conditions  • Fail  • Out of Business  • Business Not Located  • No Entry  • Not Ready” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
