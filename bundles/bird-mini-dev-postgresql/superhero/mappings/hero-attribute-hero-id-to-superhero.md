---
type: relationship
title: hero_attribute.hero_id → superhero.id
description: Rows of hero_attribute refer to rows of superhero, the hero whose attribute value is recorded; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/superhero/
'@id': mappings/hero-attribute-hero-id-to-superhero
'@type': Relationship
isPartOf: ./
page: mappings/hero-attribute-hero-id-to-superhero.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/hero-attribute
referencedTable: tables/superhero
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/hero-attribute#col-hero-id
  rightColumn: tables/superhero#col-id
profile:
  '@id': mappings/hero-attribute-hero-id-to-superhero#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 3738
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 623
  matchedSourceRowCount: 3738
  matchedDistinctKeyCount: 623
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
  '@id': mappings/hero-attribute-hero-id-to-superhero#predicate
  '@type': ObjectProperty
  label: hero
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/hero-attribute-hero-id-to-superhero#inverse
    '@type': ObjectProperty
    label: attribute values
    namingBasis: concept-binding
  subjectConcept: concepts/hero-attribute-value
  objectConcept: concepts/superhero
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/hero-attribute-hero-id-to-superhero
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/hero-attribute-hero-id-to-superhero#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/hero-attribute-hero-id-to-superhero
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/hero-attribute-hero-id-to-superhero#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/hero-attribute-hero-id-to-superhero#membership
  '@type': Claim
  statement: hero_attribute rows refer to superhero rows through hero_attribute.hero_id = superhero.id.
  about: mappings/hero-attribute-hero-id-to-superhero
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#hero-attribute]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship hero_attribute.hero_id → superhero.id

hero_attribute rows refer to superhero rows through hero_attribute.hero_id = superhero.id.

Predicate *hero* (`hero_attribute` → `superhero`), inverse *attribute values* (`superhero` → `hero_attribute`); named in the concept [superhero](../concepts/superhero.md). Measured: each `hero_attribute` row has exactly one hero; 623 of 750 `superhero` keys have attribute values, 6.0 on average.

Meaning: for a `hero_attribute` row, the referenced `superhero` row is the hero whose attribute value is recorded, as the concept [superhero](../concepts/superhero.md) (candidate) states for `hero_attribute.hero_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `hero_attribute` row refers to 0 or 1 `superhero` row; each `superhero` row is referred to by any number of `hero_attribute` rows.

## What the data shows

- `hero_attribute` has 3738 rows; all have a value in `hero_id`.
- 3738 of the 3738 rows with a value match a row in `superhero`; none is unmatched.
- `id` is unique in `superhero` (750 rows, 750 distinct values): the join returns at most one `superhero` row for each `hero_attribute` row.
- The rows of `hero_attribute` use 623 of these 750 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
