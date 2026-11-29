---
type: table
title: player
description: PostgreSQL table player with 7 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/european-football-2/
'@id': tables/player
'@type': Table
isPartOf: ./
page: tables/player.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://european-football-2/player
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/player#col-id
    '@type': Column
    name: id
    belongsToTable: tables/player
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: player.id
    evidence: [references/database-schema#player]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 11060
      nullCount: 0
      distinctCount: 11060
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 11075
    claim:
    - '@id': tables/player#col-id-description
      '@type': Claim
      statement: the unique id for players
      about: tables/player#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/player#col-player-api-id
    '@type': Column
    name: player_api_id
    belongsToTable: tables/player
    sqlType: bigint
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: player.player_api_id
    evidence: [references/database-schema#player]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 11060
      nullCount: 0
      distinctCount: 11060
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2625
      maxValue: 750584
    claim:
    - '@id': tables/player#col-player-api-id-description
      '@type': Claim
      statement: the id of the player api
      about: tables/player#col-player-api-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-player-api-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/player#col-player-name
    '@type': Column
    name: player_name
    belongsToTable: tables/player
    sqlType: text
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: player.player_name
    evidence: [references/database-schema#player]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 11060
      nullCount: 0
      distinctCount: 10848
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Aaron Appindangoye
      maxValue: Zvjezdan Misimovic
    claim:
    - '@id': tables/player#col-player-name-description
      '@type': Claim
      statement: The player's name, as recorded in the data source.
      about: tables/player#col-player-name
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/player#col-player-fifa-api-id
    '@type': Column
    name: player_fifa_api_id
    belongsToTable: tables/player
    sqlType: bigint
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: player.player_fifa_api_id
    evidence: [references/database-schema#player]
    altLabel: player federation international football association api id
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 11060
      nullCount: 0
      distinctCount: 11060
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2
      maxValue: 234141
    claim:
    - '@id': tables/player#col-player-fifa-api-id-description
      '@type': Claim
      statement: the id of the player fifa api
      about: tables/player#col-player-fifa-api-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-player-fifa-api-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/player#col-birthday
    '@type': Column
    name: birthday
    belongsToTable: tables/player
    sqlType: text
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: player.birthday
    evidence: [references/database-schema#player]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 11060
      nullCount: 0
      distinctCount: 5762
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '1967-01-23 00:00:00'
      maxValue: '1999-04-24 00:00:00'
      description: Stored as text in the date format YYYY-MM-DD hh:mm[:ss]; in the first 1000 non-NULL values.
    claim:
    - '@id': tables/player#col-birthday-description
      '@type': Claim
      statement: the player's birthday
      about: tables/player#col-birthday
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-birthday]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player#col-birthday-scale
      '@type': Claim
      statement: 'Scale: Player A is older than player B means that A''s birthday is earlier than B''s'
      about: tables/player#col-birthday
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-birthday]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: Player A is older than player B means that A's birthday is earlier than B's
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/player#col-height
    '@type': Column
    name: height
    belongsToTable: tables/player
    sqlType: bigint
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: player.height
    evidence: [references/database-schema#player]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 11060
      nullCount: 0
      distinctCount: 20
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 157
      maxValue: 208
      frequentValue:
      - {'@type': ValueCount, storedValue: 182, valueRowCount: 1954}
      - {'@type': ValueCount, storedValue: 177, valueRowCount: 1489}
      - {'@type': ValueCount, storedValue: 180, valueRowCount: 1388}
      - {'@type': ValueCount, storedValue: 187, valueRowCount: 1305}
      - {'@type': ValueCount, storedValue: 185, valueRowCount: 1278}
      - {'@type': ValueCount, storedValue: 175, valueRowCount: 1188}
      - {'@type': ValueCount, storedValue: 190, valueRowCount: 652}
      - {'@type': ValueCount, storedValue: 172, valueRowCount: 530}
      - {'@type': ValueCount, storedValue: 193, valueRowCount: 470}
      - {'@type': ValueCount, storedValue: 170, valueRowCount: 403}
      frequentValuesComplete: false
    claim:
    - '@id': tables/player#col-height-description
      '@type': Claim
      statement: the player's height
      about: tables/player#col-height
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-height]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player#col-height-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Height is a physical attribute of a player; summing heights across players has no meaningful interpretation.'
      about: tables/player#col-height
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/player#col-height-unit
      '@type': Claim
      statement: 'Unit: centimetres'
      about: tables/player#col-height
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown, rationale: 'Not documented: proposed from the column name and the stored values from 157 to 208 (The column name ''height'' and the range 157-208 match typical adult human height in centimetres).'}
  - '@id': tables/player#col-weight
    '@type': Column
    name: weight
    belongsToTable: tables/player
    sqlType: bigint
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: player.weight
    evidence: [references/database-schema#player]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 11060
      nullCount: 0
      distinctCount: 50
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 117
      maxValue: 243
      frequentValue:
      - {'@type': ValueCount, storedValue: 165, valueRowCount: 811}
      - {'@type': ValueCount, storedValue: 176, valueRowCount: 697}
      - {'@type': ValueCount, storedValue: 154, valueRowCount: 660}
      - {'@type': ValueCount, storedValue: 172, valueRowCount: 656}
      - {'@type': ValueCount, storedValue: 168, valueRowCount: 600}
      - {'@type': ValueCount, storedValue: 159, valueRowCount: 595}
      - {'@type': ValueCount, storedValue: 163, valueRowCount: 577}
      - {'@type': ValueCount, storedValue: 161, valueRowCount: 565}
      - {'@type': ValueCount, storedValue: 170, valueRowCount: 551}
      - {'@type': ValueCount, storedValue: 174, valueRowCount: 488}
      frequentValuesComplete: false
    claim:
    - '@id': tables/player#col-weight-description
      '@type': Claim
      statement: the player's weight
      about: tables/player#col-weight
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-weight]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player#col-weight-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Weight is a physical attribute of a player; summing weights across players has no meaningful interpretation.'
      about: tables/player#col-weight
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/player#col-weight-unit
      '@type': Claim
      statement: 'Unit: pounds'
      about: tables/player#col-weight
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown, rationale: 'Not documented: proposed from the column name and the stored values from 117 to 243 (The column name ''weight'' and the range 117-243 match typical adult human weight in pounds).'}
  primaryKey: [id]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 11060
alternateKey:
- '@id': tables/player#key-1
  '@type': Key
  label: Declared unique key player_fifa_api_id
  keyKind: alternate
  keyColumn: [tables/player#col-player-fifa-api-id]
  declared: true
  evidence: [references/database-schema#player]
- '@id': tables/player#key-2
  '@type': Key
  label: Declared unique key player_api_id
  keyKind: alternate
  keyColumn: [tables/player#col-player-api-id]
  declared: true
  evidence: [references/database-schema#player]
claim:
- '@id': tables/player#row-meaning
  '@type': Claim
  statement: Each row represents a single football player, identified by a unique internal id and API ids, with personal attributes such as name, birthday, height, and weight.
  about: tables/player
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#player, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/player#table-description
  '@type': Claim
  statement: The Player table stores information about individual football players, including their names, birthdays, and physical measurements. It provides unique identifiers for each player from both the player API and the FIFA API, enabling linkage to other data sources.
  about: tables/player
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#player, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/player#gap-4
  '@type': KnowledgeGap
  label: Unit of player height
  description: Which unit does `player.height` use?
  scope: scopes/snapshot-v1
  about: [tables/player#col-height]
---

# Table `player`

- **row meaning** (candidate, hypothesized, model-proposal): Each row represents a single football player, identified by a unique internal id and API ids, with personal attributes such as name, birthday, height, and weight.
- **table description** (candidate, hypothesized, model-proposal): The Player table stores information about individual football players, including their names, birthdays, and physical measurements. It provides unique identifiers for each player from both the player API and the FIFA API, enabling linkage to other data sources.

Each row is one [player](../concepts/player.md) (candidate): A football player, identified by its API id and FIFA API id, with personal attributes such as name, birthday, height, and weight. Named by `player_name`.

Rows: 11060.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | bigint | PK | 0 | 11060 | 1 | 11075 |  | the unique id for players (accepted, documented, verbatim) |
| `player_api_id` | bigint |  | 0 | 11060 | 2625 | 750584 |  | the id of the player api (accepted, documented, verbatim) |
| `player_name` | text |  | 0 | 10848 | Aaron Appindangoye | Zvjezdan Misimovic |  | The player's name, as recorded in the data source. (candidate, hypothesized, model-proposal) <br> names concept [player](../concepts/player.md): name of the player (candidate) |
| `player_fifa_api_id` | bigint |  | 0 | 11060 | 2 | 234141 |  | the id of the player fifa api (accepted, documented, verbatim) |
| `birthday` | text |  | 0 | 5762 | 1967-01-23 00:00:00 | 1999-04-24 00:00:00 |  | the player's birthday (accepted, documented, verbatim) <br> Scale: Player A is older than player B means that A's birthday is earlier than B's (candidate, documented, model-extraction, data check not-possible) Quote: “Player A is older than player B means that A's birthday is earlier than B's” |
| `height` | bigint |  | 0 | 20 | 157 | 208 | 10 most frequent of 20 values, 96% of the non-NULL rows: `182` (1954), `177` (1489), `180` (1388), `187` (1305), `185` (1278), `175` (1188), `190` (652), `172` (530), `193` (470), `170` (403) | the player's height (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Height is a physical attribute of a player; summing heights across players has no meaningful interpretation. (candidate, hypothesized, model-proposal, data check not-possible) <br> Unit: centimetres (candidate, hypothesized, model-proposal) Note: Not documented: proposed from the column name and the stored values from 157 to 208 (The column name 'height' and the range 157-208 match typical adult human height in centimetres). |
| `weight` | bigint |  | 0 | 50 | 117 | 243 | 10 most frequent of 50 values, 56% of the non-NULL rows: `165` (811), `176` (697), `154` (660), `172` (656), `168` (600), `159` (595), `163` (577), `161` (565), `170` (551), `174` (488) | the player's weight (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Weight is a physical attribute of a player; summing weights across players has no meaningful interpretation. (candidate, hypothesized, model-proposal, data check not-possible) <br> Unit: pounds (candidate, hypothesized, model-proposal) Note: Not documented: proposed from the column name and the stored values from 117 to 243 (The column name 'weight' and the range 117-243 match typical adult human weight in pounds). |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `birthday`: Stored as text in the date format YYYY-MM-DD hh:mm[:ss]; in the first 1000 non-NULL values.

Documented alternative names: `player_fifa_api_id`: player federation international football association api id

Declared unique keys: player_fifa_api_id; player_api_id

Keys from the original SQLite schema of the database, not declared by this server; the server's data hold them at this snapshot (no duplicate, and no NULL in a primary key): unique key `player_api_id` ([original schema](../references/original-schema.md)).

## Relationships

- [match.away_player_1 → player.player_api_id](../mappings/match-away-player-1-to-player.md) (accepted, declared): *away player 1* (inverse *away matches as player 1*), the `player` row is the first away player in the starting lineup ([player](../concepts/player.md))
- [match.away_player_10 → player.player_api_id](../mappings/match-away-player-10-to-player.md) (accepted, declared): *away player 10* (inverse *away matches as player 10*), the `player` row is the tenth away player in the starting lineup ([player](../concepts/player.md))
- [match.away_player_11 → player.player_api_id](../mappings/match-away-player-11-to-player.md) (accepted, declared): *away player 11* (inverse *away matches as player 11*), the `player` row is the eleventh away player in the starting lineup ([player](../concepts/player.md))
- [match.away_player_2 → player.player_api_id](../mappings/match-away-player-2-to-player.md) (accepted, declared): *away player 2* (inverse *away matches as player 2*), the `player` row is the second away player in the starting lineup ([player](../concepts/player.md))
- [match.away_player_3 → player.player_api_id](../mappings/match-away-player-3-to-player.md) (accepted, declared): *away player 3* (inverse *away matches as player 3*), the `player` row is the third away player in the starting lineup ([player](../concepts/player.md))
- [match.away_player_4 → player.player_api_id](../mappings/match-away-player-4-to-player.md) (accepted, declared): *away player 4* (inverse *away matches as player 4*), the `player` row is the fourth away player in the starting lineup ([player](../concepts/player.md))
- [match.away_player_5 → player.player_api_id](../mappings/match-away-player-5-to-player.md) (accepted, declared): *away player 5* (inverse *away matches as player 5*), the `player` row is the fifth away player in the starting lineup ([player](../concepts/player.md))
- [match.away_player_6 → player.player_api_id](../mappings/match-away-player-6-to-player.md) (accepted, declared): *away player 6* (inverse *away matches as player 6*), the `player` row is the sixth away player in the starting lineup ([player](../concepts/player.md))
- [match.away_player_7 → player.player_api_id](../mappings/match-away-player-7-to-player.md) (accepted, declared): *away player 7* (inverse *away matches as player 7*), the `player` row is the seventh away player in the starting lineup ([player](../concepts/player.md))
- [match.away_player_8 → player.player_api_id](../mappings/match-away-player-8-to-player.md) (accepted, declared): *away player 8* (inverse *away matches as player 8*), the `player` row is the eighth away player in the starting lineup ([player](../concepts/player.md))
- [match.away_player_9 → player.player_api_id](../mappings/match-away-player-9-to-player.md) (accepted, declared): *away player 9* (inverse *away matches as player 9*), the `player` row is the ninth away player in the starting lineup ([player](../concepts/player.md))
- [match.home_player_1 → player.player_api_id](../mappings/match-home-player-1-to-player.md) (accepted, declared): *home player 1* (inverse *home matches as player 1*), the `player` row is the first home player in the starting lineup ([player](../concepts/player.md))
- [match.home_player_10 → player.player_api_id](../mappings/match-home-player-10-to-player.md) (accepted, declared): *home player 10* (inverse *home matches as player 10*), the `player` row is the tenth home player in the starting lineup ([player](../concepts/player.md))
- [match.home_player_11 → player.player_api_id](../mappings/match-home-player-11-to-player.md) (accepted, declared): *home player 11* (inverse *home matches as player 11*), the `player` row is the eleventh home player in the starting lineup ([player](../concepts/player.md))
- [match.home_player_2 → player.player_api_id](../mappings/match-home-player-2-to-player.md) (accepted, declared): *home player 2* (inverse *home matches as player 2*), the `player` row is the second home player in the starting lineup ([player](../concepts/player.md))
- [match.home_player_3 → player.player_api_id](../mappings/match-home-player-3-to-player.md) (accepted, declared): *home player 3* (inverse *home matches as player 3*), the `player` row is the third home player in the starting lineup ([player](../concepts/player.md))
- [match.home_player_4 → player.player_api_id](../mappings/match-home-player-4-to-player.md) (accepted, declared): *home player 4* (inverse *home matches as player 4*), the `player` row is the fourth home player in the starting lineup ([player](../concepts/player.md))
- [match.home_player_5 → player.player_api_id](../mappings/match-home-player-5-to-player.md) (accepted, declared): *home player 5* (inverse *home matches as player 5*), the `player` row is the fifth home player in the starting lineup ([player](../concepts/player.md))
- [match.home_player_6 → player.player_api_id](../mappings/match-home-player-6-to-player.md) (accepted, declared): *home player 6* (inverse *home matches as player 6*), the `player` row is the sixth home player in the starting lineup ([player](../concepts/player.md))
- [match.home_player_7 → player.player_api_id](../mappings/match-home-player-7-to-player.md) (accepted, declared): *home player 7* (inverse *home matches as player 7*), the `player` row is the seventh home player in the starting lineup ([player](../concepts/player.md))
- [match.home_player_8 → player.player_api_id](../mappings/match-home-player-8-to-player.md) (accepted, declared): *home player 8* (inverse *home matches as player 8*), the `player` row is the eighth home player in the starting lineup ([player](../concepts/player.md))
- [match.home_player_9 → player.player_api_id](../mappings/match-home-player-9-to-player.md) (accepted, declared): *home player 9* (inverse *home matches as player 9*), the `player` row is the ninth home player in the starting lineup ([player](../concepts/player.md))
- [player_attributes.player_api_id → player.player_api_id](../mappings/player-attributes-player-api-id-to-player.md) (accepted, declared): *player (API id)* (inverse *attribute snapshots*), the `player` row is the player whose attributes are recorded (API id) ([player](../concepts/player.md))
- [player_attributes.player_fifa_api_id → player.player_fifa_api_id](../mappings/player-attributes-player-fifa-api-id-to-player.md) (accepted, original-schema): *player (FIFA API id)* (inverse *attribute snapshots*), the `player` row is the player whose attributes are recorded (FIFA API id) ([player](../concepts/player.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`match`](../tables/match.md) to [`country`](../tables/country.md), [`league`](../tables/league.md), [`team`](../tables/team.md); `match` rows per `player` row that has any (`match.away_player_1`: 26.7 on average; `match.away_player_10`: 6.3 on average; `match.away_player_11`: 8.0 on average; `match.away_player_2`: 9.9 on average; `match.away_player_3`: 10.0 on average; `match.away_player_4`: 9.3 on average; `match.away_player_5`: 8.5 on average; `match.away_player_6`: 6.3 on average; `match.away_player_7`: 6.8 on average; `match.away_player_8`: 5.8 on average; `match.away_player_9`: 5.7 on average; `match.home_player_1`: 27.3 on average; `match.home_player_10`: 6.7 on average; `match.home_player_11`: 8.5 on average; `match.home_player_2`: 10.2 on average; `match.home_player_3`: 10.4 on average; `match.home_player_4`: 9.5 on average; `match.home_player_5`: 8.9 on average; `match.home_player_6`: 6.5 on average; `match.home_player_7`: 7.2 on average; `match.home_player_8`: 6.1 on average; `match.home_player_9`: 6.0 on average).

## Open questions

Raised by the builder model; the documentation does not answer them.

- Which unit does `player.height` use? Affects: player.height.
