---
type: relationship
title: superhero.alignment_id → alignment.id
description: Rows of superhero refer to rows of alignment, the alignment of the superhero; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/superhero/
'@id': mappings/superhero-alignment-id-to-alignment
'@type': Relationship
isPartOf: ./
page: mappings/superhero-alignment-id-to-alignment.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/superhero
referencedTable: tables/alignment
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/superhero#col-alignment-id
  rightColumn: tables/alignment#col-id
profile:
  '@id': mappings/superhero-alignment-id-to-alignment#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 750
  nullKeyRowCount: 6
  sourceDistinctKeyCount: 3
  matchedSourceRowCount: 744
  matchedDistinctKeyCount: 3
  orphanRowCount: 0
  targetRowCount: 4
  targetDistinctKeyCount: 4
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/superhero-alignment-id-to-alignment#predicate
  '@type': ObjectProperty
  label: alignment
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/superhero-alignment-id-to-alignment#inverse
    '@type': ObjectProperty
    label: superheroes
    namingBasis: concept-binding
  subjectConcept: concepts/superhero
  objectConcept: concepts/alignment
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/superhero-alignment-id-to-alignment
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/superhero-alignment-id-to-alignment#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
  violation: [required-source-key-is-null]
- '@type': LookupAssessment
  binding: mappings/superhero-alignment-id-to-alignment
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/superhero-alignment-id-to-alignment#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
claim:
- '@id': mappings/superhero-alignment-id-to-alignment#membership
  '@type': Claim
  statement: superhero rows refer to alignment rows through superhero.alignment_id = alignment.id.
  about: mappings/superhero-alignment-id-to-alignment
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#superhero]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship superhero.alignment_id → alignment.id

superhero rows refer to alignment rows through superhero.alignment_id = alignment.id.

Predicate *alignment* (`superhero` → `alignment`), inverse *superheroes* (`alignment` → `superhero`); named in the concept [alignment](../concepts/alignment.md). Measured: each `superhero` row has at most one alignment; 3 of 4 `alignment` keys have superheroes, 248.0 on average.

Meaning: for a `superhero` row, the referenced `alignment` row is the alignment of the superhero, as the concept [alignment](../concepts/alignment.md) (candidate) states for `superhero.alignment_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `superhero` row refers to 0 or 1 `alignment` row; each `alignment` row is referred to by any number of `superhero` rows.

## What the data shows

- `superhero` has 750 rows; 6 with NULL in `alignment_id` match nothing.
- 744 of the 744 rows with a value match a row in `alignment`; none is unmatched.
- `id` is unique in `alignment` (4 rows, 4 distinct values): the join returns at most one `alignment` row for each `superhero` row.
- The rows of `superhero` use 3 of these 4 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): some referring rows have no key (NULL) (`required-source-key-is-null`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
