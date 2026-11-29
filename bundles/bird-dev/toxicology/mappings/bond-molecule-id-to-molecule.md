---
type: relationship
title: bond.molecule_id → molecule.molecule_id
description: Rows of bond refer to rows of molecule, the molecule in which the bond appears; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/toxicology/
'@id': mappings/bond-molecule-id-to-molecule
'@type': Relationship
isPartOf: ./
page: mappings/bond-molecule-id-to-molecule.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/bond
referencedTable: tables/molecule
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/bond#col-molecule-id
  rightColumn: tables/molecule#col-molecule-id
profile:
  '@id': mappings/bond-molecule-id-to-molecule#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-sqlite
  sourceRowCount: 12379
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 444
  matchedSourceRowCount: 9156
  matchedDistinctKeyCount: 343
  orphanRowCount: 3223
  targetRowCount: 343
  targetDistinctKeyCount: 343
  targetNullKeyRowCount: 0
  counterexample: ['Example of a value without a match: TR003.']
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/bond-molecule-id-to-molecule#predicate
  '@type': ObjectProperty
  label: molecule
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/bond-molecule-id-to-molecule#inverse
    '@type': ObjectProperty
    label: bonds
    namingBasis: concept-binding
  subjectConcept: concepts/bond
  objectConcept: concepts/molecule
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/bond-molecule-id-to-molecule
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/bond-molecule-id-to-molecule#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '0.73964'
  distinctKeyCoverage: '0.772523'
  observation: [unmatched-nonnull-source-keys]
  violation: [row-coverage-below-policy, distinct-key-coverage-below-policy]
- '@type': LookupAssessment
  binding: mappings/bond-molecule-id-to-molecule
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/bond-molecule-id-to-molecule#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '0.73964'
  distinctKeyCoverage: '0.772523'
  observation: [unmatched-nonnull-source-keys]
  violation: [row-coverage-below-policy, distinct-key-coverage-below-policy]
claim:
- '@id': mappings/bond-molecule-id-to-molecule#membership
  '@type': Claim
  statement: bond rows refer to molecule rows through bond.molecule_id = molecule.molecule_id.
  about: mappings/bond-molecule-id-to-molecule
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#bond]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship bond.molecule_id → molecule.molecule_id

bond rows refer to molecule rows through bond.molecule_id = molecule.molecule_id.

Predicate *molecule* (`bond` → `molecule`), inverse *bonds* (`molecule` → `bond`); named in the concept [molecule](../concepts/molecule.md). Measured: each `bond` row has at most one molecule; 343 of 343 `molecule` keys have bonds, 27.9 on average.

Meaning: for a `bond` row, the referenced `molecule` row is the molecule in which the bond appears, as the concept [molecule](../concepts/molecule.md) (candidate) states for `bond.molecule_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `bond` row refers to 0 or 1 `molecule` row; each `molecule` row is referred to by any number of `bond` rows.

## What the data shows

- `bond` has 12379 rows; all have a value in `molecule_id`.
- 9156 of the 12379 rows with a value match a row in `molecule`; 3223 do not, so an inner join drops them.
- `molecule_id` is unique in `molecule` (343 rows, 343 distinct values): the join returns at most one `molecule` row for each `bond` row.
- The rows of `bond` use 343 of these 343 values; 101 further values of `molecule_id` have no match.

Example of a value without a match: `TR003`.

Measured on the full tables with the query template `kordp:join-coverage-sqlite` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): too few referring rows find a match (`row-coverage-below-policy`); too few distinct keys find a match (`distinct-key-coverage-below-policy`).
- Fails the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (incompatible): too few referring rows find a match (`row-coverage-below-policy`); too few distinct keys find a match (`distinct-key-coverage-below-policy`).
