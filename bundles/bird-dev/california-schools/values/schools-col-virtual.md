---
type: value_dictionary
title: Codes of schools.Virtual
description: Documented stored codes of schools.Virtual.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/california-schools/
'@id': values/schools-col-virtual
'@type': ValueDictionary
isPartOf: ./
page: values/schools-col-virtual.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/schools#col-virtual
valuesComplete: true
entry:
- '@id': values/schools-col-virtual#code-f-entry
  '@type': ValueEntry
  code: F
  prefLabel: Exclusively Virtual – The school has no physical building where students meet with each other or with teachers, all instruction is virtual.
  inScheme: values/schools-col-virtual
  claim:
  - '@id': values/schools-col-virtual#code-f
    '@type': Claim
    statement: Stored code F means Exclusively Virtual – The school has no physical building where students meet with each other or with teachers, all instruction is virtual. in schools.Virtual.
    about: values/schools-col-virtual#code-f-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#schools-virtual]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: F = Exclusively Virtual – The school has no physical building where students meet with each other or with teachers, all instruction is virtual.
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/schools-col-virtual#code-v-entry
  '@type': ValueEntry
  code: V
  prefLabel: Primarily Virtual – The school focuses on a systematic program of virtual instruction but includes some physical meetings among students or with teachers.
  inScheme: values/schools-col-virtual
  claim:
  - '@id': values/schools-col-virtual#code-v
    '@type': Claim
    statement: Stored code V means Primarily Virtual – The school focuses on a systematic program of virtual instruction but includes some physical meetings among students or with teachers. in schools.Virtual.
    about: values/schools-col-virtual#code-v-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#schools-virtual]
    lifecycle: candidate
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: not-possible
    quote: V = Primarily Virtual – The school focuses on a systematic program of virtual instruction but includes some physical meetings among students or with teachers.
    assessment: {'@type': Assessment, supportState: supported, rationale: The documented value does not occur among the stored values.}
- '@id': values/schools-col-virtual#code-c-entry
  '@type': ValueEntry
  code: C
  prefLabel: Primarily Classroom – The school offers virtual courses but virtual instruction is not the primary means of instruction.
  inScheme: values/schools-col-virtual
  claim:
  - '@id': values/schools-col-virtual#code-c
    '@type': Claim
    statement: Stored code C means Primarily Classroom – The school offers virtual courses but virtual instruction is not the primary means of instruction. in schools.Virtual.
    about: values/schools-col-virtual#code-c-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#schools-virtual]
    lifecycle: candidate
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: not-possible
    quote: C = Primarily Classroom – The school offers virtual courses but virtual instruction is not the primary means of instruction.
    assessment: {'@type': Assessment, supportState: supported, rationale: The documented value does not occur among the stored values.}
- '@id': values/schools-col-virtual#code-n-entry
  '@type': ValueEntry
  code: N
  prefLabel: Not Virtual – The school does not offer any virtual instruction.
  inScheme: values/schools-col-virtual
  claim:
  - '@id': values/schools-col-virtual#code-n
    '@type': Claim
    statement: Stored code N means Not Virtual – The school does not offer any virtual instruction. in schools.Virtual.
    about: values/schools-col-virtual#code-n-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#schools-virtual]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: N = Not Virtual – The school does not offer any virtual instruction.
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/schools-col-virtual#code-p-entry
  '@type': ValueEntry
  code: P
  prefLabel: 'Partial Virtual – The school offers some, but not all, instruction through virtual instruction. Note: This value was retired and replaced with the Primarily Virtual and Primarily Classroom values beginning with the 2016–17 school year.'
  inScheme: values/schools-col-virtual
  claim:
  - '@id': values/schools-col-virtual#code-p
    '@type': Claim
    statement: 'Stored code P means Partial Virtual – The school offers some, but not all, instruction through virtual instruction. Note: This value was retired and replaced with the Primarily Virtual and Primarily Classroom values beginning with the 2016–17 school year. in schools.Virtual.'
    about: values/schools-col-virtual#code-p-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#schools-virtual]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'P = Partial Virtual – The school offers some, but not all, instruction through virtual instruction. Note: This value was retired and replaced with the Primarily Virtual and Primarily Classroom values beginning with the 2016–17 school year.'
    assessment: {'@type': Assessment, supportState: supported}
completenessScope: {'@id': scopes/snapshot-v1}
---

# Codes of `schools.Virtual`

Source passage: `references/database-description#schools-virtual`. All 3 distinct values stored in `schools.Virtual` are documented here. Each row states that the stored code has this meaning in `schools.Virtual`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `F` | Exclusively Virtual – The school has no physical building where students meet with each other or with teachers, all instruction is virtual. | accepted, documented, model-extraction, data check passed | “F = Exclusively Virtual – The school has no physical building where students meet with each other or with teachers, all instruction is virtual.” |
| `V` | Primarily Virtual – The school focuses on a systematic program of virtual instruction but includes some physical meetings among students or with teachers. | candidate, documented, model-extraction, data check not-possible | “V = Primarily Virtual – The school focuses on a systematic program of virtual instruction but includes some physical meetings among students or with teachers.” Note: The documented value does not occur among the stored values. |
| `C` | Primarily Classroom – The school offers virtual courses but virtual instruction is not the primary means of instruction. | candidate, documented, model-extraction, data check not-possible | “C = Primarily Classroom – The school offers virtual courses but virtual instruction is not the primary means of instruction.” Note: The documented value does not occur among the stored values. |
| `N` | Not Virtual – The school does not offer any virtual instruction. | accepted, documented, model-extraction, data check passed | “N = Not Virtual – The school does not offer any virtual instruction.” |
| `P` | Partial Virtual – The school offers some, but not all, instruction through virtual instruction. Note: This value was retired and replaced with the Primarily Virtual and Primarily Classroom values beginning with the 2016–17 school year. | accepted, documented, model-extraction, data check passed | “P = Partial Virtual – The school offers some, but not all, instruction through virtual instruction. Note: This value was retired and replaced with the Primarily Virtual and Primarily Classroom values beginning with the 2016–17 school year.” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
