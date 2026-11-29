---
type: relationship
title: atom.molecule_id → molecule.molecule_id
description: Rows of atom refer to rows of molecule, the molecule to which the atom belongs; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/toxicology/
'@id': mappings/atom-molecule-id-to-molecule
'@type': Relationship
isPartOf: ./
page: mappings/atom-molecule-id-to-molecule.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/atom
referencedTable: tables/molecule
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/atom#col-molecule-id
  rightColumn: tables/molecule#col-molecule-id
profile:
  '@id': mappings/atom-molecule-id-to-molecule#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 9111
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 343
  matchedSourceRowCount: 9111
  matchedDistinctKeyCount: 343
  orphanRowCount: 0
  targetRowCount: 343
  targetDistinctKeyCount: 343
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/atom-molecule-id-to-molecule#predicate
  '@type': ObjectProperty
  label: molecule
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/atom-molecule-id-to-molecule#inverse
    '@type': ObjectProperty
    label: atoms
    namingBasis: concept-binding
  subjectConcept: concepts/atom
  objectConcept: concepts/molecule
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/atom-molecule-id-to-molecule
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/atom-molecule-id-to-molecule#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/atom-molecule-id-to-molecule
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/atom-molecule-id-to-molecule#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/atom-molecule-id-to-molecule#membership
  '@type': Claim
  statement: atom rows refer to molecule rows through atom.molecule_id = molecule.molecule_id.
  about: mappings/atom-molecule-id-to-molecule
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#atom]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship atom.molecule_id → molecule.molecule_id

atom rows refer to molecule rows through atom.molecule_id = molecule.molecule_id.

Predicate *molecule* (`atom` → `molecule`), inverse *atoms* (`molecule` → `atom`); named in the concept [molecule](../concepts/molecule.md). Measured: each `atom` row has exactly one molecule; 343 of 343 `molecule` keys have atoms, 26.6 on average.

Meaning: for a `atom` row, the referenced `molecule` row is the molecule to which the atom belongs, as the concept [molecule](../concepts/molecule.md) (candidate) states for `atom.molecule_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `atom` row refers to 0 or 1 `molecule` row; each `molecule` row is referred to by any number of `atom` rows.

## What the data shows

- `atom` has 9111 rows; all have a value in `molecule_id`.
- 9111 of the 9111 rows with a value match a row in `molecule`; none is unmatched.
- `molecule_id` is unique in `molecule` (343 rows, 343 distinct values): the join returns at most one `molecule` row for each `atom` row.
- The rows of `atom` use 343 of these 343 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
