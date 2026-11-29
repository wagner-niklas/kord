---
type: value_dictionary
title: Codes of schools.statustype
description: Documented stored codes of schools.statustype.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/california-schools/
'@id': values/schools-col-statustype
'@type': ValueDictionary
isPartOf: ./
page: values/schools-col-statustype.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/schools#col-statustype
valuesComplete: true
entry:
- '@id': values/schools-col-statustype#code-active-entry
  '@type': ValueEntry
  code: Active
  prefLabel: The district is in operation and providing instructional services.
  inScheme: values/schools-col-statustype
  claim:
  - '@id': values/schools-col-statustype#code-active
    '@type': Claim
    statement: Stored code Active means The district is in operation and providing instructional services. in schools.statustype.
    about: values/schools-col-statustype#code-active-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#schools-statustype]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'Active: The district is in operation and providing instructional services.'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/schools-col-statustype#code-closed-entry
  '@type': ValueEntry
  code: Closed
  prefLabel: The district is not in operation and no longer providing instructional services.
  inScheme: values/schools-col-statustype
  claim:
  - '@id': values/schools-col-statustype#code-closed
    '@type': Claim
    statement: Stored code Closed means The district is not in operation and no longer providing instructional services. in schools.statustype.
    about: values/schools-col-statustype#code-closed-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#schools-statustype]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'Closed: The district is not in operation and no longer providing instructional services.'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/schools-col-statustype#code-merged-entry
  '@type': ValueEntry
  code: Merged
  prefLabel: The district has combined with another district or districts.
  inScheme: values/schools-col-statustype
  claim:
  - '@id': values/schools-col-statustype#code-merged
    '@type': Claim
    statement: Stored code Merged means The district has combined with another district or districts. in schools.statustype.
    about: values/schools-col-statustype#code-merged-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#schools-statustype]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'Merged: The district has combined with another district or districts.'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/schools-col-statustype#code-pending-entry
  '@type': ValueEntry
  code: Pending
  prefLabel: The district has not opened for operation and instructional services yet, but plans to open within the next 9–12 months.
  inScheme: values/schools-col-statustype
  claim:
  - '@id': values/schools-col-statustype#code-pending
    '@type': Claim
    statement: Stored code Pending means The district has not opened for operation and instructional services yet, but plans to open within the next 9–12 months. in schools.statustype.
    about: values/schools-col-statustype#code-pending-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#schools-statustype]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'Pending: The district has not opened for operation and instructional services yet, but plans to open within the next 9–12 months.'
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `schools.statustype`

Source passage: `references/database-description#schools-statustype`. All 4 distinct values stored in `schools.statustype` are documented here. Each row states that the stored code has this meaning in `schools.statustype`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `Active` | The district is in operation and providing instructional services. | accepted, documented, model-extraction, data check passed | “Active: The district is in operation and providing instructional services.” |
| `Closed` | The district is not in operation and no longer providing instructional services. | accepted, documented, model-extraction, data check passed | “Closed: The district is not in operation and no longer providing instructional services.” |
| `Merged` | The district has combined with another district or districts. | accepted, documented, model-extraction, data check passed | “Merged: The district has combined with another district or districts.” |
| `Pending` | The district has not opened for operation and instructional services yet, but plans to open within the next 9–12 months. | accepted, documented, model-extraction, data check passed | “Pending: The district has not opened for operation and instructional services yet, but plans to open within the next 9–12 months.” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
