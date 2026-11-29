---
type: relationship
title: Quantity.ingredient_id → Ingredient.ingredient_id
description: Rows of Quantity refer to rows of Ingredient, the ingredient used in the recipe quantity; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-mysql/cookbook/
'@id': mappings/quantity-ingredient-id-to-ingredient
'@type': Relationship
isPartOf: ./
page: mappings/quantity-ingredient-id-to-ingredient.md
generated: {'@id': activities/build-bird-train-subset-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/quantity
referencedTable: tables/ingredient
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/quantity#col-ingredient-id
  rightColumn: tables/ingredient#col-ingredient-id
profile:
  '@id': mappings/quantity-ingredient-id-to-ingredient#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-mysql
  sourceRowCount: 5116
  nullKeyRowCount: 24
  sourceDistinctKeyCount: 1103
  matchedSourceRowCount: 5092
  matchedDistinctKeyCount: 1103
  orphanRowCount: 0
  targetRowCount: 3346
  targetDistinctKeyCount: 3346
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/quantity-ingredient-id-to-ingredient#predicate
  '@type': ObjectProperty
  label: ingredient
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/quantity-ingredient-id-to-ingredient#inverse
    '@type': ObjectProperty
    label: quantity records
    namingBasis: concept-binding
  subjectConcept: concepts/ingredient-quantity
  objectConcept: concepts/ingredient
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/quantity-ingredient-id-to-ingredient
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/quantity-ingredient-id-to-ingredient#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
  violation: [required-source-key-is-null]
- '@type': LookupAssessment
  binding: mappings/quantity-ingredient-id-to-ingredient
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/quantity-ingredient-id-to-ingredient#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
claim:
- '@id': mappings/quantity-ingredient-id-to-ingredient#membership
  '@type': Claim
  statement: Quantity rows refer to Ingredient rows through Quantity.ingredient_id = Ingredient.ingredient_id.
  about: mappings/quantity-ingredient-id-to-ingredient
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#quantity]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship Quantity.ingredient_id → Ingredient.ingredient_id

Quantity rows refer to Ingredient rows through Quantity.ingredient_id = Ingredient.ingredient_id.

Predicate *ingredient* (`Quantity` → `Ingredient`), inverse *quantity records* (`Ingredient` → `Quantity`); named in the concept [ingredient](../concepts/ingredient.md). Measured: each `Quantity` row has at most one ingredient; 1103 of 3346 `Ingredient` keys have quantity records, 4.6 on average.

Meaning: for a `Quantity` row, the referenced `Ingredient` row is the ingredient used in the recipe quantity, as the concept [ingredient](../concepts/ingredient.md) (candidate) states for `Quantity.ingredient_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `Quantity` row refers to 0 or 1 `Ingredient` row; each `Ingredient` row is referred to by any number of `Quantity` rows.

## What the data shows

- `Quantity` has 5116 rows; 24 with NULL in `ingredient_id` match nothing.
- 5092 of the 5092 rows with a value match a row in `Ingredient`; none is unmatched.
- `ingredient_id` is unique in `Ingredient` (3346 rows, 3346 distinct values): the join returns at most one `Ingredient` row for each `Quantity` row.
- The rows of `Quantity` use 1103 of these 3346 values.

Measured on the full tables with the query template `kordp:join-coverage-mysql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): some referring rows have no key (NULL) (`required-source-key-is-null`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
