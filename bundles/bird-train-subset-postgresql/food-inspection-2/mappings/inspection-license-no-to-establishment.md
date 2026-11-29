---
type: relationship
title: inspection.license_no → establishment.license_no
description: Rows of inspection refer to rows of establishment, the establishment that was inspected; declared in the original SQLite schema of the database, not in this server's.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/food-inspection-2/
'@id': mappings/inspection-license-no-to-establishment
'@type': Relationship
isPartOf: ./
page: mappings/inspection-license-no-to-establishment.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/inspection
referencedTable: tables/establishment
candidateSource: original-schema
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/inspection#col-license-no
  rightColumn: tables/establishment#col-license-no
profile:
  '@id': mappings/inspection-license-no-to-establishment#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 143870
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 31733
  matchedSourceRowCount: 143692
  matchedDistinctKeyCount: 31642
  orphanRowCount: 178
  targetRowCount: 31642
  targetDistinctKeyCount: 31642
  targetNullKeyRowCount: 0
  counterexample: ['Example of a value without a match: 24311.']
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/inspection-license-no-to-establishment#predicate
  '@type': ObjectProperty
  label: inspected establishment
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/inspection-license-no-to-establishment#inverse
    '@type': ObjectProperty
    label: inspections
    namingBasis: concept-binding
  subjectConcept: concepts/inspection
  objectConcept: concepts/establishment
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/inspection-license-no-to-establishment
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/inspection-license-no-to-establishment#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '0.998763'
  distinctKeyCoverage: '0.997132'
  observation: [unmatched-nonnull-source-keys]
  violation: [row-coverage-below-policy, distinct-key-coverage-below-policy]
- '@type': LookupAssessment
  binding: mappings/inspection-license-no-to-establishment
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/inspection-license-no-to-establishment#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '0.998763'
  distinctKeyCoverage: '0.997132'
  observation: [unmatched-nonnull-source-keys]
claim:
- '@id': mappings/inspection-license-no-to-establishment#membership
  '@type': Claim
  statement: inspection rows refer to establishment rows through inspection.license_no = establishment.license_no.
  about: mappings/inspection-license-no-to-establishment
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/original-schema#inspection]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship inspection.license_no → establishment.license_no

inspection rows refer to establishment rows through inspection.license_no = establishment.license_no.

Predicate *inspected establishment* (`inspection` → `establishment`), inverse *inspections* (`establishment` → `inspection`); named in the concept [establishment](../concepts/establishment.md). Measured: each `inspection` row has at most one inspected establishment; 31642 of 31642 `establishment` keys have inspections, 4.5 on average.

Meaning: for a `inspection` row, the referenced `establishment` row is the establishment that was inspected, as the concept [establishment](../concepts/establishment.md) (candidate) states for `inspection.license_no`.

Status: accepted, documented, verbatim; declared in the original SQLite schema of the database, not in this server's (`original-schema`).

Declared cardinality: each `inspection` row refers to 0 or 1 `establishment` row; each `establishment` row is referred to by any number of `inspection` rows.

## What the data shows

- `inspection` has 143870 rows; all have a value in `license_no`.
- 143692 of the 143870 rows with a value match a row in `establishment`; 178 do not, so an inner join drops them.
- `license_no` is unique in `establishment` (31642 rows, 31642 distinct values): the join returns at most one `establishment` row for each `inspection` row.
- The rows of `inspection` use 31642 of these 31642 values; 91 further values of `license_no` have no match.

Example of a value without a match: `24311`.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): too few referring rows find a match (`row-coverage-below-policy`); too few distinct keys find a match (`distinct-key-coverage-below-policy`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
