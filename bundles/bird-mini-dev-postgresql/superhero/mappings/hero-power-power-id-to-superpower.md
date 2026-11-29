---
type: relationship
title: hero_power.power_id → superpower.id
description: Rows of hero_power refer to rows of superpower, the power assigned to the hero; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/superhero/
'@id': mappings/hero-power-power-id-to-superpower
'@type': Relationship
isPartOf: ./
page: mappings/hero-power-power-id-to-superpower.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/hero-power
referencedTable: tables/superpower
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/hero-power#col-power-id
  rightColumn: tables/superpower#col-id
profile:
  '@id': mappings/hero-power-power-id-to-superpower#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 5825
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 167
  matchedSourceRowCount: 5825
  matchedDistinctKeyCount: 167
  orphanRowCount: 0
  targetRowCount: 167
  targetDistinctKeyCount: 167
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/hero-power-power-id-to-superpower#predicate
  '@type': ObjectProperty
  label: power
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/hero-power-power-id-to-superpower#inverse
    '@type': ObjectProperty
    label: heroes with this power
    namingBasis: concept-binding
  subjectConcept: concepts/hero-power-assignment
  objectConcept: concepts/superpower
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/hero-power-power-id-to-superpower
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/hero-power-power-id-to-superpower#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/hero-power-power-id-to-superpower
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/hero-power-power-id-to-superpower#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/hero-power-power-id-to-superpower#membership
  '@type': Claim
  statement: hero_power rows refer to superpower rows through hero_power.power_id = superpower.id.
  about: mappings/hero-power-power-id-to-superpower
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#hero-power]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship hero_power.power_id → superpower.id

hero_power rows refer to superpower rows through hero_power.power_id = superpower.id.

Predicate *power* (`hero_power` → `superpower`), inverse *heroes with this power* (`superpower` → `hero_power`); named in the concept [superpower](../concepts/superpower.md). Measured: each `hero_power` row has exactly one power; 167 of 167 `superpower` keys have heroes with this power, 34.9 on average.

Meaning: for a `hero_power` row, the referenced `superpower` row is the power assigned to the hero, as the concept [superpower](../concepts/superpower.md) (candidate) states for `hero_power.power_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `hero_power` row refers to 0 or 1 `superpower` row; each `superpower` row is referred to by any number of `hero_power` rows.

## What the data shows

- `hero_power` has 5825 rows; all have a value in `power_id`.
- 5825 of the 5825 rows with a value match a row in `superpower`; none is unmatched.
- `id` is unique in `superpower` (167 rows, 167 distinct values): the join returns at most one `superpower` row for each `hero_power` row.
- The rows of `hero_power` use 167 of these 167 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
