---
type: relationship
title: hero_attribute.attribute_id → attribute.id
description: Rows of hero_attribute refer to rows of attribute, the attribute whose value is recorded for the hero; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/superhero/
'@id': mappings/hero-attribute-attribute-id-to-attribute
'@type': Relationship
isPartOf: ./
page: mappings/hero-attribute-attribute-id-to-attribute.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/hero-attribute
referencedTable: tables/attribute
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/hero-attribute#col-attribute-id
  rightColumn: tables/attribute#col-id
profile:
  '@id': mappings/hero-attribute-attribute-id-to-attribute#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 3738
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 6
  matchedSourceRowCount: 3738
  matchedDistinctKeyCount: 6
  orphanRowCount: 0
  targetRowCount: 6
  targetDistinctKeyCount: 6
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/hero-attribute-attribute-id-to-attribute#predicate
  '@type': ObjectProperty
  label: attribute
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/hero-attribute-attribute-id-to-attribute#inverse
    '@type': ObjectProperty
    label: hero attribute values
    namingBasis: concept-binding
  subjectConcept: concepts/hero-attribute-value
  objectConcept: concepts/attribute
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/hero-attribute-attribute-id-to-attribute
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/hero-attribute-attribute-id-to-attribute#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/hero-attribute-attribute-id-to-attribute
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/hero-attribute-attribute-id-to-attribute#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/hero-attribute-attribute-id-to-attribute#membership
  '@type': Claim
  statement: hero_attribute rows refer to attribute rows through hero_attribute.attribute_id = attribute.id.
  about: mappings/hero-attribute-attribute-id-to-attribute
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#hero-attribute]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship hero_attribute.attribute_id → attribute.id

hero_attribute rows refer to attribute rows through hero_attribute.attribute_id = attribute.id.

Predicate *attribute* (`hero_attribute` → `attribute`), inverse *hero attribute values* (`attribute` → `hero_attribute`); named in the concept [attribute](../concepts/attribute.md). Measured: each `hero_attribute` row has exactly one attribute; 6 of 6 `attribute` keys have hero attribute values, 623.0 on average.

Meaning: for a `hero_attribute` row, the referenced `attribute` row is the attribute whose value is recorded for the hero, as the concept [attribute](../concepts/attribute.md) (candidate) states for `hero_attribute.attribute_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `hero_attribute` row refers to 0 or 1 `attribute` row; each `attribute` row is referred to by any number of `hero_attribute` rows.

## What the data shows

- `hero_attribute` has 3738 rows; all have a value in `attribute_id`.
- 3738 of the 3738 rows with a value match a row in `attribute`; none is unmatched.
- `id` is unique in `attribute` (6 rows, 6 distinct values): the join returns at most one `attribute` row for each `hero_attribute` row.
- The rows of `hero_attribute` use 6 of these 6 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
