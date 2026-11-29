---
type: relationship
title: nutrition.recipe_id → recipe.recipe_id
description: Rows of nutrition refer to rows of recipe, the recipe whose nutritional content is recorded; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cookbook/
'@id': mappings/nutrition-recipe-id-to-recipe
'@type': Relationship
isPartOf: ./
page: mappings/nutrition-recipe-id-to-recipe.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/nutrition
referencedTable: tables/recipe
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/nutrition#col-recipe-id
  rightColumn: tables/recipe#col-recipe-id
profile:
  '@id': mappings/nutrition-recipe-id-to-recipe#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 878
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 878
  matchedSourceRowCount: 878
  matchedDistinctKeyCount: 878
  orphanRowCount: 0
  targetRowCount: 1031
  targetDistinctKeyCount: 1031
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 1
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/nutrition-recipe-id-to-recipe#predicate
  '@type': ObjectProperty
  label: recipe
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/nutrition-recipe-id-to-recipe#inverse
    '@type': ObjectProperty
    label: nutrition records
    namingBasis: concept-binding
  subjectConcept: concepts/nutrition-facts
  objectConcept: concepts/recipe
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/nutrition-recipe-id-to-recipe
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/nutrition-recipe-id-to-recipe#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/nutrition-recipe-id-to-recipe
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/nutrition-recipe-id-to-recipe#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/nutrition-recipe-id-to-recipe#membership
  '@type': Claim
  statement: nutrition rows refer to recipe rows through nutrition.recipe_id = recipe.recipe_id.
  about: mappings/nutrition-recipe-id-to-recipe
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#nutrition]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship nutrition.recipe_id → recipe.recipe_id

nutrition rows refer to recipe rows through nutrition.recipe_id = recipe.recipe_id.

Predicate *recipe* (`nutrition` → `recipe`), inverse *nutrition records* (`recipe` → `nutrition`); named in the concept [recipe](../concepts/recipe.md). Measured: each `nutrition` row has exactly one recipe; 878 of 1031 `recipe` keys have nutrition records, 1.0 on average.

Meaning: for a `nutrition` row, the referenced `recipe` row is the recipe whose nutritional content is recorded, as the concept [recipe](../concepts/recipe.md) (candidate) states for `nutrition.recipe_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `nutrition` row refers to exactly 1 `recipe` row; each `recipe` row is referred to by any number of `nutrition` rows.

## What the data shows

- `nutrition` has 878 rows; all have a value in `recipe_id`.
- 878 of the 878 rows with a value match a row in `recipe`; none is unmatched.
- `recipe_id` is unique in `recipe` (1031 rows, 1031 distinct values): the join returns at most one `recipe` row for each `nutrition` row.
- The rows of `nutrition` use 878 of these 1031 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
