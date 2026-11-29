---
type: relationship
title: Team_Attributes.team_api_id → Team.team_api_id
description: Rows of Team_Attributes refer to rows of Team, the team whose attributes are recorded (API identifier); declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/european-football-2/
'@id': mappings/team-attributes-team-api-id-to-team
'@type': Relationship
isPartOf: ./
page: mappings/team-attributes-team-api-id-to-team.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/team-attributes
referencedTable: tables/team
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/team-attributes#col-team-api-id
  rightColumn: tables/team#col-team-api-id
profile:
  '@id': mappings/team-attributes-team-api-id-to-team#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-sqlite
  sourceRowCount: 1458
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 288
  matchedSourceRowCount: 1458
  matchedDistinctKeyCount: 288
  orphanRowCount: 0
  targetRowCount: 299
  targetDistinctKeyCount: 299
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/team-attributes-team-api-id-to-team#predicate
  '@type': ObjectProperty
  label: team by API id
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/team-attributes-team-api-id-to-team#inverse
    '@type': ObjectProperty
    label: attribute records by API id
    namingBasis: concept-binding
  subjectConcept: concepts/team-attribute-snapshot
  objectConcept: concepts/team
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/team-attributes-team-api-id-to-team
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/team-attributes-team-api-id-to-team#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/team-attributes-team-api-id-to-team
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/team-attributes-team-api-id-to-team#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/team-attributes-team-api-id-to-team#membership
  '@type': Claim
  statement: Team_Attributes rows refer to Team rows through Team_Attributes.team_api_id = Team.team_api_id.
  about: mappings/team-attributes-team-api-id-to-team
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#team-attributes]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship Team_Attributes.team_api_id → Team.team_api_id

Team_Attributes rows refer to Team rows through Team_Attributes.team_api_id = Team.team_api_id.

Predicate *team by API id* (`Team_Attributes` → `Team`), inverse *attribute records by API id* (`Team` → `Team_Attributes`); named in the concept [team](../concepts/team.md). Measured: each `Team_Attributes` row has exactly one team by API id; 288 of 299 `Team` keys have attribute records by API id, 5.1 on average.

Meaning: for a `Team_Attributes` row, the referenced `Team` row is the team whose attributes are recorded (API identifier), as the concept [team](../concepts/team.md) (candidate) states for `Team_Attributes.team_api_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `Team_Attributes` row refers to 0 or 1 `Team` row; each `Team` row is referred to by any number of `Team_Attributes` rows.

## What the data shows

- `Team_Attributes` has 1458 rows; all have a value in `team_api_id`.
- 1458 of the 1458 rows with a value match a row in `Team`; none is unmatched.
- `team_api_id` is unique in `Team` (299 rows, 299 distinct values): the join returns at most one `Team` row for each `Team_Attributes` row.
- The rows of `Team_Attributes` use 288 of these 299 values.

Measured on the full tables with the query template `kordp:join-coverage-sqlite` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
