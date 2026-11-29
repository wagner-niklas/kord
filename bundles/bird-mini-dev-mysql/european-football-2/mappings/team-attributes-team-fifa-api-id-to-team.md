---
type: relationship
title: Team_Attributes.team_fifa_api_id → Team.team_fifa_api_id
description: Rows of Team_Attributes refer to rows of Team, the team whose attributes are recorded (FIFA API id); declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/european-football-2/
'@id': mappings/team-attributes-team-fifa-api-id-to-team
'@type': Relationship
isPartOf: ./
page: mappings/team-attributes-team-fifa-api-id-to-team.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/team-attributes
referencedTable: tables/team
candidateSource: declared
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
  profileTemplate: kordp:join-coverage-mysql
  sourceRowCount: 1451
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 285
  matchedSourceRowCount: 1451
  matchedDistinctKeyCount: 285
  orphanRowCount: 0
  targetRowCount: 296
  targetDistinctKeyCount: 285
  targetNullKeyRowCount: 11
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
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
  violation: [required-target-key-is-null]
- '@type': LookupAssessment
  binding: mappings/team-attributes-team-fifa-api-id-to-team
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/team-attributes-team-fifa-api-id-to-team#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [target-null-keys]
claim:
- '@id': mappings/team-attributes-team-fifa-api-id-to-team#membership
  '@type': Claim
  statement: Team_Attributes rows refer to Team rows through Team_Attributes.team_fifa_api_id = Team.team_fifa_api_id.
  about: mappings/team-attributes-team-fifa-api-id-to-team
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#team-attributes]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship Team_Attributes.team_fifa_api_id → Team.team_fifa_api_id

Team_Attributes rows refer to Team rows through Team_Attributes.team_fifa_api_id = Team.team_fifa_api_id.

Predicate *team (FIFA API id)* (`Team_Attributes` → `Team`), inverse *attribute snapshots* (`Team` → `Team_Attributes`); named in the concept [team](../concepts/team.md). Measured: each `Team_Attributes` row has exactly one team (FIFA API id); 285 of 285 `Team` keys have attribute snapshots, 5.1 on average.

Meaning: for a `Team_Attributes` row, the referenced `Team` row is the team whose attributes are recorded (FIFA API id), as the concept [team](../concepts/team.md) (candidate) states for `Team_Attributes.team_fifa_api_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `Team_Attributes` row refers to 0 or 1 `Team` row; each `Team` row is referred to by any number of `Team_Attributes` rows.

## What the data shows

- `Team_Attributes` has 1451 rows; all have a value in `team_fifa_api_id`.
- 1451 of the 1451 rows with a value match a row in `Team`; none is unmatched.
- `team_fifa_api_id` is unique in `Team` (296 rows, 285 distinct values, 11 NULL): the join returns at most one `Team` row for each `Team_Attributes` row.
- The rows of `Team_Attributes` use 285 of these 285 values.

Measured on the full tables with the query template `kordp:join-coverage-mysql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): some referenced rows have no key (NULL) (`required-target-key-is-null`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
