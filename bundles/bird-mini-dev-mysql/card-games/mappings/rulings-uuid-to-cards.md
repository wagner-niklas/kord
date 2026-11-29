---
type: relationship
title: rulings.uuid → cards.uuid
description: Rows of rulings refer to rows of cards, the Card to which this ruling applies; declared in the original SQLite schema of the database, not in this server's.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/card-games/
'@id': mappings/rulings-uuid-to-cards
'@type': Relationship
isPartOf: ./
page: mappings/rulings-uuid-to-cards.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/rulings
referencedTable: tables/cards
candidateSource: original-schema
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/rulings#col-uuid
  rightColumn: tables/cards#col-uuid
profile:
  '@id': mappings/rulings-uuid-to-cards#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-mysql
  sourceRowCount: 87769
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 26141
  matchedSourceRowCount: 87769
  matchedDistinctKeyCount: 26141
  orphanRowCount: 0
  targetRowCount: 56822
  targetDistinctKeyCount: 56822
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/rulings-uuid-to-cards#predicate
  '@type': ObjectProperty
  label: card
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/rulings-uuid-to-cards#inverse
    '@type': ObjectProperty
    label: rulings
    namingBasis: concept-binding
  subjectConcept: concepts/card-ruling
  objectConcept: concepts/card
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/rulings-uuid-to-cards
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/rulings-uuid-to-cards#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/rulings-uuid-to-cards
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/rulings-uuid-to-cards#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/rulings-uuid-to-cards#membership
  '@type': Claim
  statement: rulings rows refer to cards rows through rulings.uuid = cards.uuid.
  about: mappings/rulings-uuid-to-cards
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/original-schema#rulings]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship rulings.uuid → cards.uuid

rulings rows refer to cards rows through rulings.uuid = cards.uuid.

Predicate *card* (`rulings` → `cards`), inverse *rulings* (`cards` → `rulings`); named in the concept [card](../concepts/card.md). Measured: each `rulings` row has exactly one card; 26141 of 56822 `cards` keys have rulings, 3.4 on average.

Meaning: for a `rulings` row, the referenced `cards` row is the Card to which this ruling applies, as the concept [card](../concepts/card.md) (candidate) states for `rulings.uuid`.

Status: accepted, documented, verbatim; declared in the original SQLite schema of the database, not in this server's (`original-schema`).

Declared cardinality: each `rulings` row refers to 0 or 1 `cards` row; each `cards` row is referred to by any number of `rulings` rows.

## What the data shows

- `rulings` has 87769 rows; all have a value in `uuid`.
- 87769 of the 87769 rows with a value match a row in `cards`; none is unmatched.
- `uuid` is unique in `cards` (56822 rows, 56822 distinct values): the join returns at most one `cards` row for each `rulings` row.
- The rows of `rulings` use 26141 of these 56822 values.

Measured on the full tables with the query template `kordp:join-coverage-mysql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
