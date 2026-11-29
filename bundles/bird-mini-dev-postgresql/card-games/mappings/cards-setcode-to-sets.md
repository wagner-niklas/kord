---
type: relationship
title: cards.setcode → sets.code
description: Rows of cards refer to rows of sets, the Set that the card is from; proposed from the data.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/card-games/
'@id': mappings/cards-setcode-to-sets
'@type': Relationship
isPartOf: ./
page: mappings/cards-setcode-to-sets.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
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
  profileTemplate: kordp:join-coverage-postgresql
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
  objectConcept: concepts/set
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
  rationale: The source column cards.setCode has 536 distinct values, all of which match rows in sets.code, with zero orphan rows and 100% row and distinct-key coverage. The target column sets.code is unique and declared as the set code, and the source description says it is the set printing code, indicating the same entity. The matching examples (e.g., '10E', '2XM') are set codes, not generic small integers or unrelated codes.
claim:
- '@id': mappings/cards-setcode-to-sets#membership
  '@type': Claim
  statement: cards rows refer to sets rows through cards.setcode = sets.code.
  about: mappings/cards-setcode-to-sets
  scope: scopes/snapshot-v1
  evidenceBasis: observed
  evidence: [references/database-schema#cards, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  assessment: {'@type': Assessment, supportState: unknown}
---

# Relationship cards.setcode → sets.code

cards rows refer to sets rows through cards.setcode = sets.code.

Predicate *set* (`cards` → `sets`), inverse *cards* (`sets` → `cards`); named in the concept [set](../concepts/set.md). Measured: each `cards` row has exactly one set; 536 of 551 `sets` keys have cards, 106.0 on average.

Meaning: for a `cards` row, the referenced `sets` row is the Set that the card is from, as the concept [set](../concepts/set.md) (candidate) states for `cards.setcode`.

Status: candidate, observed, model-proposal; proposed from the data (`data-proposal`).

## What the data shows

- `cards` has 56822 rows; all have a value in `setcode`.
- 56822 of the 56822 rows with a value match a row in `sets`; none is unmatched.
- `code` is unique in `sets` (551 rows, 551 distinct values): the join returns at most one `sets` row for each `cards` row.
- The rows of `cards` use 536 of these 551 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Model judgement

plausible: The source column cards.setCode has 536 distinct values, all of which match rows in sets.code, with zero orphan rows and 100% row and distinct-key coverage. The target column sets.code is unique and declared as the set code, and the source description says it is the set printing code, indicating the same entity. The matching examples (e.g., '10E', '2XM') are set codes, not generic small integers or unrelated codes.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
