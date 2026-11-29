---
type: value_dictionary
title: Codes of bond.bond_type
description: Documented stored codes of bond.bond_type.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/toxicology/
'@id': values/bond-col-bond-type
'@type': ValueDictionary
isPartOf: ./
page: values/bond-col-bond-type.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/bond#col-bond-type
valuesComplete: true
entry:
- '@id': values/bond-col-bond-type#code-x-entry
  '@type': ValueEntry
  code: '-'
  prefLabel: single bond
  inScheme: values/bond-col-bond-type
  claim:
  - '@id': values/bond-col-bond-type#code-x
    '@type': Claim
    statement: Stored code - means single bond in bond.bond_type.
    about: values/bond-col-bond-type#code-x-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#bond-bond-type]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '“-”: single bond'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/bond-col-bond-type#code-x-2-entry
  '@type': ValueEntry
  code: '='
  prefLabel: double bond
  inScheme: values/bond-col-bond-type
  claim:
  - '@id': values/bond-col-bond-type#code-x-2
    '@type': Claim
    statement: Stored code = means double bond in bond.bond_type.
    about: values/bond-col-bond-type#code-x-2-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#bond-bond-type]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '''='': double bond'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/bond-col-bond-type#code-x-3-entry
  '@type': ValueEntry
  code: '#'
  prefLabel: triple bond
  inScheme: values/bond-col-bond-type
  claim:
  - '@id': values/bond-col-bond-type#code-x-3
    '@type': Claim
    statement: 'Stored code # means triple bond in bond.bond_type.'
    about: values/bond-col-bond-type#code-x-3-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#bond-bond-type]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: '''#'': triple bond'
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `bond.bond_type`

Source passage: `references/database-description#bond-bond-type`. All 3 distinct values stored in `bond.bond_type` are documented here. Each row states that the stored code has this meaning in `bond.bond_type`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `-` | single bond | accepted, documented, model-extraction, data check passed | ““-”: single bond” |
| `=` | double bond | accepted, documented, model-extraction, data check passed | “'=': double bond” |
| `#` | triple bond | accepted, documented, model-extraction, data check passed | “'#': triple bond” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
