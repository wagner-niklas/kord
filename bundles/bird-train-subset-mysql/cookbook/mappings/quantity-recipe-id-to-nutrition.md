---
type: relationship
title: Quantity.recipe_id → Nutrition.recipe_id
description: Rows of Quantity refer to rows of Nutrition; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-mysql/cookbook/
'@id': mappings/quantity-recipe-id-to-nutrition
'@type': Relationship
isPartOf: ./
page: mappings/quantity-recipe-id-to-nutrition.md
generated: {'@id': activities/build-bird-train-subset-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/quantity
referencedTable: tables/nutrition
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/quantity#col-recipe-id
  rightColumn: tables/nutrition#col-recipe-id
profile:
  '@id': mappings/quantity-recipe-id-to-nutrition#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-mysql
  sourceRowCount: 5116
  nullKeyRowCount: 24
  sourceDistinctKeyCount: 843
  matchedSourceRowCount: 5092
  matchedDistinctKeyCount: 843
  orphanRowCount: 0
  targetRowCount: 878
  targetDistinctKeyCount: 878
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/quantity-recipe-id-to-nutrition#predicate
  '@type': ObjectProperty
  label: recipe
  namingBasis: column-name
  inverseOf:
    '@id': mappings/quantity-recipe-id-to-nutrition#inverse
    '@type': ObjectProperty
    label: quantity
    namingBasis: column-name
  subjectConcept: concepts/ingredient-quantity
  objectConcept: concepts/nutrition-facts
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/quantity-recipe-id-to-nutrition
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/quantity-recipe-id-to-nutrition#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
  violation: [required-source-key-is-null]
- '@type': LookupAssessment
  binding: mappings/quantity-recipe-id-to-nutrition
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/quantity-recipe-id-to-nutrition#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
claim:
- '@id': mappings/quantity-recipe-id-to-nutrition#membership
  '@type': Claim
  statement: Quantity rows refer to Nutrition rows through Quantity.recipe_id = Nutrition.recipe_id.
  about: mappings/quantity-recipe-id-to-nutrition
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#quantity]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship Quantity.recipe_id → Nutrition.recipe_id

Quantity rows refer to Nutrition rows through Quantity.recipe_id = Nutrition.recipe_id.

Predicate *recipe* (`Quantity` → `Nutrition`), inverse *quantity* (`Nutrition` → `Quantity`); named from the column, not by a concept. Measured: each `Quantity` row has at most one recipe; 843 of 878 `Nutrition` keys have quantity, 6.0 on average.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `Quantity` row refers to 0 or 1 `Nutrition` row; each `Nutrition` row is referred to by any number of `Quantity` rows.

## What the data shows

- `Quantity` has 5116 rows; 24 with NULL in `recipe_id` match nothing.
- 5092 of the 5092 rows with a value match a row in `Nutrition`; none is unmatched.
- `recipe_id` is unique in `Nutrition` (878 rows, 878 distinct values): the join returns at most one `Nutrition` row for each `Quantity` row.
- The rows of `Quantity` use 843 of these 878 values.

Measured on the full tables with the query template `kordp:join-coverage-mysql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): some referring rows have no key (NULL) (`required-source-key-is-null`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
