---
type: relationship
title: constructorresults.constructorid → constructors.constructorid
description: Rows of constructorresults refer to rows of constructors, the constructor that achieved the result; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/formula-1/
'@id': mappings/constructorresults-constructorid-to-constructors
'@type': Relationship
isPartOf: ./
page: mappings/constructorresults-constructorid-to-constructors.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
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
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 11082
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 172
  matchedSourceRowCount: 11082
  matchedDistinctKeyCount: 172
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
  statement: constructorresults rows refer to constructors rows through constructorresults.constructorid = constructors.constructorid.
  about: mappings/constructorresults-constructorid-to-constructors
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#constructorresults]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship constructorresults.constructorid → constructors.constructorid

constructorresults rows refer to constructors rows through constructorresults.constructorid = constructors.constructorid.

Predicate *constructor* (`constructorresults` → `constructors`), inverse *constructor results* (`constructors` → `constructorresults`); named in the concept [constructor](../concepts/constructor.md). Measured: each `constructorresults` row has exactly one constructor; 172 of 208 `constructors` keys have constructor results, 64.4 on average.

Meaning: for a `constructorresults` row, the referenced `constructors` row is the constructor that achieved the result, as the concept [constructor](../concepts/constructor.md) (candidate) states for `constructorresults.constructorid`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `constructorresults` row refers to 0 or 1 `constructors` row; each `constructors` row is referred to by any number of `constructorresults` rows.

## What the data shows

- `constructorresults` has 11082 rows; all have a value in `constructorid`.
- 11082 of the 11082 rows with a value match a row in `constructors`; none is unmatched.
- `constructorid` is unique in `constructors` (208 rows, 208 distinct values): the join returns at most one `constructors` row for each `constructorresults` row.
- The rows of `constructorresults` use 172 of these 208 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
