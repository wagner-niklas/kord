---
type: relationship
title: connected.bond_id → bond.bond_id
description: Rows of connected refer to rows of bond, the bond that connects the two atoms; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/toxicology/
'@id': mappings/connected-bond-id-to-bond
'@type': Relationship
isPartOf: ./
page: mappings/connected-bond-id-to-bond.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/connected
referencedTable: tables/bond
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/connected#col-bond-id
  rightColumn: tables/bond#col-bond-id
profile:
  '@id': mappings/connected-bond-id-to-bond#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 18312
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 9156
  matchedSourceRowCount: 18312
  matchedDistinctKeyCount: 9156
  orphanRowCount: 0
  targetRowCount: 9156
  targetDistinctKeyCount: 9156
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/connected-bond-id-to-bond#predicate
  '@type': ObjectProperty
  label: bond
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/connected-bond-id-to-bond#inverse
    '@type': ObjectProperty
    label: connections
    namingBasis: concept-binding
  subjectConcept: concepts/atom-connection
  objectConcept: concepts/bond
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/connected-bond-id-to-bond
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/connected-bond-id-to-bond#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/connected-bond-id-to-bond
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/connected-bond-id-to-bond#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/connected-bond-id-to-bond#membership
  '@type': Claim
  statement: connected rows refer to bond rows through connected.bond_id = bond.bond_id.
  about: mappings/connected-bond-id-to-bond
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#connected]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship connected.bond_id → bond.bond_id

connected rows refer to bond rows through connected.bond_id = bond.bond_id.

Predicate *bond* (`connected` → `bond`), inverse *connections* (`bond` → `connected`); named in the concept [bond](../concepts/bond.md). Measured: each `connected` row has exactly one bond; 9156 of 9156 `bond` keys have connections, 2.0 on average.

Meaning: for a `connected` row, the referenced `bond` row is the bond that connects the two atoms, as the concept [bond](../concepts/bond.md) (candidate) states for `connected.bond_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `connected` row refers to 0 or 1 `bond` row; each `bond` row is referred to by any number of `connected` rows.

## What the data shows

- `connected` has 18312 rows; all have a value in `bond_id`.
- 18312 of the 18312 rows with a value match a row in `bond`; none is unmatched.
- `bond_id` is unique in `bond` (9156 rows, 9156 distinct values): the join returns at most one `bond` row for each `connected` row.
- The rows of `connected` use 9156 of these 9156 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
