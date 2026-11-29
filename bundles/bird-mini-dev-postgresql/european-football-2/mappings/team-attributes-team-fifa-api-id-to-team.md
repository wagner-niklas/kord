---
type: relationship
title: team_attributes.team_fifa_api_id → team.team_fifa_api_id
description: Rows of team_attributes refer to rows of team, the team whose attributes are recorded (FIFA API id); declared in the original SQLite schema of the database, not in this server's.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/european-football-2/
'@id': mappings/team-attributes-team-fifa-api-id-to-team
'@type': Relationship
isPartOf: ./
page: mappings/team-attributes-team-fifa-api-id-to-team.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/team-attributes
referencedTable: tables/team
candidateSource: original-schema
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/team-attributes#col-team-fifa-api-id
  rightColumn: tables/team#col-team-fifa-api-id
profile:
  '@id': mappings/team-attributes-team-fifa-api-id-to-team#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 1458
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 285
  matchedSourceRowCount: 1458
  matchedDistinctKeyCount: 285
  orphanRowCount: 0
  targetRowCount: 299
  targetDistinctKeyCount: 285
  targetNullKeyRowCount: 11
  counterexample: ['Example (duplicate): 301.']
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximumState: unbounded
predicate:
  '@id': mappings/team-attributes-team-fifa-api-id-to-team#predicate
  '@type': ObjectProperty
  label: team (FIFA API id)
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/team-attributes-team-fifa-api-id-to-team#inverse
    '@type': ObjectProperty
    label: attribute snapshots
    namingBasis: concept-binding
  subjectConcept: concepts/team-attribute-snapshot
  objectConcept: concepts/team
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/team-attributes-team-fifa-api-id-to-team
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/team-attributes-team-fifa-api-id-to-team#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [target-null-keys]
  violation: [required-target-key-is-null, repeated-nonnull-target-values]
- '@type': LookupAssessment
  binding: mappings/team-attributes-team-fifa-api-id-to-team
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/team-attributes-team-fifa-api-id-to-team#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [target-null-keys]
  violation: [repeated-nonnull-target-values]
claim:
- '@id': mappings/team-attributes-team-fifa-api-id-to-team#membership
  '@type': Claim
  statement: team_attributes rows refer to team rows through team_attributes.team_fifa_api_id = team.team_fifa_api_id.
  about: mappings/team-attributes-team-fifa-api-id-to-team
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/original-schema#team-attributes]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship team_attributes.team_fifa_api_id → team.team_fifa_api_id

team_attributes rows refer to team rows through team_attributes.team_fifa_api_id = team.team_fifa_api_id.

Predicate *team (FIFA API id)* (`team_attributes` → `team`), inverse *attribute snapshots* (`team` → `team_attributes`); named in the concept [team](../concepts/team.md). Measured: each `team_attributes` row has at least one team (FIFA API id) (the key is not unique in `team`, so the join can multiply rows); 285 of 285 `team` keys have attribute snapshots, 5.1 on average.

Meaning: for a `team_attributes` row, the referenced `team` row is the team whose attributes are recorded (FIFA API id), as the concept [team](../concepts/team.md) (candidate) states for `team_attributes.team_fifa_api_id`.

Status: accepted, documented, verbatim; declared in the original SQLite schema of the database, not in this server's (`original-schema`).

Declared cardinality: each `team_attributes` row refers to any number of `team` rows; each `team` row is referred to by any number of `team_attributes` rows.

## What the data shows

- `team_attributes` has 1458 rows; all have a value in `team_fifa_api_id`.
- 1458 of the 1458 rows with a value match a row in `team`; none is unmatched.
- `team_fifa_api_id` is not unique in `team` (299 rows, 285 distinct values, 11 NULL): one `team_attributes` row can match several rows, so the join can multiply rows.
- The rows of `team_attributes` use 285 of these 285 values.

Example (duplicate): `301`.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): some referenced rows have no key (NULL) (`required-target-key-is-null`); the key is not unique in the referenced table, so a row can match several rows (`repeated-nonnull-target-values`).
- Fails the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (incompatible): the key is not unique in the referenced table, so a row can match several rows (`repeated-nonnull-target-values`).
