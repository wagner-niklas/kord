---
type: relationship
title: superhero.hair_colour_id → colour.id
description: Rows of superhero refer to rows of colour, the hair colour of the superhero; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/superhero/
'@id': mappings/superhero-hair-colour-id-to-colour
'@type': Relationship
isPartOf: ./
page: mappings/superhero-hair-colour-id-to-colour.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/superhero
referencedTable: tables/colour
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/superhero#col-hair-colour-id
  rightColumn: tables/colour#col-id
profile:
  '@id': mappings/superhero-hair-colour-id-to-colour#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 750
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 26
  matchedSourceRowCount: 750
  matchedDistinctKeyCount: 26
  orphanRowCount: 0
  targetRowCount: 35
  targetDistinctKeyCount: 35
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/superhero-hair-colour-id-to-colour#predicate
  '@type': ObjectProperty
  label: hair colour
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/superhero-hair-colour-id-to-colour#inverse
    '@type': ObjectProperty
    label: superheroes with this hair colour
    namingBasis: concept-binding
  subjectConcept: concepts/superhero
  objectConcept: concepts/colour
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/superhero-hair-colour-id-to-colour
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/superhero-hair-colour-id-to-colour#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/superhero-hair-colour-id-to-colour
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/superhero-hair-colour-id-to-colour#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/superhero-hair-colour-id-to-colour#membership
  '@type': Claim
  statement: superhero rows refer to colour rows through superhero.hair_colour_id = colour.id.
  about: mappings/superhero-hair-colour-id-to-colour
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#superhero]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship superhero.hair_colour_id → colour.id

superhero rows refer to colour rows through superhero.hair_colour_id = colour.id.

Predicate *hair colour* (`superhero` → `colour`), inverse *superheroes with this hair colour* (`colour` → `superhero`); named in the concept [colour](../concepts/colour.md). Measured: each `superhero` row has exactly one hair colour; 26 of 35 `colour` keys have superheroes with this hair colour, 28.8 on average.

Meaning: for a `superhero` row, the referenced `colour` row is the hair colour of the superhero, as the concept [colour](../concepts/colour.md) (candidate) states for `superhero.hair_colour_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `superhero` row refers to 0 or 1 `colour` row; each `colour` row is referred to by any number of `superhero` rows.

## What the data shows

- `superhero` has 750 rows; all have a value in `hair_colour_id`.
- 750 of the 750 rows with a value match a row in `colour`; none is unmatched.
- `id` is unique in `colour` (35 rows, 35 distinct values): the join returns at most one `colour` row for each `superhero` row.
- The rows of `superhero` use 26 of these 35 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
