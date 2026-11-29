---
type: relationship
title: hero_power.hero_id → superhero.id
description: Rows of hero_power refer to rows of superhero, the hero who has the power; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/superhero/
'@id': mappings/hero-power-hero-id-to-superhero
'@type': Relationship
isPartOf: ./
page: mappings/hero-power-hero-id-to-superhero.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/hero-power
referencedTable: tables/superhero
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/hero-power#col-hero-id
  rightColumn: tables/superhero#col-id
profile:
  '@id': mappings/hero-power-hero-id-to-superhero#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 5825
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 652
  matchedSourceRowCount: 5825
  matchedDistinctKeyCount: 652
  orphanRowCount: 0
  targetRowCount: 750
  targetDistinctKeyCount: 750
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/hero-power-hero-id-to-superhero#predicate
  '@type': ObjectProperty
  label: hero
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/hero-power-hero-id-to-superhero#inverse
    '@type': ObjectProperty
    label: powers
    namingBasis: concept-binding
  subjectConcept: concepts/hero-power-assignment
  objectConcept: concepts/superhero
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/hero-power-hero-id-to-superhero
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/hero-power-hero-id-to-superhero#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/hero-power-hero-id-to-superhero
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/hero-power-hero-id-to-superhero#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/hero-power-hero-id-to-superhero#membership
  '@type': Claim
  statement: hero_power rows refer to superhero rows through hero_power.hero_id = superhero.id.
  about: mappings/hero-power-hero-id-to-superhero
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#hero-power]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship hero_power.hero_id → superhero.id

hero_power rows refer to superhero rows through hero_power.hero_id = superhero.id.

Predicate *hero* (`hero_power` → `superhero`), inverse *powers* (`superhero` → `hero_power`); named in the concept [superhero](../concepts/superhero.md). Measured: each `hero_power` row has exactly one hero; 652 of 750 `superhero` keys have powers, 8.9 on average.

Meaning: for a `hero_power` row, the referenced `superhero` row is the hero who has the power, as the concept [superhero](../concepts/superhero.md) (candidate) states for `hero_power.hero_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `hero_power` row refers to 0 or 1 `superhero` row; each `superhero` row is referred to by any number of `hero_power` rows.

## What the data shows

- `hero_power` has 5825 rows; all have a value in `hero_id`.
- 5825 of the 5825 rows with a value match a row in `superhero`; none is unmatched.
- `id` is unique in `superhero` (750 rows, 750 distinct values): the join returns at most one `superhero` row for each `hero_power` row.
- The rows of `hero_power` use 652 of these 750 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
