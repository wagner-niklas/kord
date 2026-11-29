---
okf_version: '0.3'
title: bird-dev european_football_2
description: Knowledge bundle for writing SQL against the SQLite database european_football_2 (bird-dev), built automatically from its schema, data and documentation.
license: CC-BY-SA-4.0
---

# european_football_2

Automatically built bundle for `european_football_2` (bird-dev). SQL dialect: SQLite. Model proposals are published as candidates with their status; there was no independent human review. The same records are an RDF graph (`graph/context.ttl`, written once the bundle is validated) and, as a conceptual model in RDF/OWL terms, with a class per table and a property per relationship and column ([graph/conceptual-model.ttl](graph/conceptual-model.ttl)).

## Tables

| Table | Rows | One row is |
|---|---|---|
| [`Country`](tables/country.md) | 11 | A single row represents one country. (candidate) |
| [`League`](tables/league.md) | 11 | A row represents a football league, identified by a unique id and associated with a country. (candidate) |
| [`Match`](tables/match.md) | 25979 | A single row represents one football match, including the teams, date, season, stage, goals, player lineups, match events, and betting odds. (candidate) |
| [`Player`](tables/player.md) | 11060 | Each row represents a single football player, identified by a unique player API ID and FIFA API ID, with their name, birthday, height, and weight. (candidate) |
| [`Player_Attributes`](tables/player-attributes.md) | 183978 | A row records the FIFA attributes of a player at a specific date, identified by the player's API IDs. (candidate) |
| [`Team`](tables/team.md) | 299 | A single row represents one football team, identified by its unique internal id and API ids, with its long and short names. (candidate) |
| [`Team_Attributes`](tables/team-attributes.md) | 1458 | A row records the tactical attribute settings of a team at a specific date, identified by team API and FIFA API IDs. (candidate) |

## Mappings

Relationships between tables: which column refers to which.

- [League.country_id → Country.id](mappings/league-country-id-to-country.md) (accepted, declared)
- [Match.away_player_1 → Player.player_api_id](mappings/match-away-player-1-to-player.md) (accepted, declared)
- [Match.away_player_10 → Player.player_api_id](mappings/match-away-player-10-to-player.md) (accepted, declared)
- [Match.away_player_11 → Player.player_api_id](mappings/match-away-player-11-to-player.md) (accepted, declared)
- [Match.away_player_2 → Player.player_api_id](mappings/match-away-player-2-to-player.md) (accepted, declared)
- [Match.away_player_3 → Player.player_api_id](mappings/match-away-player-3-to-player.md) (accepted, declared)
- [Match.away_player_4 → Player.player_api_id](mappings/match-away-player-4-to-player.md) (accepted, declared)
- [Match.away_player_5 → Player.player_api_id](mappings/match-away-player-5-to-player.md) (accepted, declared)
- [Match.away_player_6 → Player.player_api_id](mappings/match-away-player-6-to-player.md) (accepted, declared)
- [Match.away_player_7 → Player.player_api_id](mappings/match-away-player-7-to-player.md) (accepted, declared)
- [Match.away_player_8 → Player.player_api_id](mappings/match-away-player-8-to-player.md) (accepted, declared)
- [Match.away_player_9 → Player.player_api_id](mappings/match-away-player-9-to-player.md) (accepted, declared)
- [Match.away_team_api_id → Team.team_api_id](mappings/match-away-team-api-id-to-team.md) (accepted, declared)
- [Match.country_id → Country.id](mappings/match-country-id-to-country.md) (accepted, declared)
- [Match.home_player_1 → Player.player_api_id](mappings/match-home-player-1-to-player.md) (accepted, declared)
- [Match.home_player_10 → Player.player_api_id](mappings/match-home-player-10-to-player.md) (accepted, declared)
- [Match.home_player_11 → Player.player_api_id](mappings/match-home-player-11-to-player.md) (accepted, declared)
- [Match.home_player_2 → Player.player_api_id](mappings/match-home-player-2-to-player.md) (accepted, declared)
- [Match.home_player_3 → Player.player_api_id](mappings/match-home-player-3-to-player.md) (accepted, declared)
- [Match.home_player_4 → Player.player_api_id](mappings/match-home-player-4-to-player.md) (accepted, declared)
- [Match.home_player_5 → Player.player_api_id](mappings/match-home-player-5-to-player.md) (accepted, declared)
- [Match.home_player_6 → Player.player_api_id](mappings/match-home-player-6-to-player.md) (accepted, declared)
- [Match.home_player_7 → Player.player_api_id](mappings/match-home-player-7-to-player.md) (accepted, declared)
- [Match.home_player_8 → Player.player_api_id](mappings/match-home-player-8-to-player.md) (accepted, declared)
- [Match.home_player_9 → Player.player_api_id](mappings/match-home-player-9-to-player.md) (accepted, declared)
- [Match.home_team_api_id → Team.team_api_id](mappings/match-home-team-api-id-to-team.md) (accepted, declared)
- [Match.league_id → League.id](mappings/match-league-id-to-league.md) (accepted, declared)
- [Player_Attributes.player_api_id → Player.player_api_id](mappings/player-attributes-player-api-id-to-player.md) (accepted, declared)
- [Player_Attributes.player_fifa_api_id → Player.player_fifa_api_id](mappings/player-attributes-player-fifa-api-id-to-player.md) (accepted, declared)
- [Team_Attributes.team_api_id → Team.team_api_id](mappings/team-attributes-team-api-id-to-team.md) (accepted, declared)
- [Team_Attributes.team_fifa_api_id → Team.team_fifa_api_id](mappings/team-attributes-team-fifa-api-id-to-team.md) (accepted, declared)

## Concepts

- [country](concepts/country.md) (candidate): A country that hosts football leagues and matches.
- [football match](concepts/football-match.md) (candidate): A football match is a game between a home team and an away team on a date, with goals, player lineups, match events, and betting odds.
- [league](concepts/league.md) (candidate): A football league, associated with a country, to which matches belong.
- [player](concepts/player.md) (candidate): A football player, identified by API identifiers, with name, birthday, height, and weight.
- [player attribute snapshot](concepts/player-attribute-snapshot.md) (candidate): A player attribute snapshot is a set of FIFA attributes recorded for a player on a specific date.
- [team](concepts/team.md) (candidate): A football team, identified by internal and API identifiers, with long and short names.
- [team attribute snapshot](concepts/team-attribute-snapshot.md) (candidate): A team attribute snapshot is a set of tactical attribute settings recorded for a team on a specific date.

## Values

Documented codes of a column and their meaning.

- [`Player_Attributes.attacking_work_rate`](values/player-attributes-col-attacking-work-rate.md): `high`, `medium`, `low`
- [`Player_Attributes.defensive_work_rate`](values/player-attributes-col-defensive-work-rate.md): `high`, `medium`, `low`
- [`Player_Attributes.preferred_foot`](values/player-attributes-col-preferred-foot.md): `right`, `left`
- [`Team_Attributes.buildUpPlayDribblingClass`](values/team-attributes-col-buildupplaydribblingclass.md): `Little`, `Normal`, `Lots`
- [`Team_Attributes.buildUpPlayPassingClass`](values/team-attributes-col-buildupplaypassingclass.md): `Short`, `Mixed`, `Long`
- [`Team_Attributes.buildUpPlayPositioningClass`](values/team-attributes-col-buildupplaypositioningclass.md): `Organised`, `Free Form`
- [`Team_Attributes.buildUpPlaySpeedClass`](values/team-attributes-col-buildupplayspeedclass.md): `Slow`, `Balanced`, `Fast`
- [`Team_Attributes.chanceCreationCrossingClass`](values/team-attributes-col-chancecreationcrossingclass.md): `Little`, `Normal`, `Lots`
- [`Team_Attributes.chanceCreationPassingClass`](values/team-attributes-col-chancecreationpassingclass.md): `Safe`, `Normal`, `Risky`
- [`Team_Attributes.chanceCreationPositioningClass`](values/team-attributes-col-chancecreationpositioningclass.md): `Organised`, `Free Form`
- [`Team_Attributes.chanceCreationShootingClass`](values/team-attributes-col-chancecreationshootingclass.md): `Little`, `Normal`, `Lots`
- [`Team_Attributes.defenceAggressionClass`](values/team-attributes-col-defenceaggressionclass.md): `Contain`, `Press`, `Double`
- [`Team_Attributes.defenceDefenderLineClass`](values/team-attributes-col-defencedefenderlineclass.md): `Cover`, `Offside Trap`
- [`Team_Attributes.defencePressureClass`](values/team-attributes-col-defencepressureclass.md): `Deep`, `Medium`, `High`
- [`Team_Attributes.defenceTeamWidthClass`](values/team-attributes-col-defenceteamwidthclass.md): `Narrow`, `Normal`, `Wide`

## Rules

Documented calculations, categories and thresholds.

- [buildUpPlayDribblingClass ranges](rules/buildupplaydribblingclass-ranges.md) (candidate): Little: 1-33; Normal: 34-66; Lots: 66-100
- [buildUpPlayPassingClass ranges](rules/buildupplaypassingclass-ranges.md) (candidate): Short: 1-33; Mixed: 34-66; Long: 66-100
- [buildUpPlaySpeed range](rules/buildupplayspeed-range.md) (candidate): the score which is between 1-00
- [buildUpPlaySpeedClass range classification](rules/buildupplayspeedclass-range-classification.md) (candidate): Slow: 1-33, Balanced: 34-66, Fast: 66-100
- [chance creation crossing class ranges](rules/chance-creation-crossing-class-ranges.md) (candidate): Little: 1-33, Normal: 34-66, Lots: 66-100
- [chance creation passing class ranges](rules/chance-creation-passing-class-ranges.md) (candidate): Safe: 1-33, Normal: 34-66, Risky: 66-100
- [chance creation shooting class ranges](rules/chance-creation-shooting-class-ranges.md) (candidate): Little: 1-33; Normal: 34-66; Lots: 66-100
- [crossing score range](rules/crossing-score-range.md) (candidate): The crossing score is between 0-100
- [defence aggression class ranges](rules/defence-aggression-class-ranges.md) (candidate): Contain: 1-33; Press: 34-66; Double: 66-100
- [defence pressure class ranges](rules/defence-pressure-class-ranges.md) (candidate): Deep: 1-33; Medium: 34-66; High: 66-100
- [defence team width class](rules/defence-team-width-class.md) (candidate): Narrow: 1-33; Normal: 34-66; Wide: 66-100
- [overall rating range](rules/overall-rating-range.md) (candidate): The rating is between 0-100
- [potential score range](rules/potential-score-range.md) (candidate): The potential score is between 0-100

## References

- [Database description files](references/database-description.md): The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
- [Declared SQLite schema](references/database-schema.md): The CREATE statements of the database as stored in its SQLite catalog, one passage per table.
- [Database snapshot](references/database-snapshot.md): Read-only SQLite file european_football_2.sqlite as inspected by this build.

## Policies

A lookup policy is a measurable test of whether a column pair works as a lookup: each referring row finds exactly one row of the referenced table. A relationship page states for each policy whether its measured counts pass it. Passing means the counts fit; it does not show that the relationship is meant.

- [Pipeline optional lookup policy](policies/pipeline-optional-lookup-v1.md): passing means that a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
- [Pipeline required lookup policy](policies/pipeline-required-lookup-v1.md): passing means that every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.

