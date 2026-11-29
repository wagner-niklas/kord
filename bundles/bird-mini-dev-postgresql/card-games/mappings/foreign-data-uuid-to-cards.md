---
type: relationship
title: foreign_data.uuid → cards.uuid
description: Rows of foreign_data refer to rows of cards, the Card that this foreign-language version belongs to; declared in the original SQLite schema of the database, not in this server's.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/card-games/
'@id': mappings/foreign-data-uuid-to-cards
'@type': Relationship
isPartOf: ./
page: mappings/foreign-data-uuid-to-cards.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/foreign-data
referencedTable: tables/cards
candidateSource: original-schema
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/foreign-data#col-uuid
  rightColumn: tables/cards#col-uuid
profile:
  '@id': mappings/foreign-data-uuid-to-cards#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 229186
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 34056
  matchedSourceRowCount: 229170
  matchedDistinctKeyCount: 34053
  orphanRowCount: 16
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
  '@id': mappings/foreign-data-uuid-to-cards#predicate
  '@type': ObjectProperty
  label: card
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/foreign-data-uuid-to-cards#inverse
    '@type': ObjectProperty
    label: foreign_data entries
    namingBasis: concept-binding
  subjectConcept: concepts/localized-card-version
  objectConcept: concepts/card
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/foreign-data-uuid-to-cards
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/foreign-data-uuid-to-cards#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '0.99993'
  distinctKeyCoverage: '0.999912'
  observation: [unmatched-nonnull-source-keys]
  violation: [row-coverage-below-policy, distinct-key-coverage-below-policy]
- '@type': LookupAssessment
  binding: mappings/foreign-data-uuid-to-cards
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/foreign-data-uuid-to-cards#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '0.99993'
  distinctKeyCoverage: '0.999912'
  observation: [unmatched-nonnull-source-keys]
claim:
- '@id': mappings/foreign-data-uuid-to-cards#membership
  '@type': Claim
  statement: foreign_data rows refer to cards rows through foreign_data.uuid = cards.uuid.
  about: mappings/foreign-data-uuid-to-cards
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/original-schema#foreign-data]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship foreign_data.uuid → cards.uuid

foreign_data rows refer to cards rows through foreign_data.uuid = cards.uuid.

Predicate *card* (`foreign_data` → `cards`), inverse *foreign_data entries* (`cards` → `foreign_data`); named in the concept [card](../concepts/card.md). Measured: each `foreign_data` row has at most one card; 34053 of 56822 `cards` keys have foreign_data entries, 6.7 on average.

Meaning: for a `foreign_data` row, the referenced `cards` row is the Card that this foreign-language version belongs to, as the concept [card](../concepts/card.md) (candidate) states for `foreign_data.uuid`.

Status: accepted, documented, verbatim; declared in the original SQLite schema of the database, not in this server's (`original-schema`).

Declared cardinality: each `foreign_data` row refers to 0 or 1 `cards` row; each `cards` row is referred to by any number of `foreign_data` rows.

## What the data shows

- `foreign_data` has 229186 rows; all have a value in `uuid`.
- 229170 of the 229186 rows with a value match a row in `cards`; 16 do not, so an inner join drops them.
- `uuid` is unique in `cards` (56822 rows, 56822 distinct values): the join returns at most one `cards` row for each `foreign_data` row.
- The rows of `foreign_data` use 34053 of these 56822 values; 3 further values of `uuid` have no match.

Example of a value without a match: `1ca5c1fe-e999-51eb-8fc5-9f0389f3763b`.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): too few referring rows find a match (`row-coverage-below-policy`); too few distinct keys find a match (`distinct-key-coverage-below-policy`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
