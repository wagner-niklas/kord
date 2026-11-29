---
type: relationship
title: set_translations.setCode → sets.code
description: Rows of set_translations refer to rows of sets, the Set to which this translation applies; declared in the original SQLite schema of the database, not in this server's.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/card-games/
'@id': mappings/set-translations-setcode-to-sets
'@type': Relationship
isPartOf: ./
page: mappings/set-translations-setcode-to-sets.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/set-translations
referencedTable: tables/sets
candidateSource: original-schema
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/set-translations#col-setcode
  rightColumn: tables/sets#col-code
profile:
  '@id': mappings/set-translations-setcode-to-sets#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-mysql
  sourceRowCount: 1210
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 121
  matchedSourceRowCount: 1210
  matchedDistinctKeyCount: 121
  orphanRowCount: 0
  targetRowCount: 551
  targetDistinctKeyCount: 551
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/set-translations-setcode-to-sets#predicate
  '@type': ObjectProperty
  label: set
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/set-translations-setcode-to-sets#inverse
    '@type': ObjectProperty
    label: translations
    namingBasis: concept-binding
  subjectConcept: concepts/set-name-translation
  objectConcept: concepts/set
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/set-translations-setcode-to-sets
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/set-translations-setcode-to-sets#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/set-translations-setcode-to-sets
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/set-translations-setcode-to-sets#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/set-translations-setcode-to-sets#membership
  '@type': Claim
  statement: set_translations rows refer to sets rows through set_translations.setCode = sets.code.
  about: mappings/set-translations-setcode-to-sets
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/original-schema#set-translations]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship set_translations.setCode → sets.code

set_translations rows refer to sets rows through set_translations.setCode = sets.code.

Predicate *set* (`set_translations` → `sets`), inverse *translations* (`sets` → `set_translations`); named in the concept [set](../concepts/set.md). Measured: each `set_translations` row has exactly one set; 121 of 551 `sets` keys have translations, 10.0 on average.

Meaning: for a `set_translations` row, the referenced `sets` row is the Set to which this translation applies, as the concept [set](../concepts/set.md) (candidate) states for `set_translations.setCode`.

Status: accepted, documented, verbatim; declared in the original SQLite schema of the database, not in this server's (`original-schema`).

Declared cardinality: each `set_translations` row refers to 0 or 1 `sets` row; each `sets` row is referred to by any number of `set_translations` rows.

## What the data shows

- `set_translations` has 1210 rows; all have a value in `setCode`.
- 1210 of the 1210 rows with a value match a row in `sets`; none is unmatched.
- `code` is unique in `sets` (551 rows, 551 distinct values): the join returns at most one `sets` row for each `set_translations` row.
- The rows of `set_translations` use 121 of these 551 values.

Measured on the full tables with the query template `kordp:join-coverage-mysql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
