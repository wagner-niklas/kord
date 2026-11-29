---
type: relationship
title: results.constructorid → constructors.constructorid
description: Rows of results refer to rows of constructors, the constructor that achieved the race result; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/formula-1/
'@id': mappings/results-constructorid-to-constructors
'@type': Relationship
isPartOf: ./
page: mappings/results-constructorid-to-constructors.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/results
referencedTable: tables/constructors
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/results#col-constructorid
  rightColumn: tables/constructors#col-constructorid
profile:
  '@id': mappings/results-constructorid-to-constructors#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 23179
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 207
  matchedSourceRowCount: 23179
  matchedDistinctKeyCount: 207
  orphanRowCount: 0
  targetRowCount: 208
  targetDistinctKeyCount: 208
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/results-constructorid-to-constructors#predicate
  '@type': ObjectProperty
  label: constructor
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/results-constructorid-to-constructors#inverse
    '@type': ObjectProperty
    label: results
    namingBasis: concept-binding
  subjectConcept: concepts/race-result
  objectConcept: concepts/constructor
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/results-constructorid-to-constructors
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/results-constructorid-to-constructors#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/results-constructorid-to-constructors
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/results-constructorid-to-constructors#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/results-constructorid-to-constructors#membership
  '@type': Claim
  statement: results rows refer to constructors rows through results.constructorid = constructors.constructorid.
  about: mappings/results-constructorid-to-constructors
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#results]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship results.constructorid → constructors.constructorid

results rows refer to constructors rows through results.constructorid = constructors.constructorid.

Predicate *constructor* (`results` → `constructors`), inverse *results* (`constructors` → `results`); named in the concept [constructor](../concepts/constructor.md). Measured: each `results` row has exactly one constructor; 207 of 208 `constructors` keys have results, 112.0 on average.

Meaning: for a `results` row, the referenced `constructors` row is the constructor that achieved the race result, as the concept [constructor](../concepts/constructor.md) (candidate) states for `results.constructorid`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `results` row refers to 0 or 1 `constructors` row; each `constructors` row is referred to by any number of `results` rows.

## What the data shows

- `results` has 23179 rows; all have a value in `constructorid`.
- 23179 of the 23179 rows with a value match a row in `constructors`; none is unmatched.
- `constructorid` is unique in `constructors` (208 rows, 208 distinct values): the join returns at most one `constructors` row for each `results` row.
- The rows of `results` use 207 of these 208 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
