---
type: table
title: match
description: PostgreSQL table match with 115 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/european-football-2/
'@id': tables/match
'@type': Table
isPartOf: ./
page: tables/match.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://european-football-2/match
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/match#col-id
    '@type': Column
    name: id
    belongsToTable: tables/match
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: match.id
    evidence: [references/database-schema#match]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 0
      distinctCount: 25979
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 25979
    claim:
    - '@id': tables/match#col-id-description
      '@type': Claim
      statement: the unique id for matches
      about: tables/match#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#match-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/match#col-country-id
    '@type': Column
    name: country_id
    belongsToTable: tables/match
    sqlType: bigint
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.country_id
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 0
      distinctCount: 11
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 24558
    claim:
    - '@id': tables/match#col-country-id-description
      '@type': Claim
      statement: Identifier of the country where the match took place, referencing the Country table.
      about: tables/match#col-country-id
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-league-id
    '@type': Column
    name: league_id
    belongsToTable: tables/match
    sqlType: bigint
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.league_id
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 0
      distinctCount: 11
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 24558
    claim:
    - '@id': tables/match#col-league-id-description
      '@type': Claim
      statement: Identifier of the league in which the match was played, referencing the League table.
      about: tables/match#col-league-id
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-season
    '@type': Column
    name: season
    belongsToTable: tables/match
    sqlType: text
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: match.season
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 0
      distinctCount: 8
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2008/2009
      maxValue: 2015/2016
      description: 'Stored as text in 1 form (of 25979 non-NULL rows): like `2008/2009` (25979 rows). Min and Max compare these values as text, not by size.'
      frequentValue:
      - {'@type': ValueCount, storedValue: 2008/2009, valueRowCount: 3326}
      - {'@type': ValueCount, storedValue: 2015/2016, valueRowCount: 3326}
      - {'@type': ValueCount, storedValue: 2014/2015, valueRowCount: 3325}
      - {'@type': ValueCount, storedValue: 2010/2011, valueRowCount: 3260}
      - {'@type': ValueCount, storedValue: 2012/2013, valueRowCount: 3260}
      - {'@type': ValueCount, storedValue: 2009/2010, valueRowCount: 3230}
      - {'@type': ValueCount, storedValue: 2011/2012, valueRowCount: 3220}
      - {'@type': ValueCount, storedValue: 2013/2014, valueRowCount: 3032}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-season-description
      '@type': Claim
      statement: the season of the match
      about: tables/match#col-season
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#match-season]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/match#col-stage
    '@type': Column
    name: stage
    belongsToTable: tables/match
    sqlType: bigint
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.stage
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 0
      distinctCount: 38
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 38
    claim:
    - '@id': tables/match#col-stage-description
      '@type': Claim
      statement: the stage of the match
      about: tables/match#col-stage
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#match-stage]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/match#col-date
    '@type': Column
    name: date
    belongsToTable: tables/match
    sqlType: text
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: match.date
    evidence: [references/database-schema#match]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 0
      distinctCount: 1694
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '2008-07-18 00:00:00'
      maxValue: '2016-05-25 00:00:00'
      description: Stored as text in the date format YYYY-MM-DD hh:mm[:ss]; in the first 1000 non-NULL values.
    claim:
    - '@id': tables/match#col-date-description
      '@type': Claim
      statement: the date of the match
      about: tables/match#col-date
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#match-date]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/match#col-match-api-id
    '@type': Column
    name: match_api_id
    belongsToTable: tables/match
    sqlType: bigint
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.match_api_id
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 0
      distinctCount: 25979
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 483129
      maxValue: 2216672
    claim:
    - '@id': tables/match#col-match-api-id-description
      '@type': Claim
      statement: the id of the match api
      about: tables/match#col-match-api-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#match-match-api-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/match#col-home-team-api-id
    '@type': Column
    name: home_team_api_id
    belongsToTable: tables/match
    sqlType: bigint
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.home_team_api_id
    evidence: [references/database-schema#match]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 0
      distinctCount: 299
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1601
      maxValue: 274581
    claim:
    - '@id': tables/match#col-home-team-api-id-description
      '@type': Claim
      statement: the id of the home team api
      about: tables/match#col-home-team-api-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#match-home-team-api-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/match#col-away-team-api-id
    '@type': Column
    name: away_team_api_id
    belongsToTable: tables/match
    sqlType: bigint
    position: 9
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.away_team_api_id
    evidence: [references/database-schema#match]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 0
      distinctCount: 299
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1601
      maxValue: 274581
    claim:
    - '@id': tables/match#col-away-team-api-id-description
      '@type': Claim
      statement: the id of the away team api
      about: tables/match#col-away-team-api-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#match-away-team-api-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/match#col-home-team-goal
    '@type': Column
    name: home_team_goal
    belongsToTable: tables/match
    sqlType: bigint
    position: 10
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.home_team_goal
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 0
      distinctCount: 11
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 10
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 8400}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 6339}
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 5896}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 3288}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 1385}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 457}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 161}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 38}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 9}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 4}
      frequentValuesComplete: false
    claim:
    - '@id': tables/match#col-home-team-goal-description
      '@type': Claim
      statement: the goal of the home team
      about: tables/match#col-home-team-goal
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#match-home-team-goal]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/match#col-home-team-goal-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The number of goals scored by the home team in a match is a count that can be summed across matches.'
      about: tables/match#col-home-team-goal
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-away-team-goal
    '@type': Column
    name: away_team_goal
    belongsToTable: tables/match
    sqlType: bigint
    position: 11
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.away_team_goal
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 0
      distinctCount: 10
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 9
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 8989}
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 8687}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 5146}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 2145}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 718}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 215}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 63}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 10}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 5}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-away-team-goal-description
      '@type': Claim
      statement: the goal of the away team
      about: tables/match#col-away-team-goal
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#match-away-team-goal]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/match#col-away-team-goal-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The number of goals scored by the away team in a match is a count that can be summed across matches.'
      about: tables/match#col-away-team-goal
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-home-player-x1
    '@type': Column
    name: home_player_x1
    belongsToTable: tables/match
    sqlType: bigint
    position: 12
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.home_player_x1
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1821
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 2
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 24146}
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 11}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-home-player-x1-description
      '@type': Claim
      statement: X-coordinate on the pitch for the first home player in the starting lineup.
      about: tables/match#col-home-player-x1
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-home-player-x2
    '@type': Column
    name: home_player_x2
    belongsToTable: tables/match
    sqlType: bigint
    position: 13
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.home_player_x2
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1821
      distinctCount: 9
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 8
      frequentValue:
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 22229}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 1414}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 258}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 188}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 31}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 19}
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 11}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 6}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 2}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-home-player-x2-description
      '@type': Claim
      statement: X-coordinate on the pitch for the second home player in the starting lineup.
      about: tables/match#col-home-player-x2
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-home-player-x3
    '@type': Column
    name: home_player_x3
    belongsToTable: tables/match
    sqlType: bigint
    position: 14
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.home_player_x3
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1832
      distinctCount: 8
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 8
      frequentValue:
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 22575}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 920}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 274}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 257}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 70}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 33}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 17}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-home-player-x3-description
      '@type': Claim
      statement: X-coordinate on the pitch for the third home player in the starting lineup.
      about: tables/match#col-home-player-x3
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-home-player-x4
    '@type': Column
    name: home_player_x4
    belongsToTable: tables/match
    sqlType: bigint
    position: 15
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.home_player_x4
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1832
      distinctCount: 7
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2
      maxValue: 8
      frequentValue:
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 21967}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 1409}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 313}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 264}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 93}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 92}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 9}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-home-player-x4-description
      '@type': Claim
      statement: X-coordinate on the pitch for the fourth home player in the starting lineup.
      about: tables/match#col-home-player-x4
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-home-player-x5
    '@type': Column
    name: home_player_x5
    belongsToTable: tables/match
    sqlType: bigint
    position: 16
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.home_player_x5
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1832
      distinctCount: 9
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 9
      frequentValue:
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 22056}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 796}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 690}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 253}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 175}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 120}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 27}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 24}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 6}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-home-player-x5-description
      '@type': Claim
      statement: X-coordinate on the pitch for the fifth home player in the starting lineup.
      about: tables/match#col-home-player-x5
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-home-player-x6
    '@type': Column
    name: home_player_x6
    belongsToTable: tables/match
    sqlType: bigint
    position: 17
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.home_player_x6
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1832
      distinctCount: 9
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 9
      frequentValue:
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 7549}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 7245}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 6034}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 1960}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 932}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 255}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 121}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 37}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 14}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-home-player-x6-description
      '@type': Claim
      statement: X-coordinate on the pitch for the sixth home player in the starting lineup.
      about: tables/match#col-home-player-x6
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-home-player-x7
    '@type': Column
    name: home_player_x7
    belongsToTable: tables/match
    sqlType: bigint
    position: 18
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.home_player_x7
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1832
      distinctCount: 9
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 9
      frequentValue:
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 8073}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 7526}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 5998}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 1543}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 796}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 161}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 41}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 2}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-home-player-x7-description
      '@type': Claim
      statement: X-coordinate on the pitch for the seventh home player in the starting lineup.
      about: tables/match#col-home-player-x7
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-home-player-x8
    '@type': Column
    name: home_player_x8
    belongsToTable: tables/match
    sqlType: bigint
    position: 19
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.home_player_x8
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1832
      distinctCount: 9
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 9
      frequentValue:
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 8069}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 6302}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 5991}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 1603}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 828}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 747}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 584}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 17}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 6}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-home-player-x8-description
      '@type': Claim
      statement: X-coordinate on the pitch for the eighth home player in the starting lineup.
      about: tables/match#col-home-player-x8
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-home-player-x9
    '@type': Column
    name: home_player_x9
    belongsToTable: tables/match
    sqlType: bigint
    position: 20
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.home_player_x9
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1832
      distinctCount: 9
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 9
      frequentValue:
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 7757}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 7686}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 4738}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 1524}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 826}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 809}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 756}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 45}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 6}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-home-player-x9-description
      '@type': Claim
      statement: X-coordinate on the pitch for the ninth home player in the starting lineup.
      about: tables/match#col-home-player-x9
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-home-player-x10
    '@type': Column
    name: home_player_x10
    belongsToTable: tables/match
    sqlType: bigint
    position: 21
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.home_player_x10
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1832
      distinctCount: 9
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 9
      frequentValue:
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 9696}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 6357}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 5522}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 921}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 874}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 682}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 76}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 10}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 9}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-home-player-x10-description
      '@type': Claim
      statement: X-coordinate on the pitch for the tenth home player in the starting lineup.
      about: tables/match#col-home-player-x10
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-home-player-x11
    '@type': Column
    name: home_player_x11
    belongsToTable: tables/match
    sqlType: bigint
    position: 22
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.home_player_x11
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1832
      distinctCount: 6
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 7
      frequentValue:
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 9796}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 9571}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 4654}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 65}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 59}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 2}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-home-player-x11-description
      '@type': Claim
      statement: X-coordinate on the pitch for the eleventh home player in the starting lineup.
      about: tables/match#col-home-player-x11
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-away-player-x1
    '@type': Column
    name: away_player_x1
    belongsToTable: tables/match
    sqlType: bigint
    position: 23
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.away_player_x1
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1832
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 6
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 24144}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 2}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-away-player-x1-description
      '@type': Claim
      statement: X-coordinate on the pitch for the first away player in the starting lineup.
      about: tables/match#col-away-player-x1
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-away-player-x2
    '@type': Column
    name: away_player_x2
    belongsToTable: tables/match
    sqlType: bigint
    position: 24
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.away_player_x2
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1832
      distinctCount: 8
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 8
      frequentValue:
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 22109}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 1469}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 329}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 175}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 28}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 28}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 2}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-away-player-x2-description
      '@type': Claim
      statement: X-coordinate on the pitch for the second away player in the starting lineup.
      about: tables/match#col-away-player-x2
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-away-player-x3
    '@type': Column
    name: away_player_x3
    belongsToTable: tables/match
    sqlType: bigint
    position: 25
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.away_player_x3
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1832
      distinctCount: 8
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2
      maxValue: 9
      frequentValue:
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 22465}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 967}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 331}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 271}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 65}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 34}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 13}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-away-player-x3-description
      '@type': Claim
      statement: X-coordinate on the pitch for the third away player in the starting lineup.
      about: tables/match#col-away-player-x3
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-away-player-x4
    '@type': Column
    name: away_player_x4
    belongsToTable: tables/match
    sqlType: bigint
    position: 26
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.away_player_x4
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1832
      distinctCount: 8
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 8
      frequentValue:
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 21856}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 1468}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 331}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 325}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 88}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 69}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 3}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-away-player-x4-description
      '@type': Claim
      statement: X-coordinate on the pitch for the fourth away player in the starting lineup.
      about: tables/match#col-away-player-x4
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-away-player-x5
    '@type': Column
    name: away_player_x5
    belongsToTable: tables/match
    sqlType: bigint
    position: 27
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.away_player_x5
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1832
      distinctCount: 9
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 9
      frequentValue:
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 21915}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 837}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 695}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 321}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 175}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 152}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 21}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 19}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 12}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-away-player-x5-description
      '@type': Claim
      statement: X-coordinate on the pitch for the fifth away player in the starting lineup.
      about: tables/match#col-away-player-x5
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-away-player-x6
    '@type': Column
    name: away_player_x6
    belongsToTable: tables/match
    sqlType: bigint
    position: 28
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.away_player_x6
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1832
      distinctCount: 9
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 9
      frequentValue:
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 7564}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 6865}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 6038}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 1978}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 1214}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 322}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 117}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 37}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 12}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-away-player-x6-description
      '@type': Claim
      statement: X-coordinate on the pitch for the sixth away player in the starting lineup.
      about: tables/match#col-away-player-x6
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-away-player-x7
    '@type': Column
    name: away_player_x7
    belongsToTable: tables/match
    sqlType: bigint
    position: 29
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.away_player_x7
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1832
      distinctCount: 9
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 9
      frequentValue:
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 7637}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 7530}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 6022}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 1868}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 914}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 137}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 35}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-away-player-x7-description
      '@type': Claim
      statement: X-coordinate on the pitch for the seventh away player in the starting lineup.
      about: tables/match#col-away-player-x7
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-away-player-x8
    '@type': Column
    name: away_player_x8
    belongsToTable: tables/match
    sqlType: bigint
    position: 30
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.away_player_x8
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1832
      distinctCount: 9
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 9
      frequentValue:
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 7621}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 6268}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 6007}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 1894}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 905}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 858}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 574}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 17}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 3}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-away-player-x8-description
      '@type': Claim
      statement: X-coordinate on the pitch for the eighth away player in the starting lineup.
      about: tables/match#col-away-player-x8
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-away-player-x9
    '@type': Column
    name: away_player_x9
    belongsToTable: tables/match
    sqlType: bigint
    position: 31
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.away_player_x9
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1833
      distinctCount: 9
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 9
      frequentValue:
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 7525}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 7350}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 4749}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 1823}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 929}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 879}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 847}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 39}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 5}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-away-player-x9-description
      '@type': Claim
      statement: X-coordinate on the pitch for the ninth away player in the starting lineup.
      about: tables/match#col-away-player-x9
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-away-player-x10
    '@type': Column
    name: away_player_x10
    belongsToTable: tables/match
    sqlType: bigint
    position: 32
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.away_player_x10
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1833
      distinctCount: 9
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 9
      frequentValue:
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 9193}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 6332}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 5544}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 1206}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 921}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 840}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 97}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 8}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 5}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-away-player-x10-description
      '@type': Claim
      statement: X-coordinate on the pitch for the tenth away player in the starting lineup.
      about: tables/match#col-away-player-x10
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-away-player-x11
    '@type': Column
    name: away_player_x11
    belongsToTable: tables/match
    sqlType: bigint
    position: 33
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.away_player_x11
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1839
      distinctCount: 6
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 3
      maxValue: 8
      frequentValue:
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 10043}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 9322}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 4664}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 61}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 49}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-away-player-x11-description
      '@type': Claim
      statement: X-coordinate on the pitch for the eleventh away player in the starting lineup.
      about: tables/match#col-away-player-x11
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-home-player-y1
    '@type': Column
    name: home_player_y1
    belongsToTable: tables/match
    sqlType: bigint
    position: 34
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.home_player_y1
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1821
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 3
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 24146}
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 11}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-home-player-y1-description
      '@type': Claim
      statement: Y-coordinate on the pitch for the first home player in the starting lineup.
      about: tables/match#col-home-player-y1
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-home-player-y2
    '@type': Column
    name: home_player_y2
    belongsToTable: tables/match
    sqlType: bigint
    position: 35
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.home_player_y2
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1821
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 3
      frequentValue:
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 24147}
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 11}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-home-player-y2-description
      '@type': Claim
      statement: Y-coordinate on the pitch for the second home player in the starting lineup.
      about: tables/match#col-home-player-y2
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-home-player-y3
    '@type': Column
    name: home_player_y3
    belongsToTable: tables/match
    sqlType: bigint
    position: 36
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.home_player_y3
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1832
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 3
      maxValue: 5
      frequentValue:
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 24146}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-home-player-y3-description
      '@type': Claim
      statement: Y-coordinate on the pitch for the third home player in the starting lineup.
      about: tables/match#col-home-player-y3
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-home-player-y4
    '@type': Column
    name: home_player_y4
    belongsToTable: tables/match
    sqlType: bigint
    position: 37
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.home_player_y4
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1832
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 3
      maxValue: 5
      frequentValue:
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 24142}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 5}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-home-player-y4-description
      '@type': Claim
      statement: Y-coordinate on the pitch for the fourth home player in the starting lineup.
      about: tables/match#col-home-player-y4
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-home-player-y5
    '@type': Column
    name: home_player_y5
    belongsToTable: tables/match
    sqlType: bigint
    position: 38
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.home_player_y5
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1832
      distinctCount: 5
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 3
      maxValue: 8
      frequentValue:
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 22691}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 1403}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 45}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-home-player-y5-description
      '@type': Claim
      statement: Y-coordinate on the pitch for the fifth home player in the starting lineup.
      about: tables/match#col-home-player-y5
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-home-player-y6
    '@type': Column
    name: home_player_y6
    belongsToTable: tables/match
    sqlType: bigint
    position: 39
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.home_player_y6
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1832
      distinctCount: 6
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 3
      maxValue: 9
      frequentValue:
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 14027}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 7967}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 1793}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 288}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 69}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 3}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-home-player-y6-description
      '@type': Claim
      statement: Y-coordinate on the pitch for the sixth home player in the starting lineup.
      about: tables/match#col-home-player-y6
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-home-player-y7
    '@type': Column
    name: home_player_y7
    belongsToTable: tables/match
    sqlType: bigint
    position: 40
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.home_player_y7
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1832
      distinctCount: 6
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 3
      maxValue: 9
      frequentValue:
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 15634}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 7016}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 795}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 694}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 5}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 3}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-home-player-y7-description
      '@type': Claim
      statement: Y-coordinate on the pitch for the seventh home player in the starting lineup.
      about: tables/match#col-home-player-y7
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-home-player-y8
    '@type': Column
    name: home_player_y8
    belongsToTable: tables/match
    sqlType: bigint
    position: 41
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.home_player_y8
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1832
      distinctCount: 7
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 3
      maxValue: 10
      frequentValue:
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 15943}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 7194}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 519}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 463}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 21}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 6}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-home-player-y8-description
      '@type': Claim
      statement: Y-coordinate on the pitch for the eighth home player in the starting lineup.
      about: tables/match#col-home-player-y8
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-home-player-y9
    '@type': Column
    name: home_player_y9
    belongsToTable: tables/match
    sqlType: bigint
    position: 42
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.home_player_y9
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1832
      distinctCount: 6
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 10
      frequentValue:
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 10024}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 8041}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 4772}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 1247}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 62}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-home-player-y9-description
      '@type': Claim
      statement: Y-coordinate on the pitch for the ninth home player in the starting lineup.
      about: tables/match#col-home-player-y9
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-home-player-y10
    '@type': Column
    name: home_player_y10
    belongsToTable: tables/match
    sqlType: bigint
    position: 43
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.home_player_y10
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1832
      distinctCount: 7
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 3
      maxValue: 11
      frequentValue:
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 13568}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 7083}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 1516}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 1188}
      - {'@type': ValueCount, storedValue: 11, valueRowCount: 711}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 80}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-home-player-y10-description
      '@type': Claim
      statement: Y-coordinate on the pitch for the tenth home player in the starting lineup.
      about: tables/match#col-home-player-y10
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-home-player-y11
    '@type': Column
    name: home_player_y11
    belongsToTable: tables/match
    sqlType: bigint
    position: 44
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.home_player_y11
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1832
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 11
      frequentValue:
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 13567}
      - {'@type': ValueCount, storedValue: 11, valueRowCount: 10577}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 2}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-home-player-y11-description
      '@type': Claim
      statement: Y-coordinate on the pitch for the eleventh home player in the starting lineup.
      about: tables/match#col-home-player-y11
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-away-player-y1
    '@type': Column
    name: away_player_y1
    belongsToTable: tables/match
    sqlType: bigint
    position: 45
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.away_player_y1
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1832
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 3
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 24144}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 3}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-away-player-y1-description
      '@type': Claim
      statement: Y-coordinate on the pitch for the first away player in the starting lineup.
      about: tables/match#col-away-player-y1
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-away-player-y2
    '@type': Column
    name: away_player_y2
    belongsToTable: tables/match
    sqlType: bigint
    position: 46
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.away_player_y2
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1832
      distinctCount: 1
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 3
      maxValue: 3
      frequentValue:
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 24147}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-away-player-y2-description
      '@type': Claim
      statement: Y-coordinate on the pitch for the second away player in the starting lineup.
      about: tables/match#col-away-player-y2
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-away-player-y3
    '@type': Column
    name: away_player_y3
    belongsToTable: tables/match
    sqlType: bigint
    position: 47
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.away_player_y3
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1832
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 3
      maxValue: 7
      frequentValue:
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 24146}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-away-player-y3-description
      '@type': Claim
      statement: Y-coordinate on the pitch for the third away player in the starting lineup.
      about: tables/match#col-away-player-y3
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-away-player-y4
    '@type': Column
    name: away_player_y4
    belongsToTable: tables/match
    sqlType: bigint
    position: 48
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.away_player_y4
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1832
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 3
      maxValue: 7
      frequentValue:
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 24145}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-away-player-y4-description
      '@type': Claim
      statement: Y-coordinate on the pitch for the fourth away player in the starting lineup.
      about: tables/match#col-away-player-y4
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-away-player-y5
    '@type': Column
    name: away_player_y5
    belongsToTable: tables/match
    sqlType: bigint
    position: 49
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.away_player_y5
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1832
      distinctCount: 5
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 3
      maxValue: 9
      frequentValue:
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 22645}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 1448}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 38}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 15}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-away-player-y5-description
      '@type': Claim
      statement: Y-coordinate on the pitch for the fifth away player in the starting lineup.
      about: tables/match#col-away-player-y5
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-away-player-y6
    '@type': Column
    name: away_player_y6
    belongsToTable: tables/match
    sqlType: bigint
    position: 50
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.away_player_y6
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1832
      distinctCount: 7
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 3
      maxValue: 10
      frequentValue:
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 13954}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 8054}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 1715}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 350}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 70}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-away-player-y6-description
      '@type': Claim
      statement: Y-coordinate on the pitch for the sixth away player in the starting lineup.
      about: tables/match#col-away-player-y6
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-away-player-y7
    '@type': Column
    name: away_player_y7
    belongsToTable: tables/match
    sqlType: bigint
    position: 51
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.away_player_y7
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1832
      distinctCount: 7
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 3
      maxValue: 10
      frequentValue:
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 15607}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 7037}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 772}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 725}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 2}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-away-player-y7-description
      '@type': Claim
      statement: Y-coordinate on the pitch for the seventh away player in the starting lineup.
      about: tables/match#col-away-player-y7
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-away-player-y8
    '@type': Column
    name: away_player_y8
    belongsToTable: tables/match
    sqlType: bigint
    position: 52
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.away_player_y8
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1832
      distinctCount: 7
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 3
      maxValue: 10
      frequentValue:
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 15903}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 7265}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 541}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 412}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 22}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-away-player-y8-description
      '@type': Claim
      statement: Y-coordinate on the pitch for the eighth away player in the starting lineup.
      about: tables/match#col-away-player-y8
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-away-player-y9
    '@type': Column
    name: away_player_y9
    belongsToTable: tables/match
    sqlType: bigint
    position: 53
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.away_player_y9
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1833
      distinctCount: 7
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 5
      maxValue: 11
      frequentValue:
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 10043}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 8057}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 4767}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 1199}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 78}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 11, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-away-player-y9-description
      '@type': Claim
      statement: Y-coordinate on the pitch for the ninth away player in the starting lineup.
      about: tables/match#col-away-player-y9
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-away-player-y10
    '@type': Column
    name: away_player_y10
    belongsToTable: tables/match
    sqlType: bigint
    position: 54
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.away_player_y10
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1833
      distinctCount: 6
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 6
      maxValue: 11
      frequentValue:
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 13145}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 7173}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 1575}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 1518}
      - {'@type': ValueCount, storedValue: 11, valueRowCount: 655}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 80}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-away-player-y10-description
      '@type': Claim
      statement: Y-coordinate on the pitch for the tenth away player in the starting lineup.
      about: tables/match#col-away-player-y10
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-away-player-y11
    '@type': Column
    name: away_player_y11
    belongsToTable: tables/match
    sqlType: bigint
    position: 55
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.away_player_y11
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1839
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 7
      maxValue: 11
      frequentValue:
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 13145}
      - {'@type': ValueCount, storedValue: 11, valueRowCount: 10993}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/match#col-away-player-y11-description
      '@type': Claim
      statement: Y-coordinate on the pitch for the eleventh away player in the starting lineup.
      about: tables/match#col-away-player-y11
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-home-player-1
    '@type': Column
    name: home_player_1
    belongsToTable: tables/match
    sqlType: bigint
    position: 56
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.home_player_1
    evidence: [references/database-schema#match]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1224
      distinctCount: 906
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2984
      maxValue: 698273
    claim:
    - '@id': tables/match#col-home-player-1-description
      '@type': Claim
      statement: Identifier of the first home player in the starting lineup, referencing the Player table.
      about: tables/match#col-home-player-1
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-home-player-2
    '@type': Column
    name: home_player_2
    belongsToTable: tables/match
    sqlType: bigint
    position: 57
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.home_player_2
    evidence: [references/database-schema#match]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1315
      distinctCount: 2414
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2802
      maxValue: 748432
    claim:
    - '@id': tables/match#col-home-player-2-description
      '@type': Claim
      statement: Identifier of the second home player in the starting lineup, referencing the Player table.
      about: tables/match#col-home-player-2
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-home-player-3
    '@type': Column
    name: home_player_3
    belongsToTable: tables/match
    sqlType: bigint
    position: 58
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.home_player_3
    evidence: [references/database-schema#match]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1281
      distinctCount: 2375
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2752
      maxValue: 705484
    claim:
    - '@id': tables/match#col-home-player-3-description
      '@type': Claim
      statement: Identifier of the third home player in the starting lineup, referencing the Player table.
      about: tables/match#col-home-player-3
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-home-player-4
    '@type': Column
    name: home_player_4
    belongsToTable: tables/match
    sqlType: bigint
    position: 59
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.home_player_4
    evidence: [references/database-schema#match]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1323
      distinctCount: 2606
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2752
      maxValue: 723037
    claim:
    - '@id': tables/match#col-home-player-4-description
      '@type': Claim
      statement: Identifier of the fourth home player in the starting lineup, referencing the Player table.
      about: tables/match#col-home-player-4
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-home-player-5
    '@type': Column
    name: home_player_5
    belongsToTable: tables/match
    sqlType: bigint
    position: 60
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.home_player_5
    evidence: [references/database-schema#match]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1316
      distinctCount: 2769
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2752
      maxValue: 733787
    claim:
    - '@id': tables/match#col-home-player-5-description
      '@type': Claim
      statement: Identifier of the fifth home player in the starting lineup, referencing the Player table.
      about: tables/match#col-home-player-5
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-home-player-6
    '@type': Column
    name: home_player_6
    belongsToTable: tables/match
    sqlType: bigint
    position: 61
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.home_player_6
    evidence: [references/database-schema#match]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1325
      distinctCount: 3798
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2625
      maxValue: 750584
    claim:
    - '@id': tables/match#col-home-player-6-description
      '@type': Claim
      statement: Identifier of the sixth home player in the starting lineup, referencing the Player table.
      about: tables/match#col-home-player-6
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-home-player-7
    '@type': Column
    name: home_player_7
    belongsToTable: tables/match
    sqlType: bigint
    position: 62
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.home_player_7
    evidence: [references/database-schema#match]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1227
      distinctCount: 3422
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2625
      maxValue: 692984
    claim:
    - '@id': tables/match#col-home-player-7-description
      '@type': Claim
      statement: Identifier of the seventh home player in the starting lineup, referencing the Player table.
      about: tables/match#col-home-player-7
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-home-player-8
    '@type': Column
    name: home_player_8
    belongsToTable: tables/match
    sqlType: bigint
    position: 63
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.home_player_8
    evidence: [references/database-schema#match]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1309
      distinctCount: 4076
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2625
      maxValue: 693171
    claim:
    - '@id': tables/match#col-home-player-8-description
      '@type': Claim
      statement: Identifier of the eighth home player in the starting lineup, referencing the Player table.
      about: tables/match#col-home-player-8
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-home-player-9
    '@type': Column
    name: home_player_9
    belongsToTable: tables/match
    sqlType: bigint
    position: 64
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.home_player_9
    evidence: [references/database-schema#match]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1273
      distinctCount: 4114
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2625
      maxValue: 730065
    claim:
    - '@id': tables/match#col-home-player-9-description
      '@type': Claim
      statement: Identifier of the ninth home player in the starting lineup, referencing the Player table.
      about: tables/match#col-home-player-9
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-home-player-10
    '@type': Column
    name: home_player_10
    belongsToTable: tables/match
    sqlType: bigint
    position: 65
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.home_player_10
    evidence: [references/database-schema#match]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1436
      distinctCount: 3642
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2625
      maxValue: 742405
    claim:
    - '@id': tables/match#col-home-player-10-description
      '@type': Claim
      statement: Identifier of the tenth home player in the starting lineup, referencing the Player table.
      about: tables/match#col-home-player-10
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-home-player-11
    '@type': Column
    name: home_player_11
    belongsToTable: tables/match
    sqlType: bigint
    position: 66
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.home_player_11
    evidence: [references/database-schema#match]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1555
      distinctCount: 2890
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2802
      maxValue: 726956
    claim:
    - '@id': tables/match#col-home-player-11-description
      '@type': Claim
      statement: Identifier of the eleventh home player in the starting lineup, referencing the Player table.
      about: tables/match#col-home-player-11
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-away-player-1
    '@type': Column
    name: away_player_1
    belongsToTable: tables/match
    sqlType: bigint
    position: 67
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.away_player_1
    evidence: [references/database-schema#match]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1234
      distinctCount: 926
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2796
      maxValue: 698273
    claim:
    - '@id': tables/match#col-away-player-1-description
      '@type': Claim
      statement: Identifier of the first away player in the starting lineup, referencing the Player table.
      about: tables/match#col-away-player-1
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-away-player-2
    '@type': Column
    name: away_player_2
    belongsToTable: tables/match
    sqlType: bigint
    position: 68
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.away_player_2
    evidence: [references/database-schema#match]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1278
      distinctCount: 2504
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2790
      maxValue: 748432
    claim:
    - '@id': tables/match#col-away-player-2-description
      '@type': Claim
      statement: Identifier of the second away player in the starting lineup, referencing the Player table.
      about: tables/match#col-away-player-2
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-away-player-3
    '@type': Column
    name: away_player_3
    belongsToTable: tables/match
    sqlType: bigint
    position: 69
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.away_player_3
    evidence: [references/database-schema#match]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1293
      distinctCount: 2470
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2752
      maxValue: 705484
    claim:
    - '@id': tables/match#col-away-player-3-description
      '@type': Claim
      statement: Identifier of the third away player in the starting lineup, referencing the Player table.
      about: tables/match#col-away-player-3
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-away-player-4
    '@type': Column
    name: away_player_4
    belongsToTable: tables/match
    sqlType: bigint
    position: 70
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.away_player_4
    evidence: [references/database-schema#match]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1321
      distinctCount: 2657
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2752
      maxValue: 728414
    claim:
    - '@id': tables/match#col-away-player-4-description
      '@type': Claim
      statement: Identifier of the fourth away player in the starting lineup, referencing the Player table.
      about: tables/match#col-away-player-4
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-away-player-5
    '@type': Column
    name: away_player_5
    belongsToTable: tables/match
    sqlType: bigint
    position: 71
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.away_player_5
    evidence: [references/database-schema#match]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1335
      distinctCount: 2884
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2790
      maxValue: 746419
    claim:
    - '@id': tables/match#col-away-player-5-description
      '@type': Claim
      statement: Identifier of the fifth away player in the starting lineup, referencing the Player table.
      about: tables/match#col-away-player-5
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-away-player-6
    '@type': Column
    name: away_player_6
    belongsToTable: tables/match
    sqlType: bigint
    position: 72
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.away_player_6
    evidence: [references/database-schema#match]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1313
      distinctCount: 3930
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2625
      maxValue: 722766
    claim:
    - '@id': tables/match#col-away-player-6-description
      '@type': Claim
      statement: Identifier of the sixth away player in the starting lineup, referencing the Player table.
      about: tables/match#col-away-player-6
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-away-player-7
    '@type': Column
    name: away_player_7
    belongsToTable: tables/match
    sqlType: bigint
    position: 73
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.away_player_7
    evidence: [references/database-schema#match]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1235
      distinctCount: 3620
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2625
      maxValue: 750435
    claim:
    - '@id': tables/match#col-away-player-7-description
      '@type': Claim
      statement: Identifier of the seventh away player in the starting lineup, referencing the Player table.
      about: tables/match#col-away-player-7
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-away-player-8
    '@type': Column
    name: away_player_8
    belongsToTable: tables/match
    sqlType: bigint
    position: 74
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.away_player_8
    evidence: [references/database-schema#match]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1341
      distinctCount: 4249
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2625
      maxValue: 717248
    claim:
    - '@id': tables/match#col-away-player-8-description
      '@type': Claim
      statement: Identifier of the eighth away player in the starting lineup, referencing the Player table.
      about: tables/match#col-away-player-8
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-away-player-9
    '@type': Column
    name: away_player_9
    belongsToTable: tables/match
    sqlType: bigint
    position: 75
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.away_player_9
    evidence: [references/database-schema#match]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1328
      distinctCount: 4319
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2625
      maxValue: 722766
    claim:
    - '@id': tables/match#col-away-player-9-description
      '@type': Claim
      statement: Identifier of the ninth away player in the starting lineup, referencing the Player table.
      about: tables/match#col-away-player-9
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-away-player-10
    '@type': Column
    name: away_player_10
    belongsToTable: tables/match
    sqlType: bigint
    position: 76
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.away_player_10
    evidence: [references/database-schema#match]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1441
      distinctCount: 3891
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2770
      maxValue: 722766
    claim:
    - '@id': tables/match#col-away-player-10-description
      '@type': Claim
      statement: Identifier of the tenth away player in the starting lineup, referencing the Player table.
      about: tables/match#col-away-player-10
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-away-player-11
    '@type': Column
    name: away_player_11
    belongsToTable: tables/match
    sqlType: bigint
    position: 77
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: match.away_player_11
    evidence: [references/database-schema#match]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 1554
      distinctCount: 3040
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2802
      maxValue: 726956
    claim:
    - '@id': tables/match#col-away-player-11-description
      '@type': Claim
      statement: Identifier of the eleventh away player in the starting lineup, referencing the Player table.
      about: tables/match#col-away-player-11
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-goal
    '@type': Column
    name: goal
    belongsToTable: tables/match
    sqlType: text
    position: 78
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: match.goal
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 11762
      distinctCount: 13225
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: <goal />
      maxValue: <goal><value><comment>rp</comment><event_incident_typefk>486</event_incident_typefk><elapsed>15</elapsed><sortorder>0</sortorder><team>9875</team><id>1801816</id><n>42</n><type>goal</type><goal_type>rp</goal_type></value><value><comment>npm</comment><event_incident_typefk>22</event_incident_typefk><elapsed>16</elapsed><subtype>missed</subtype><player1>41658</player1><sortorder>0</sortorder><team>9875</team><id>1801827</id><n>43</n><type>goal</type><goal_type>npm</goal_type></value><value><comment>n</comment><stats><goals>1</goals><shoton>1</shoton></stats><event_incident_typefk>44</event_incident_typefk><elapsed>23</elapsed><subtype>header</subtype><player1>41658</player1><sortorder>2</sortorder><team>9875</team><id>1801897</id><n>246</n><type>goal</type><goal_type>n</goal_type></value><value><comment>n</comment><stats><goals>1</goals><shoton>1</shoton></stats><event_incident_typefk>393</event_incident_typefk><elapsed>40</elapsed><player2>39535</player2><subtype>shot</subtype><player1>25597</player1><sortorder>3</sortorder><team>9875</team><id>1802073</id><n>259</n><type>goal</type><goal_type>n</goal_type></value><value><comment>n</comment><stats><goals>1</goals><shoton>1</shoton></stats><event_incident_typefk>393</event_incident_typefk><elapsed>48</elapsed><player2>49939</player2><subtype>shot</subtype><player1>41411</player1><sortorder>1</sortorder><team>9885</team><id>1802231</id><n>267</n><type>goal</type><goal_type>n</goal_type></value><value><comment>n</comment><stats><goals>1</goals><shoton>1</shoton></stats><event_incident_typefk>393</event_incident_typefk><elapsed>68</elapsed><player2>39535</player2><subtype>shot</subtype><player1>25597</player1><sortorder>2</sortorder><team>9875</team><id>1802409</id><n>293</n><type>goal</type><goal_type>n</goal_type></value><value><comment>n</comment><stats><goals>1</goals><shoton>1</shoton></stats><event_incident_typefk>393</event_incident_typefk><elapsed>72</elapsed><player2>41411</player2><subtype>shot</subtype><player1>68436</player1><sortorder>1</sortorder><team>9885</team><id>1802453</id><n>288</n><type>goal</type><goal_type>n</goal_type></value><value><comment>n</comment><stats><goals>1</goals><shoton>1</shoton></stats><event_incident_typefk>393</event_incident_typefk><elapsed>79</elapsed><player2>41884</player2><subtype>shot</subtype><player1>39232</player1><sortorder>1</sortorder><team>9885</team><id>1802538</id><n>300</n><type>goal</type><goal_type>n</goal_type></value></goal>
    claim:
    - '@id': tables/match#col-goal-description
      '@type': Claim
      statement: the goal of the match
      about: tables/match#col-goal
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#match-goal]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/match#col-shoton
    '@type': Column
    name: shoton
    belongsToTable: tables/match
    sqlType: text
    position: 79
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: match.shoton
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 11762
      distinctCount: 8464
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: <shoton />
      maxValue: <shoton><value><stats><shoton>1</shoton></stats><event_incident_typefk>8</event_incident_typefk><elapsed>9</elapsed><subtype>header</subtype><player1>56686</player1><sortorder>2</sortorder><team>8661</team><n>269</n><type>shoton</type><id>1078548</id></value><value><stats><shoton>1</shoton></stats><event_incident_typefk>68</event_incident_typefk><elapsed>13</elapsed><subtype>shot</subtype><player1>21445</player1><sortorder>1</sortorder><team>9783</team><n>272</n><type>shoton</type><id>1078596</id></value><value><stats><shoton>1</shoton></stats><event_incident_typefk>68</event_incident_typefk><elapsed>18</elapsed><subtype>shot</subtype><player1>33028</player1><sortorder>1</sortorder><team>8661</team><n>277</n><type>shoton</type><id>1078647</id></value><value><stats><shoton>1</shoton></stats><event_incident_typefk>137</event_incident_typefk><elapsed>21</elapsed><subtype>distance</subtype><player1>30271</player1><sortorder>0</sortorder><team>9783</team><n>282</n><type>shoton</type><id>1078681</id></value><value><event_incident_typefk>139</event_incident_typefk><elapsed>51</elapsed><subtype>direct_freekick</subtype><player1>21445</player1><sortorder>4</sortorder><team>9783</team><n>122</n><type>shoton</type><id>1079053</id></value><value><stats><shoton>1</shoton></stats><event_incident_typefk>135</event_incident_typefk><elapsed>90</elapsed><subtype>shot</subtype><player1>37449</player1><sortorder>1</sortorder><team>9783</team><n>361</n><type>shoton</type><id>1079487</id></value><value><stats><shoton>1</shoton></stats><elapsed_plus>2</elapsed_plus><event_incident_typefk>36</event_incident_typefk><elapsed>90</elapsed><subtype>distance</subtype><player1>38160</player1><sortorder>0</sortorder><team>8661</team><n>366</n><type>shoton</type><id>1079522</id></value></shoton>
      frequentValue:
      - {'@type': ValueCount, storedValue: <shoton />, valueRowCount: 5754}
      frequentValuesComplete: false
    claim:
    - '@id': tables/match#col-shoton-description
      '@type': Claim
      statement: the shot on goal of the match
      about: tables/match#col-shoton
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#match-shoton]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/match#col-shotoff
    '@type': Column
    name: shotoff
    belongsToTable: tables/match
    sqlType: text
    position: 80
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: match.shotoff
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 11762
      distinctCount: 8464
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: <shotoff />
      maxValue: <shotoff><value><stats><shotoff>1</shotoff></stats><event_incident_typefk>9</event_incident_typefk><elapsed>9</elapsed><subtype>distance</subtype><player1>94916</player1><sortorder>2</sortorder><team>9904</team><n>254</n><type>shotoff</type><id>1947924</id></value><value><stats><shotoff>1</shotoff></stats><event_incident_typefk>47</event_incident_typefk><elapsed>21</elapsed><subtype>header</subtype><player1>72735</player1><sortorder>0</sortorder><team>9904</team><n>264</n><type>shotoff</type><id>1948014</id></value><value><stats><shotoff>1</shotoff></stats><event_incident_typefk>46</event_incident_typefk><elapsed>21</elapsed><subtype>shot</subtype><player1>36132</player1><sortorder>3</sortorder><team>10269</team><n>265</n><type>shotoff</type><id>1948021</id></value><value><stats><shotoff>1</shotoff></stats><event_incident_typefk>53</event_incident_typefk><elapsed>23</elapsed><subtype>volley</subtype><player1>39840</player1><sortorder>0</sortorder><team>9904</team><n>269</n><type>shotoff</type><id>1948031</id></value><value><stats><shotoff>1</shotoff></stats><event_incident_typefk>46</event_incident_typefk><elapsed>34</elapsed><subtype>shot</subtype><player1>47357</player1><sortorder>1</sortorder><team>9904</team><n>281</n><type>shotoff</type><id>1948132</id></value><value><stats><shotoff>1</shotoff></stats><event_incident_typefk>587</event_incident_typefk><elapsed>35</elapsed><subtype>big chance shot</subtype><player1>47357</player1><sortorder>1</sortorder><team>9904</team><n>285</n><type>shotoff</type><id>1948146</id></value><value><stats><shotoff>1</shotoff></stats><event_incident_typefk>587</event_incident_typefk><elapsed>41</elapsed><subtype>big chance shot</subtype><player1>36186</player1><sortorder>1</sortorder><team>9904</team><n>289</n><type>shotoff</type><id>1948210</id></value><value><stats><shotoff>1</shotoff></stats><event_incident_typefk>46</event_incident_typefk><elapsed>42</elapsed><subtype>shot</subtype><player1>20694</player1><sortorder>0</sortorder><team>10269</team><n>294</n><type>shotoff</type><id>1948221</id></value><value><stats><shotoff>1</shotoff></stats><event_incident_typefk>9</event_incident_typefk><elapsed>45</elapsed><subtype>distance</subtype><player1>26782</player1><sortorder>0</sortorder><team>10269</team><n>295</n><type>shotoff</type><id>1948254</id></value><value><stats><shotoff>1</shotoff></stats><event_incident_typefk>46</event_incident_typefk><elapsed>50</elapsed><subtype>shot</subtype><player1>20694</player1><sortorder>1</sortorder><team>10269</team><n>301</n><type>shotoff</type><id>1948416</id></value><value><stats><shotoff>1</shotoff></stats><event_incident_typefk>46</event_incident_typefk><elapsed>53</elapsed><subtype>shot</subtype><player1>27234</player1><sortorder>1</sortorder><team>10269</team><n>302</n><type>shotoff</type><id>1948447</id></value><value><stats><shotoff>1</shotoff></stats><event_incident_typefk>46</event_incident_typefk><elapsed>59</elapsed><subtype>shot</subtype><player1>72735</player1><sortorder>2</sortorder><team>9904</team><n>309</n><type>shotoff</type><id>1948511</id></value><value><stats><shotoff>1</shotoff></stats><event_incident_typefk>46</event_incident_typefk><elapsed>59</elapsed><subtype>shot</subtype><player1>47357</player1><sortorder>5</sortorder><team>9904</team><n>312</n><type>shotoff</type><id>1948515</id></value><value><stats><shotoff>1</shotoff></stats><event_incident_typefk>46</event_incident_typefk><elapsed>81</elapsed><subtype>shot</subtype><player1>47357</player1><sortorder>0</sortorder><team>9904</team><n>329</n><type>shotoff</type><id>1948657</id></value><value><event_incident_typefk>589</event_incident_typefk><elapsed>86</elapsed><subtype>big chance post</subtype><player1>26928</player1><sortorder>1</sortorder><team>9904</team><n>211</n><type>shotoff</type><id>1948726</id></value><value><stats><shotoff>1</shotoff></stats><elapsed_plus>1</elapsed_plus><event_incident_typefk>9</event_incident_typefk><elapsed>90</elapsed><subtype>distance</subtype><player1>39834</player1><sortorder>0</sortorder><team>9904</team><n>342</n><type>shotoff</type><id>1948778</id></value></shotoff>
      frequentValue:
      - {'@type': ValueCount, storedValue: <shotoff />, valueRowCount: 5754}
      frequentValuesComplete: false
    claim:
    - '@id': tables/match#col-shotoff-description
      '@type': Claim
      statement: the shot off goal of the match, which is the opposite of shot on
      about: tables/match#col-shotoff
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#match-shotoff]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/match#col-foulcommit
    '@type': Column
    name: foulcommit
    belongsToTable: tables/match
    sqlType: text
    position: 81
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: match.foulcommit
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 11762
      distinctCount: 8466
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: <foulcommit />
      maxValue: <foulcommit><value><stats><foulscommitted>1</foulscommitted></stats><event_incident_typefk>730</event_incident_typefk><elapsed>9</elapsed><player2>78324</player2><subtype>trip</subtype><player1>25075</player1><sortorder>2</sortorder><team>8472</team><n>232</n><type>foulcommit</type><id>2735581</id></value><value><stats><foulscommitted>1</foulscommitted></stats><event_incident_typefk>320</event_incident_typefk><elapsed>11</elapsed><player2>78324</player2><subtype>pushing</subtype><player1>111801</player1><sortorder>0</sortorder><team>8472</team><n>184</n><type>foulcommit</type><id>2735582</id></value><value><stats><foulscommitted>1</foulscommitted></stats><event_incident_typefk>320</event_incident_typefk><elapsed>13</elapsed><player2>23264</player2><subtype>pushing</subtype><player1>24150</player1><sortorder>0</sortorder><team>8472</team><n>226</n><type>foulcommit</type><id>2735584</id></value><value><stats><foulscommitted>1</foulscommitted></stats><event_incident_typefk>730</event_incident_typefk><elapsed>4</elapsed><player2>36786</player2><subtype>trip</subtype><player1>148315</player1><sortorder>1</sortorder><team>10252</team><n>227</n><type>foulcommit</type><id>2735593</id></value><value><stats><foulscommitted>1</foulscommitted></stats><event_incident_typefk>320</event_incident_typefk><elapsed>19</elapsed><player2>148315</player2><subtype>pushing</subtype><player1>111801</player1><sortorder>2</sortorder><team>8472</team><n>187</n><type>foulcommit</type><id>2735597</id></value><value><stats><foulscommitted>1</foulscommitted></stats><event_incident_typefk>320</event_incident_typefk><elapsed>20</elapsed><player2>35443</player2><subtype>pushing</subtype><player1>30602</player1><sortorder>1</sortorder><team>10252</team><n>252</n><type>foulcommit</type><id>2735599</id></value><value><stats><foulscommitted>1</foulscommitted></stats><event_incident_typefk>730</event_incident_typefk><elapsed>22</elapsed><player2>46353</player2><subtype>trip</subtype><player1>23264</player1><sortorder>0</sortorder><team>10252</team><n>210</n><type>foulcommit</type><id>2735603</id></value><value><stats><foulscommitted>1</foulscommitted></stats><event_incident_typefk>730</event_incident_typefk><elapsed>25</elapsed><player2>24159</player2><subtype>trip</subtype><player1>156007</player1><sortorder>0</sortorder><team>10252</team><n>188</n><type>foulcommit</type><id>2735610</id></value><value><stats><foulscommitted>1</foulscommitted></stats><event_incident_typefk>19</event_incident_typefk><elapsed>29</elapsed><player2>33468</player2><subtype>from_behind</subtype><player1>30602</player1><sortorder>0</sortorder><team>10252</team><n>262</n><type>foulcommit</type><id>2735618</id></value><value><stats><foulscommitted>1</foulscommitted></stats><event_incident_typefk>19</event_incident_typefk><elapsed>34</elapsed><player2>148315</player2><subtype>from_behind</subtype><player1>33863</player1><sortorder>0</sortorder><team>8472</team><n>238</n><type>foulcommit</type><id>2735626</id></value><value><stats><foulscommitted>1</foulscommitted></stats><event_incident_typefk>320</event_incident_typefk><elapsed>45</elapsed><player2>69650</player2><subtype>pushing</subtype><player1>38759</player1><sortorder>1</sortorder><team>8472</team><n>217</n><type>foulcommit</type><id>2735654</id></value><value><stats><foulscommitted>1</foulscommitted></stats><elapsed_plus>1</elapsed_plus><event_incident_typefk>730</event_incident_typefk><elapsed>45</elapsed><player2>24159</player2><subtype>trip</subtype><player1>139673</player1><sortorder>1</sortorder><team>10252</team><n>222</n><type>foulcommit</type><id>2735656</id></value><value><stats><foulscommitted>1</foulscommitted></stats><elapsed_plus>3</elapsed_plus><event_incident_typefk>730</event_incident_typefk><elapsed>45</elapsed><player2>182223</player2><subtype>trip</subtype><player1>111801</player1><sortorder>0</sortorder><team>8472</team><n>216</n><type>foulcommit</type><id>2735660</id></value><value><stats><foulscommitted>1</foulscommitted></stats><elapsed_plus>3</elapsed_plus><event_incident_typefk>728</event_incident_typefk><elapsed>45</elapsed><player2>24150</player2><subtype>pull</subtype><player1>139673</player1><sortorder>2</sortorder><team>10252</team><n>219</n><type>foulcommit</type><id>2735662</id></value><value><stats><foulscommitted>1</foulscommitted></stats><event_incident_typefk>730</event_incident_typefk><elapsed>50</elapsed><player2>183715</player2><subtype>trip</subtype><player1>111801</player1><sortorder>0</sortorder><team>8472</team><n>269</n><type>foulcommit</type><id>2735671</id></value><value><stats><foulscommitted>1</foulscommitted></stats><event_incident_typefk>728</event_incident_typefk><elapsed>52</elapsed><player2>46353</player2><subtype>pull</subtype><player1>179793</player1><sortorder>0</sortorder><team>10252</team><n>224</n><type>foulcommit</type><id>2735678</id></value><value><stats><foulscommitted>1</foulscommitted></stats><event_incident_typefk>730</event_incident_typefk><elapsed>57</elapsed><player2>46353</player2><subtype>trip</subtype><player1>148315</player1><sortorder>0</sortorder><team>10252</team><n>218</n><type>foulcommit</type><id>2735682</id></value><value><stats><foulscommitted>1</foulscommitted></stats><event_incident_typefk>19</event_incident_typefk><elapsed>67</elapsed><player2>184360</player2><subtype>from_behind</subtype><player1>46353</player1><sortorder>0</sortorder><team>8472</team><n>196</n><type>foulcommit</type><id>2735702</id></value><value><stats><foulscommitted>1</foulscommitted></stats><event_incident_typefk>5</event_incident_typefk><elapsed>70</elapsed><player2>179793</player2><subtype>serious_foul</subtype><player1>33468</player1><sortorder>1</sortorder><team>8472</team><n>245</n><type>foulcommit</type><id>2735709</id></value><value><stats><foulscommitted>1</foulscommitted></stats><event_incident_typefk>730</event_incident_typefk><elapsed>74</elapsed><player2>148315</player2><subtype>trip</subtype><player1>36786</player1><sortorder>0</sortorder><team>8472</team><n>274</n><type>foulcommit</type><id>2735713</id></value><value><stats><foulscommitted>1</foulscommitted></stats><event_incident_typefk>19</event_incident_typefk><elapsed>76</elapsed><player2>148315</player2><subtype>from_behind</subtype><player1>36786</player1><sortorder>0</sortorder><team>8472</team><n>267</n><type>foulcommit</type><id>2735719</id></value><value><stats><foulscommitted>1</foulscommitted></stats><event_incident_typefk>730</event_incident_typefk><elapsed>78</elapsed><player2>23264</player2><subtype>trip</subtype><player1>25075</player1><sortorder>0</sortorder><team>8472</team><n>195</n><type>foulcommit</type><id>2735724</id></value><value><stats><foulscommitted>1</foulscommitted></stats><event_incident_typefk>730</event_incident_typefk><elapsed>78</elapsed><player2>46353</player2><subtype>trip</subtype><player1>23264</player1><sortorder>1</sortorder><team>10252</team><n>276</n><type>foulcommit</type><id>2735725</id></value></foulcommit>
      frequentValue:
      - {'@type': ValueCount, storedValue: <foulcommit />, valueRowCount: 5752}
      frequentValuesComplete: false
    claim:
    - '@id': tables/match#col-foulcommit-description
      '@type': Claim
      statement: the fouls occurred in the match
      about: tables/match#col-foulcommit
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#match-foulcommit]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/match#col-card
    '@type': Column
    name: card
    belongsToTable: tables/match
    sqlType: text
    position: 82
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: match.card
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 11762
      distinctCount: 13777
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: <card />
      maxValue: <card><value><comment>y</comment><stats><ycards>1</ycards></stats><event_incident_typefk>79</event_incident_typefk><elapsed>9</elapsed><card_type>y</card_type><subtype>verbal_abuse</subtype><player1>2805</player1><sortorder>1</sortorder><team>7878</team><n>35</n><type>card</type><id>5194831</id></value><value><comment>y</comment><stats><ycards>1</ycards></stats><event_incident_typefk>70</event_incident_typefk><elapsed>10</elapsed><card_type>y</card_type><player1>533227</player1><sortorder>3</sortorder><team>7878</team><n>41</n><type>card</type><id>5194835</id></value><value><comment>y</comment><stats><ycards>1</ycards></stats><event_incident_typefk>70</event_incident_typefk><elapsed>14</elapsed><card_type>y</card_type><player1>495841</player1><sortorder>1</sortorder><team>7878</team><n>64</n><type>card</type><id>5194846</id></value><value><comment>y</comment><event_incident_typefk>70</event_incident_typefk><elapsed>9</elapsed><del>1</del><sortorder>0</sortorder><n>321</n><type>card</type><id>5194847</id></value><value><comment>y</comment><stats><ycards>1</ycards></stats><event_incident_typefk>70</event_incident_typefk><elapsed>22</elapsed><card_type>y</card_type><player1>449492</player1><sortorder>2</sortorder><team>8372</team><n>104</n><type>card</type><id>5194867</id></value><value><comment>y</comment><stats><ycards>1</ycards></stats><event_incident_typefk>505</event_incident_typefk><elapsed>86</elapsed><card_type>y</card_type><subtype>Unsportsmanlike Cond</subtype><player1>239350</player1><sortorder>1</sortorder><team>7878</team><n>471</n><type>card</type><id>5195202</id></value></card>
    claim:
    - '@id': tables/match#col-card-description
      '@type': Claim
      statement: the cards given in the match
      about: tables/match#col-card
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#match-card]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/match#col-cross
    '@type': Column
    name: cross
    belongsToTable: tables/match
    sqlType: text
    position: 83
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: match.cross
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 11762
      distinctCount: 8466
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: <cross />
      maxValue: <cross><value><stats><crosses>1</crosses></stats><event_incident_typefk>7</event_incident_typefk><elapsed>9</elapsed><subtype>cross</subtype><player1>77690</player1><sortorder>0</sortorder><team>8668</team><n>306</n><type>cross</type><id>1792017</id></value><value><event_incident_typefk>123</event_incident_typefk><elapsed>10</elapsed><subtype>cross</subtype><sortorder>0</sortorder><team>8668</team><n>48</n><type>throwin</type><id>1792022</id></value><value><stats><corners>1</corners></stats><event_incident_typefk>329</event_incident_typefk><elapsed>10</elapsed><subtype>cross</subtype><player1>24846</player1><sortorder>3</sortorder><team>8668</team><n>282</n><type>corner</type><id>1792033</id></value><value><stats><corners>1</corners></stats><event_incident_typefk>329</event_incident_typefk><elapsed>10</elapsed><subtype>cross</subtype><player1>24846</player1><sortorder>5</sortorder><team>8668</team><n>279</n><type>corner</type><id>1792038</id></value><value><stats><corners>1</corners></stats><event_incident_typefk>329</event_incident_typefk><elapsed>11</elapsed><subtype>cross</subtype><player1>24846</player1><sortorder>1</sortorder><team>8668</team><n>322</n><type>corner</type><id>1792042</id></value><value><stats><crosses>1</crosses></stats><event_incident_typefk>7</event_incident_typefk><elapsed>12</elapsed><subtype>cross</subtype><player1>24728</player1><sortorder>4</sortorder><team>8559</team><n>301</n><type>cross</type><id>1792065</id></value><value><stats><crosses>1</crosses></stats><event_incident_typefk>7</event_incident_typefk><elapsed>13</elapsed><subtype>cross</subtype><player1>24728</player1><sortorder>3</sortorder><team>8559</team><n>284</n><type>cross</type><id>1792078</id></value><value><stats><crosses>1</crosses></stats><event_incident_typefk>7</event_incident_typefk><elapsed>24</elapsed><subtype>cross</subtype><player1>38856</player1><sortorder>1</sortorder><team>8559</team><n>289</n><type>cross</type><id>1792293</id></value><value><stats><crosses>1</crosses></stats><event_incident_typefk>7</event_incident_typefk><elapsed>24</elapsed><subtype>cross</subtype><player1>38856</player1><sortorder>2</sortorder><team>8559</team><n>346</n><type>cross</type><id>1792295</id></value><value><stats><crosses>1</crosses></stats><event_incident_typefk>7</event_incident_typefk><elapsed>25</elapsed><subtype>cross</subtype><player1>77690</player1><sortorder>2</sortorder><team>8668</team><n>318</n><type>cross</type><id>1792309</id></value><value><stats><crosses>1</crosses></stats><event_incident_typefk>7</event_incident_typefk><elapsed>28</elapsed><subtype>cross</subtype><player1>24846</player1><sortorder>0</sortorder><team>8668</team><n>345</n><type>cross</type><id>1792354</id></value><value><stats><crosses>1</crosses></stats><event_incident_typefk>7</event_incident_typefk><elapsed>29</elapsed><subtype>cross</subtype><player1>24023</player1><sortorder>0</sortorder><team>8668</team><n>290</n><type>cross</type><id>1792373</id></value><value><stats><crosses>1</crosses></stats><event_incident_typefk>7</event_incident_typefk><elapsed>35</elapsed><subtype>cross</subtype><player1>35532</player1><sortorder>2</sortorder><team>8559</team><n>288</n><type>cross</type><id>1792472</id></value><value><stats><crosses>1</crosses></stats><event_incident_typefk>7</event_incident_typefk><elapsed>41</elapsed><subtype>cross</subtype><player1>24780</player1><sortorder>1</sortorder><team>8559</team><n>299</n><type>cross</type><id>1792613</id></value><value><stats><crosses>1</crosses></stats><event_incident_typefk>7</event_incident_typefk><elapsed>42</elapsed><subtype>cross</subtype><player1>10491</player1><sortorder>2</sortorder><team>8668</team><n>342</n><type>cross</type><id>1792637</id></value><value><stats><crosses>1</crosses></stats><elapsed_plus>1</elapsed_plus><event_incident_typefk>7</event_incident_typefk><elapsed>45</elapsed><subtype>cross</subtype><player1>24846</player1><sortorder>0</sortorder><team>8668</team><n>308</n><type>cross</type><id>1792710</id></value><value><stats><crosses>1</crosses></stats><event_incident_typefk>7</event_incident_typefk><elapsed>48</elapsed><subtype>cross</subtype><player1>77690</player1><sortorder>1</sortorder><team>8668</team><n>362</n><type>cross</type><id>1792861</id></value><value><stats><crosses>1</crosses></stats><event_incident_typefk>7</event_incident_typefk><elapsed>55</elapsed><subtype>cross</subtype><player1>24846</player1><sortorder>2</sortorder><team>8668</team><n>360</n><type>cross</type><id>1793009</id></value><value><stats><crosses>1</crosses></stats><event_incident_typefk>7</event_incident_typefk><elapsed>57</elapsed><subtype>cross</subtype><player1>77690</player1><sortorder>0</sortorder><team>8668</team><n>292</n><type>cross</type><id>1793051</id></value><value><stats><corners>1</corners></stats><event_incident_typefk>329</event_incident_typefk><elapsed>60</elapsed><subtype>cross</subtype><player1>38856</player1><sortorder>3</sortorder><team>8559</team><n>326</n><type>corner</type><id>1793148</id></value><value><stats><corners>1</corners></stats><event_incident_typefk>329</event_incident_typefk><elapsed>61</elapsed><subtype>cross</subtype><player1>38856</player1><sortorder>0</sortorder><team>8559</team><n>328</n><type>corner</type><id>1793160</id></value><value><stats><corners>1</corners></stats><event_incident_typefk>329</event_incident_typefk><elapsed>63</elapsed><subtype>cross</subtype><player1>10491</player1><sortorder>0</sortorder><team>8668</team><n>361</n><type>corner</type><id>1793195</id></value><value><stats><crosses>1</crosses></stats><event_incident_typefk>7</event_incident_typefk><elapsed>67</elapsed><subtype>cross</subtype><player1>33048</player1><sortorder>0</sortorder><team>8559</team><n>331</n><type>cross</type><id>1793288</id></value><value><stats><crosses>1</crosses></stats><event_incident_typefk>7</event_incident_typefk><elapsed>70</elapsed><subtype>cross</subtype><player1>10491</player1><sortorder>0</sortorder><team>8668</team><n>304</n><type>cross</type><id>1793349</id></value><value><stats><crosses>1</crosses></stats><event_incident_typefk>7</event_incident_typefk><elapsed>71</elapsed><subtype>cross</subtype><player1>30876</player1><sortorder>0</sortorder><team>8668</team><n>363</n><type>cross</type><id>1793368</id></value><value><stats><crosses>1</crosses></stats><event_incident_typefk>7</event_incident_typefk><elapsed>73</elapsed><subtype>cross</subtype><player1>24846</player1><sortorder>0</sortorder><team>8668</team><n>312</n><type>cross</type><id>1793422</id></value><value><stats><crosses>1</crosses></stats><event_incident_typefk>7</event_incident_typefk><elapsed>74</elapsed><subtype>cross</subtype><player1>30753</player1><sortorder>3</sortorder><team>8559</team><n>359</n><type>cross</type><id>1793445</id></value><value><event_incident_typefk>123</event_incident_typefk><elapsed>77</elapsed><subtype>cross</subtype><sortorder>0</sortorder><team>8559</team><n>180</n><type>throwin</type><id>1793497</id></value><value><stats><crosses>1</crosses></stats><event_incident_typefk>7</event_incident_typefk><elapsed>81</elapsed><subtype>cross</subtype><player1>24006</player1><sortorder>0</sortorder><team>8668</team><n>370</n><type>cross</type><id>1793579</id></value><value><stats><crosses>1</crosses></stats><event_incident_typefk>7</event_incident_typefk><elapsed>84</elapsed><subtype>cross</subtype><player1>38856</player1><sortorder>2</sortorder><team>8559</team><n>374</n><type>cross</type><id>1793653</id></value><value><stats><crosses>1</crosses></stats><event_incident_typefk>7</event_incident_typefk><elapsed>86</elapsed><subtype>cross</subtype><player1>38856</player1><sortorder>1</sortorder><team>8559</team><n>319</n><type>cross</type><id>1793693</id></value><value><stats><crosses>1</crosses></stats><event_incident_typefk>7</event_incident_typefk><elapsed>87</elapsed><subtype>cross</subtype><player1>38856</player1><sortorder>0</sortorder><team>8559</team><n>344</n><type>cross</type><id>1793698</id></value><value><event_incident_typefk>123</event_incident_typefk><elapsed>88</elapsed><subtype>cross</subtype><sortorder>1</sortorder><team>8559</team><n>259</n><type>throwin</type><id>1793733</id></value><value><stats><crosses>1</crosses></stats><event_incident_typefk>7</event_incident_typefk><elapsed>90</elapsed><subtype>cross</subtype><player1>26454</player1><sortorder>0</sortorder><team>8559</team><n>335</n><type>cross</type><id>1793775</id></value><value><stats><crosses>1</crosses></stats><elapsed_plus>3</elapsed_plus><event_incident_typefk>7</event_incident_typefk><elapsed>90</elapsed><subtype>cross</subtype><player1>77690</player1><sortorder>0</sortorder><team>8668</team><n>321</n><type>cross</type><id>1793830</id></value></cross>
      frequentValue:
      - {'@type': ValueCount, storedValue: <cross />, valueRowCount: 5752}
      frequentValuesComplete: false
    claim:
    - '@id': tables/match#col-cross-description
      '@type': Claim
      statement: Balls sent into the opposition team's area from a wide position in the match
      about: tables/match#col-cross
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#match-cross]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/match#col-corner
    '@type': Column
    name: corner
    belongsToTable: tables/match
    sqlType: text
    position: 84
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: match.corner
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 11762
      distinctCount: 8465
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: <corner />
      maxValue: <corner><value><stats><corners>1</corners></stats><event_incident_typefk>873</event_incident_typefk><coordinates><value>45</value><value>69</value></coordinates><elapsed>3</elapsed><subtype>short_right</subtype><player1>469852</player1><sortorder>2</sortorder><team>9748</team><n>26</n><type>corner</type><id>4210241</id></value><value><stats><corners>1</corners></stats><event_incident_typefk>871</event_incident_typefk><coordinates><value>45</value><value>69</value></coordinates><elapsed>30</elapsed><subtype>short_left</subtype><player1>469852</player1><sortorder>1</sortorder><team>9748</team><n>142</n><type>corner</type><id>4210810</id></value><value><stats><corners>1</corners></stats><event_incident_typefk>869</event_incident_typefk><coordinates><value>1</value><value>69</value></coordinates><elapsed>63</elapsed><subtype>cross_right</subtype><player1>469852</player1><sortorder>1</sortorder><team>9748</team><n>307</n><type>corner</type><id>4211978</id></value><value><stats><corners>1</corners></stats><event_incident_typefk>871</event_incident_typefk><coordinates><value>45</value><value>69</value></coordinates><elapsed>72</elapsed><subtype>short_left</subtype><player1>33744</player1><sortorder>2</sortorder><team>9748</team><n>369</n><type>corner</type><id>4212206</id></value><value><stats><corners>1</corners></stats><elapsed_plus>1</elapsed_plus><event_incident_typefk>867</event_incident_typefk><coordinates><value>45</value><value>69</value></coordinates><elapsed>90</elapsed><subtype>cross_left</subtype><player1>469852</player1><sortorder>7</sortorder><team>9748</team><n>468</n><type>corner</type><id>4212620</id></value></corner>
      frequentValue:
      - {'@type': ValueCount, storedValue: <corner />, valueRowCount: 5753}
      frequentValuesComplete: false
    claim:
    - '@id': tables/match#col-corner-description
      '@type': Claim
      statement: Ball goes out of play for a corner kick in the match
      about: tables/match#col-corner
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#match-corner]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/match#col-possession
    '@type': Column
    name: possession
    belongsToTable: tables/match
    sqlType: text
    position: 85
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: match.possession
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 11762
      distinctCount: 8420
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: <possession />
      maxValue: <possession><value><comment>92</comment><stats><homepos>92</homepos><awaypos>8</awaypos></stats><event_incident_typefk>352</event_incident_typefk><elapsed>6</elapsed><subtype>possession</subtype><sortorder>0</sortorder><awaypos>8</awaypos><homepos>92</homepos><n>27</n><type>special</type><id>5612116</id></value><value><comment>81</comment><stats><homepos>81</homepos><awaypos>19</awaypos></stats><event_incident_typefk>352</event_incident_typefk><elapsed>10</elapsed><subtype>possession</subtype><sortorder>0</sortorder><awaypos>19</awaypos><homepos>81</homepos><n>50</n><type>special</type><id>5612206</id></value><value><comment>68</comment><stats><homepos>68</homepos><awaypos>32</awaypos></stats><event_incident_typefk>352</event_incident_typefk><elapsed>15</elapsed><subtype>possession</subtype><sortorder>0</sortorder><awaypos>32</awaypos><homepos>68</homepos><n>82</n><type>special</type><id>5612331</id></value><value><comment>64</comment><stats><homepos>64</homepos><awaypos>36</awaypos></stats><event_incident_typefk>352</event_incident_typefk><elapsed>20</elapsed><subtype>possession</subtype><sortorder>0</sortorder><awaypos>36</awaypos><homepos>64</homepos><n>105</n><type>special</type><id>5612449</id></value><value><comment>59</comment><stats><homepos>59</homepos><awaypos>41</awaypos></stats><event_incident_typefk>352</event_incident_typefk><elapsed>25</elapsed><subtype>possession</subtype><sortorder>1</sortorder><awaypos>41</awaypos><homepos>59</homepos><n>117</n><type>special</type><id>5612547</id></value><value><comment>63</comment><stats><homepos>63</homepos><awaypos>37</awaypos></stats><event_incident_typefk>352</event_incident_typefk><elapsed>30</elapsed><subtype>possession</subtype><sortorder>2</sortorder><awaypos>37</awaypos><homepos>63</homepos><n>140</n><type>special</type><id>5612666</id></value><value><comment>64</comment><stats><homepos>64</homepos><awaypos>36</awaypos></stats><event_incident_typefk>352</event_incident_typefk><elapsed>35</elapsed><subtype>possession</subtype><sortorder>2</sortorder><awaypos>36</awaypos><homepos>64</homepos><n>164</n><type>special</type><id>5612777</id></value><value><comment>59</comment><stats><homepos>59</homepos><awaypos>41</awaypos></stats><event_incident_typefk>352</event_incident_typefk><elapsed>40</elapsed><subtype>possession</subtype><sortorder>5</sortorder><awaypos>41</awaypos><homepos>59</homepos><n>184</n><type>special</type><id>5612914</id></value><value><comment>58</comment><stats><homepos>58</homepos><awaypos>42</awaypos></stats><elapsed_plus>1</elapsed_plus><event_incident_typefk>352</event_incident_typefk><elapsed>45</elapsed><subtype>possession</subtype><sortorder>0</sortorder><awaypos>42</awaypos><homepos>58</homepos><n>191</n><type>special</type><id>5613011</id></value><value><comment>60</comment><stats><homepos>60</homepos><awaypos>40</awaypos></stats><event_incident_typefk>352</event_incident_typefk><elapsed>50</elapsed><subtype>possession</subtype><sortorder>1</sortorder><awaypos>40</awaypos><homepos>60</homepos><n>210</n><type>special</type><id>5613202</id></value><value><comment>58</comment><stats><homepos>58</homepos><awaypos>42</awaypos></stats><event_incident_typefk>352</event_incident_typefk><elapsed>55</elapsed><subtype>possession</subtype><sortorder>0</sortorder><awaypos>42</awaypos><homepos>58</homepos><n>217</n><type>special</type><id>5613256</id></value><value><comment>55</comment><stats><homepos>55</homepos><awaypos>45</awaypos></stats><event_incident_typefk>352</event_incident_typefk><elapsed>60</elapsed><subtype>possession</subtype><sortorder>2</sortorder><awaypos>45</awaypos><homepos>55</homepos><n>263</n><type>special</type><id>5613382</id></value><value><comment>56</comment><stats><homepos>56</homepos><awaypos>44</awaypos></stats><event_incident_typefk>352</event_incident_typefk><elapsed>65</elapsed><subtype>possession</subtype><sortorder>3</sortorder><awaypos>44</awaypos><homepos>56</homepos><n>284</n><type>special</type><id>5613503</id></value><value><comment>57</comment><stats><homepos>57</homepos><awaypos>43</awaypos></stats><event_incident_typefk>352</event_incident_typefk><elapsed>70</elapsed><subtype>possession</subtype><sortorder>0</sortorder><awaypos>43</awaypos><homepos>57</homepos><n>301</n><type>special</type><id>5613625</id></value><value><comment>58</comment><stats><homepos>58</homepos><awaypos>42</awaypos></stats><event_incident_typefk>352</event_incident_typefk><elapsed>75</elapsed><subtype>possession</subtype><sortorder>0</sortorder><awaypos>42</awaypos><homepos>58</homepos><n>324</n><type>special</type><id>5613726</id></value><value><comment>59</comment><stats><homepos>59</homepos><awaypos>41</awaypos></stats><event_incident_typefk>352</event_incident_typefk><elapsed>80</elapsed><subtype>possession</subtype><sortorder>0</sortorder><awaypos>41</awaypos><homepos>59</homepos><n>345</n><type>special</type><id>5613846</id></value><value><comment>58</comment><stats><homepos>58</homepos><awaypos>42</awaypos></stats><event_incident_typefk>352</event_incident_typefk><elapsed>85</elapsed><subtype>possession</subtype><sortorder>1</sortorder><awaypos>42</awaypos><homepos>58</homepos><n>379</n><type>special</type><id>5613945</id></value><value><comment>60</comment><stats><homepos>60</homepos><awaypos>40</awaypos></stats><event_incident_typefk>352</event_incident_typefk><elapsed>90</elapsed><subtype>possession</subtype><sortorder>0</sortorder><awaypos>40</awaypos><homepos>60</homepos><n>393</n><type>special</type><id>5614085</id></value><value><comment>60</comment><stats><homepos>60</homepos><awaypos>40</awaypos></stats><elapsed_plus>4</elapsed_plus><event_incident_typefk>352</event_incident_typefk><elapsed>90</elapsed><subtype>possession</subtype><sortorder>9</sortorder><awaypos>40</awaypos><homepos>60</homepos><n>414</n><type>special</type><id>5614167</id></value></possession>
      frequentValue:
      - {'@type': ValueCount, storedValue: <possession />, valueRowCount: 5798}
      frequentValuesComplete: false
    claim:
    - '@id': tables/match#col-possession-description
      '@type': Claim
      statement: The duration from a player taking over the ball in the match
      about: tables/match#col-possession
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#match-possession]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/match#col-b365h
    '@type': Column
    name: b365h
    belongsToTable: tables/match
    sqlType: real
    position: 86
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: match.b365h
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 3387
      distinctCount: 121
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.04', '@type': 'xsd:decimal'}
      maxValue: {'@value': '26.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/match#col-b365h-description
      '@type': Claim
      statement: Betting odds for a home win from bookmaker B365.
      about: tables/match#col-b365h
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/match#col-b365h-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing them has no meaningful interpretation.'
      about: tables/match#col-b365h
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-b365d
    '@type': Column
    name: b365d
    belongsToTable: tables/match
    sqlType: real
    position: 87
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: match.b365d
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 3387
      distinctCount: 72
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.4', '@type': 'xsd:decimal'}
      maxValue: {'@value': '17.0', '@type': 'xsd:decimal'}
      frequentValue:
      - {'@type': ValueCount, storedValue: {'@value': '3.4', '@type': 'xsd:decimal'}, valueRowCount: 3055}
      - {'@type': ValueCount, storedValue: {'@value': '3.3', '@type': 'xsd:decimal'}, valueRowCount: 2532}
      - {'@type': ValueCount, storedValue: {'@value': '3.5', '@type': 'xsd:decimal'}, valueRowCount: 2120}
      - {'@type': ValueCount, storedValue: {'@value': '3.6', '@type': 'xsd:decimal'}, valueRowCount: 1666}
      - {'@type': ValueCount, storedValue: {'@value': '3.25', '@type': 'xsd:decimal'}, valueRowCount: 1664}
      - {'@type': ValueCount, storedValue: {'@value': '3.2', '@type': 'xsd:decimal'}, valueRowCount: 1652}
      - {'@type': ValueCount, storedValue: {'@value': '3.1', '@type': 'xsd:decimal'}, valueRowCount: 1324}
      - {'@type': ValueCount, storedValue: {'@value': '3.75', '@type': 'xsd:decimal'}, valueRowCount: 1093}
      - {'@type': ValueCount, storedValue: {'@value': '4.0', '@type': 'xsd:decimal'}, valueRowCount: 963}
      - {'@type': ValueCount, storedValue: {'@value': '3.0', '@type': 'xsd:decimal'}, valueRowCount: 807}
      frequentValuesComplete: false
    claim:
    - '@id': tables/match#col-b365d-description
      '@type': Claim
      statement: Betting odds for a draw from bookmaker B365.
      about: tables/match#col-b365d
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/match#col-b365d-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing them has no meaningful interpretation.'
      about: tables/match#col-b365d
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-b365a
    '@type': Column
    name: b365a
    belongsToTable: tables/match
    sqlType: real
    position: 88
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: match.b365a
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 3387
      distinctCount: 115
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.08', '@type': 'xsd:decimal'}
      maxValue: {'@value': '51.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/match#col-b365a-description
      '@type': Claim
      statement: Betting odds for an away win from bookmaker B365.
      about: tables/match#col-b365a
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/match#col-b365a-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing them has no meaningful interpretation.'
      about: tables/match#col-b365a
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-bwh
    '@type': Column
    name: bwh
    belongsToTable: tables/match
    sqlType: real
    position: 89
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: match.bwh
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 3404
      distinctCount: 237
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.03', '@type': 'xsd:decimal'}
      maxValue: {'@value': '34.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/match#col-bwh-description
      '@type': Claim
      statement: Betting odds for a home win from bookmaker BW.
      about: tables/match#col-bwh
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/match#col-bwh-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing them has no meaningful interpretation.'
      about: tables/match#col-bwh
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-bwd
    '@type': Column
    name: bwd
    belongsToTable: tables/match
    sqlType: real
    position: 90
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: match.bwd
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 3404
      distinctCount: 133
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.65', '@type': 'xsd:decimal'}
      maxValue: {'@value': '19.5', '@type': 'xsd:decimal'}
      frequentValue:
      - {'@type': ValueCount, storedValue: {'@value': '3.3', '@type': 'xsd:decimal'}, valueRowCount: 2339}
      - {'@type': ValueCount, storedValue: {'@value': '3.2', '@type': 'xsd:decimal'}, valueRowCount: 2276}
      - {'@type': ValueCount, storedValue: {'@value': '3.4', '@type': 'xsd:decimal'}, valueRowCount: 2166}
      - {'@type': ValueCount, storedValue: {'@value': '3.25', '@type': 'xsd:decimal'}, valueRowCount: 1961}
      - {'@type': ValueCount, storedValue: {'@value': '3.5', '@type': 'xsd:decimal'}, valueRowCount: 1493}
      - {'@type': ValueCount, storedValue: {'@value': '3.1', '@type': 'xsd:decimal'}, valueRowCount: 1458}
      - {'@type': ValueCount, storedValue: {'@value': '3.6', '@type': 'xsd:decimal'}, valueRowCount: 1057}
      - {'@type': ValueCount, storedValue: {'@value': '3.0', '@type': 'xsd:decimal'}, valueRowCount: 765}
      - {'@type': ValueCount, storedValue: {'@value': '4.0', '@type': 'xsd:decimal'}, valueRowCount: 557}
      - {'@type': ValueCount, storedValue: {'@value': '3.7', '@type': 'xsd:decimal'}, valueRowCount: 506}
      frequentValuesComplete: false
    claim:
    - '@id': tables/match#col-bwd-description
      '@type': Claim
      statement: Betting odds for a draw from bookmaker BW.
      about: tables/match#col-bwd
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/match#col-bwd-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing them has no meaningful interpretation.'
      about: tables/match#col-bwd
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-bwa
    '@type': Column
    name: bwa
    belongsToTable: tables/match
    sqlType: real
    position: 91
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: match.bwa
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 3404
      distinctCount: 261
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.1', '@type': 'xsd:decimal'}
      maxValue: {'@value': '51.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/match#col-bwa-description
      '@type': Claim
      statement: Betting odds for an away win from bookmaker BW.
      about: tables/match#col-bwa
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/match#col-bwa-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing them has no meaningful interpretation.'
      about: tables/match#col-bwa
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-iwh
    '@type': Column
    name: iwh
    belongsToTable: tables/match
    sqlType: real
    position: 92
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: match.iwh
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 3459
      distinctCount: 147
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.03', '@type': 'xsd:decimal'}
      maxValue: {'@value': '20.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/match#col-iwh-description
      '@type': Claim
      statement: Betting odds for a home win from bookmaker IW.
      about: tables/match#col-iwh
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/match#col-iwh-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing them has no meaningful interpretation.'
      about: tables/match#col-iwh
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-iwd
    '@type': Column
    name: iwd
    belongsToTable: tables/match
    sqlType: real
    position: 93
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: match.iwd
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 3459
      distinctCount: 73
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.5', '@type': 'xsd:decimal'}
      maxValue: {'@value': '11.0', '@type': 'xsd:decimal'}
      frequentValue:
      - {'@type': ValueCount, storedValue: {'@value': '3.3', '@type': 'xsd:decimal'}, valueRowCount: 4143}
      - {'@type': ValueCount, storedValue: {'@value': '3.2', '@type': 'xsd:decimal'}, valueRowCount: 3917}
      - {'@type': ValueCount, storedValue: {'@value': '3.1', '@type': 'xsd:decimal'}, valueRowCount: 2409}
      - {'@type': ValueCount, storedValue: {'@value': '3.4', '@type': 'xsd:decimal'}, valueRowCount: 1542}
      - {'@type': ValueCount, storedValue: {'@value': '3.5', '@type': 'xsd:decimal'}, valueRowCount: 1402}
      - {'@type': ValueCount, storedValue: {'@value': '3.0', '@type': 'xsd:decimal'}, valueRowCount: 903}
      - {'@type': ValueCount, storedValue: {'@value': '4.0', '@type': 'xsd:decimal'}, valueRowCount: 842}
      - {'@type': ValueCount, storedValue: {'@value': '3.6', '@type': 'xsd:decimal'}, valueRowCount: 772}
      - {'@type': ValueCount, storedValue: {'@value': '3.7', '@type': 'xsd:decimal'}, valueRowCount: 710}
      - {'@type': ValueCount, storedValue: {'@value': '3.9', '@type': 'xsd:decimal'}, valueRowCount: 642}
      frequentValuesComplete: false
    claim:
    - '@id': tables/match#col-iwd-description
      '@type': Claim
      statement: Betting odds for a draw from bookmaker IW.
      about: tables/match#col-iwd
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/match#col-iwd-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing them has no meaningful interpretation.'
      about: tables/match#col-iwd
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-iwa
    '@type': Column
    name: iwa
    belongsToTable: tables/match
    sqlType: real
    position: 94
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: match.iwa
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 3459
      distinctCount: 159
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.1', '@type': 'xsd:decimal'}
      maxValue: {'@value': '25.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/match#col-iwa-description
      '@type': Claim
      statement: Betting odds for an away win from bookmaker IW.
      about: tables/match#col-iwa
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/match#col-iwa-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing them has no meaningful interpretation.'
      about: tables/match#col-iwa
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-lbh
    '@type': Column
    name: lbh
    belongsToTable: tables/match
    sqlType: real
    position: 95
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: match.lbh
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 3423
      distinctCount: 129
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.04', '@type': 'xsd:decimal'}
      maxValue: {'@value': '26.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/match#col-lbh-description
      '@type': Claim
      statement: Betting odds for a home win from bookmaker LB.
      about: tables/match#col-lbh
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/match#col-lbh-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing them has no meaningful interpretation.'
      about: tables/match#col-lbh
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-lbd
    '@type': Column
    name: lbd
    belongsToTable: tables/match
    sqlType: real
    position: 96
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: match.lbd
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 3423
      distinctCount: 72
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.4', '@type': 'xsd:decimal'}
      maxValue: {'@value': '19.0', '@type': 'xsd:decimal'}
      frequentValue:
      - {'@type': ValueCount, storedValue: {'@value': '3.2', '@type': 'xsd:decimal'}, valueRowCount: 2846}
      - {'@type': ValueCount, storedValue: {'@value': '3.3', '@type': 'xsd:decimal'}, valueRowCount: 2640}
      - {'@type': ValueCount, storedValue: {'@value': '3.4', '@type': 'xsd:decimal'}, valueRowCount: 2609}
      - {'@type': ValueCount, storedValue: {'@value': '3.5', '@type': 'xsd:decimal'}, valueRowCount: 2073}
      - {'@type': ValueCount, storedValue: {'@value': '3.25', '@type': 'xsd:decimal'}, valueRowCount: 1847}
      - {'@type': ValueCount, storedValue: {'@value': '3.0', '@type': 'xsd:decimal'}, valueRowCount: 1335}
      - {'@type': ValueCount, storedValue: {'@value': '3.75', '@type': 'xsd:decimal'}, valueRowCount: 1204}
      - {'@type': ValueCount, storedValue: {'@value': '3.6', '@type': 'xsd:decimal'}, valueRowCount: 1148}
      - {'@type': ValueCount, storedValue: {'@value': '3.1', '@type': 'xsd:decimal'}, valueRowCount: 1023}
      - {'@type': ValueCount, storedValue: {'@value': '4.0', '@type': 'xsd:decimal'}, valueRowCount: 961}
      frequentValuesComplete: false
    claim:
    - '@id': tables/match#col-lbd-description
      '@type': Claim
      statement: Betting odds for a draw from bookmaker LB.
      about: tables/match#col-lbd
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/match#col-lbd-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing them has no meaningful interpretation.'
      about: tables/match#col-lbd
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-lba
    '@type': Column
    name: lba
    belongsToTable: tables/match
    sqlType: real
    position: 97
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: match.lba
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 3423
      distinctCount: 128
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.1', '@type': 'xsd:decimal'}
      maxValue: {'@value': '51.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/match#col-lba-description
      '@type': Claim
      statement: Betting odds for an away win from bookmaker LB.
      about: tables/match#col-lba
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/match#col-lba-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing them has no meaningful interpretation.'
      about: tables/match#col-lba
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-psh
    '@type': Column
    name: psh
    belongsToTable: tables/match
    sqlType: real
    position: 98
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: match.psh
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 14811
      distinctCount: 948
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.04', '@type': 'xsd:decimal'}
      maxValue: {'@value': '36.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/match#col-psh-description
      '@type': Claim
      statement: Betting odds for a home win from bookmaker PS.
      about: tables/match#col-psh
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/match#col-psh-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing odds across matches has no meaningful interpretation.'
      about: tables/match#col-psh
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-psd
    '@type': Column
    name: psd
    belongsToTable: tables/match
    sqlType: real
    position: 99
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: match.psd
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 14811
      distinctCount: 665
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '2.2', '@type': 'xsd:decimal'}
      maxValue: {'@value': '29.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/match#col-psd-description
      '@type': Claim
      statement: Betting odds for a draw from bookmaker PS.
      about: tables/match#col-psd
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/match#col-psd-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing odds across matches has no meaningful interpretation.'
      about: tables/match#col-psd
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-psa
    '@type': Column
    name: psa
    belongsToTable: tables/match
    sqlType: real
    position: 100
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: match.psa
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 14811
      distinctCount: 1475
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.09', '@type': 'xsd:decimal'}
      maxValue: {'@value': '47.5', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/match#col-psa-description
      '@type': Claim
      statement: Betting odds for an away win from bookmaker PS.
      about: tables/match#col-psa
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/match#col-psa-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing odds across matches has no meaningful interpretation.'
      about: tables/match#col-psa
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-whh
    '@type': Column
    name: whh
    belongsToTable: tables/match
    sqlType: real
    position: 101
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: match.whh
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 3408
      distinctCount: 125
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.02', '@type': 'xsd:decimal'}
      maxValue: {'@value': '26.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/match#col-whh-description
      '@type': Claim
      statement: Betting odds for a home win from bookmaker WH.
      about: tables/match#col-whh
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/match#col-whh-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing odds across matches has no meaningful interpretation.'
      about: tables/match#col-whh
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-whd
    '@type': Column
    name: whd
    belongsToTable: tables/match
    sqlType: real
    position: 102
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: match.whd
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 3408
      distinctCount: 78
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.02', '@type': 'xsd:decimal'}
      maxValue: {'@value': '17.0', '@type': 'xsd:decimal'}
      frequentValue:
      - {'@type': ValueCount, storedValue: {'@value': '3.2', '@type': 'xsd:decimal'}, valueRowCount: 3094}
      - {'@type': ValueCount, storedValue: {'@value': '3.1', '@type': 'xsd:decimal'}, valueRowCount: 2759}
      - {'@type': ValueCount, storedValue: {'@value': '3.3', '@type': 'xsd:decimal'}, valueRowCount: 2374}
      - {'@type': ValueCount, storedValue: {'@value': '3.4', '@type': 'xsd:decimal'}, valueRowCount: 1992}
      - {'@type': ValueCount, storedValue: {'@value': '3.5', '@type': 'xsd:decimal'}, valueRowCount: 1691}
      - {'@type': ValueCount, storedValue: {'@value': '3.0', '@type': 'xsd:decimal'}, valueRowCount: 1408}
      - {'@type': ValueCount, storedValue: {'@value': '3.25', '@type': 'xsd:decimal'}, valueRowCount: 1258}
      - {'@type': ValueCount, storedValue: {'@value': '3.6', '@type': 'xsd:decimal'}, valueRowCount: 1090}
      - {'@type': ValueCount, storedValue: {'@value': '4.0', '@type': 'xsd:decimal'}, valueRowCount: 976}
      - {'@type': ValueCount, storedValue: {'@value': '3.75', '@type': 'xsd:decimal'}, valueRowCount: 912}
      frequentValuesComplete: false
    claim:
    - '@id': tables/match#col-whd-description
      '@type': Claim
      statement: Betting odds for a draw from bookmaker WH.
      about: tables/match#col-whd
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/match#col-whd-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing odds across matches has no meaningful interpretation.'
      about: tables/match#col-whd
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-wha
    '@type': Column
    name: wha
    belongsToTable: tables/match
    sqlType: real
    position: 103
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: match.wha
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 3408
      distinctCount: 136
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.08', '@type': 'xsd:decimal'}
      maxValue: {'@value': '51.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/match#col-wha-description
      '@type': Claim
      statement: Betting odds for an away win from bookmaker WH.
      about: tables/match#col-wha
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/match#col-wha-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing odds across matches has no meaningful interpretation.'
      about: tables/match#col-wha
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-sjh
    '@type': Column
    name: sjh
    belongsToTable: tables/match
    sqlType: real
    position: 104
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: match.sjh
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 8882
      distinctCount: 137
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.04', '@type': 'xsd:decimal'}
      maxValue: {'@value': '23.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/match#col-sjh-description
      '@type': Claim
      statement: Betting odds for a home win from bookmaker SJ.
      about: tables/match#col-sjh
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/match#col-sjh-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing odds across matches has no meaningful interpretation.'
      about: tables/match#col-sjh
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-sjd
    '@type': Column
    name: sjd
    belongsToTable: tables/match
    sqlType: real
    position: 105
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: match.sjd
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 8882
      distinctCount: 79
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.4', '@type': 'xsd:decimal'}
      maxValue: {'@value': '15.0', '@type': 'xsd:decimal'}
      frequentValue:
      - {'@type': ValueCount, storedValue: {'@value': '3.4', '@type': 'xsd:decimal'}, valueRowCount: 2306}
      - {'@type': ValueCount, storedValue: {'@value': '3.25', '@type': 'xsd:decimal'}, valueRowCount: 1873}
      - {'@type': ValueCount, storedValue: {'@value': '3.5', '@type': 'xsd:decimal'}, valueRowCount: 1563}
      - {'@type': ValueCount, storedValue: {'@value': '3.2', '@type': 'xsd:decimal'}, valueRowCount: 1526}
      - {'@type': ValueCount, storedValue: {'@value': '3.3', '@type': 'xsd:decimal'}, valueRowCount: 1396}
      - {'@type': ValueCount, storedValue: {'@value': '3.6', '@type': 'xsd:decimal'}, valueRowCount: 1146}
      - {'@type': ValueCount, storedValue: {'@value': '3.0', '@type': 'xsd:decimal'}, valueRowCount: 983}
      - {'@type': ValueCount, storedValue: {'@value': '4.0', '@type': 'xsd:decimal'}, valueRowCount: 805}
      - {'@type': ValueCount, storedValue: {'@value': '3.75', '@type': 'xsd:decimal'}, valueRowCount: 723}
      - {'@type': ValueCount, storedValue: {'@value': '4.33', '@type': 'xsd:decimal'}, valueRowCount: 512}
      frequentValuesComplete: false
    claim:
    - '@id': tables/match#col-sjd-description
      '@type': Claim
      statement: Betting odds for a draw from bookmaker SJ.
      about: tables/match#col-sjd
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/match#col-sjd-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing odds across matches has no meaningful interpretation.'
      about: tables/match#col-sjd
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-sja
    '@type': Column
    name: sja
    belongsToTable: tables/match
    sqlType: real
    position: 106
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: match.sja
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 8882
      distinctCount: 132
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.1', '@type': 'xsd:decimal'}
      maxValue: {'@value': '41.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/match#col-sja-description
      '@type': Claim
      statement: Betting odds for an away win from bookmaker SJ.
      about: tables/match#col-sja
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/match#col-sja-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing odds across matches has no meaningful interpretation.'
      about: tables/match#col-sja
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-vch
    '@type': Column
    name: vch
    belongsToTable: tables/match
    sqlType: real
    position: 107
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: match.vch
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 3411
      distinctCount: 160
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.03', '@type': 'xsd:decimal'}
      maxValue: {'@value': '36.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/match#col-vch-description
      '@type': Claim
      statement: Betting odds for a home win from bookmaker VC.
      about: tables/match#col-vch
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/match#col-vch-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing odds across matches has no meaningful interpretation.'
      about: tables/match#col-vch
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-vcd
    '@type': Column
    name: vcd
    belongsToTable: tables/match
    sqlType: real
    position: 108
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: match.vcd
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 3411
      distinctCount: 82
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.62', '@type': 'xsd:decimal'}
      maxValue: {'@value': '26.0', '@type': 'xsd:decimal'}
      frequentValue:
      - {'@type': ValueCount, storedValue: {'@value': '3.4', '@type': 'xsd:decimal'}, valueRowCount: 2656}
      - {'@type': ValueCount, storedValue: {'@value': '3.3', '@type': 'xsd:decimal'}, valueRowCount: 2156}
      - {'@type': ValueCount, storedValue: {'@value': '3.5', '@type': 'xsd:decimal'}, valueRowCount: 2132}
      - {'@type': ValueCount, storedValue: {'@value': '3.6', '@type': 'xsd:decimal'}, valueRowCount: 1720}
      - {'@type': ValueCount, storedValue: {'@value': '3.25', '@type': 'xsd:decimal'}, valueRowCount: 1715}
      - {'@type': ValueCount, storedValue: {'@value': '3.2', '@type': 'xsd:decimal'}, valueRowCount: 1671}
      - {'@type': ValueCount, storedValue: {'@value': '4.0', '@type': 'xsd:decimal'}, valueRowCount: 895}
      - {'@type': ValueCount, storedValue: {'@value': '3.75', '@type': 'xsd:decimal'}, valueRowCount: 803}
      - {'@type': ValueCount, storedValue: {'@value': '3.8', '@type': 'xsd:decimal'}, valueRowCount: 745}
      - {'@type': ValueCount, storedValue: {'@value': '3.0', '@type': 'xsd:decimal'}, valueRowCount: 737}
      frequentValuesComplete: false
    claim:
    - '@id': tables/match#col-vcd-description
      '@type': Claim
      statement: Betting odds for a draw from bookmaker VC.
      about: tables/match#col-vcd
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/match#col-vcd-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing odds across matches has no meaningful interpretation.'
      about: tables/match#col-vcd
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-vca
    '@type': Column
    name: vca
    belongsToTable: tables/match
    sqlType: real
    position: 109
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: match.vca
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 3411
      distinctCount: 151
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.08', '@type': 'xsd:decimal'}
      maxValue: {'@value': '67.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/match#col-vca-description
      '@type': Claim
      statement: Betting odds for an away win from bookmaker VC.
      about: tables/match#col-vca
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/match#col-vca-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing odds across matches has no meaningful interpretation.'
      about: tables/match#col-vca
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-gbh
    '@type': Column
    name: gbh
    belongsToTable: tables/match
    sqlType: real
    position: 110
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: match.gbh
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 11817
      distinctCount: 159
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.05', '@type': 'xsd:decimal'}
      maxValue: {'@value': '21.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/match#col-gbh-description
      '@type': Claim
      statement: Betting odds for a home win from bookmaker GB.
      about: tables/match#col-gbh
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/match#col-gbh-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, so summing them across matches is not meaningful.'
      about: tables/match#col-gbh
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-gbd
    '@type': Column
    name: gbd
    belongsToTable: tables/match
    sqlType: real
    position: 111
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: match.gbd
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 11817
      distinctCount: 84
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.45', '@type': 'xsd:decimal'}
      maxValue: {'@value': '11.0', '@type': 'xsd:decimal'}
      frequentValue:
      - {'@type': ValueCount, storedValue: {'@value': '3.25', '@type': 'xsd:decimal'}, valueRowCount: 1890}
      - {'@type': ValueCount, storedValue: {'@value': '3.2', '@type': 'xsd:decimal'}, valueRowCount: 1779}
      - {'@type': ValueCount, storedValue: {'@value': '3.3', '@type': 'xsd:decimal'}, valueRowCount: 1429}
      - {'@type': ValueCount, storedValue: {'@value': '3.4', '@type': 'xsd:decimal'}, valueRowCount: 1315}
      - {'@type': ValueCount, storedValue: {'@value': '3.5', '@type': 'xsd:decimal'}, valueRowCount: 1035}
      - {'@type': ValueCount, storedValue: {'@value': '3.1', '@type': 'xsd:decimal'}, valueRowCount: 1023}
      - {'@type': ValueCount, storedValue: {'@value': '3.0', '@type': 'xsd:decimal'}, valueRowCount: 860}
      - {'@type': ValueCount, storedValue: {'@value': '3.75', '@type': 'xsd:decimal'}, valueRowCount: 683}
      - {'@type': ValueCount, storedValue: {'@value': '3.6', '@type': 'xsd:decimal'}, valueRowCount: 662}
      - {'@type': ValueCount, storedValue: {'@value': '4.0', '@type': 'xsd:decimal'}, valueRowCount: 532}
      frequentValuesComplete: false
    claim:
    - '@id': tables/match#col-gbd-description
      '@type': Claim
      statement: Betting odds for a draw from bookmaker GB.
      about: tables/match#col-gbd
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/match#col-gbd-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, so summing them across matches is not meaningful.'
      about: tables/match#col-gbd
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-gba
    '@type': Column
    name: gba
    belongsToTable: tables/match
    sqlType: real
    position: 112
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: match.gba
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 11817
      distinctCount: 172
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.12', '@type': 'xsd:decimal'}
      maxValue: {'@value': '34.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/match#col-gba-description
      '@type': Claim
      statement: Betting odds for an away win from bookmaker GB.
      about: tables/match#col-gba
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/match#col-gba-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, so summing them across matches is not meaningful.'
      about: tables/match#col-gba
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-bsh
    '@type': Column
    name: bsh
    belongsToTable: tables/match
    sqlType: real
    position: 113
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: match.bsh
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 11818
      distinctCount: 101
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.04', '@type': 'xsd:decimal'}
      maxValue: {'@value': '17.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/match#col-bsh-description
      '@type': Claim
      statement: Betting odds for a home win from bookmaker BS.
      about: tables/match#col-bsh
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/match#col-bsh-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, so summing them across matches is not meaningful.'
      about: tables/match#col-bsh
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-bsd
    '@type': Column
    name: bsd
    belongsToTable: tables/match
    sqlType: real
    position: 114
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: match.bsd
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 11818
      distinctCount: 59
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.33', '@type': 'xsd:decimal'}
      maxValue: {'@value': '13.0', '@type': 'xsd:decimal'}
      frequentValue:
      - {'@type': ValueCount, storedValue: {'@value': '3.25', '@type': 'xsd:decimal'}, valueRowCount: 1883}
      - {'@type': ValueCount, storedValue: {'@value': '3.3', '@type': 'xsd:decimal'}, valueRowCount: 1761}
      - {'@type': ValueCount, storedValue: {'@value': '3.4', '@type': 'xsd:decimal'}, valueRowCount: 1664}
      - {'@type': ValueCount, storedValue: {'@value': '3.2', '@type': 'xsd:decimal'}, valueRowCount: 1459}
      - {'@type': ValueCount, storedValue: {'@value': '3.1', '@type': 'xsd:decimal'}, valueRowCount: 1015}
      - {'@type': ValueCount, storedValue: {'@value': '3.5', '@type': 'xsd:decimal'}, valueRowCount: 993}
      - {'@type': ValueCount, storedValue: {'@value': '3.6', '@type': 'xsd:decimal'}, valueRowCount: 734}
      - {'@type': ValueCount, storedValue: {'@value': '3.0', '@type': 'xsd:decimal'}, valueRowCount: 604}
      - {'@type': ValueCount, storedValue: {'@value': '3.75', '@type': 'xsd:decimal'}, valueRowCount: 603}
      - {'@type': ValueCount, storedValue: {'@value': '4.0', '@type': 'xsd:decimal'}, valueRowCount: 571}
      frequentValuesComplete: false
    claim:
    - '@id': tables/match#col-bsd-description
      '@type': Claim
      statement: Betting odds for a draw from bookmaker BS.
      about: tables/match#col-bsd
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/match#col-bsd-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, so summing them across matches is not meaningful.'
      about: tables/match#col-bsd
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/match#col-bsa
    '@type': Column
    name: bsa
    belongsToTable: tables/match
    sqlType: real
    position: 115
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: match.bsa
    evidence: [references/database-schema#match]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25979
      nullCount: 11818
      distinctCount: 96
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.12', '@type': 'xsd:decimal'}
      maxValue: {'@value': '34.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/match#col-bsa-description
      '@type': Claim
      statement: Betting odds for an away win from bookmaker BS.
      about: tables/match#col-bsa
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/match#col-bsa-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, so summing them across matches is not meaningful.'
      about: tables/match#col-bsa
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#match, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [id]
foreignKey: [mappings/match-away-player-1-to-player, mappings/match-away-player-10-to-player, mappings/match-away-player-11-to-player, mappings/match-away-player-2-to-player, mappings/match-away-player-3-to-player, mappings/match-away-player-4-to-player, mappings/match-away-player-5-to-player, mappings/match-away-player-6-to-player, mappings/match-away-player-7-to-player, mappings/match-away-player-8-to-player, mappings/match-away-player-9-to-player, mappings/match-away-team-api-id-to-team, mappings/match-home-player-1-to-player, mappings/match-home-player-10-to-player, mappings/match-home-player-11-to-player, mappings/match-home-player-2-to-player, mappings/match-home-player-3-to-player, mappings/match-home-player-4-to-player, mappings/match-home-player-5-to-player, mappings/match-home-player-6-to-player, mappings/match-home-player-7-to-player, mappings/match-home-player-8-to-player, mappings/match-home-player-9-to-player, mappings/match-home-team-api-id-to-team]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 25979
alternateKey:
- '@id': tables/match#key-1
  '@type': Key
  label: Declared unique key match_api_id
  keyKind: alternate
  keyColumn: [tables/match#col-match-api-id]
  declared: true
  evidence: [references/database-schema#match]
claim:
- '@id': tables/match#row-meaning
  '@type': Claim
  statement: A single row represents one football match, including its teams, date, season, stage, goals, player lineups and positions, match events, and betting odds.
  about: tables/match
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#match, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/match#table-description
  '@type': Claim
  statement: The Match table contains records of football matches from various leagues and seasons. Each row stores match metadata, team identifiers, final scores, player lineup and on-field coordinates, detailed event data (goals, shots, cards, etc.), and betting odds from multiple bookmakers. The table covers multiple countries and leagues over several seasons.
  about: tables/match
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#match, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/match#gap-1
  '@type': KnowledgeGap
  label: Meaning of player position coordinates
  description: What do the values in the home_player_X* and away_player_X* columns represent?
  scope: scopes/snapshot-v1
  about: [tables/match#col-home-player-x1, tables/match#col-home-player-x2, tables/match#col-home-player-x3, tables/match#col-home-player-x4, tables/match#col-home-player-x5, tables/match#col-home-player-x6, tables/match#col-home-player-x7, tables/match#col-home-player-x8, tables/match#col-home-player-x9, tables/match#col-home-player-x10, tables/match#col-home-player-x11, tables/match#col-away-player-x1, tables/match#col-away-player-x2, tables/match#col-away-player-x3, tables/match#col-away-player-x4, tables/match#col-away-player-x5, tables/match#col-away-player-x6, tables/match#col-away-player-x7, tables/match#col-away-player-x8, tables/match#col-away-player-x9, tables/match#col-away-player-x10, tables/match#col-away-player-x11]
- '@id': tables/match#gap-2
  '@type': KnowledgeGap
  label: Meaning of player position coordinates
  description: What do the values in the home_player_Y* and away_player_Y* columns represent?
  scope: scopes/snapshot-v1
  about: [tables/match#col-home-player-y1, tables/match#col-home-player-y2, tables/match#col-home-player-y3, tables/match#col-home-player-y4, tables/match#col-home-player-y5, tables/match#col-home-player-y6, tables/match#col-home-player-y7, tables/match#col-home-player-y8, tables/match#col-home-player-y9, tables/match#col-home-player-y10, tables/match#col-home-player-y11, tables/match#col-away-player-y1, tables/match#col-away-player-y2, tables/match#col-away-player-y3, tables/match#col-away-player-y4, tables/match#col-away-player-y5, tables/match#col-away-player-y6, tables/match#col-away-player-y7, tables/match#col-away-player-y8, tables/match#col-away-player-y9, tables/match#col-away-player-y10, tables/match#col-away-player-y11]
- '@id': tables/match#gap-3
  '@type': KnowledgeGap
  label: Unit of betting odds
  description: Which unit or scale do the betting odds columns use?
  scope: scopes/snapshot-v1
  about: [tables/match#col-b365h, tables/match#col-b365d, tables/match#col-b365a, tables/match#col-bwh, tables/match#col-bwd, tables/match#col-bwa, tables/match#col-iwh, tables/match#col-iwd, tables/match#col-iwa, tables/match#col-lbh, tables/match#col-lbd, tables/match#col-lba, tables/match#col-psh, tables/match#col-psd, tables/match#col-psa, tables/match#col-whh, tables/match#col-whd, tables/match#col-wha, tables/match#col-sjh, tables/match#col-sjd, tables/match#col-sja, tables/match#col-vch, tables/match#col-vcd, tables/match#col-vca, tables/match#col-gbh, tables/match#col-gbd, tables/match#col-gba, tables/match#col-bsh, tables/match#col-bsd, tables/match#col-bsa]
- '@id': tables/match#gap-5
  '@type': KnowledgeGap
  label: Meaning of season values
  description: What do the values in `match.season` represent?
  scope: scopes/snapshot-v1
  about: [tables/match#col-season]
---

# Table `match`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one football match, including its teams, date, season, stage, goals, player lineups and positions, match events, and betting odds.
- **table description** (candidate, hypothesized, model-proposal): The Match table contains records of football matches from various leagues and seasons. Each row stores match metadata, team identifiers, final scores, player lineup and on-field coordinates, detailed event data (goals, shots, cards, etc.), and betting odds from multiple bookmakers. The table covers multiple countries and leagues over several seasons.

Each row is one [football match](../concepts/football-match.md) (candidate): A football match is a game between a home team and an away team on a date, with goals, player lineups, match events, and betting odds.

Rows: 25979.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | bigint | PK | 0 | 25979 | 1 | 25979 |  | the unique id for matches (accepted, documented, verbatim) |
| `country_id` | bigint | ref | 0 | 11 | 1 | 24558 |  | Identifier of the country where the match took place, referencing the Country table. (candidate, hypothesized, model-proposal) <br> refers to concept [country](../concepts/country.md): country where the match took place (candidate); a country is named by `country.name` |
| `league_id` | bigint | ref | 0 | 11 | 1 | 24558 |  | Identifier of the league in which the match was played, referencing the League table. (candidate, hypothesized, model-proposal) <br> refers to concept [league](../concepts/league.md): league in which the match was played (candidate); a league is named by `league.name` |
| `season` | text |  | 0 | 8 | 2008/2009 (as text) | 2015/2016 (as text) | all 8 values: `2008/2009` (3326), `2015/2016` (3326), `2014/2015` (3325), `2010/2011` (3260), `2012/2013` (3260), `2009/2010` (3230), `2011/2012` (3220), `2013/2014` (3032) | the season of the match (accepted, documented, verbatim) |
| `stage` | bigint |  | 0 | 38 | 1 | 38 |  | the stage of the match (accepted, documented, verbatim) |
| `date` | text |  | 0 | 1694 | 2008-07-18 00:00:00 | 2016-05-25 00:00:00 |  | the date of the match (accepted, documented, verbatim) |
| `match_api_id` | bigint |  | 0 | 25979 | 483129 | 2216672 |  | the id of the match api (accepted, documented, verbatim) |
| `home_team_api_id` | bigint | FK | 0 | 299 | 1601 | 274581 |  | the id of the home team api (accepted, documented, verbatim) <br> refers to concept [team](../concepts/team.md): home team of the match (candidate); a team is named by `team.team_long_name`, `team.team_short_name` |
| `away_team_api_id` | bigint | FK | 0 | 299 | 1601 | 274581 |  | the id of the away team api (accepted, documented, verbatim) <br> refers to concept [team](../concepts/team.md): away team of the match (candidate); a team is named by `team.team_long_name`, `team.team_short_name` |
| `home_team_goal` | bigint |  | 0 | 11 | 0 | 10 | 10 most frequent of 11 values, 99% of the non-NULL rows: `1` (8400), `2` (6339), `0` (5896), `3` (3288), `4` (1385), `5` (457), `6` (161), `7` (38), `8` (9), `9` (4) | the goal of the home team (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The number of goals scored by the home team in a match is a count that can be summed across matches. (candidate, hypothesized, model-proposal, data check not-possible) |
| `away_team_goal` | bigint |  | 0 | 10 | 0 | 9 | all 10 values: `1` (8989), `0` (8687), `2` (5146), `3` (2145), `4` (718), `5` (215), `6` (63), `7` (10), `8` (5), `9` (1) | the goal of the away team (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The number of goals scored by the away team in a match is a count that can be summed across matches. (candidate, hypothesized, model-proposal, data check not-possible) |
| `home_player_x1` | bigint |  | 1821 | 3 | 0 | 2 | all 3 values: `1` (24146), `0` (11), `2` (1) | X-coordinate on the pitch for the first home player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `home_player_x2` | bigint |  | 1821 | 9 | 0 | 8 | all 9 values: `2` (22229), `3` (1414), `1` (258), `4` (188), `6` (31), `8` (19), `0` (11), `5` (6), `7` (2) | X-coordinate on the pitch for the second home player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `home_player_x3` | bigint |  | 1832 | 8 | 1 | 8 | all 8 values: `4` (22575), `5` (920), `6` (274), `3` (257), `8` (70), `2` (33), `7` (17), `1` (1) | X-coordinate on the pitch for the third home player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `home_player_x4` | bigint |  | 1832 | 7 | 2 | 8 | all 7 values: `6` (21967), `7` (1409), `8` (313), `5` (264), `2` (93), `4` (92), `3` (9) | X-coordinate on the pitch for the fourth home player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `home_player_x5` | bigint |  | 1832 | 9 | 1 | 9 | all 9 values: `8` (22056), `1` (796), `2` (690), `7` (253), `6` (175), `4` (120), `5` (27), `3` (24), `9` (6) | X-coordinate on the pitch for the fifth home player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `home_player_x6` | bigint |  | 1832 | 9 | 1 | 9 | all 9 values: `4` (7549), `2` (7245), `3` (6034), `5` (1960), `1` (932), `9` (255), `6` (121), `7` (37), `8` (14) | X-coordinate on the pitch for the sixth home player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `home_player_x7` | bigint |  | 1832 | 9 | 1 | 9 | all 9 values: `4` (8073), `6` (7526), `5` (5998), `3` (1543), `2` (796), `7` (161), `8` (41), `9` (7), `1` (2) | X-coordinate on the pitch for the seventh home player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `home_player_x8` | bigint |  | 1832 | 9 | 1 | 9 | all 9 values: `6` (8069), `3` (6302), `7` (5991), `5` (1603), `8` (828), `4` (747), `2` (584), `9` (17), `1` (6) | X-coordinate on the pitch for the eighth home player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `home_player_x9` | bigint |  | 1832 | 9 | 1 | 9 | all 9 values: `8` (7757), `5` (7686), `3` (4738), `7` (1524), `4` (826), `9` (809), `6` (756), `2` (45), `1` (6) | X-coordinate on the pitch for the ninth home player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `home_player_x10` | bigint |  | 1832 | 9 | 1 | 9 | all 9 values: `4` (9696), `7` (6357), `5` (5522), `9` (921), `6` (874), `8` (682), `3` (76), `1` (10), `2` (9) | X-coordinate on the pitch for the tenth home player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `home_player_x11` | bigint |  | 1832 | 6 | 1 | 7 | all 6 values: `6` (9796), `5` (9571), `7` (4654), `4` (65), `3` (59), `1` (2) | X-coordinate on the pitch for the eleventh home player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `away_player_x1` | bigint |  | 1832 | 3 | 1 | 6 | all 3 values: `1` (24144), `2` (2), `6` (1) | X-coordinate on the pitch for the first away player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `away_player_x2` | bigint |  | 1832 | 8 | 1 | 8 | all 8 values: `2` (22109), `3` (1469), `1` (329), `4` (175), `6` (28), `8` (28), `5` (7), `7` (2) | X-coordinate on the pitch for the second away player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `away_player_x3` | bigint |  | 1832 | 8 | 2 | 9 | all 8 values: `4` (22465), `5` (967), `3` (331), `6` (271), `8` (65), `2` (34), `7` (13), `9` (1) | X-coordinate on the pitch for the third away player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `away_player_x4` | bigint |  | 1832 | 8 | 1 | 8 | all 8 values: `6` (21856), `7` (1468), `5` (331), `8` (325), `2` (88), `4` (69), `3` (7), `1` (3) | X-coordinate on the pitch for the fourth away player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `away_player_x5` | bigint |  | 1832 | 9 | 1 | 9 | all 9 values: `8` (21915), `1` (837), `2` (695), `7` (321), `6` (175), `4` (152), `3` (21), `5` (19), `9` (12) | X-coordinate on the pitch for the fifth away player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `away_player_x6` | bigint |  | 1832 | 9 | 1 | 9 | all 9 values: `4` (7564), `2` (6865), `3` (6038), `5` (1978), `1` (1214), `9` (322), `6` (117), `7` (37), `8` (12) | X-coordinate on the pitch for the sixth away player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `away_player_x7` | bigint |  | 1832 | 9 | 1 | 9 | all 9 values: `4` (7637), `6` (7530), `5` (6022), `3` (1868), `2` (914), `7` (137), `8` (35), `1` (3), `9` (1) | X-coordinate on the pitch for the seventh away player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `away_player_x8` | bigint |  | 1832 | 9 | 1 | 9 | all 9 values: `6` (7621), `3` (6268), `7` (6007), `5` (1894), `4` (905), `8` (858), `2` (574), `9` (17), `1` (3) | X-coordinate on the pitch for the eighth away player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `away_player_x9` | bigint |  | 1833 | 9 | 1 | 9 | all 9 values: `5` (7525), `8` (7350), `3` (4749), `7` (1823), `6` (929), `4` (879), `9` (847), `2` (39), `1` (5) | X-coordinate on the pitch for the ninth away player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `away_player_x10` | bigint |  | 1833 | 9 | 1 | 9 | all 9 values: `4` (9193), `7` (6332), `5` (5544), `9` (1206), `6` (921), `8` (840), `3` (97), `2` (8), `1` (5) | X-coordinate on the pitch for the tenth away player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `away_player_x11` | bigint |  | 1839 | 6 | 3 | 8 | all 6 values: `5` (10043), `6` (9322), `7` (4664), `4` (61), `3` (49), `8` (1) | X-coordinate on the pitch for the eleventh away player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `home_player_y1` | bigint |  | 1821 | 3 | 0 | 3 | all 3 values: `1` (24146), `0` (11), `3` (1) | Y-coordinate on the pitch for the first home player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `home_player_y2` | bigint |  | 1821 | 2 | 0 | 3 | all 2 values: `3` (24147), `0` (11) | Y-coordinate on the pitch for the second home player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `home_player_y3` | bigint |  | 1832 | 2 | 3 | 5 | all 2 values: `3` (24146), `5` (1) | Y-coordinate on the pitch for the third home player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `home_player_y4` | bigint |  | 1832 | 2 | 3 | 5 | all 2 values: `3` (24142), `5` (5) | Y-coordinate on the pitch for the fourth home player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `home_player_y5` | bigint |  | 1832 | 5 | 3 | 8 | all 5 values: `3` (22691), `7` (1403), `5` (45), `6` (7), `8` (1) | Y-coordinate on the pitch for the fifth home player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `home_player_y6` | bigint |  | 1832 | 6 | 3 | 9 | all 6 values: `7` (14027), `6` (7967), `5` (1793), `3` (288), `8` (69), `9` (3) | Y-coordinate on the pitch for the sixth home player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `home_player_y7` | bigint |  | 1832 | 6 | 3 | 9 | all 6 values: `7` (15634), `6` (7016), `5` (795), `8` (694), `9` (5), `3` (3) | Y-coordinate on the pitch for the seventh home player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `home_player_y8` | bigint |  | 1832 | 7 | 3 | 10 | all 7 values: `7` (15943), `8` (7194), `6` (519), `5` (463), `9` (21), `3` (6), `10` (1) | Y-coordinate on the pitch for the eighth home player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `home_player_y9` | bigint |  | 1832 | 6 | 1 | 10 | all 6 values: `7` (10024), `8` (8041), `10` (4772), `9` (1247), `6` (62), `1` (1) | Y-coordinate on the pitch for the ninth home player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `home_player_y10` | bigint |  | 1832 | 7 | 3 | 11 | all 7 values: `10` (13568), `8` (7083), `9` (1516), `7` (1188), `11` (711), `6` (80), `3` (1) | Y-coordinate on the pitch for the tenth home player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `home_player_y11` | bigint |  | 1832 | 4 | 1 | 11 | all 4 values: `10` (13567), `11` (10577), `1` (2), `3` (1) | Y-coordinate on the pitch for the eleventh home player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `away_player_y1` | bigint |  | 1832 | 2 | 1 | 3 | all 2 values: `1` (24144), `3` (3) | Y-coordinate on the pitch for the first away player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `away_player_y2` | bigint |  | 1832 | 1 | 3 | 3 | the only value: `3` (24147) | Y-coordinate on the pitch for the second away player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `away_player_y3` | bigint |  | 1832 | 2 | 3 | 7 | all 2 values: `3` (24146), `7` (1) | Y-coordinate on the pitch for the third away player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `away_player_y4` | bigint |  | 1832 | 3 | 3 | 7 | all 3 values: `3` (24145), `5` (1), `7` (1) | Y-coordinate on the pitch for the fourth away player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `away_player_y5` | bigint |  | 1832 | 5 | 3 | 9 | all 5 values: `3` (22645), `7` (1448), `5` (38), `6` (15), `9` (1) | Y-coordinate on the pitch for the fifth away player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `away_player_y6` | bigint |  | 1832 | 7 | 3 | 10 | all 7 values: `7` (13954), `6` (8054), `5` (1715), `3` (350), `8` (70), `9` (3), `10` (1) | Y-coordinate on the pitch for the sixth away player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `away_player_y7` | bigint |  | 1832 | 7 | 3 | 10 | all 7 values: `7` (15607), `6` (7037), `8` (772), `5` (725), `3` (3), `9` (2), `10` (1) | Y-coordinate on the pitch for the seventh away player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `away_player_y8` | bigint |  | 1832 | 7 | 3 | 10 | all 7 values: `7` (15903), `8` (7265), `6` (541), `5` (412), `9` (22), `10` (3), `3` (1) | Y-coordinate on the pitch for the eighth away player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `away_player_y9` | bigint |  | 1833 | 7 | 5 | 11 | all 7 values: `7` (10043), `8` (8057), `10` (4767), `9` (1199), `6` (78), `5` (1), `11` (1) | Y-coordinate on the pitch for the ninth away player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `away_player_y10` | bigint |  | 1833 | 6 | 6 | 11 | all 6 values: `10` (13145), `8` (7173), `7` (1575), `9` (1518), `11` (655), `6` (80) | Y-coordinate on the pitch for the tenth away player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `away_player_y11` | bigint |  | 1839 | 4 | 7 | 11 | all 4 values: `10` (13145), `11` (10993), `7` (1), `8` (1) | Y-coordinate on the pitch for the eleventh away player in the starting lineup. (candidate, hypothesized, model-proposal) |
| `home_player_1` | bigint | FK | 1224 | 906 | 2984 | 698273 |  | Identifier of the first home player in the starting lineup, referencing the Player table. (candidate, hypothesized, model-proposal) <br> refers to concept [player](../concepts/player.md): first home player in the starting lineup (candidate); a player is named by `player.player_name` |
| `home_player_2` | bigint | FK | 1315 | 2414 | 2802 | 748432 |  | Identifier of the second home player in the starting lineup, referencing the Player table. (candidate, hypothesized, model-proposal) <br> refers to concept [player](../concepts/player.md): second home player in the starting lineup (candidate); a player is named by `player.player_name` |
| `home_player_3` | bigint | FK | 1281 | 2375 | 2752 | 705484 |  | Identifier of the third home player in the starting lineup, referencing the Player table. (candidate, hypothesized, model-proposal) <br> refers to concept [player](../concepts/player.md): third home player in the starting lineup (candidate); a player is named by `player.player_name` |
| `home_player_4` | bigint | FK | 1323 | 2606 | 2752 | 723037 |  | Identifier of the fourth home player in the starting lineup, referencing the Player table. (candidate, hypothesized, model-proposal) <br> refers to concept [player](../concepts/player.md): fourth home player in the starting lineup (candidate); a player is named by `player.player_name` |
| `home_player_5` | bigint | FK | 1316 | 2769 | 2752 | 733787 |  | Identifier of the fifth home player in the starting lineup, referencing the Player table. (candidate, hypothesized, model-proposal) <br> refers to concept [player](../concepts/player.md): fifth home player in the starting lineup (candidate); a player is named by `player.player_name` |
| `home_player_6` | bigint | FK | 1325 | 3798 | 2625 | 750584 |  | Identifier of the sixth home player in the starting lineup, referencing the Player table. (candidate, hypothesized, model-proposal) <br> refers to concept [player](../concepts/player.md): sixth home player in the starting lineup (candidate); a player is named by `player.player_name` |
| `home_player_7` | bigint | FK | 1227 | 3422 | 2625 | 692984 |  | Identifier of the seventh home player in the starting lineup, referencing the Player table. (candidate, hypothesized, model-proposal) <br> refers to concept [player](../concepts/player.md): seventh home player in the starting lineup (candidate); a player is named by `player.player_name` |
| `home_player_8` | bigint | FK | 1309 | 4076 | 2625 | 693171 |  | Identifier of the eighth home player in the starting lineup, referencing the Player table. (candidate, hypothesized, model-proposal) <br> refers to concept [player](../concepts/player.md): eighth home player in the starting lineup (candidate); a player is named by `player.player_name` |
| `home_player_9` | bigint | FK | 1273 | 4114 | 2625 | 730065 |  | Identifier of the ninth home player in the starting lineup, referencing the Player table. (candidate, hypothesized, model-proposal) <br> refers to concept [player](../concepts/player.md): ninth home player in the starting lineup (candidate); a player is named by `player.player_name` |
| `home_player_10` | bigint | FK | 1436 | 3642 | 2625 | 742405 |  | Identifier of the tenth home player in the starting lineup, referencing the Player table. (candidate, hypothesized, model-proposal) <br> refers to concept [player](../concepts/player.md): tenth home player in the starting lineup (candidate); a player is named by `player.player_name` |
| `home_player_11` | bigint | FK | 1555 | 2890 | 2802 | 726956 |  | Identifier of the eleventh home player in the starting lineup, referencing the Player table. (candidate, hypothesized, model-proposal) <br> refers to concept [player](../concepts/player.md): eleventh home player in the starting lineup (candidate); a player is named by `player.player_name` |
| `away_player_1` | bigint | FK | 1234 | 926 | 2796 | 698273 |  | Identifier of the first away player in the starting lineup, referencing the Player table. (candidate, hypothesized, model-proposal) <br> refers to concept [player](../concepts/player.md): first away player in the starting lineup (candidate); a player is named by `player.player_name` |
| `away_player_2` | bigint | FK | 1278 | 2504 | 2790 | 748432 |  | Identifier of the second away player in the starting lineup, referencing the Player table. (candidate, hypothesized, model-proposal) <br> refers to concept [player](../concepts/player.md): second away player in the starting lineup (candidate); a player is named by `player.player_name` |
| `away_player_3` | bigint | FK | 1293 | 2470 | 2752 | 705484 |  | Identifier of the third away player in the starting lineup, referencing the Player table. (candidate, hypothesized, model-proposal) <br> refers to concept [player](../concepts/player.md): third away player in the starting lineup (candidate); a player is named by `player.player_name` |
| `away_player_4` | bigint | FK | 1321 | 2657 | 2752 | 728414 |  | Identifier of the fourth away player in the starting lineup, referencing the Player table. (candidate, hypothesized, model-proposal) <br> refers to concept [player](../concepts/player.md): fourth away player in the starting lineup (candidate); a player is named by `player.player_name` |
| `away_player_5` | bigint | FK | 1335 | 2884 | 2790 | 746419 |  | Identifier of the fifth away player in the starting lineup, referencing the Player table. (candidate, hypothesized, model-proposal) <br> refers to concept [player](../concepts/player.md): fifth away player in the starting lineup (candidate); a player is named by `player.player_name` |
| `away_player_6` | bigint | FK | 1313 | 3930 | 2625 | 722766 |  | Identifier of the sixth away player in the starting lineup, referencing the Player table. (candidate, hypothesized, model-proposal) <br> refers to concept [player](../concepts/player.md): sixth away player in the starting lineup (candidate); a player is named by `player.player_name` |
| `away_player_7` | bigint | FK | 1235 | 3620 | 2625 | 750435 |  | Identifier of the seventh away player in the starting lineup, referencing the Player table. (candidate, hypothesized, model-proposal) <br> refers to concept [player](../concepts/player.md): seventh away player in the starting lineup (candidate); a player is named by `player.player_name` |
| `away_player_8` | bigint | FK | 1341 | 4249 | 2625 | 717248 |  | Identifier of the eighth away player in the starting lineup, referencing the Player table. (candidate, hypothesized, model-proposal) <br> refers to concept [player](../concepts/player.md): eighth away player in the starting lineup (candidate); a player is named by `player.player_name` |
| `away_player_9` | bigint | FK | 1328 | 4319 | 2625 | 722766 |  | Identifier of the ninth away player in the starting lineup, referencing the Player table. (candidate, hypothesized, model-proposal) <br> refers to concept [player](../concepts/player.md): ninth away player in the starting lineup (candidate); a player is named by `player.player_name` |
| `away_player_10` | bigint | FK | 1441 | 3891 | 2770 | 722766 |  | Identifier of the tenth away player in the starting lineup, referencing the Player table. (candidate, hypothesized, model-proposal) <br> refers to concept [player](../concepts/player.md): tenth away player in the starting lineup (candidate); a player is named by `player.player_name` |
| `away_player_11` | bigint | FK | 1554 | 3040 | 2802 | 726956 |  | Identifier of the eleventh away player in the starting lineup, referencing the Player table. (candidate, hypothesized, model-proposal) <br> refers to concept [player](../concepts/player.md): eleventh away player in the starting lineup (candidate); a player is named by `player.player_name` |
| `goal` | text |  | 11762 | 13225 | <goal /> | <goal><value><comment>rp</comment><event… |  | the goal of the match (accepted, documented, verbatim) |
| `shoton` | text |  | 11762 | 8464 | <shoton /> | <shoton><value><stats><shoton>1</shoton>… | the most frequent of 8464 values, 40% of the non-NULL rows: `<shoton />` (5754) | the shot on goal of the match (accepted, documented, verbatim) |
| `shotoff` | text |  | 11762 | 8464 | <shotoff /> | <shotoff><value><stats><shotoff>1</shoto… | the most frequent of 8464 values, 40% of the non-NULL rows: `<shotoff />` (5754) | the shot off goal of the match, which is the opposite of shot on (accepted, documented, verbatim) |
| `foulcommit` | text |  | 11762 | 8466 | <foulcommit /> | <foulcommit><value><stats><foulscommitte… | the most frequent of 8466 values, 40% of the non-NULL rows: `<foulcommit />` (5752) | the fouls occurred in the match (accepted, documented, verbatim) |
| `card` | text |  | 11762 | 13777 | <card /> | <card><value><comment>y</comment><stats>… |  | the cards given in the match (accepted, documented, verbatim) |
| `cross` | text |  | 11762 | 8466 | <cross /> | <cross><value><stats><crosses>1</crosses… | the most frequent of 8466 values, 40% of the non-NULL rows: `<cross />` (5752) | Balls sent into the opposition team's area from a wide position in the match (accepted, documented, verbatim) |
| `corner` | text |  | 11762 | 8465 | <corner /> | <corner><value><stats><corners>1</corner… | the most frequent of 8465 values, 40% of the non-NULL rows: `<corner />` (5753) | Ball goes out of play for a corner kick in the match (accepted, documented, verbatim) |
| `possession` | text |  | 11762 | 8420 | <possession /> | <possession><value><comment>92</comment>… | the most frequent of 8420 values, 40% of the non-NULL rows: `<possession />` (5798) | The duration from a player taking over the ball in the match (accepted, documented, verbatim) |
| `b365h` | real |  | 3387 | 121 | 1.04 | 26.0 |  | Betting odds for a home win from bookmaker B365. (candidate, hypothesized, model-proposal) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing them has no meaningful interpretation. (candidate, hypothesized, model-proposal, data check not-possible) |
| `b365d` | real |  | 3387 | 72 | 1.4 | 17.0 | 10 most frequent of 72 values, 74% of the non-NULL rows: `3.4` (3055), `3.3` (2532), `3.5` (2120), `3.6` (1666), `3.25` (1664), `3.2` (1652), `3.1` (1324), `3.75` (1093), `4.0` (963), `3.0` (807) | Betting odds for a draw from bookmaker B365. (candidate, hypothesized, model-proposal) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing them has no meaningful interpretation. (candidate, hypothesized, model-proposal, data check not-possible) |
| `b365a` | real |  | 3387 | 115 | 1.08 | 51.0 |  | Betting odds for an away win from bookmaker B365. (candidate, hypothesized, model-proposal) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing them has no meaningful interpretation. (candidate, hypothesized, model-proposal, data check not-possible) |
| `bwh` | real |  | 3404 | 237 | 1.03 | 34.0 |  | Betting odds for a home win from bookmaker BW. (candidate, hypothesized, model-proposal) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing them has no meaningful interpretation. (candidate, hypothesized, model-proposal, data check not-possible) |
| `bwd` | real |  | 3404 | 133 | 1.65 | 19.5 | 10 most frequent of 133 values, 64% of the non-NULL rows: `3.3` (2339), `3.2` (2276), `3.4` (2166), `3.25` (1961), `3.5` (1493), `3.1` (1458), `3.6` (1057), `3.0` (765), `4.0` (557), `3.7` (506) | Betting odds for a draw from bookmaker BW. (candidate, hypothesized, model-proposal) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing them has no meaningful interpretation. (candidate, hypothesized, model-proposal, data check not-possible) |
| `bwa` | real |  | 3404 | 261 | 1.1 | 51.0 |  | Betting odds for an away win from bookmaker BW. (candidate, hypothesized, model-proposal) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing them has no meaningful interpretation. (candidate, hypothesized, model-proposal, data check not-possible) |
| `iwh` | real |  | 3459 | 147 | 1.03 | 20.0 |  | Betting odds for a home win from bookmaker IW. (candidate, hypothesized, model-proposal) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing them has no meaningful interpretation. (candidate, hypothesized, model-proposal, data check not-possible) |
| `iwd` | real |  | 3459 | 73 | 1.5 | 11.0 | 10 most frequent of 73 values, 76% of the non-NULL rows: `3.3` (4143), `3.2` (3917), `3.1` (2409), `3.4` (1542), `3.5` (1402), `3.0` (903), `4.0` (842), `3.6` (772), `3.7` (710), `3.9` (642) | Betting odds for a draw from bookmaker IW. (candidate, hypothesized, model-proposal) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing them has no meaningful interpretation. (candidate, hypothesized, model-proposal, data check not-possible) |
| `iwa` | real |  | 3459 | 159 | 1.1 | 25.0 |  | Betting odds for an away win from bookmaker IW. (candidate, hypothesized, model-proposal) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing them has no meaningful interpretation. (candidate, hypothesized, model-proposal, data check not-possible) |
| `lbh` | real |  | 3423 | 129 | 1.04 | 26.0 |  | Betting odds for a home win from bookmaker LB. (candidate, hypothesized, model-proposal) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing them has no meaningful interpretation. (candidate, hypothesized, model-proposal, data check not-possible) |
| `lbd` | real |  | 3423 | 72 | 1.4 | 19.0 | 10 most frequent of 72 values, 78% of the non-NULL rows: `3.2` (2846), `3.3` (2640), `3.4` (2609), `3.5` (2073), `3.25` (1847), `3.0` (1335), `3.75` (1204), `3.6` (1148), `3.1` (1023), `4.0` (961) | Betting odds for a draw from bookmaker LB. (candidate, hypothesized, model-proposal) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing them has no meaningful interpretation. (candidate, hypothesized, model-proposal, data check not-possible) |
| `lba` | real |  | 3423 | 128 | 1.1 | 51.0 |  | Betting odds for an away win from bookmaker LB. (candidate, hypothesized, model-proposal) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing them has no meaningful interpretation. (candidate, hypothesized, model-proposal, data check not-possible) |
| `psh` | real |  | 14811 | 948 | 1.04 | 36.0 |  | Betting odds for a home win from bookmaker PS. (candidate, hypothesized, model-proposal) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing odds across matches has no meaningful interpretation. (candidate, hypothesized, model-proposal, data check not-possible) |
| `psd` | real |  | 14811 | 665 | 2.2 | 29.0 |  | Betting odds for a draw from bookmaker PS. (candidate, hypothesized, model-proposal) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing odds across matches has no meaningful interpretation. (candidate, hypothesized, model-proposal, data check not-possible) |
| `psa` | real |  | 14811 | 1475 | 1.09 | 47.5 |  | Betting odds for an away win from bookmaker PS. (candidate, hypothesized, model-proposal) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing odds across matches has no meaningful interpretation. (candidate, hypothesized, model-proposal, data check not-possible) |
| `whh` | real |  | 3408 | 125 | 1.02 | 26.0 |  | Betting odds for a home win from bookmaker WH. (candidate, hypothesized, model-proposal) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing odds across matches has no meaningful interpretation. (candidate, hypothesized, model-proposal, data check not-possible) |
| `whd` | real |  | 3408 | 78 | 1.02 | 17.0 | 10 most frequent of 78 values, 77% of the non-NULL rows: `3.2` (3094), `3.1` (2759), `3.3` (2374), `3.4` (1992), `3.5` (1691), `3.0` (1408), `3.25` (1258), `3.6` (1090), `4.0` (976), `3.75` (912) | Betting odds for a draw from bookmaker WH. (candidate, hypothesized, model-proposal) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing odds across matches has no meaningful interpretation. (candidate, hypothesized, model-proposal, data check not-possible) |
| `wha` | real |  | 3408 | 136 | 1.08 | 51.0 |  | Betting odds for an away win from bookmaker WH. (candidate, hypothesized, model-proposal) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing odds across matches has no meaningful interpretation. (candidate, hypothesized, model-proposal, data check not-possible) |
| `sjh` | real |  | 8882 | 137 | 1.04 | 23.0 |  | Betting odds for a home win from bookmaker SJ. (candidate, hypothesized, model-proposal) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing odds across matches has no meaningful interpretation. (candidate, hypothesized, model-proposal, data check not-possible) |
| `sjd` | real |  | 8882 | 79 | 1.4 | 15.0 | 10 most frequent of 79 values, 75% of the non-NULL rows: `3.4` (2306), `3.25` (1873), `3.5` (1563), `3.2` (1526), `3.3` (1396), `3.6` (1146), `3.0` (983), `4.0` (805), `3.75` (723), `4.33` (512) | Betting odds for a draw from bookmaker SJ. (candidate, hypothesized, model-proposal) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing odds across matches has no meaningful interpretation. (candidate, hypothesized, model-proposal, data check not-possible) |
| `sja` | real |  | 8882 | 132 | 1.1 | 41.0 |  | Betting odds for an away win from bookmaker SJ. (candidate, hypothesized, model-proposal) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing odds across matches has no meaningful interpretation. (candidate, hypothesized, model-proposal, data check not-possible) |
| `vch` | real |  | 3411 | 160 | 1.03 | 36.0 |  | Betting odds for a home win from bookmaker VC. (candidate, hypothesized, model-proposal) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing odds across matches has no meaningful interpretation. (candidate, hypothesized, model-proposal, data check not-possible) |
| `vcd` | real |  | 3411 | 82 | 1.62 | 26.0 | 10 most frequent of 82 values, 67% of the non-NULL rows: `3.4` (2656), `3.3` (2156), `3.5` (2132), `3.6` (1720), `3.25` (1715), `3.2` (1671), `4.0` (895), `3.75` (803), `3.8` (745), `3.0` (737) | Betting odds for a draw from bookmaker VC. (candidate, hypothesized, model-proposal) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing odds across matches has no meaningful interpretation. (candidate, hypothesized, model-proposal, data check not-possible) |
| `vca` | real |  | 3411 | 151 | 1.08 | 67.0 |  | Betting odds for an away win from bookmaker VC. (candidate, hypothesized, model-proposal) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, not additive quantities; summing odds across matches has no meaningful interpretation. (candidate, hypothesized, model-proposal, data check not-possible) |
| `gbh` | real |  | 11817 | 159 | 1.05 | 21.0 |  | Betting odds for a home win from bookmaker GB. (candidate, hypothesized, model-proposal) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, so summing them across matches is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `gbd` | real |  | 11817 | 84 | 1.45 | 11.0 | 10 most frequent of 84 values, 79% of the non-NULL rows: `3.25` (1890), `3.2` (1779), `3.3` (1429), `3.4` (1315), `3.5` (1035), `3.1` (1023), `3.0` (860), `3.75` (683), `3.6` (662), `4.0` (532) | Betting odds for a draw from bookmaker GB. (candidate, hypothesized, model-proposal) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, so summing them across matches is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `gba` | real |  | 11817 | 172 | 1.12 | 34.0 |  | Betting odds for an away win from bookmaker GB. (candidate, hypothesized, model-proposal) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, so summing them across matches is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `bsh` | real |  | 11818 | 101 | 1.04 | 17.0 |  | Betting odds for a home win from bookmaker BS. (candidate, hypothesized, model-proposal) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, so summing them across matches is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `bsd` | real |  | 11818 | 59 | 1.33 | 13.0 | 10 most frequent of 59 values, 79% of the non-NULL rows: `3.25` (1883), `3.3` (1761), `3.4` (1664), `3.2` (1459), `3.1` (1015), `3.5` (993), `3.6` (734), `3.0` (604), `3.75` (603), `4.0` (571) | Betting odds for a draw from bookmaker BS. (candidate, hypothesized, model-proposal) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, so summing them across matches is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `bsa` | real |  | 11818 | 96 | 1.12 | 34.0 |  | Betting odds for an away win from bookmaker BS. (candidate, hypothesized, model-proposal) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Betting odds are ratios or multipliers, so summing them across matches is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `season`: Stored as text in 1 form (of 25979 non-NULL rows): like `2008/2009` (25979 rows). Min and Max compare these values as text, not by size. `date`: Stored as text in the date format YYYY-MM-DD hh:mm[:ss]; in the first 1000 non-NULL values.

Declared unique keys: match_api_id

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
- [match.away_team_api_id → team.team_api_id](../mappings/match-away-team-api-id-to-team.md) (accepted, declared): *away team* (inverse *away matches*), the `team` row is the away team of the match ([team](../concepts/team.md))
- [match.country_id → country.id](../mappings/match-country-id-to-country.md) (accepted, original-schema): *country* (inverse *matches*), the `country` row is the country where the match took place ([country](../concepts/country.md))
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
- [match.home_team_api_id → team.team_api_id](../mappings/match-home-team-api-id-to-team.md) (accepted, declared): *home team* (inverse *home matches*), the `team` row is the home team of the match ([team](../concepts/team.md))
- [match.league_id → league.id](../mappings/match-league-id-to-league.md) (accepted, original-schema): *league* (inverse *matches*), the `league` row is the league in which the match was played ([league](../concepts/league.md))

## Open questions

Raised by the builder model; the documentation does not answer them.

- What do the values in the home_player_X* and away_player_X* columns represent? Affects: match.home_player_x1, match.home_player_x2, match.home_player_x3, match.home_player_x4, match.home_player_x5, match.home_player_x6, match.home_player_x7, match.home_player_x8, match.home_player_x9, match.home_player_x10, match.home_player_x11, match.away_player_x1, match.away_player_x2, match.away_player_x3, match.away_player_x4, match.away_player_x5, match.away_player_x6, match.away_player_x7, match.away_player_x8, match.away_player_x9, match.away_player_x10, match.away_player_x11.
- What do the values in the home_player_Y* and away_player_Y* columns represent? Affects: match.home_player_y1, match.home_player_y2, match.home_player_y3, match.home_player_y4, match.home_player_y5, match.home_player_y6, match.home_player_y7, match.home_player_y8, match.home_player_y9, match.home_player_y10, match.home_player_y11, match.away_player_y1, match.away_player_y2, match.away_player_y3, match.away_player_y4, match.away_player_y5, match.away_player_y6, match.away_player_y7, match.away_player_y8, match.away_player_y9, match.away_player_y10, match.away_player_y11.
- Which unit or scale do the betting odds columns use? Affects: match.b365h, match.b365d, match.b365a, match.bwh, match.bwd, match.bwa, match.iwh, match.iwd, match.iwa, match.lbh, match.lbd, match.lba, match.psh, match.psd, match.psa, match.whh, match.whd, match.wha, match.sjh, match.sjd, match.sja, match.vch, match.vcd, match.vca, match.gbh, match.gbd, match.gba, match.bsh, match.bsd, match.bsa.
- What do the values in `match.season` represent? Affects: match.season.
