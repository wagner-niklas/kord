---
type: relationship
title: team_attributes.team_api_id → team.team_api_id
description: Rows of team_attributes refer to rows of team, the team whose attributes are recorded (API id); declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/european-football-2/
'@id': mappings/team-attributes-team-api-id-to-team
'@type': Relationship
isPartOf: ./
page: mappings/team-attributes-team-api-id-to-team.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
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
  profileTemplate: kordp:join-coverage-postgresql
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
  label: team (API id)
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/team-attributes-team-api-id-to-team#inverse
    '@type': ObjectProperty
    label: attribute snapshots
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
  statement: team_attributes rows refer to team rows through team_attributes.team_api_id = team.team_api_id.
  about: mappings/team-attributes-team-api-id-to-team
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#team-attributes]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship team_attributes.team_api_id → team.team_api_id

team_attributes rows refer to team rows through team_attributes.team_api_id = team.team_api_id.

Predicate *team (API id)* (`team_attributes` → `team`), inverse *attribute snapshots* (`team` → `team_attributes`); named in the concept [team](../concepts/team.md). Measured: each `team_attributes` row has exactly one team (API id); 288 of 299 `team` keys have attribute snapshots, 5.1 on average.

Meaning: for a `team_attributes` row, the referenced `team` row is the team whose attributes are recorded (API id), as the concept [team](../concepts/team.md) (candidate) states for `team_attributes.team_api_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `team_attributes` row refers to 0 or 1 `team` row; each `team` row is referred to by any number of `team_attributes` rows.

## What the data shows

- `team_attributes` has 1458 rows; all have a value in `team_api_id`.
- 1458 of the 1458 rows with a value match a row in `team`; none is unmatched.
- `team_api_id` is unique in `team` (299 rows, 299 distinct values): the join returns at most one `team` row for each `team_attributes` row.
- The rows of `team_attributes` use 288 of these 299 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
