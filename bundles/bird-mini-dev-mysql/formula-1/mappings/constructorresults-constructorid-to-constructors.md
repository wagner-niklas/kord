---
type: relationship
title: constructorResults.constructorId → constructors.constructorId
description: Rows of constructorResults refer to rows of constructors, the constructor that achieved the result; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/formula-1/
'@id': mappings/constructorresults-constructorid-to-constructors
'@type': Relationship
isPartOf: ./
page: mappings/constructorresults-constructorid-to-constructors.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/constructorresults
referencedTable: tables/constructors
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/constructorresults#col-constructorid
  rightColumn: tables/constructors#col-constructorid
profile:
  '@id': mappings/constructorresults-constructorid-to-constructors#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-mysql
  sourceRowCount: 10843
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 172
  matchedSourceRowCount: 10843
  matchedDistinctKeyCount: 172
  orphanRowCount: 0
  targetRowCount: 208
  targetDistinctKeyCount: 208
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 1
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/constructorresults-constructorid-to-constructors#predicate
  '@type': ObjectProperty
  label: constructor
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/constructorresults-constructorid-to-constructors#inverse
    '@type': ObjectProperty
    label: constructor results
    namingBasis: concept-binding
  subjectConcept: concepts/constructor-race-result
  objectConcept: concepts/constructor
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/constructorresults-constructorid-to-constructors
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/constructorresults-constructorid-to-constructors#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/constructorresults-constructorid-to-constructors
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/constructorresults-constructorid-to-constructors#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/constructorresults-constructorid-to-constructors#membership
  '@type': Claim
  statement: constructorResults rows refer to constructors rows through constructorResults.constructorId = constructors.constructorId.
  about: mappings/constructorresults-constructorid-to-constructors
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#constructorresults]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship constructorResults.constructorId → constructors.constructorId

constructorResults rows refer to constructors rows through constructorResults.constructorId = constructors.constructorId.

Predicate *constructor* (`constructorResults` → `constructors`), inverse *constructor results* (`constructors` → `constructorResults`); named in the concept [constructor](../concepts/constructor.md). Measured: each `constructorResults` row has exactly one constructor; 172 of 208 `constructors` keys have constructor results, 63.0 on average.

Meaning: for a `constructorResults` row, the referenced `constructors` row is the constructor that achieved the result, as the concept [constructor](../concepts/constructor.md) (candidate) states for `constructorResults.constructorId`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `constructorResults` row refers to exactly 1 `constructors` row; each `constructors` row is referred to by any number of `constructorResults` rows.

## What the data shows

- `constructorResults` has 10843 rows; all have a value in `constructorId`.
- 10843 of the 10843 rows with a value match a row in `constructors`; none is unmatched.
- `constructorId` is unique in `constructors` (208 rows, 208 distinct values): the join returns at most one `constructors` row for each `constructorResults` row.
- The rows of `constructorResults` use 172 of these 208 values.

Measured on the full tables with the query template `kordp:join-coverage-mysql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
