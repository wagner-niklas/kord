---
type: relationship
title: legalities.uuid → cards.uuid
description: Rows of legalities refer to rows of cards, the Card to which this legality record applies; declared in the original SQLite schema of the database, not in this server's.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/card-games/
'@id': mappings/legalities-uuid-to-cards
'@type': Relationship
isPartOf: ./
page: mappings/legalities-uuid-to-cards.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/legalities
referencedTable: tables/cards
candidateSource: original-schema
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/legalities#col-uuid
  rightColumn: tables/cards#col-uuid
profile:
  '@id': mappings/legalities-uuid-to-cards#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 427907
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 55608
  matchedSourceRowCount: 427835
  matchedDistinctKeyCount: 55599
  orphanRowCount: 72
  targetRowCount: 56822
  targetDistinctKeyCount: 56822
  targetNullKeyRowCount: 0
  counterexample: ['Example of a value without a match: 1ca5c1fe-e999-51eb-8fc5-9f0389f3763b.']
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/legalities-uuid-to-cards#predicate
  '@type': ObjectProperty
  label: card
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/legalities-uuid-to-cards#inverse
    '@type': ObjectProperty
    label: legalities
    namingBasis: concept-binding
  subjectConcept: concepts/card-legality
  objectConcept: concepts/card
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/legalities-uuid-to-cards
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/legalities-uuid-to-cards#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '0.999832'
  distinctKeyCoverage: '0.999838'
  observation: [unmatched-nonnull-source-keys]
  violation: [row-coverage-below-policy, distinct-key-coverage-below-policy]
- '@type': LookupAssessment
  binding: mappings/legalities-uuid-to-cards
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/legalities-uuid-to-cards#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '0.999832'
  distinctKeyCoverage: '0.999838'
  observation: [unmatched-nonnull-source-keys]
claim:
- '@id': mappings/legalities-uuid-to-cards#membership
  '@type': Claim
  statement: legalities rows refer to cards rows through legalities.uuid = cards.uuid.
  about: mappings/legalities-uuid-to-cards
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/original-schema#legalities]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship legalities.uuid → cards.uuid

legalities rows refer to cards rows through legalities.uuid = cards.uuid.

Predicate *card* (`legalities` → `cards`), inverse *legalities* (`cards` → `legalities`); named in the concept [card](../concepts/card.md). Measured: each `legalities` row has at most one card; 55599 of 56822 `cards` keys have legalities, 7.7 on average.

Meaning: for a `legalities` row, the referenced `cards` row is the Card to which this legality record applies, as the concept [card](../concepts/card.md) (candidate) states for `legalities.uuid`.

Status: accepted, documented, verbatim; declared in the original SQLite schema of the database, not in this server's (`original-schema`).

Declared cardinality: each `legalities` row refers to 0 or 1 `cards` row; each `cards` row is referred to by any number of `legalities` rows.

## What the data shows

- `legalities` has 427907 rows; all have a value in `uuid`.
- 427835 of the 427907 rows with a value match a row in `cards`; 72 do not, so an inner join drops them.
- `uuid` is unique in `cards` (56822 rows, 56822 distinct values): the join returns at most one `cards` row for each `legalities` row.
- The rows of `legalities` use 55599 of these 56822 values; 9 further values of `uuid` have no match.

Example of a value without a match: `1ca5c1fe-e999-51eb-8fc5-9f0389f3763b`.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): too few referring rows find a match (`row-coverage-below-policy`); too few distinct keys find a match (`distinct-key-coverage-below-policy`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
