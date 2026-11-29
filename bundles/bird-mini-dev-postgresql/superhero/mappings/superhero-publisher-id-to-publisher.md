---
type: relationship
title: superhero.publisher_id → publisher.id
description: Rows of superhero refer to rows of publisher, the publisher of the superhero; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/superhero/
'@id': mappings/superhero-publisher-id-to-publisher
'@type': Relationship
isPartOf: ./
page: mappings/superhero-publisher-id-to-publisher.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/superhero
referencedTable: tables/publisher
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/superhero#col-publisher-id
  rightColumn: tables/publisher#col-id
profile:
  '@id': mappings/superhero-publisher-id-to-publisher#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 750
  nullKeyRowCount: 3
  sourceDistinctKeyCount: 25
  matchedSourceRowCount: 747
  matchedDistinctKeyCount: 25
  orphanRowCount: 0
  targetRowCount: 25
  targetDistinctKeyCount: 25
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/superhero-publisher-id-to-publisher#predicate
  '@type': ObjectProperty
  label: publisher
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/superhero-publisher-id-to-publisher#inverse
    '@type': ObjectProperty
    label: superheroes
    namingBasis: concept-binding
  subjectConcept: concepts/superhero
  objectConcept: concepts/publisher
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/superhero-publisher-id-to-publisher
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/superhero-publisher-id-to-publisher#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
  violation: [required-source-key-is-null]
- '@type': LookupAssessment
  binding: mappings/superhero-publisher-id-to-publisher
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/superhero-publisher-id-to-publisher#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
claim:
- '@id': mappings/superhero-publisher-id-to-publisher#membership
  '@type': Claim
  statement: superhero rows refer to publisher rows through superhero.publisher_id = publisher.id.
  about: mappings/superhero-publisher-id-to-publisher
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#superhero]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship superhero.publisher_id → publisher.id

superhero rows refer to publisher rows through superhero.publisher_id = publisher.id.

Predicate *publisher* (`superhero` → `publisher`), inverse *superheroes* (`publisher` → `superhero`); named in the concept [publisher](../concepts/publisher.md). Measured: each `superhero` row has at most one publisher; 25 of 25 `publisher` keys have superheroes, 29.9 on average.

Meaning: for a `superhero` row, the referenced `publisher` row is the publisher of the superhero, as the concept [publisher](../concepts/publisher.md) (candidate) states for `superhero.publisher_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `superhero` row refers to 0 or 1 `publisher` row; each `publisher` row is referred to by any number of `superhero` rows.

## What the data shows

- `superhero` has 750 rows; 3 with NULL in `publisher_id` match nothing.
- 747 of the 747 rows with a value match a row in `publisher`; none is unmatched.
- `id` is unique in `publisher` (25 rows, 25 distinct values): the join returns at most one `publisher` row for each `superhero` row.
- The rows of `superhero` use 25 of these 25 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): some referring rows have no key (NULL) (`required-source-key-is-null`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
