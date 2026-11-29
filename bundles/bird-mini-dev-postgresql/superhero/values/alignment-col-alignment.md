---
type: value_dictionary
title: Codes of alignment.alignment
description: Documented stored codes of alignment.alignment.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/superhero/
'@id': values/alignment-col-alignment
'@type': ValueDictionary
isPartOf: ./
page: values/alignment-col-alignment.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
dictionaryFor: tables/alignment#col-alignment
valuesComplete: false
entry:
- '@id': values/alignment-col-alignment#code-good-entry
  '@type': ValueEntry
  code: Good
  prefLabel: These superheroes are typically kind, selfless, and dedicated to protecting others and upholding justice.
  inScheme: values/alignment-col-alignment
  claim:
  - '@id': values/alignment-col-alignment#code-good
    '@type': Claim
    statement: Stored code Good means These superheroes are typically kind, selfless, and dedicated to protecting others and upholding justice. in alignment.alignment.
    about: values/alignment-col-alignment#code-good-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#alignment-alignment]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'Good: These superheroes are typically kind, selfless, and dedicated to protecting others and upholding justice.'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/alignment-col-alignment#code-neutral-entry
  '@type': ValueEntry
  code: Neutral
  prefLabel: These superheroes may not always prioritize the greater good, but they are not necessarily evil either. They may act in their own self-interest or make decisions based on their own moral code.
  inScheme: values/alignment-col-alignment
  claim:
  - '@id': values/alignment-col-alignment#code-neutral
    '@type': Claim
    statement: Stored code Neutral means These superheroes may not always prioritize the greater good, but they are not necessarily evil either. They may act in their own self-interest or make decisions based on their own moral code. in alignment.alignment.
    about: values/alignment-col-alignment#code-neutral-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#alignment-alignment]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'Neutral: These superheroes may not always prioritize the greater good, but they are not necessarily evil either. They may act in their own self-interest or make decisions based on their own moral code.'
    assessment: {'@type': Assessment, supportState: supported}
- '@id': values/alignment-col-alignment#code-bad-entry
  '@type': ValueEntry
  code: Bad
  prefLabel: These superheroes are typically selfish, manipulative, and willing to harm others in pursuit of their own goals.
  inScheme: values/alignment-col-alignment
  claim:
  - '@id': values/alignment-col-alignment#code-bad
    '@type': Claim
    statement: Stored code Bad means These superheroes are typically selfish, manipulative, and willing to harm others in pursuit of their own goals. in alignment.alignment.
    about: values/alignment-col-alignment#code-bad-entry
    scope: scopes/snapshot-v1
    evidenceBasis: documented
    evidence: [references/database-description#alignment-alignment]
    lifecycle: accepted
    extractionMethod: model-extraction
    quoteIntegrity: passed
    dataCrossCheck: passed
    quote: 'Bad: These superheroes are typically selfish, manipulative, and willing to harm others in pursuit of their own goals.'
    assessment: {'@type': Assessment, supportState: supported}
---

# Codes of `alignment.alignment`

Source passage: `references/database-description#alignment-alignment`. The column stores 4 distinct values; 1 of them has no documented code here: `N/A` (1 rows). Each row states that the stored code has this meaning in `alignment.alignment`; "(value only)" marks a documented value without a separate meaning.

| Code | Meaning | Status | Quote |
|---|---|---|---|
| `Good` | These superheroes are typically kind, selfless, and dedicated to protecting others and upholding justice. | accepted, documented, model-extraction, data check passed | “Good: These superheroes are typically kind, selfless, and dedicated to protecting others and upholding justice.” |
| `Neutral` | These superheroes may not always prioritize the greater good, but they are not necessarily evil either. They may act in their own self-interest or make decisions based on their own moral code. | accepted, documented, model-extraction, data check passed | “Neutral: These superheroes may not always prioritize the greater good, but they are not necessarily evil either. They may act in their own self-interest or make decisions based on their own moral code.” |
| `Bad` | These superheroes are typically selfish, manipulative, and willing to harm others in pursuit of their own goals. | accepted, documented, model-extraction, data check passed | “Bad: These superheroes are typically selfish, manipulative, and willing to harm others in pursuit of their own goals.” |

Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently.
