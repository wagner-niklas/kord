---
type: relationship
title: card.disp_id → disp.disp_id
description: Rows of card refer to rows of disp, the disposition to which the credit card is issued; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/financial/
'@id': mappings/card-disp-id-to-disp
'@type': Relationship
isPartOf: ./
page: mappings/card-disp-id-to-disp.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/card
referencedTable: tables/disp
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/card#col-disp-id
  rightColumn: tables/disp#col-disp-id
profile:
  '@id': mappings/card-disp-id-to-disp#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 892
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 892
  matchedSourceRowCount: 892
  matchedDistinctKeyCount: 892
  orphanRowCount: 0
  targetRowCount: 5369
  targetDistinctKeyCount: 5369
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/card-disp-id-to-disp#predicate
  '@type': ObjectProperty
  label: disposition
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/card-disp-id-to-disp#inverse
    '@type': ObjectProperty
    label: cards
    namingBasis: concept-binding
  subjectConcept: concepts/credit-card
  objectConcept: concepts/disposition
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/card-disp-id-to-disp
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/card-disp-id-to-disp#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/card-disp-id-to-disp
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/card-disp-id-to-disp#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/card-disp-id-to-disp#membership
  '@type': Claim
  statement: card rows refer to disp rows through card.disp_id = disp.disp_id.
  about: mappings/card-disp-id-to-disp
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#card]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship card.disp_id → disp.disp_id

card rows refer to disp rows through card.disp_id = disp.disp_id.

Predicate *disposition* (`card` → `disp`), inverse *cards* (`disp` → `card`); named in the concept [disposition](../concepts/disposition.md). Measured: each `card` row has exactly one disposition; 892 of 5369 `disp` keys have cards, 1.0 on average.

Meaning: for a `card` row, the referenced `disp` row is the disposition to which the credit card is issued, as the concept [disposition](../concepts/disposition.md) (candidate) states for `card.disp_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `card` row refers to 0 or 1 `disp` row; each `disp` row is referred to by any number of `card` rows.

## What the data shows

- `card` has 892 rows; all have a value in `disp_id`.
- 892 of the 892 rows with a value match a row in `disp`; none is unmatched.
- `disp_id` is unique in `disp` (5369 rows, 5369 distinct values): the join returns at most one `disp` row for each `card` row.
- The rows of `card` use 892 of these 5369 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
