---
type: value_dictionary
title: Codes of establishment.facility_type
description: Documented stored codes of establishment.facility_type.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/food-inspection-2/
'@id': values/establishment-col-facility-type
'@type': ValueDictionary
isPartOf: ./
page: values/establishment-col-facility-type.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/establishment#col-facility-type
valuesComplete: false
entry:
- '@id': values/establishment-col-facility-type#code-restaurant-entry
  '@type': ValueEntry
  code: Restaurant
  prefLabel: restaurants
  inScheme: values/establishment-col-facility-type
  claim:
  - '@id': values/establishment-col-facility-type#code-restaurant
    '@type': Claim
    statement: Stored code Restaurant means restaurants in establishment.facility_type.
    about: values/establishment-col-facility-type#code-restaurant-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#establishment-facility-type]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"Restaurant" and "Cafeteria" refers to restaurants'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/establishment-col-facility-type#code-cafeteria-entry
  '@type': ValueEntry
  code: Cafeteria
  prefLabel: restaurants
  inScheme: values/establishment-col-facility-type
  claim:
  - '@id': values/establishment-col-facility-type#code-cafeteria
    '@type': Claim
    statement: Stored code Cafeteria means restaurants in establishment.facility_type.
    about: values/establishment-col-facility-type#code-cafeteria-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#establishment-facility-type]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '"Restaurant" and "Cafeteria" refers to restaurants'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/establishment-col-facility-type#code-pastry-school-entry
  '@type': ValueEntry
  code: PASTRY school
  prefLabel: Education or School
  inScheme: values/establishment-col-facility-type
  claim:
  - '@id': values/establishment-col-facility-type#code-pastry-school
    '@type': Claim
    statement: Stored code PASTRY school means Education or School in establishment.facility_type.
    about: values/establishment-col-facility-type#code-pastry-school-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#establishment-facility-type]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: ”PASTRY school“ and "CULINARY ARTS SCHOOL" belongs to "Education" or "School".
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/establishment-col-facility-type#code-culinary-arts-school-entry
  '@type': ValueEntry
  code: CULINARY ARTS SCHOOL
  prefLabel: Education or School
  inScheme: values/establishment-col-facility-type
  claim:
  - '@id': values/establishment-col-facility-type#code-culinary-arts-school
    '@type': Claim
    statement: Stored code CULINARY ARTS SCHOOL means Education or School in establishment.facility_type.
    about: values/establishment-col-facility-type#code-culinary-arts-school-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#establishment-facility-type]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: ”PASTRY school“ and "CULINARY ARTS SCHOOL" belongs to "Education" or "School".
    assessment: {'@type': Assessment, supportState: supported}
---

# Codes of `establishment.facility_type`

Source passage: `references/database-description#establishment-facility-type`. The column stores 396 distinct values; this list documents 4 codes, so further stored values may have no documented meaning. Each row states that the stored code has this meaning in `establishment.facility_type`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `Restaurant` | restaurants | accepted, documented, model-extraction, data check passed | “"Restaurant" and "Cafeteria" refers to restaurants” |
| `Cafeteria` | restaurants | accepted, documented, model-extraction, data check passed | “"Restaurant" and "Cafeteria" refers to restaurants” |
| `PASTRY school` | Education or School | accepted, documented, model-extraction, data check passed | “”PASTRY school“ and "CULINARY ARTS SCHOOL" belongs to "Education" or "School".” |
| `CULINARY ARTS SCHOOL` | Education or School | accepted, documented, model-extraction, data check passed | “”PASTRY school“ and "CULINARY ARTS SCHOOL" belongs to "Education" or "School".” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
