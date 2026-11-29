---
type: reference
title: Declared PostgreSQL schema
description: The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/european-football-2/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#country
  '@type': Passage
  locator: information_schema.columns#country
  text: "CREATE TABLE \"country\" (\n    \"id\" bigint NOT NULL DEFAULT nextval('country_id_seq'::regclass),\n    \"name\" text,\n    PRIMARY KEY (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: c9c17c04513bcc309687fdf6c0365dce25089ac98481ce6fdee306193fc3edc4
  passageSha256: 082a434472b322c1920736281795d86e9e3096f09fd53f3b3c4172e46923772d
  label: 'Declared PostgreSQL schema: country'
- '@id': references/database-schema#league
  '@type': Passage
  locator: information_schema.columns#league
  text: "CREATE TABLE \"league\" (\n    \"id\" bigint NOT NULL DEFAULT nextval('league_id_seq'::regclass),\n    \"country_id\" bigint,\n    \"name\" text,\n    PRIMARY KEY (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: c9c17c04513bcc309687fdf6c0365dce25089ac98481ce6fdee306193fc3edc4
  passageSha256: ecec867a650ecf1de8cbe410d8aa0e634965333200860808c8c2fea9649177df
  label: 'Declared PostgreSQL schema: league'
- '@id': references/database-schema#match
  '@type': Passage
  locator: information_schema.columns#match
  text: "CREATE TABLE \"match\" (\n    \"id\" bigint NOT NULL DEFAULT nextval('match_id_seq'::regclass),\n    \"country_id\" bigint,\n    \"league_id\" bigint,\n    \"season\" text,\n    \"stage\" bigint,\n    \"date\" text,\n    \"match_api_id\" bigint,\n    \"home_team_api_id\" bigint,\n    \"away_team_api_id\" bigint,\n    \"home_team_goal\" bigint,\n    \"away_team_goal\" bigint,\n    \"home_player_x1\" bigint,\n    \"home_player_x2\" bigint,\n    \"home_player_x3\" bigint,\n    \"home_player_x4\" bigint,\n    \"home_player_x5\" bigint,\n    \"home_player_x6\" bigint,\n    \"home_player_x7\" bigint,\n    \"home_player_x8\" bigint,\n    \"home_player_x9\" bigint,\n    \"home_player_x10\" bigint,\n    \"home_player_x11\" bigint,\n    \"away_player_x1\" bigint,\n    \"away_player_x2\" bigint,\n    \"away_player_x3\" bigint,\n    \"away_player_x4\" bigint,\n    \"away_player_x5\" bigint,\n    \"away_player_x6\" bigint,\n    \"away_player_x7\" bigint,\n    \"away_player_x8\" bigint,\n    \"away_player_x9\" bigint,\n    \"away_player_x10\" bigint,\n    \"away_player_x11\" bigint,\n    \"home_player_y1\" bigint,\n    \"home_player_y2\" bigint,\n    \"home_player_y3\" bigint,\n    \"home_player_y4\" bigint,\n    \"home_player_y5\" bigint,\n    \"home_player_y6\" bigint,\n    \"home_player_y7\" bigint,\n    \"home_player_y8\" bigint,\n    \"home_player_y9\" bigint,\n    \"home_player_y10\" bigint,\n    \"home_player_y11\" bigint,\n    \"away_player_y1\" bigint,\n    \"away_player_y2\" bigint,\n    \"away_player_y3\" bigint,\n    \"away_player_y4\" bigint,\n    \"away_player_y5\" bigint,\n    \"away_player_y6\" bigint,\n    \"away_player_y7\" bigint,\n    \"away_player_y8\" bigint,\n    \"away_player_y9\" bigint,\n    \"away_player_y10\" bigint,\n    \"away_player_y11\" bigint,\n    \"home_player_1\" bigint,\n    \"home_player_2\" bigint,\n    \"home_player_3\" bigint,\n    \"home_player_4\" bigint,\n    \"home_player_5\" bigint,\n    \"home_player_6\" bigint,\n    \"home_player_7\" bigint,\n    \"home_player_8\" bigint,\n    \"home_player_9\" bigint,\n    \"home_player_10\" bigint,\n    \"home_player_11\" bigint,\n    \"away_player_1\" bigint,\n    \"away_player_2\" bigint,\n    \"away_player_3\" bigint,\n    \"away_player_4\" bigint,\n    \"away_player_5\" bigint,\n    \"away_player_6\" bigint,\n    \"away_player_7\" bigint,\n    \"away_player_8\" bigint,\n    \"away_player_9\" bigint,\n    \"away_player_10\" bigint,\n    \"away_player_11\" bigint,\n    \"goal\" text,\n    \"shoton\" text,\n    \"shotoff\" text,\n    \"foulcommit\" text,\n    \"card\" text,\n    \"cross\" text,\n    \"corner\" text,\n    \"possession\" text,\n    \"b365h\" real,\n    \"b365d\" real,\n    \"b365a\" real,\n    \"bwh\" real,\n    \"bwd\" real,\n    \"bwa\" real,\n    \"iwh\" real,\n    \"iwd\" real,\n    \"iwa\" real,\n    \"lbh\" real,\n    \"lbd\" real,\n    \"lba\" real,\n    \"psh\" real,\n    \"psd\" real,\n    \"psa\" real,\n    \"whh\" real,\n    \"whd\" real,\n    \"wha\" real,\n    \"sjh\" real,\n    \"sjd\" real,\n    \"sja\" real,\n    \"vch\" real,\n    \"vcd\" real,\n    \"vca\" real,\n    \"gbh\" real,\n    \"gbd\" real,\n    \"gba\" real,\n    \"bsh\" real,\n    \"bsd\" real,\n    \"bsa\" real,\n    PRIMARY KEY (\"id\"),\n    FOREIGN KEY (\"away_player_10\") REFERENCES \"player\" (\"player_api_id\"),\n    FOREIGN KEY (\"away_player_11\") REFERENCES \"player\" (\"player_api_id\"),\n    FOREIGN KEY (\"away_player_1\") REFERENCES \"player\" (\"player_api_id\"),\n    FOREIGN KEY (\"away_player_2\") REFERENCES \"player\" (\"player_api_id\"),\n    FOREIGN KEY (\"away_player_3\") REFERENCES \"player\" (\"player_api_id\"),\n    FOREIGN KEY (\"away_player_4\") REFERENCES \"player\" (\"player_api_id\"),\n    FOREIGN KEY (\"away_player_5\") REFERENCES \"player\" (\"player_api_id\"),\n    FOREIGN KEY (\"away_player_6\") REFERENCES \"player\" (\"player_api_id\"),\n    FOREIGN KEY (\"away_player_7\") REFERENCES \"player\" (\"player_api_id\"),\n    FOREIGN KEY (\"away_player_8\") REFERENCES \"player\" (\"player_api_id\"),\n    FOREIGN KEY (\"away_player_9\") REFERENCES \"player\" (\"player_api_id\"),\n    FOREIGN KEY (\"away_team_api_id\") REFERENCES \"team\" (\"team_api_id\"),\n    FOREIGN KEY (\"home_player_10\") REFERENCES \"player\" (\"player_api_id\"),\n    FOREIGN KEY (\"home_player_11\") REFERENCES \"player\" (\"player_api_id\"),\n    FOREIGN KEY (\"home_player_1\") REFERENCES \"player\" (\"player_api_id\"),\n    FOREIGN KEY (\"home_player_2\") REFERENCES \"player\" (\"player_api_id\"),\n    FOREIGN KEY (\"home_player_3\") REFERENCES \"player\" (\"player_api_id\"),\n    FOREIGN KEY (\"home_player_4\") REFERENCES \"player\" (\"player_api_id\"),\n    FOREIGN KEY (\"home_player_5\") REFERENCES \"player\" (\"player_api_id\"),\n    FOREIGN KEY (\"home_player_6\") REFERENCES \"player\" (\"player_api_id\"),\n    FOREIGN KEY (\"home_player_7\") REFERENCES \"player\" (\"player_api_id\"),\n    FOREIGN KEY (\"home_player_8\") REFERENCES \"player\" (\"player_api_id\"),\n    FOREIGN KEY (\"home_player_9\") REFERENCES \"player\" (\"player_api_id\"),\n    FOREIGN KEY (\"home_team_api_id\") REFERENCES \"team\" (\"team_api_id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: c9c17c04513bcc309687fdf6c0365dce25089ac98481ce6fdee306193fc3edc4
  passageSha256: bb3c2e6c7664c8f46884887b87c82fee1275df4f2239bb3b811f1bdc9c79b405
  label: 'Declared PostgreSQL schema: match'
- '@id': references/database-schema#player
  '@type': Passage
  locator: information_schema.columns#player
  text: "CREATE TABLE \"player\" (\n    \"id\" bigint NOT NULL DEFAULT nextval('player_id_seq'::regclass),\n    \"player_api_id\" bigint,\n    \"player_name\" text,\n    \"player_fifa_api_id\" bigint,\n    \"birthday\" text,\n    \"height\" bigint,\n    \"weight\" bigint,\n    PRIMARY KEY (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: c9c17c04513bcc309687fdf6c0365dce25089ac98481ce6fdee306193fc3edc4
  passageSha256: a6744578f91c592bc43dd8d52ffef54e7d1882206ce32a2d139aa05a0ae3692a
  label: 'Declared PostgreSQL schema: player'
- '@id': references/database-schema#player-attributes
  '@type': Passage
  locator: information_schema.columns#player_attributes
  text: "CREATE TABLE \"player_attributes\" (\n    \"id\" bigint NOT NULL DEFAULT nextval('player_attributes_id_seq'::regclass),\n    \"player_fifa_api_id\" bigint,\n    \"player_api_id\" bigint,\n    \"date\" text,\n    \"overall_rating\" bigint,\n    \"potential\" bigint,\n    \"preferred_foot\" text,\n    \"attacking_work_rate\" text,\n    \"defensive_work_rate\" text,\n    \"crossing\" bigint,\n    \"finishing\" bigint,\n    \"heading_accuracy\" bigint,\n    \"short_passing\" bigint,\n    \"volleys\" bigint,\n    \"dribbling\" bigint,\n    \"curve\" bigint,\n    \"free_kick_accuracy\" bigint,\n    \"long_passing\" bigint,\n    \"ball_control\" bigint,\n    \"acceleration\" bigint,\n    \"sprint_speed\" bigint,\n    \"agility\" bigint,\n    \"reactions\" bigint,\n    \"balance\" bigint,\n    \"shot_power\" bigint,\n    \"jumping\" bigint,\n    \"stamina\" bigint,\n    \"strength\" bigint,\n    \"long_shots\" bigint,\n    \"aggression\" bigint,\n    \"interceptions\" bigint,\n    \"positioning\" bigint,\n    \"vision\" bigint,\n    \"penalties\" bigint,\n    \"marking\" bigint,\n    \"standing_tackle\" bigint,\n    \"sliding_tackle\" bigint,\n    \"gk_diving\" bigint,\n    \"gk_handling\" bigint,\n    \"gk_kicking\" bigint,\n    \"gk_positioning\" bigint,\n    \"gk_reflexes\" bigint,\n    PRIMARY KEY (\"id\"),\n    FOREIGN KEY (\"player_api_id\") REFERENCES \"player\" (\"player_api_id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: c9c17c04513bcc309687fdf6c0365dce25089ac98481ce6fdee306193fc3edc4
  passageSha256: 859456c082d63e2682f826120d9bd2e5d8469ef9b497c48c85fcc5db26d56955
  label: 'Declared PostgreSQL schema: player-attributes'
- '@id': references/database-schema#team
  '@type': Passage
  locator: information_schema.columns#team
  text: "CREATE TABLE \"team\" (\n    \"id\" bigint NOT NULL DEFAULT nextval('team_id_seq'::regclass),\n    \"team_api_id\" bigint,\n    \"team_fifa_api_id\" bigint,\n    \"team_long_name\" text,\n    \"team_short_name\" text,\n    PRIMARY KEY (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: c9c17c04513bcc309687fdf6c0365dce25089ac98481ce6fdee306193fc3edc4
  passageSha256: 04e027dbccf21226c752e9dc897e1392381d879f4ee85d22a43d4e046c27b696
  label: 'Declared PostgreSQL schema: team'
- '@id': references/database-schema#team-attributes
  '@type': Passage
  locator: information_schema.columns#team_attributes
  text: "CREATE TABLE \"team_attributes\" (\n    \"id\" bigint NOT NULL DEFAULT nextval('team_attributes_id_seq'::regclass),\n    \"team_fifa_api_id\" bigint,\n    \"team_api_id\" bigint,\n    \"date\" text,\n    \"buildupplayspeed\" bigint,\n    \"buildupplayspeedclass\" text,\n    \"buildupplaydribbling\" bigint,\n    \"buildupplaydribblingclass\" text,\n    \"buildupplaypassing\" bigint,\n    \"buildupplaypassingclass\" text,\n    \"buildupplaypositioningclass\" text,\n    \"chancecreationpassing\" bigint,\n    \"chancecreationpassingclass\" text,\n    \"chancecreationcrossing\" bigint,\n    \"chancecreationcrossingclass\" text,\n    \"chancecreationshooting\" bigint,\n    \"chancecreationshootingclass\" text,\n    \"chancecreationpositioningclass\" text,\n    \"defencepressure\" bigint,\n    \"defencepressureclass\" text,\n    \"defenceaggression\" bigint,\n    \"defenceaggressionclass\" text,\n    \"defenceteamwidth\" bigint,\n    \"defenceteamwidthclass\" text,\n    \"defencedefenderlineclass\" text,\n    PRIMARY KEY (\"id\"),\n    FOREIGN KEY (\"team_api_id\") REFERENCES \"team\" (\"team_api_id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: c9c17c04513bcc309687fdf6c0365dce25089ac98481ce6fdee306193fc3edc4
  passageSha256: 96f1057aa12c09cd5f74369967cc06adfa48f9476620739715c80b930ab594b3
  label: 'Declared PostgreSQL schema: team-attributes'
---

# Declared PostgreSQL schema

## country

Locator: `information_schema.columns#country`

```text
CREATE TABLE "country" (
    "id" bigint NOT NULL DEFAULT nextval('country_id_seq'::regclass),
    "name" text,
    PRIMARY KEY ("id")
)
```

## league

Locator: `information_schema.columns#league`

```text
CREATE TABLE "league" (
    "id" bigint NOT NULL DEFAULT nextval('league_id_seq'::regclass),
    "country_id" bigint,
    "name" text,
    PRIMARY KEY ("id")
)
```

## match

Locator: `information_schema.columns#match`

```text
CREATE TABLE "match" (
    "id" bigint NOT NULL DEFAULT nextval('match_id_seq'::regclass),
    "country_id" bigint,
    "league_id" bigint,
    "season" text,
    "stage" bigint,
    "date" text,
    "match_api_id" bigint,
    "home_team_api_id" bigint,
    "away_team_api_id" bigint,
    "home_team_goal" bigint,
    "away_team_goal" bigint,
    "home_player_x1" bigint,
    "home_player_x2" bigint,
    "home_player_x3" bigint,
    "home_player_x4" bigint,
    "home_player_x5" bigint,
    "home_player_x6" bigint,
    "home_player_x7" bigint,
    "home_player_x8" bigint,
    "home_player_x9" bigint,
    "home_player_x10" bigint,
    "home_player_x11" bigint,
    "away_player_x1" bigint,
    "away_player_x2" bigint,
    "away_player_x3" bigint,
    "away_player_x4" bigint,
    "away_player_x5" bigint,
    "away_player_x6" bigint,
    "away_player_x7" bigint,
    "away_player_x8" bigint,
    "away_player_x9" bigint,
    "away_player_x10" bigint,
    "away_player_x11" bigint,
    "home_player_y1" bigint,
    "home_player_y2" bigint,
    "home_player_y3" bigint,
    "home_player_y4" bigint,
    "home_player_y5" bigint,
    "home_player_y6" bigint,
    "home_player_y7" bigint,
    "home_player_y8" bigint,
    "home_player_y9" bigint,
    "home_player_y10" bigint,
    "home_player_y11" bigint,
    "away_player_y1" bigint,
    "away_player_y2" bigint,
    "away_player_y3" bigint,
    "away_player_y4" bigint,
    "away_player_y5" bigint,
    "away_player_y6" bigint,
    "away_player_y7" bigint,
    "away_player_y8" bigint,
    "away_player_y9" bigint,
    "away_player_y10" bigint,
    "away_player_y11" bigint,
    "home_player_1" bigint,
    "home_player_2" bigint,
    "home_player_3" bigint,
    "home_player_4" bigint,
    "home_player_5" bigint,
    "home_player_6" bigint,
    "home_player_7" bigint,
    "home_player_8" bigint,
    "home_player_9" bigint,
    "home_player_10" bigint,
    "home_player_11" bigint,
    "away_player_1" bigint,
    "away_player_2" bigint,
    "away_player_3" bigint,
    "away_player_4" bigint,
    "away_player_5" bigint,
    "away_player_6" bigint,
    "away_player_7" bigint,
    "away_player_8" bigint,
    "away_player_9" bigint,
    "away_player_10" bigint,
    "away_player_11" bigint,
    "goal" text,
    "shoton" text,
    "shotoff" text,
    "foulcommit" text,
    "card" text,
    "cross" text,
    "corner" text,
    "possession" text,
    "b365h" real,
    "b365d" real,
    "b365a" real,
    "bwh" real,
    "bwd" real,
    "bwa" real,
    "iwh" real,
    "iwd" real,
    "iwa" real,
    "lbh" real,
    "lbd" real,
    "lba" real,
    "psh" real,
    "psd" real,
    "psa" real,
    "whh" real,
    "whd" real,
    "wha" real,
    "sjh" real,
    "sjd" real,
    "sja" real,
    "vch" real,
    "vcd" real,
    "vca" real,
    "gbh" real,
    "gbd" real,
    "gba" real,
    "bsh" real,
    "bsd" real,
    "bsa" real,
    PRIMARY KEY ("id"),
    FOREIGN KEY ("away_player_10") REFERENCES "player" ("player_api_id"),
    FOREIGN KEY ("away_player_11") REFERENCES "player" ("player_api_id"),
    FOREIGN KEY ("away_player_1") REFERENCES "player" ("player_api_id"),
    FOREIGN KEY ("away_player_2") REFERENCES "player" ("player_api_id"),
    FOREIGN KEY ("away_player_3") REFERENCES "player" ("player_api_id"),
    FOREIGN KEY ("away_player_4") REFERENCES "player" ("player_api_id"),
    FOREIGN KEY ("away_player_5") REFERENCES "player" ("player_api_id"),
    FOREIGN KEY ("away_player_6") REFERENCES "player" ("player_api_id"),
    FOREIGN KEY ("away_player_7") REFERENCES "player" ("player_api_id"),
    FOREIGN KEY ("away_player_8") REFERENCES "player" ("player_api_id"),
    FOREIGN KEY ("away_player_9") REFERENCES "player" ("player_api_id"),
    FOREIGN KEY ("away_team_api_id") REFERENCES "team" ("team_api_id"),
    FOREIGN KEY ("home_player_10") REFERENCES "player" ("player_api_id"),
    FOREIGN KEY ("home_player_11") REFERENCES "player" ("player_api_id"),
    FOREIGN KEY ("home_player_1") REFERENCES "player" ("player_api_id"),
    FOREIGN KEY ("home_player_2") REFERENCES "player" ("player_api_id"),
    FOREIGN KEY ("home_player_3") REFERENCES "player" ("player_api_id"),
    FOREIGN KEY ("home_player_4") REFERENCES "player" ("player_api_id"),
    FOREIGN KEY ("home_player_5") REFERENCES "player" ("player_api_id"),
    FOREIGN KEY ("home_player_6") REFERENCES "player" ("player_api_id"),
    FOREIGN KEY ("home_player_7") REFERENCES "player" ("player_api_id"),
    FOREIGN KEY ("home_player_8") REFERENCES "player" ("player_api_id"),
    FOREIGN KEY ("home_player_9") REFERENCES "player" ("player_api_id"),
    FOREIGN KEY ("home_team_api_id") REFERENCES "team" ("team_api_id")
)
```

## player

Locator: `information_schema.columns#player`

```text
CREATE TABLE "player" (
    "id" bigint NOT NULL DEFAULT nextval('player_id_seq'::regclass),
    "player_api_id" bigint,
    "player_name" text,
    "player_fifa_api_id" bigint,
    "birthday" text,
    "height" bigint,
    "weight" bigint,
    PRIMARY KEY ("id")
)
```

## player-attributes

Locator: `information_schema.columns#player_attributes`

```text
CREATE TABLE "player_attributes" (
    "id" bigint NOT NULL DEFAULT nextval('player_attributes_id_seq'::regclass),
    "player_fifa_api_id" bigint,
    "player_api_id" bigint,
    "date" text,
    "overall_rating" bigint,
    "potential" bigint,
    "preferred_foot" text,
    "attacking_work_rate" text,
    "defensive_work_rate" text,
    "crossing" bigint,
    "finishing" bigint,
    "heading_accuracy" bigint,
    "short_passing" bigint,
    "volleys" bigint,
    "dribbling" bigint,
    "curve" bigint,
    "free_kick_accuracy" bigint,
    "long_passing" bigint,
    "ball_control" bigint,
    "acceleration" bigint,
    "sprint_speed" bigint,
    "agility" bigint,
    "reactions" bigint,
    "balance" bigint,
    "shot_power" bigint,
    "jumping" bigint,
    "stamina" bigint,
    "strength" bigint,
    "long_shots" bigint,
    "aggression" bigint,
    "interceptions" bigint,
    "positioning" bigint,
    "vision" bigint,
    "penalties" bigint,
    "marking" bigint,
    "standing_tackle" bigint,
    "sliding_tackle" bigint,
    "gk_diving" bigint,
    "gk_handling" bigint,
    "gk_kicking" bigint,
    "gk_positioning" bigint,
    "gk_reflexes" bigint,
    PRIMARY KEY ("id"),
    FOREIGN KEY ("player_api_id") REFERENCES "player" ("player_api_id")
)
```

## team

Locator: `information_schema.columns#team`

```text
CREATE TABLE "team" (
    "id" bigint NOT NULL DEFAULT nextval('team_id_seq'::regclass),
    "team_api_id" bigint,
    "team_fifa_api_id" bigint,
    "team_long_name" text,
    "team_short_name" text,
    PRIMARY KEY ("id")
)
```

## team-attributes

Locator: `information_schema.columns#team_attributes`

```text
CREATE TABLE "team_attributes" (
    "id" bigint NOT NULL DEFAULT nextval('team_attributes_id_seq'::regclass),
    "team_fifa_api_id" bigint,
    "team_api_id" bigint,
    "date" text,
    "buildupplayspeed" bigint,
    "buildupplayspeedclass" text,
    "buildupplaydribbling" bigint,
    "buildupplaydribblingclass" text,
    "buildupplaypassing" bigint,
    "buildupplaypassingclass" text,
    "buildupplaypositioningclass" text,
    "chancecreationpassing" bigint,
    "chancecreationpassingclass" text,
    "chancecreationcrossing" bigint,
    "chancecreationcrossingclass" text,
    "chancecreationshooting" bigint,
    "chancecreationshootingclass" text,
    "chancecreationpositioningclass" text,
    "defencepressure" bigint,
    "defencepressureclass" text,
    "defenceaggression" bigint,
    "defenceaggressionclass" text,
    "defenceteamwidth" bigint,
    "defenceteamwidthclass" text,
    "defencedefenderlineclass" text,
    PRIMARY KEY ("id"),
    FOREIGN KEY ("team_api_id") REFERENCES "team" ("team_api_id")
)
```
