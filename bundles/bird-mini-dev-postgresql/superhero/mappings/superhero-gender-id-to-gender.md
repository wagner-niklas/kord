---
type: relationship
title: superhero.gender_id → gender.id
description: Rows of superhero refer to rows of gender, the gender of the superhero; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/superhero/
'@id': mappings/superhero-gender-id-to-gender
'@type': Relationship
isPartOf: ./
page: mappings/superhero-gender-id-to-gender.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/superhero
referencedTable: tables/gender
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/superhero#col-gender-id
  rightColumn: tables/gender#col-id
profile:
  '@id': mappings/superhero-gender-id-to-gender#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 750
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 3
  matchedSourceRowCount: 750
  matchedDistinctKeyCount: 3
  orphanRowCount: 0
  targetRowCount: 3
  targetDistinctKeyCount: 3
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/superhero-gender-id-to-gender#predicate
  '@type': ObjectProperty
  label: gender
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/superhero-gender-id-to-gender#inverse
    '@type': ObjectProperty
    label: superheroes
    namingBasis: concept-binding
  subjectConcept: concepts/superhero
  objectConcept: concepts/gender
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/superhero-gender-id-to-gender
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/superhero-gender-id-to-gender#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/superhero-gender-id-to-gender
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/superhero-gender-id-to-gender#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/superhero-gender-id-to-gender#membership
  '@type': Claim
  statement: superhero rows refer to gender rows through superhero.gender_id = gender.id.
  about: mappings/superhero-gender-id-to-gender
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#superhero]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship superhero.gender_id → gender.id

superhero rows refer to gender rows through superhero.gender_id = gender.id.

Predicate *gender* (`superhero` → `gender`), inverse *superheroes* (`gender` → `superhero`); named in the concept [gender](../concepts/gender.md). Measured: each `superhero` row has exactly one gender; 3 of 3 `gender` keys have superheroes, 250.0 on average.

Meaning: for a `superhero` row, the referenced `gender` row is the gender of the superhero, as the concept [gender](../concepts/gender.md) (candidate) states for `superhero.gender_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `superhero` row refers to 0 or 1 `gender` row; each `gender` row is referred to by any number of `superhero` rows.

## What the data shows

- `superhero` has 750 rows; all have a value in `gender_id`.
- 750 of the 750 rows with a value match a row in `gender`; none is unmatched.
- `id` is unique in `gender` (3 rows, 3 distinct values): the join returns at most one `gender` row for each `superhero` row.
- The rows of `superhero` use 3 of these 3 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
