---
type: relationship
title: results.statusId → status.statusId
description: Rows of results refer to rows of status, the status of the driver's race result; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/formula-1/
'@id': mappings/results-statusid-to-status
'@type': Relationship
isPartOf: ./
page: mappings/results-statusid-to-status.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/results
referencedTable: tables/status
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/results#col-statusid
  rightColumn: tables/status#col-statusid
profile:
  '@id': mappings/results-statusid-to-status#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-sqlite
  sourceRowCount: 23657
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 132
  matchedSourceRowCount: 23657
  matchedDistinctKeyCount: 132
  orphanRowCount: 0
  targetRowCount: 134
  targetDistinctKeyCount: 134
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 1
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/results-statusid-to-status#predicate
  '@type': ObjectProperty
  label: status
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/results-statusid-to-status#inverse
    '@type': ObjectProperty
    label: results
    namingBasis: concept-binding
  subjectConcept: concepts/race-result
  objectConcept: concepts/race-result-status
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/results-statusid-to-status
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/results-statusid-to-status#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/results-statusid-to-status
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/results-statusid-to-status#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/results-statusid-to-status#membership
  '@type': Claim
  statement: results rows refer to status rows through results.statusId = status.statusId.
  about: mappings/results-statusid-to-status
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#results]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship results.statusId → status.statusId

results rows refer to status rows through results.statusId = status.statusId.

Predicate *status* (`results` → `status`), inverse *results* (`status` → `results`); named in the concept [race result status](../concepts/race-result-status.md). Measured: each `results` row has exactly one status; 132 of 134 `status` keys have results, 179.2 on average.

Meaning: for a `results` row, the referenced `status` row is the status of the driver's race result, as the concept [race result status](../concepts/race-result-status.md) (candidate) states for `results.statusId`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `results` row refers to exactly 1 `status` row; each `status` row is referred to by any number of `results` rows.

## What the data shows

- `results` has 23657 rows; all have a value in `statusId`.
- 23657 of the 23657 rows with a value match a row in `status`; none is unmatched.
- `statusId` is unique in `status` (134 rows, 134 distinct values): the join returns at most one `status` row for each `results` row.
- The rows of `results` use 132 of these 134 values.

Measured on the full tables with the query template `kordp:join-coverage-sqlite` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
