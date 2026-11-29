---
type: relationship
title: quantity.recipe_id → recipe.recipe_id
description: Rows of quantity refer to rows of recipe, the recipe in which the ingredient quantity is used; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cookbook/
'@id': mappings/quantity-recipe-id-to-recipe
'@type': Relationship
isPartOf: ./
page: mappings/quantity-recipe-id-to-recipe.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/quantity
referencedTable: tables/recipe
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/quantity#col-recipe-id
  rightColumn: tables/recipe#col-recipe-id
profile:
  '@id': mappings/quantity-recipe-id-to-recipe#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 5116
  nullKeyRowCount: 24
  sourceDistinctKeyCount: 843
  matchedSourceRowCount: 5092
  matchedDistinctKeyCount: 843
  orphanRowCount: 0
  targetRowCount: 1031
  targetDistinctKeyCount: 1031
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/quantity-recipe-id-to-recipe#predicate
  '@type': ObjectProperty
  label: recipe
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/quantity-recipe-id-to-recipe#inverse
    '@type': ObjectProperty
    label: quantity records
    namingBasis: concept-binding
  subjectConcept: concepts/ingredient-quantity
  objectConcept: concepts/recipe
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/quantity-recipe-id-to-recipe
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/quantity-recipe-id-to-recipe#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
  violation: [required-source-key-is-null]
- '@type': LookupAssessment
  binding: mappings/quantity-recipe-id-to-recipe
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/quantity-recipe-id-to-recipe#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
claim:
- '@id': mappings/quantity-recipe-id-to-recipe#membership
  '@type': Claim
  statement: quantity rows refer to recipe rows through quantity.recipe_id = recipe.recipe_id.
  about: mappings/quantity-recipe-id-to-recipe
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#quantity]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship quantity.recipe_id → recipe.recipe_id

quantity rows refer to recipe rows through quantity.recipe_id = recipe.recipe_id.

Predicate *recipe* (`quantity` → `recipe`), inverse *quantity records* (`recipe` → `quantity`); named in the concept [recipe](../concepts/recipe.md). Measured: each `quantity` row has at most one recipe; 843 of 1031 `recipe` keys have quantity records, 6.0 on average.

Meaning: for a `quantity` row, the referenced `recipe` row is the recipe in which the ingredient quantity is used, as the concept [recipe](../concepts/recipe.md) (candidate) states for `quantity.recipe_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `quantity` row refers to 0 or 1 `recipe` row; each `recipe` row is referred to by any number of `quantity` rows.

## What the data shows

- `quantity` has 5116 rows; 24 with NULL in `recipe_id` match nothing.
- 5092 of the 5092 rows with a value match a row in `recipe`; none is unmatched.
- `recipe_id` is unique in `recipe` (1031 rows, 1031 distinct values): the join returns at most one `recipe` row for each `quantity` row.
- The rows of `quantity` use 843 of these 1031 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): some referring rows have no key (NULL) (`required-source-key-is-null`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
