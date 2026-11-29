---
type: table
title: Team
description: MySQL table Team with 5 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/european-football-2/
'@id': tables/team
'@type': Table
isPartOf: ./
page: tables/team.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: mysql://european-football-2/Team
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/team#col-id
    '@type': Column
    name: id
    belongsToTable: tables/team
    sqlType: int
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: Team.id
    evidence: [references/database-schema#team]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 296
      nullCount: 0
      distinctCount: 296
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 1
      maxValue: 51606
    claim:
    - '@id': tables/team#col-id-description
      '@type': Claim
      statement: the unique id for teams
      about: tables/team#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#team-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/team#col-team-api-id
    '@type': Column
    name: team_api_id
    belongsToTable: tables/team
    sqlType: int
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Team.team_api_id
    evidence: [references/database-schema#team]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 296
      nullCount: 0
      distinctCount: 296
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 1601
      maxValue: 208931
    claim:
    - '@id': tables/team#col-team-api-id-description
      '@type': Claim
      statement: the id of the team api
      about: tables/team#col-team-api-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#team-team-api-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/team#col-team-fifa-api-id
    '@type': Column
    name: team_fifa_api_id
    belongsToTable: tables/team
    sqlType: int
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Team.team_fifa_api_id
    evidence: [references/database-schema#team]
    altLabel: team federation international football association api id
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 296
      nullCount: 11
      distinctCount: 285
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 1
      maxValue: 112513
    claim:
    - '@id': tables/team#col-team-fifa-api-id-description
      '@type': Claim
      statement: the id of the team fifa api
      about: tables/team#col-team-fifa-api-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#team-team-fifa-api-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/team#col-team-long-name
    '@type': Column
    name: team_long_name
    belongsToTable: tables/team
    sqlType: text
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: Team.team_long_name
    evidence: [references/database-schema#team]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 296
      nullCount: 0
      distinctCount: 296
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 1. FC Kaiserslautern
      maxValue: Śląsk Wrocław
    claim:
    - '@id': tables/team#col-team-long-name-description
      '@type': Claim
      statement: the team's long name
      about: tables/team#col-team-long-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#team-team-long-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/team#col-team-short-name
    '@type': Column
    name: team_short_name
    belongsToTable: tables/team
    sqlType: text
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: Team.team_short_name
    evidence: [references/database-schema#team]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 296
      nullCount: 0
      distinctCount: 256
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: AAR
      maxValue: ZWO
    claim:
    - '@id': tables/team#col-team-short-name-description
      '@type': Claim
      statement: the team's short name
      about: tables/team#col-team-short-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#team-team-short-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [id]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 296
alternateKey:
- '@id': tables/team#key-1
  '@type': Key
  label: Declared unique key team_api_id
  keyKind: alternate
  keyColumn: [tables/team#col-team-api-id]
  declared: true
  evidence: [references/database-schema#team]
- '@id': tables/team#key-2
  '@type': Key
  label: Declared unique key team_fifa_api_id
  keyKind: alternate
  keyColumn: [tables/team#col-team-fifa-api-id]
  declared: true
  evidence: [references/database-schema#team]
claim:
- '@id': tables/team#row-meaning
  '@type': Claim
  statement: A single row represents one football team, identified by its unique internal id and API ids, with its long and short names.
  about: tables/team
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#team, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/team#table-description
  '@type': Claim
  statement: The table contains a list of football teams, each with a unique internal id, an API id, a FIFA API id, and long and short names. The team_api_id is unique and the team_fifa_api_id is mostly present but can be missing for some teams.
  about: tables/team
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#team, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `Team`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one football team, identified by its unique internal id and API ids, with its long and short names.
- **table description** (candidate, hypothesized, model-proposal): The table contains a list of football teams, each with a unique internal id, an API id, a FIFA API id, and long and short names. The team_api_id is unique and the team_fifa_api_id is mostly present but can be missing for some teams.

Each row is one [team](../concepts/team.md) (candidate): A football team, identified by its API id and FIFA API id, with its long and short names. Named by `team_long_name`, `team_short_name`.

Rows: 296.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | int | PK | 0 | 296 | 1 | 51606 |  | the unique id for teams (accepted, documented, verbatim) |
| `team_api_id` | int |  | 0 | 296 | 1601 | 208931 |  | the id of the team api (accepted, documented, verbatim) |
| `team_fifa_api_id` | int |  | 11 | 285 | 1 | 112513 |  | the id of the team fifa api (accepted, documented, verbatim) |
| `team_long_name` | text |  | 0 | 296 | 1. FC Kaiserslautern | Śląsk Wrocław |  | the team's long name (accepted, documented, verbatim) <br> names concept [team](../concepts/team.md): long name of the team (candidate) |
| `team_short_name` | text |  | 0 | 256 | AAR | ZWO |  | the team's short name (accepted, documented, verbatim) <br> names concept [team](../concepts/team.md): short name of the team (candidate) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

Documented alternative names: `team_fifa_api_id`: team federation international football association api id

Declared unique keys: team_api_id; team_fifa_api_id

## Relationships

- [Match.away_team_api_id → Team.team_api_id](../mappings/match-away-team-api-id-to-team.md) (accepted, original-schema): *away team* (inverse *away matches*), the `Team` row is the away team of the match ([team](../concepts/team.md))
- [Match.home_team_api_id → Team.team_api_id](../mappings/match-home-team-api-id-to-team.md) (accepted, original-schema): *home team* (inverse *home matches*), the `Team` row is the home team of the match ([team](../concepts/team.md))
- [Team_Attributes.team_api_id → Team.team_api_id](../mappings/team-attributes-team-api-id-to-team.md) (accepted, declared): *team (API id)* (inverse *attribute snapshots*), the `Team` row is the team whose attributes are recorded (API id) ([team](../concepts/team.md))
- [Team_Attributes.team_fifa_api_id → Team.team_fifa_api_id](../mappings/team-attributes-team-fifa-api-id-to-team.md) (accepted, declared): *team (FIFA API id)* (inverse *attribute snapshots*), the `Team` row is the team whose attributes are recorded (FIFA API id) ([team](../concepts/team.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`Match`](../tables/match.md) to [`Country`](../tables/country.md), [`League`](../tables/league.md), [`Player`](../tables/player.md); `Match` rows per `Team` row that has any (`Match.away_team_api_id`: 86.9 on average; `Match.home_team_api_id`: 86.9 on average).
