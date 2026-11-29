---
type: relationship
title: cards.setCode → sets.code
description: Rows of cards refer to rows of sets, the The set in which this card printing appears; proposed from the data.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/card-games/
'@id': mappings/cards-setcode-to-sets
'@type': Relationship
isPartOf: ./
page: mappings/cards-setcode-to-sets.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/cards
referencedTable: tables/sets
candidateSource: data-proposal
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/cards#col-setcode
  rightColumn: tables/sets#col-code
profile:
  '@id': mappings/cards-setcode-to-sets#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-sqlite
  sourceRowCount: 56822
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 536
  matchedSourceRowCount: 56822
  matchedDistinctKeyCount: 536
  orphanRowCount: 0
  targetRowCount: 551
  targetDistinctKeyCount: 551
  targetNullKeyRowCount: 0
lifecycle: candidate
predicate:
  '@id': mappings/cards-setcode-to-sets#predicate
  '@type': ObjectProperty
  label: set
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/cards-setcode-to-sets#inverse
    '@type': ObjectProperty
    label: cards
    namingBasis: concept-binding
  subjectConcept: concepts/card
  objectConcept: concepts/card-set
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/cards-setcode-to-sets
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/cards-setcode-to-sets#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/cards-setcode-to-sets
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/cards-setcode-to-sets#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
assessment:
  '@id': mappings/cards-setcode-to-sets#judgement
  '@type': Assessment
  judgement: plausible
  rationale: The source column description says the set printing code that the card is from, and the target column description says the set code for the set, indicating the same entity. The measured overlap shows 100% row and distinct-key coverage with zero orphans, and the target column is unique, consistent with a foreign key relationship. No documentation passage names the reference, so no passage is cited.
claim:
- '@id': mappings/cards-setcode-to-sets#membership
  '@type': Claim
  statement: cards rows refer to sets rows through cards.setCode = sets.code.
  about: mappings/cards-setcode-to-sets
  scope: scopes/snapshot-v1
  evidenceBasis: observed
  evidence: [references/database-schema#cards, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  assessment: {'@type': Assessment, supportState: unknown}
---

# Relationship cards.setCode → sets.code

cards rows refer to sets rows through cards.setCode = sets.code.

Predicate *set* (`cards` → `sets`), inverse *cards* (`sets` → `cards`); named in the concept [card set](../concepts/card-set.md). Measured: each `cards` row has exactly one set; 536 of 551 `sets` keys have cards, 106.0 on average.

Meaning: for a `cards` row, the referenced `sets` row is the The set in which this card printing appears, as the concept [card set](../concepts/card-set.md) (candidate) states for `cards.setCode`.

Status: candidate, observed, model-proposal; proposed from the data (`data-proposal`).

## What the data shows

- `cards` has 56822 rows; all have a value in `setCode`.
- 56822 of the 56822 rows with a value match a row in `sets`; none is unmatched.
- `code` is unique in `sets` (551 rows, 551 distinct values): the join returns at most one `sets` row for each `cards` row.
- The rows of `cards` use 536 of these 551 values.

Measured on the full tables with the query template `kordp:join-coverage-sqlite` of the profile vocabulary; the counts are in the page header under `profile`.

## Model judgement

plausible: The source column description says the set printing code that the card is from, and the target column description says the set code for the set, indicating the same entity. The measured overlap shows 100% row and distinct-key coverage with zero orphans, and the target column is unique, consistent with a foreign key relationship. No documentation passage names the reference, so no passage is cited.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
