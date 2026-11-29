---
type: relationship
title: races.circuitid → circuits.circuitid
description: Rows of races refer to rows of circuits, the circuit where the race is held; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/formula-1/
'@id': mappings/races-circuitid-to-circuits
'@type': Relationship
isPartOf: ./
page: mappings/races-circuitid-to-circuits.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/races
referencedTable: tables/circuits
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/races#col-circuitid
  rightColumn: tables/circuits#col-circuitid
profile:
  '@id': mappings/races-circuitid-to-circuits#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 954
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 71
  matchedSourceRowCount: 954
  matchedDistinctKeyCount: 71
  orphanRowCount: 0
  targetRowCount: 72
  targetDistinctKeyCount: 72
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/races-circuitid-to-circuits#predicate
  '@type': ObjectProperty
  label: circuit
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/races-circuitid-to-circuits#inverse
    '@type': ObjectProperty
    label: races
    namingBasis: concept-binding
  subjectConcept: concepts/race
  objectConcept: concepts/circuit
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/races-circuitid-to-circuits
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/races-circuitid-to-circuits#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/races-circuitid-to-circuits
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/races-circuitid-to-circuits#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/races-circuitid-to-circuits#membership
  '@type': Claim
  statement: races rows refer to circuits rows through races.circuitid = circuits.circuitid.
  about: mappings/races-circuitid-to-circuits
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#races]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship races.circuitid → circuits.circuitid

races rows refer to circuits rows through races.circuitid = circuits.circuitid.

Predicate *circuit* (`races` → `circuits`), inverse *races* (`circuits` → `races`); named in the concept [circuit](../concepts/circuit.md). Measured: each `races` row has exactly one circuit; 71 of 72 `circuits` keys have races, 13.4 on average.

Meaning: for a `races` row, the referenced `circuits` row is the circuit where the race is held, as the concept [circuit](../concepts/circuit.md) (candidate) states for `races.circuitid`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `races` row refers to 0 or 1 `circuits` row; each `circuits` row is referred to by any number of `races` rows.

## What the data shows

- `races` has 954 rows; all have a value in `circuitid`.
- 954 of the 954 rows with a value match a row in `circuits`; none is unmatched.
- `circuitid` is unique in `circuits` (72 rows, 72 distinct values): the join returns at most one `circuits` row for each `races` row.
- The rows of `races` use 71 of these 72 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
