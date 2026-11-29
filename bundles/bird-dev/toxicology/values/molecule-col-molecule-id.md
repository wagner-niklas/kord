---
type: value_dictionary
title: Codes of molecule.molecule_id
description: Documented stored codes of molecule.molecule_id.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/toxicology/
'@id': values/molecule-col-molecule-id
'@type': ValueDictionary
isPartOf: ./
page: values/molecule-col-molecule-id.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/molecule#col-molecule-id
valuesComplete: false
entry:
- '@id': values/molecule-col-molecule-id#code-x-entry
  '@type': ValueEntry
  code: +
  prefLabel: this molecule / compound is carcinogenic
  inScheme: values/molecule-col-molecule-id
  claim:
  - '@id': values/molecule-col-molecule-id#code-x
    '@type': Claim
    statement: Stored code + means this molecule / compound is carcinogenic in molecule.molecule_id.
    about: values/molecule-col-molecule-id#code-x-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#molecule-molecule-id]
    lifecycle: candidate
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: not-possible
    quote: '"+" --> this molecule / compound is carcinogenic'
    assessment: {'@type': Assessment, supportState: supported, rationale: 'The documented value does not occur among the stored values. It is stored in `molecule.label` (152 rows). Critic: The ''+'' code meaning is attached to molecule_id, but the passage describes the label column; molecule_id values are TRXXX identifiers, not ''+'' or ''-''.'}
- '@id': values/molecule-col-molecule-id#code-x-2-entry
  '@type': ValueEntry
  code: '-'
  prefLabel: this molecule is not / compound carcinogenic
  inScheme: values/molecule-col-molecule-id
  claim:
  - '@id': values/molecule-col-molecule-id#code-x-2
    '@type': Claim
    statement: Stored code - means this molecule is not / compound carcinogenic in molecule.molecule_id.
    about: values/molecule-col-molecule-id#code-x-2-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#molecule-molecule-id]
    lifecycle: candidate
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: not-possible
    quote: '''-'' this molecule is not / compound carcinogenic'
    assessment: {'@type': Assessment, supportState: supported, rationale: 'The documented value does not occur among the stored values. It is stored in `molecule.label` (191 rows). Critic: The ''-'' code meaning is attached to molecule_id, but the passage describes the label column; molecule_id values are TRXXX identifiers, not ''+'' or ''-''.'}
---

# Codes of `molecule.molecule_id`

Source passage: `references/database-description#molecule-molecule-id`. The column stores 343 distinct values; this list documents 2 codes, so further stored values may have no documented meaning. Each row states that the stored code has this meaning in `molecule.molecule_id`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `+` | this molecule / compound is carcinogenic | candidate, documented, model-extraction, data check not-possible | “"+" --> this molecule / compound is carcinogenic” Note: The documented value does not occur among the stored values. It is stored in `molecule.label` (152 rows). Critic: The '+' code meaning is attached to molecule_id, but the passage describes the label column; molecule_id values are TRXXX identifiers, not '+' or '-'. |
| `-` | this molecule is not / compound carcinogenic | candidate, documented, model-extraction, data check not-possible | “'-' this molecule is not / compound carcinogenic” Note: The documented value does not occur among the stored values. It is stored in `molecule.label` (191 rows). Critic: The '-' code meaning is attached to molecule_id, but the passage describes the label column; molecule_id values are TRXXX identifiers, not '+' or '-'. |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
