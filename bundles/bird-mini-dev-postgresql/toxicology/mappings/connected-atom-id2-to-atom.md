---
type: relationship
title: connected.atom_id2 → atom.atom_id
description: Rows of connected refer to rows of atom, the second atom of the connection; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/toxicology/
'@id': mappings/connected-atom-id2-to-atom
'@type': Relationship
isPartOf: ./
page: mappings/connected-atom-id2-to-atom.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/connected
referencedTable: tables/atom
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/connected#col-atom-id2
  rightColumn: tables/atom#col-atom-id
profile:
  '@id': mappings/connected-atom-id2-to-atom#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 18312
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 9073
  matchedSourceRowCount: 18312
  matchedDistinctKeyCount: 9073
  orphanRowCount: 0
  targetRowCount: 9111
  targetDistinctKeyCount: 9111
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 1
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/connected-atom-id2-to-atom#predicate
  '@type': ObjectProperty
  label: second atom
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/connected-atom-id2-to-atom#inverse
    '@type': ObjectProperty
    label: connections as second atom
    namingBasis: concept-binding
  subjectConcept: concepts/atom-connection
  objectConcept: concepts/atom
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/connected-atom-id2-to-atom
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/connected-atom-id2-to-atom#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/connected-atom-id2-to-atom
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/connected-atom-id2-to-atom#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/connected-atom-id2-to-atom#membership
  '@type': Claim
  statement: connected rows refer to atom rows through connected.atom_id2 = atom.atom_id.
  about: mappings/connected-atom-id2-to-atom
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#connected]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship connected.atom_id2 → atom.atom_id

connected rows refer to atom rows through connected.atom_id2 = atom.atom_id.

Predicate *second atom* (`connected` → `atom`), inverse *connections as second atom* (`atom` → `connected`); named in the concept [atom](../concepts/atom.md). Measured: each `connected` row has exactly one second atom; 9073 of 9111 `atom` keys have connections as second atom, 2.0 on average.

Meaning: for a `connected` row, the referenced `atom` row is the second atom of the connection, as the concept [atom](../concepts/atom.md) (candidate) states for `connected.atom_id2`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `connected` row refers to exactly 1 `atom` row; each `atom` row is referred to by any number of `connected` rows.

## What the data shows

- `connected` has 18312 rows; all have a value in `atom_id2`.
- 18312 of the 18312 rows with a value match a row in `atom`; none is unmatched.
- `atom_id` is unique in `atom` (9111 rows, 9111 distinct values): the join returns at most one `atom` row for each `connected` row.
- The rows of `connected` use 9073 of these 9111 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
