---
type: relationship
title: ra.prof_id → prof.prof_id
description: Rows of ra refer to rows of prof, the professor who advises the research assistant; declared in the original SQLite schema of the database, not in this server's.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cs-semester/
'@id': mappings/ra-prof-id-to-prof
'@type': Relationship
isPartOf: ./
page: mappings/ra-prof-id-to-prof.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/ra
referencedTable: tables/prof
candidateSource: original-schema
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/ra#col-prof-id
  rightColumn: tables/prof#col-prof-id
profile:
  '@id': mappings/ra-prof-id-to-prof#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 35
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 13
  matchedSourceRowCount: 27
  matchedDistinctKeyCount: 10
  orphanRowCount: 8
  targetRowCount: 10
  targetDistinctKeyCount: 10
  targetNullKeyRowCount: 0
  counterexample: ['Example of a value without a match: 11.']
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 1
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/ra-prof-id-to-prof#predicate
  '@type': ObjectProperty
  label: advisor
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/ra-prof-id-to-prof#inverse
    '@type': ObjectProperty
    label: RA records
    namingBasis: concept-binding
  objectConcept: concepts/professor
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/ra-prof-id-to-prof
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/ra-prof-id-to-prof#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '0.771429'
  distinctKeyCoverage: '0.769231'
  observation: [unmatched-nonnull-source-keys]
  violation: [row-coverage-below-policy, distinct-key-coverage-below-policy]
- '@type': LookupAssessment
  binding: mappings/ra-prof-id-to-prof
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/ra-prof-id-to-prof#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '0.771429'
  distinctKeyCoverage: '0.769231'
  observation: [unmatched-nonnull-source-keys]
  violation: [row-coverage-below-policy, distinct-key-coverage-below-policy]
claim:
- '@id': mappings/ra-prof-id-to-prof#membership
  '@type': Claim
  statement: ra rows refer to prof rows through ra.prof_id = prof.prof_id.
  about: mappings/ra-prof-id-to-prof
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/original-schema#ra]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship ra.prof_id → prof.prof_id

ra rows refer to prof rows through ra.prof_id = prof.prof_id.

Predicate *advisor* (`ra` → `prof`), inverse *RA records* (`prof` → `ra`); named in the concept [professor](../concepts/professor.md). Measured: each `ra` row has at most one advisor; 10 of 10 `prof` keys have RA records, 2.7 on average.

Meaning: for a `ra` row, the referenced `prof` row is the professor who advises the research assistant, as the concept [professor](../concepts/professor.md) (candidate) states for `ra.prof_id`.

Status: accepted, documented, verbatim; declared in the original SQLite schema of the database, not in this server's (`original-schema`).

Declared cardinality: each `ra` row refers to exactly 1 `prof` row; each `prof` row is referred to by any number of `ra` rows.

## What the data shows

- `ra` has 35 rows; all have a value in `prof_id`.
- 27 of the 35 rows with a value match a row in `prof`; 8 do not, so an inner join drops them.
- `prof_id` is unique in `prof` (10 rows, 10 distinct values): the join returns at most one `prof` row for each `ra` row.
- The rows of `ra` use 10 of these 10 values; 3 further values of `prof_id` have no match.

Example of a value without a match: `11`.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): too few referring rows find a match (`row-coverage-below-policy`); too few distinct keys find a match (`distinct-key-coverage-below-policy`).
- Fails the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (incompatible): too few referring rows find a match (`row-coverage-below-policy`); too few distinct keys find a match (`distinct-key-coverage-below-policy`).
