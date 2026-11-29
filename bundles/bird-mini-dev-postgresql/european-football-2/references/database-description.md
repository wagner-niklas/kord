---
type: reference
title: Database description files
description: The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/european-football-2/
'@id': references/database-description
'@type': Reference
isPartOf: ./
page: references/database-description.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: benchmark-database-description
lifecycle: accepted
passage:
- '@id': references/database-description#country-id
  '@type': Passage
  locator: database_description/Country.csv#row=2
  text: 'column: id

    description: the unique id for countries

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: e74aa65527321782a69ec5fdc68c3993aa6e1e5684426724776b81d12bcbe437
  passageSha256: a5594261f2d91e7c1f011f2034d72c4154fa28f46527b98b385d63d689afd063
  label: 'Database description files: country-id'
- '@id': references/database-description#country-name
  '@type': Passage
  locator: database_description/Country.csv#row=3
  text: 'column: name

    description: country name

    data format: text'
  textKind: csv-row-fields
  sourceVersion: e74aa65527321782a69ec5fdc68c3993aa6e1e5684426724776b81d12bcbe437
  passageSha256: 87647c002f9d1b13aad410b4f421861a7de4e00071b63a2f4bc72d0ec28786c1
  label: 'Database description files: country-name'
- '@id': references/database-description#league-id
  '@type': Passage
  locator: database_description/League.csv#row=2
  text: 'column: id

    description: the unique id for leagues

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: d44bbef373f44c16dee4729012375c1bf901664f1097e3af4bb3dfc973067437
  passageSha256: 143e1aa3c2ee35f6f8142db4a858ca8802300c28476692468311fcf7a054169b
  label: 'Database description files: league-id'
- '@id': references/database-description#league-country-id
  '@type': Passage
  locator: database_description/League.csv#row=3
  text: 'column: country_id

    expanded name: country id

    description: the unique id for countries

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: d44bbef373f44c16dee4729012375c1bf901664f1097e3af4bb3dfc973067437
  passageSha256: 6381a37815cc83ee45d95ab6a6a0f10af87ce82079e9c93f42974d57c0ceab8b
  label: 'Database description files: league-country-id'
- '@id': references/database-description#league-name
  '@type': Passage
  locator: database_description/League.csv#row=4
  text: 'column: name

    description: league name

    data format: text'
  textKind: csv-row-fields
  sourceVersion: d44bbef373f44c16dee4729012375c1bf901664f1097e3af4bb3dfc973067437
  passageSha256: e7fbd72efa8ea5af465c8ed8cede27d568505ae10ae27cb0c342e4f4fa72bfdb
  label: 'Database description files: league-name'
- '@id': references/database-description#match-id
  '@type': Passage
  locator: database_description/Match.csv#row=2
  text: 'column: id

    description: the unique id for matches

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 3c497cd4e79b5a567d66384779cc0099dc8885549fa96044df904a571b767158
  label: 'Database description files: match-id'
- '@id': references/database-description#match-country-id
  '@type': Passage
  locator: database_description/Match.csv#row=3
  text: 'column: country_id

    expanded name: country id

    description: country id

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 1aa3492e29995008932c2c87b419fa38220d8aa022fed7258575678051e6bc4c
  label: 'Database description files: match-country-id'
- '@id': references/database-description#match-league-id
  '@type': Passage
  locator: database_description/Match.csv#row=4
  text: 'column: league_id

    expanded name: league id

    description: league id

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: d955ff55fd13e802242a8be208ab8573e95b02fd5dce688f733f16408e05a244
  label: 'Database description files: match-league-id'
- '@id': references/database-description#match-season
  '@type': Passage
  locator: database_description/Match.csv#row=5
  text: 'column: season

    description: the season of the match

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 80d0357c5ba64ace0022cb7b03b84380c81d24100633734b01bd0e2b3bd45fa9
  label: 'Database description files: match-season'
- '@id': references/database-description#match-stage
  '@type': Passage
  locator: database_description/Match.csv#row=6
  text: 'column: stage

    description: the stage of the match

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 4600ea3dddb42ec4224d1f3c85d1378992b544e43e677548c0cf909984859c3e
  label: 'Database description files: match-stage'
- '@id': references/database-description#match-date
  '@type': Passage
  locator: database_description/Match.csv#row=7
  text: 'column: date

    description: the date of the match

    data format: text

    value description: e.g. 2008-08-17 00:00:00'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 15a1e286ddcede28683cf7ec79c5c22a61d3bef0d087b81de261a70afd4a989a
  label: 'Database description files: match-date'
- '@id': references/database-description#match-match-api-id
  '@type': Passage
  locator: database_description/Match.csv#row=8
  text: 'column: match_api_id

    expanded name: match api id

    description: the id of the match api

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 9abd932daeae0f92a845a295a08af373cc9d58981f2ecec642417c22dc6cfe11
  label: 'Database description files: match-match-api-id'
- '@id': references/database-description#match-home-team-api-id
  '@type': Passage
  locator: database_description/Match.csv#row=9
  text: 'column: home_team_api_id

    expanded name: home team api id

    description: the id of the home team api

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 397037b9ef80b58e486d768ca309e503156da05b398861114e8e2b61ac7e5a52
  label: 'Database description files: match-home-team-api-id'
- '@id': references/database-description#match-away-team-api-id
  '@type': Passage
  locator: database_description/Match.csv#row=10
  text: 'column: away_team_api_id

    expanded name: away team api id

    description: the id of the away team api

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 97965dc6e5d81706e29d43bf0c8cca721b7f5106eefbae4c66f5ece38318e9c5
  label: 'Database description files: match-away-team-api-id'
- '@id': references/database-description#match-home-team-goal
  '@type': Passage
  locator: database_description/Match.csv#row=11
  text: 'column: home_team_goal

    expanded name: home team goal

    description: the goal of the home team

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 2639623e41a41df77574e82110b94eb3d9ed13d567387698af135fe216d00814
  label: 'Database description files: match-home-team-goal'
- '@id': references/database-description#match-away-team-goal
  '@type': Passage
  locator: database_description/Match.csv#row=12
  text: 'column: away_team_goal

    expanded name: away team goal

    description: the goal of the away team

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: d4abf50e076056950617078e9cd46a44ef529e08367c07ed00c98a17c6109641
  label: 'Database description files: match-away-team-goal'
- '@id': references/database-description#match-home-player-x1
  '@type': Passage
  locator: database_description/Match.csv#row=13
  text: 'column: home_player_X1'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: f137f23d94bb49a01e56b82dc5da8b51b3e9e07a2f1bb16073b3b240fb1ea9b6
  label: 'Database description files: match-home-player-x1'
- '@id': references/database-description#match-home-player-x2
  '@type': Passage
  locator: database_description/Match.csv#row=14
  text: 'column: home_player_X2'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: b4c18b14ce966c683157cb0107b8d48d114b429a918adbc06720dd4141498c57
  label: 'Database description files: match-home-player-x2'
- '@id': references/database-description#match-home-player-x3
  '@type': Passage
  locator: database_description/Match.csv#row=15
  text: 'column: home_player_X3'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 0f4ca4e4063ab6f48f0f13e2fcbe014a200787713b13cdb04ae2548bece31475
  label: 'Database description files: match-home-player-x3'
- '@id': references/database-description#match-home-player-x4
  '@type': Passage
  locator: database_description/Match.csv#row=16
  text: 'column: home_player_X4'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 05d71e2890aaae5ac6eea56eacead48f2eeb78ea43cf6983f24a21993306ba21
  label: 'Database description files: match-home-player-x4'
- '@id': references/database-description#match-home-player-x5
  '@type': Passage
  locator: database_description/Match.csv#row=17
  text: 'column: home_player_X5'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 3769af75893227163a9448485b72699a58b3f6503f6039871b759822e2d0c063
  label: 'Database description files: match-home-player-x5'
- '@id': references/database-description#match-home-player-x6
  '@type': Passage
  locator: database_description/Match.csv#row=18
  text: 'column: home_player_X6'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: c4df3b3816cca134351d80612ae91ca8ce034d38469710789d82a1d50af2af0b
  label: 'Database description files: match-home-player-x6'
- '@id': references/database-description#match-home-player-x7
  '@type': Passage
  locator: database_description/Match.csv#row=19
  text: 'column: home_player_X7'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 1aa1ea8c950d0afebc81b1adcdccee6394668b56e57f2771059327a39543f3a3
  label: 'Database description files: match-home-player-x7'
- '@id': references/database-description#match-home-player-x8
  '@type': Passage
  locator: database_description/Match.csv#row=20
  text: 'column: home_player_X8'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: a2596ad297f8b471ff9151d8a4eca31ca8242a3dfb2f99af919b35d5e90adb4d
  label: 'Database description files: match-home-player-x8'
- '@id': references/database-description#match-home-player-x9
  '@type': Passage
  locator: database_description/Match.csv#row=21
  text: 'column: home_player_X9'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 482b4ea39eb6284912f4d838768428c80ab72349b3620a97f69b8fb52d6a36d2
  label: 'Database description files: match-home-player-x9'
- '@id': references/database-description#match-home-player-x10
  '@type': Passage
  locator: database_description/Match.csv#row=22
  text: 'column: home_player_X10'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: f633ea5f129640a56497ebce91fdcf97d40f8e8baab117736739cf5bf573284d
  label: 'Database description files: match-home-player-x10'
- '@id': references/database-description#match-home-player-x11
  '@type': Passage
  locator: database_description/Match.csv#row=23
  text: 'column: home_player_X11'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: c7c9e7cb9033e64cd46041012346521edfd6561c75b10a6904f69e28d188e3d8
  label: 'Database description files: match-home-player-x11'
- '@id': references/database-description#match-away-player-x1
  '@type': Passage
  locator: database_description/Match.csv#row=24
  text: 'column: away_player_X1'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: eff954ad6665391236c95477b80af87e77254a260b29ec320ef009604717d518
  label: 'Database description files: match-away-player-x1'
- '@id': references/database-description#match-away-player-x2
  '@type': Passage
  locator: database_description/Match.csv#row=25
  text: 'column: away_player_X2'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 01aca9d22816cf7cf11d066367e78b1e6cf6894bb541ebb2abfc6f78860064c9
  label: 'Database description files: match-away-player-x2'
- '@id': references/database-description#match-away-player-x3
  '@type': Passage
  locator: database_description/Match.csv#row=26
  text: 'column: away_player_X3'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: d77f4538b79cfaba6938d15d75f71f0136d750181aecc8dcd3c359036a8e0f78
  label: 'Database description files: match-away-player-x3'
- '@id': references/database-description#match-away-player-x4
  '@type': Passage
  locator: database_description/Match.csv#row=27
  text: 'column: away_player_X4'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 243aebf23ce35a6c9ef9bc17a2eeef9847f93cf4d831d7e258c4bec655dde182
  label: 'Database description files: match-away-player-x4'
- '@id': references/database-description#match-away-player-x5
  '@type': Passage
  locator: database_description/Match.csv#row=28
  text: 'column: away_player_X5'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 5b1f0b6cfb8ea5f369e59d92b128fde69b8f8cff38aac17ceb84e457ecdd1357
  label: 'Database description files: match-away-player-x5'
- '@id': references/database-description#match-away-player-x6
  '@type': Passage
  locator: database_description/Match.csv#row=29
  text: 'column: away_player_X6'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: c27c256ac8d1e3431e26221f2582b692c28877c03be3d43e890e4e9b31707b14
  label: 'Database description files: match-away-player-x6'
- '@id': references/database-description#match-away-player-x7
  '@type': Passage
  locator: database_description/Match.csv#row=30
  text: 'column: away_player_X7'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: fefa6948e1659e1009b127f55e7389ad2107a8497f93cc0250fd260853a9a554
  label: 'Database description files: match-away-player-x7'
- '@id': references/database-description#match-away-player-x8
  '@type': Passage
  locator: database_description/Match.csv#row=31
  text: 'column: away_player_X8'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 5093df3cc5143384d580b123d5406c95a7dfbbbebdebe80755835c74cb71dfb1
  label: 'Database description files: match-away-player-x8'
- '@id': references/database-description#match-away-player-x9
  '@type': Passage
  locator: database_description/Match.csv#row=32
  text: 'column: away_player_X9'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 21c59a11b9f2264e95099a6f0628b19445d79a97ad5ab4a1b3a49d79ef157fdd
  label: 'Database description files: match-away-player-x9'
- '@id': references/database-description#match-away-player-x10
  '@type': Passage
  locator: database_description/Match.csv#row=33
  text: 'column: away_player_X10'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: bc288edc3700309a1c3b6ffb0e6e8d3840c809aa104856c44e7b0f98111dc588
  label: 'Database description files: match-away-player-x10'
- '@id': references/database-description#match-away-player-x11
  '@type': Passage
  locator: database_description/Match.csv#row=34
  text: 'column: away_player_X11'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: fcc79c2797d0f64abe06cce10367177f4356cdab9154ae00f7c6004715294cfa
  label: 'Database description files: match-away-player-x11'
- '@id': references/database-description#match-home-player-y1
  '@type': Passage
  locator: database_description/Match.csv#row=35
  text: 'column: home_player_Y1'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 8b8125779c617e7adbc1e3016c677dee525adfbbd162af80b1a549c1874165d9
  label: 'Database description files: match-home-player-y1'
- '@id': references/database-description#match-home-player-y2
  '@type': Passage
  locator: database_description/Match.csv#row=36
  text: 'column: home_player_Y2'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: c2c7e6cf4857f956fbabd59e2c6dc86bd09c24d548f2acd78d20d6112e033c82
  label: 'Database description files: match-home-player-y2'
- '@id': references/database-description#match-home-player-y3
  '@type': Passage
  locator: database_description/Match.csv#row=37
  text: 'column: home_player_Y3'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 50fb6dd4b1e17515514e5d06d87cd1f24bcac84ef1b14ed06f5135768885a30d
  label: 'Database description files: match-home-player-y3'
- '@id': references/database-description#match-home-player-y4
  '@type': Passage
  locator: database_description/Match.csv#row=38
  text: 'column: home_player_Y4'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: b16ab26d699afd270e9639d8ad6c0a452b101728c5b16db0f243653a7b88b881
  label: 'Database description files: match-home-player-y4'
- '@id': references/database-description#match-home-player-y5
  '@type': Passage
  locator: database_description/Match.csv#row=39
  text: 'column: home_player_Y5'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: cab32a0af477beea8f507f08f018210f6bff572d2fbd6a6674fa959e544bdcd0
  label: 'Database description files: match-home-player-y5'
- '@id': references/database-description#match-home-player-y6
  '@type': Passage
  locator: database_description/Match.csv#row=40
  text: 'column: home_player_Y6'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: c8ef951ad41f7faf7e896a8e1db0945ac1cbe6a0bf3d9c727f25b9dd21ff6c30
  label: 'Database description files: match-home-player-y6'
- '@id': references/database-description#match-home-player-y7
  '@type': Passage
  locator: database_description/Match.csv#row=41
  text: 'column: home_player_Y7'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: c59fa57f98db8ff02434afdafbf7236ca03b8b683a0ae2ec9a9c7b2ec11ee500
  label: 'Database description files: match-home-player-y7'
- '@id': references/database-description#match-home-player-y8
  '@type': Passage
  locator: database_description/Match.csv#row=42
  text: 'column: home_player_Y8'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 900dcf26dbffbac15a5668f26d3234ae122e8cd141ca137125ea5e8ab2d74eae
  label: 'Database description files: match-home-player-y8'
- '@id': references/database-description#match-home-player-y9
  '@type': Passage
  locator: database_description/Match.csv#row=43
  text: 'column: home_player_Y9'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: c58e92792d9bcc23e0a3b63d32a177bb59f7686e3e4c54285138634671d15a5f
  label: 'Database description files: match-home-player-y9'
- '@id': references/database-description#match-home-player-y10
  '@type': Passage
  locator: database_description/Match.csv#row=44
  text: 'column: home_player_Y10'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 58ec91bac530643a6d308dadc56162340c7f66548b34fa524fc6507957b8d6ef
  label: 'Database description files: match-home-player-y10'
- '@id': references/database-description#match-home-player-y11
  '@type': Passage
  locator: database_description/Match.csv#row=45
  text: 'column: home_player_Y11'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: a853c7ecf917f733b55c6dc0435728fccbd394a3bd47df8bfe2eb708861f8251
  label: 'Database description files: match-home-player-y11'
- '@id': references/database-description#match-away-player-y1
  '@type': Passage
  locator: database_description/Match.csv#row=46
  text: 'column: away_player_Y1'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 3d36cd13c5911bd13a4c3a1da599b935922a88e9e79e3345afca8864f3cbec05
  label: 'Database description files: match-away-player-y1'
- '@id': references/database-description#match-away-player-y2
  '@type': Passage
  locator: database_description/Match.csv#row=47
  text: 'column: away_player_Y2'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 1485bd921f3f6e82f47b2e11a9d154b408812b0dd20256043152e64e2a09fda7
  label: 'Database description files: match-away-player-y2'
- '@id': references/database-description#match-away-player-y3
  '@type': Passage
  locator: database_description/Match.csv#row=48
  text: 'column: away_player_Y3'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 5b44a43ecc6edc23363db517a6c29d54df9d8ba0025f51f91c380e682159ce3f
  label: 'Database description files: match-away-player-y3'
- '@id': references/database-description#match-away-player-y4
  '@type': Passage
  locator: database_description/Match.csv#row=49
  text: 'column: away_player_Y4'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 85b272b3febed679a6bbf3d2452c7e77c614dfb47c0f37c461b21629613b7a8e
  label: 'Database description files: match-away-player-y4'
- '@id': references/database-description#match-away-player-y5
  '@type': Passage
  locator: database_description/Match.csv#row=50
  text: 'column: away_player_Y5'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: dc17c03e591ddf96885a4fab329c87c10e7679cb19f6bd29187b9e4e101d4d19
  label: 'Database description files: match-away-player-y5'
- '@id': references/database-description#match-away-player-y6
  '@type': Passage
  locator: database_description/Match.csv#row=51
  text: 'column: away_player_Y6'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 41c856bdc361aaea23ba77e2cccee555e23d3a30c5e321d8c73be3a17f87bc57
  label: 'Database description files: match-away-player-y6'
- '@id': references/database-description#match-away-player-y7
  '@type': Passage
  locator: database_description/Match.csv#row=52
  text: 'column: away_player_Y7'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: be61d82704e62c59823414683b5dcc7172061ab6b36b9604a76bea63a25ab0b8
  label: 'Database description files: match-away-player-y7'
- '@id': references/database-description#match-away-player-y8
  '@type': Passage
  locator: database_description/Match.csv#row=53
  text: 'column: away_player_Y8'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 70f0c3bbf70c1e860b50ed5a7377b21b84603289d01faff63c3ff9c334cd1634
  label: 'Database description files: match-away-player-y8'
- '@id': references/database-description#match-away-player-y9
  '@type': Passage
  locator: database_description/Match.csv#row=54
  text: 'column: away_player_Y9'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 90eb365a6fd1ebfd563fb0c26a525a84e533f2d43bf36f5ce9e1e5325dd54c72
  label: 'Database description files: match-away-player-y9'
- '@id': references/database-description#match-away-player-y10
  '@type': Passage
  locator: database_description/Match.csv#row=55
  text: 'column: away_player_Y10'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: d7ee751b08669f353ffd9278d09a12956f44d7967d31a4b2d7ec58f5036cf706
  label: 'Database description files: match-away-player-y10'
- '@id': references/database-description#match-away-player-y11
  '@type': Passage
  locator: database_description/Match.csv#row=56
  text: 'column: away_player_Y11'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 53249f10303fc7758cce841ade0535d92aa7902cb18d3fefe6d542f15c32ca6d
  label: 'Database description files: match-away-player-y11'
- '@id': references/database-description#match-home-player-1
  '@type': Passage
  locator: database_description/Match.csv#row=57
  text: 'column: home_player_1'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 3f6943bc056cceadb24c88ed840dcce9e7928d587da6a654e741da8eb55efd4e
  label: 'Database description files: match-home-player-1'
- '@id': references/database-description#match-home-player-2
  '@type': Passage
  locator: database_description/Match.csv#row=58
  text: 'column: home_player_2'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 8a95190734a43ba09290305188df368484a29564c723211b4f84a515d4650867
  label: 'Database description files: match-home-player-2'
- '@id': references/database-description#match-home-player-3
  '@type': Passage
  locator: database_description/Match.csv#row=59
  text: 'column: home_player_3'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 52e9adec8e54a643851cf19cc92afc629d30498c17854ba4f84c924a558fc1c8
  label: 'Database description files: match-home-player-3'
- '@id': references/database-description#match-home-player-4
  '@type': Passage
  locator: database_description/Match.csv#row=60
  text: 'column: home_player_4'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 5390468419e8d22339163cd13e4b29540a67b67f360acfb8acfd06a65ffdeac5
  label: 'Database description files: match-home-player-4'
- '@id': references/database-description#match-home-player-5
  '@type': Passage
  locator: database_description/Match.csv#row=61
  text: 'column: home_player_5'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 27d7c7398dc332d2d785ff03177f9a3bfe11fd1ed6c5a6442869674315a27c15
  label: 'Database description files: match-home-player-5'
- '@id': references/database-description#match-home-player-6
  '@type': Passage
  locator: database_description/Match.csv#row=62
  text: 'column: home_player_6'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: f5fbacbba45aea3d299055ffbf656a83617d638a20dac75e00933c2e0b6d2dc5
  label: 'Database description files: match-home-player-6'
- '@id': references/database-description#match-home-player-7
  '@type': Passage
  locator: database_description/Match.csv#row=63
  text: 'column: home_player_7'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 025b9914f143720a7cfc113444e01c2476457fd003ad455dbd22752ea238e861
  label: 'Database description files: match-home-player-7'
- '@id': references/database-description#match-home-player-8
  '@type': Passage
  locator: database_description/Match.csv#row=64
  text: 'column: home_player_8'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: f159a51d61290136f0594ec3c17f9a5a3fef4f1f875c26ddcaa2c017b3c745b9
  label: 'Database description files: match-home-player-8'
- '@id': references/database-description#match-home-player-9
  '@type': Passage
  locator: database_description/Match.csv#row=65
  text: 'column: home_player_9'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: f14c4cae032d249c42c5864b1cfd879b9ee27ec49421f042af369e585fbb334b
  label: 'Database description files: match-home-player-9'
- '@id': references/database-description#match-home-player-10
  '@type': Passage
  locator: database_description/Match.csv#row=66
  text: 'column: home_player_10'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 2e461fc200ae7fb75474cdf8d5dff9689a99305e9cfd828f89ea86d0b3b00ea0
  label: 'Database description files: match-home-player-10'
- '@id': references/database-description#match-home-player-11
  '@type': Passage
  locator: database_description/Match.csv#row=67
  text: 'column: home_player_11'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 892f5e6c67279314da6668194291a43b98d349e85c8404945b4cabd64fbe8024
  label: 'Database description files: match-home-player-11'
- '@id': references/database-description#match-away-player-1
  '@type': Passage
  locator: database_description/Match.csv#row=68
  text: 'column: away_player_1'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: ca946d2bc9c9083752114a03a44d08cf49da2039c61a3e0e3d9fbb69d79d5a58
  label: 'Database description files: match-away-player-1'
- '@id': references/database-description#match-away-player-2
  '@type': Passage
  locator: database_description/Match.csv#row=69
  text: 'column: away_player_2'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 48d1aa4233d273880b17550687177f9fc888d8fe1dfbdc8e376749677bfc78a9
  label: 'Database description files: match-away-player-2'
- '@id': references/database-description#match-away-player-3
  '@type': Passage
  locator: database_description/Match.csv#row=70
  text: 'column: away_player_3'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 7d9fa25d72d1eece2b2ce9e775c33a3b0a079b9e79419835e6f4720e18566595
  label: 'Database description files: match-away-player-3'
- '@id': references/database-description#match-away-player-4
  '@type': Passage
  locator: database_description/Match.csv#row=71
  text: 'column: away_player_4'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 20301ae0579a43fc0efadf9cfdd370f8cc6e7eb5ea48debb5d54c000b75f76f3
  label: 'Database description files: match-away-player-4'
- '@id': references/database-description#match-away-player-5
  '@type': Passage
  locator: database_description/Match.csv#row=72
  text: 'column: away_player_5'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 9e5d18c39f0797abe483c99ff4243579dae942ad3b5bc99737e98a424217fd3f
  label: 'Database description files: match-away-player-5'
- '@id': references/database-description#match-away-player-6
  '@type': Passage
  locator: database_description/Match.csv#row=73
  text: 'column: away_player_6'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 411262de80c1f57ae0c4cb69a5a4a7be3ceaf1f26d9b018c6c3589d7d1239e96
  label: 'Database description files: match-away-player-6'
- '@id': references/database-description#match-away-player-7
  '@type': Passage
  locator: database_description/Match.csv#row=74
  text: 'column: away_player_7'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: c913338f360e9484ff01977b67fd295c8203e5adf9dc6358ca5f1b6ec28fc836
  label: 'Database description files: match-away-player-7'
- '@id': references/database-description#match-away-player-8
  '@type': Passage
  locator: database_description/Match.csv#row=75
  text: 'column: away_player_8'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 92d9cc0d9db67b11d3f1c180d9f7bb35e65c92b8d9076a2814516ad4f30fc856
  label: 'Database description files: match-away-player-8'
- '@id': references/database-description#match-away-player-9
  '@type': Passage
  locator: database_description/Match.csv#row=76
  text: 'column: away_player_9'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 659b7f9f3ea522031195d47b1ddecfa11413b414db6c57727496c4f9e366f9cd
  label: 'Database description files: match-away-player-9'
- '@id': references/database-description#match-away-player-10
  '@type': Passage
  locator: database_description/Match.csv#row=77
  text: 'column: away_player_10'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 36a596979c399cc3a6b3822ddc6918a6bda04aeb31d24f8619a1d98b5dac1764
  label: 'Database description files: match-away-player-10'
- '@id': references/database-description#match-away-player-11
  '@type': Passage
  locator: database_description/Match.csv#row=78
  text: 'column: away_player_11'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: edf2e14966f9e84abf87b7440a125a7dc679f52a676041750ff2b3ff172568bb
  label: 'Database description files: match-away-player-11'
- '@id': references/database-description#match-goal
  '@type': Passage
  locator: database_description/Match.csv#row=79
  text: 'column: goal

    description: the goal of the match

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 6847b14617569c55e5c658141ae991573fa601ee539d5f557228ee11f04de4bb
  label: 'Database description files: match-goal'
- '@id': references/database-description#match-shoton
  '@type': Passage
  locator: database_description/Match.csv#row=80
  text: "column: shoton\nexpanded name: shot on\ndescription: the shot on goal of the match\ndata format: text\nvalue description: commonsense reasoning: \nA shot on goal is a shot that enters the goal or would have entered the goal if it had not been blocked by the goalkeeper or another defensive player."
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 56b7db0cc8f610d97f84e5b15bf032a96f20a0e8b9aaceaa1010430e87eb8981
  label: 'Database description files: match-shoton'
- '@id': references/database-description#match-shotoff
  '@type': Passage
  locator: database_description/Match.csv#row=81
  text: 'column: shotoff

    expanded name: shot off

    description: the shot off goal of the match, which is the opposite of shot on

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 1898e5df0ce9f4d317664998dec515b41c38944d4edfae8df961e17dabe7d4f6
  label: 'Database description files: match-shotoff'
- '@id': references/database-description#match-foulcommit
  '@type': Passage
  locator: database_description/Match.csv#row=82
  text: 'column: foulcommit

    expanded name: foul commit

    description: the fouls occurred in the match

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 9b0208fa2f1a029d3f37a156061e922c6451f5043ced4b2ef65751a6294c9349
  label: 'Database description files: match-foulcommit'
- '@id': references/database-description#match-card
  '@type': Passage
  locator: database_description/Match.csv#row=83
  text: 'column: card

    description: the cards given in the match

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 11794acc90d9b67ff614c53b0fc69de7081ec2a9e4cf79660a4543bec23de84a
  label: 'Database description files: match-card'
- '@id': references/database-description#match-cross
  '@type': Passage
  locator: database_description/Match.csv#row=84
  text: 'column: cross

    description: Balls sent into the opposition team''s area from a wide position in the match

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 300746f3fe7a1f035fc00be4179dda49dc483a97eb930b73f644388514e75870
  label: 'Database description files: match-cross'
- '@id': references/database-description#match-corner
  '@type': Passage
  locator: database_description/Match.csv#row=85
  text: 'column: corner

    description: Ball goes out of play for a corner kick in the match

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: ae98460f203dd12987b301dde809f30bd7f22d1d03a500623379549eb0e6ba51
  label: 'Database description files: match-corner'
- '@id': references/database-description#match-possession
  '@type': Passage
  locator: database_description/Match.csv#row=86
  text: 'column: possession

    description: The duration from a player taking over the ball in the match

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: c1d744fffb2f7fd5e8488a2e822f35ca32b5ed78c0f48bac7a522431bbedd0dc
  label: 'Database description files: match-possession'
- '@id': references/database-description#match-b365h
  '@type': Passage
  locator: database_description/Match.csv#row=87
  text: 'column: B365H'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 860b0a690f3b84d36898fac1d937df4e8365e17932f9442063af6f3c12d889c4
  label: 'Database description files: match-b365h'
- '@id': references/database-description#match-b365d
  '@type': Passage
  locator: database_description/Match.csv#row=88
  text: 'column: B365D'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 7e09fcdb1058856c2a0cd204d7c531cfd9cb648cbe72e016513923d3f0921dec
  label: 'Database description files: match-b365d'
- '@id': references/database-description#match-b365a
  '@type': Passage
  locator: database_description/Match.csv#row=89
  text: 'column: B365A'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: e7533ffd04ed15fc0e5c9e5ebed8099434421f5eb19b97efba4feb7a218982b9
  label: 'Database description files: match-b365a'
- '@id': references/database-description#match-bwh
  '@type': Passage
  locator: database_description/Match.csv#row=90
  text: 'column: BWH'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 26e25f75ace5fb968701a7070e1e4926fe693374efc383bc3e3a4e88278f680d
  label: 'Database description files: match-bwh'
- '@id': references/database-description#match-bwd
  '@type': Passage
  locator: database_description/Match.csv#row=91
  text: 'column: BWD'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 540cb94f9cf390dfc1041a421e37490338116f339f135ef257ec827e0a299fe6
  label: 'Database description files: match-bwd'
- '@id': references/database-description#match-bwa
  '@type': Passage
  locator: database_description/Match.csv#row=92
  text: 'column: BWA'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 154d4b9a15db3c11ceb0aeef27893a21a39c5beecf9978ba8e647a4390282bbb
  label: 'Database description files: match-bwa'
- '@id': references/database-description#match-iwh
  '@type': Passage
  locator: database_description/Match.csv#row=93
  text: 'column: IWH'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: dc5897cb6cf175a8d5eb531e53e9d449721f54ca68e447e614caac9f734668f8
  label: 'Database description files: match-iwh'
- '@id': references/database-description#match-iwd
  '@type': Passage
  locator: database_description/Match.csv#row=94
  text: 'column: IWD'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 9db5307c5191a11daf80ec34b11d5efe5d455b37786a0397a2a376c3d1785b29
  label: 'Database description files: match-iwd'
- '@id': references/database-description#match-iwa
  '@type': Passage
  locator: database_description/Match.csv#row=95
  text: 'column: IWA'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 2ca32cbf2932dc46c33a3fed354edd1fa98312ee7bec80e0b2ae906663e5ce87
  label: 'Database description files: match-iwa'
- '@id': references/database-description#match-lbh
  '@type': Passage
  locator: database_description/Match.csv#row=96
  text: 'column: LBH'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: efe531df7916d029327405b6554c73832a95fefcab663e5dd106a2cfb8943ecf
  label: 'Database description files: match-lbh'
- '@id': references/database-description#match-lbd
  '@type': Passage
  locator: database_description/Match.csv#row=97
  text: 'column: LBD'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 31869493354abd571cb6dae6fc2dd73c4fc1c1e567e08e937dbad23ffe036004
  label: 'Database description files: match-lbd'
- '@id': references/database-description#match-lba
  '@type': Passage
  locator: database_description/Match.csv#row=98
  text: 'column: LBA'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 4453976403689501eba15ffcd672b7dbb89bdb7f8d43f5f9f1547629ecfab6f9
  label: 'Database description files: match-lba'
- '@id': references/database-description#match-psh
  '@type': Passage
  locator: database_description/Match.csv#row=99
  text: 'column: PSH'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 5d73f66d245618ec51e0c5c082f2de819c442747f5b596e55db1dde85a8c3463
  label: 'Database description files: match-psh'
- '@id': references/database-description#match-psd
  '@type': Passage
  locator: database_description/Match.csv#row=100
  text: 'column: PSD'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: a723e73aafd0d774c2c89c32751de9946c4722d13d73907141bdccb8bd660977
  label: 'Database description files: match-psd'
- '@id': references/database-description#match-psa
  '@type': Passage
  locator: database_description/Match.csv#row=101
  text: 'column: PSA'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: b99703b4702446b25f1d6f88d64b8b702481b212e8dd3bab725d1194572373cd
  label: 'Database description files: match-psa'
- '@id': references/database-description#match-whh
  '@type': Passage
  locator: database_description/Match.csv#row=102
  text: 'column: WHH'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 5d11c17e2843aa914afe7adab39d68790fbbccbdf9dd485753ea8843460f3d68
  label: 'Database description files: match-whh'
- '@id': references/database-description#match-whd
  '@type': Passage
  locator: database_description/Match.csv#row=103
  text: 'column: WHD'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 21975ac2dde7e2dc7f605e23042f97b78c06c15998ee02ece631e3de1cd0c11a
  label: 'Database description files: match-whd'
- '@id': references/database-description#match-wha
  '@type': Passage
  locator: database_description/Match.csv#row=104
  text: 'column: WHA'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: db8a3a0adf073c4f68527394e380824b0b0b931eef690160bb00a2a450674602
  label: 'Database description files: match-wha'
- '@id': references/database-description#match-sjh
  '@type': Passage
  locator: database_description/Match.csv#row=105
  text: 'column: SJH'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: eb56888a259b3fee695c451fdf322434d04ed7a311c2d511ede3315983405fe7
  label: 'Database description files: match-sjh'
- '@id': references/database-description#match-sjd
  '@type': Passage
  locator: database_description/Match.csv#row=106
  text: 'column: SJD'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: db315c814e0c785353cbd04db54fb61c341a2f26f3343a06b334087b29528f60
  label: 'Database description files: match-sjd'
- '@id': references/database-description#match-sja
  '@type': Passage
  locator: database_description/Match.csv#row=107
  text: 'column: SJA'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: d729cb19da7394e3312fd587385be027142cc62133515b347f5835f2779fd85c
  label: 'Database description files: match-sja'
- '@id': references/database-description#match-vch
  '@type': Passage
  locator: database_description/Match.csv#row=108
  text: 'column: VCH'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 1517383a5b99746233552efc13ff874165386822d68629ae9788f91d7c6db25c
  label: 'Database description files: match-vch'
- '@id': references/database-description#match-vcd
  '@type': Passage
  locator: database_description/Match.csv#row=109
  text: 'column: VCD'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 374486bbd3872ff0de5e6191d6657be9fe1e66c76eac1968f1aa145fb35eab10
  label: 'Database description files: match-vcd'
- '@id': references/database-description#match-vca
  '@type': Passage
  locator: database_description/Match.csv#row=110
  text: 'column: VCA'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: fff2b52fbaa0215b24e76fb9b67a192ea967f2e36997a69a40101e63bb5e16c8
  label: 'Database description files: match-vca'
- '@id': references/database-description#match-gbh
  '@type': Passage
  locator: database_description/Match.csv#row=111
  text: 'column: GBH'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: f6403eb59d41f4bb8212edeac2a2398cb9faa64b0c9c52ebb8932db12db1d71b
  label: 'Database description files: match-gbh'
- '@id': references/database-description#match-gbd
  '@type': Passage
  locator: database_description/Match.csv#row=112
  text: 'column: GBD'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 9d3dbcd8ca3cf04141befa2df79fc3944a1b3d682c5a39230926bd79af00f53b
  label: 'Database description files: match-gbd'
- '@id': references/database-description#match-gba
  '@type': Passage
  locator: database_description/Match.csv#row=113
  text: 'column: GBA'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: f26bb794c1d1f53449cdb9496ee3b9bbcba6a4449255fe4bc6158e96538c1c4b
  label: 'Database description files: match-gba'
- '@id': references/database-description#match-bsh
  '@type': Passage
  locator: database_description/Match.csv#row=114
  text: 'column: BSH'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 6e7408253895266c2b9bc32ee0dc4c35f361550e05d0a6c63393f8b15503529c
  label: 'Database description files: match-bsh'
- '@id': references/database-description#match-bsd
  '@type': Passage
  locator: database_description/Match.csv#row=115
  text: 'column: BSD'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 579fa4cbffdee417852e8c8c09f2af9304a4f4e3ba14b6fd94b66a5f864b0678
  label: 'Database description files: match-bsd'
- '@id': references/database-description#match-bsa
  '@type': Passage
  locator: database_description/Match.csv#row=116
  text: 'column: BSA'
  textKind: csv-row-fields
  sourceVersion: 2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd
  passageSha256: 01d17f356106b77fafa53577e2a7599dd0edba9a139aa2c253cd079451468a61
  label: 'Database description files: match-bsa'
- '@id': references/database-description#player-id
  '@type': Passage
  locator: database_description/Player.csv#row=2
  text: 'column: id

    description: the unique id for players

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: a7a3cdc5c995227bbfcddf88d789f9244ffcfe0f6aed8aa69fcbef084149b92c
  passageSha256: 546e26e954f4719d0bc14a68511786678acd5977ddc7cfdfebf79b00d8cd9962
  label: 'Database description files: player-id'
- '@id': references/database-description#player-player-api-id
  '@type': Passage
  locator: database_description/Player.csv#row=3
  text: 'column: player_api_id

    expanded name: player api id

    description: the id of the player api

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: a7a3cdc5c995227bbfcddf88d789f9244ffcfe0f6aed8aa69fcbef084149b92c
  passageSha256: aa9b88b1041d85a9a73137929c8f807d39ce3ce44a28cf386c79a92a7ca5fb9a
  label: 'Database description files: player-player-api-id'
- '@id': references/database-description#player-player-name
  '@type': Passage
  locator: database_description/Player.csv#row=4
  text: 'column: player_name

    expanded name: player name

    description: player name

    data format: text'
  textKind: csv-row-fields
  sourceVersion: a7a3cdc5c995227bbfcddf88d789f9244ffcfe0f6aed8aa69fcbef084149b92c
  passageSha256: 420824ef3b86b872d2e784552e6b79d262d55d6c944ba68a39662a41cf8b2378
  label: 'Database description files: player-player-name'
- '@id': references/database-description#player-player-fifa-api-id
  '@type': Passage
  locator: database_description/Player.csv#row=5
  text: 'column: player_fifa_api_id

    expanded name: player federation international football association api id

    description: the id of the player fifa api

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: a7a3cdc5c995227bbfcddf88d789f9244ffcfe0f6aed8aa69fcbef084149b92c
  passageSha256: b003b4179b7dbb3c143f796bd16bc2f083be9fba5f5377477a9175b78d5b98f2
  label: 'Database description files: player-player-fifa-api-id'
- '@id': references/database-description#player-birthday
  '@type': Passage
  locator: database_description/Player.csv#row=6
  text: "column: birthday\ndescription: the player's birthday\ndata format: text\nvalue description: e.g. 1992-02-29 00:00:00 \ncommonsense reasoning: \nPlayer A is older than player B means that A's birthday is earlier than B's"
  textKind: csv-row-fields
  sourceVersion: a7a3cdc5c995227bbfcddf88d789f9244ffcfe0f6aed8aa69fcbef084149b92c
  passageSha256: a728496df58bcef128328fb496d79153f322db96b285109e058bf6a541bb6350
  label: 'Database description files: player-birthday'
- '@id': references/database-description#player-height
  '@type': Passage
  locator: database_description/Player.csv#row=7
  text: 'column: height

    description: the player''s height

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: a7a3cdc5c995227bbfcddf88d789f9244ffcfe0f6aed8aa69fcbef084149b92c
  passageSha256: 94f4baffc2d8661a0eafc0fe8867c1d425aad4c82fd42fabcfa3c468d8730717
  label: 'Database description files: player-height'
- '@id': references/database-description#player-weight
  '@type': Passage
  locator: database_description/Player.csv#row=8
  text: 'column: weight

    description: the player''s weight

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: a7a3cdc5c995227bbfcddf88d789f9244ffcfe0f6aed8aa69fcbef084149b92c
  passageSha256: d0ae589429b997d04f0640b2728c0f24185cc19a0e366028fa3bb8d9ceb5319b
  label: 'Database description files: player-weight'
- '@id': references/database-description#player-attributes-id
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=2
  text: 'column: id

    description: the unique id for players

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: 546e26e954f4719d0bc14a68511786678acd5977ddc7cfdfebf79b00d8cd9962
  label: 'Database description files: player-attributes-id'
- '@id': references/database-description#player-attributes-player-fifa-api-id
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=3
  text: 'column: player_fifa_api_id

    expanded name: player federation international football association api id

    description: the id of the player fifa api

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: b003b4179b7dbb3c143f796bd16bc2f083be9fba5f5377477a9175b78d5b98f2
  label: 'Database description files: player-attributes-player-fifa-api-id'
- '@id': references/database-description#player-attributes-player-api-id
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=4
  text: 'column: player_api_id

    expanded name: player api id

    description: the id of the player api

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: aa9b88b1041d85a9a73137929c8f807d39ce3ce44a28cf386c79a92a7ca5fb9a
  label: 'Database description files: player-attributes-player-api-id'
- '@id': references/database-description#player-attributes-date
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=5
  text: 'column: date

    description: date

    data format: text

    value description: e.g. 2016-02-18 00:00:00'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: cbbbb3e2ca57a6a2ef34553d7ce1d80361df68714725a504f022d17b40f6a716
  label: 'Database description files: player-attributes-date'
- '@id': references/database-description#player-attributes-overall-rating
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=6
  text: "column: overall_rating\ndescription: the overall rating of the player\ndata format: integer\nvalue description: commonsense reasoning: \nThe rating is between 0-100 which is calculated by FIFA.\n Higher overall rating means the player has a stronger overall strength."
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: c4a51b50588cb4fd898443ed6a32f4900ed0b6a84bdd0d466a4dfc6ef823d9c0
  label: 'Database description files: player-attributes-overall-rating'
- '@id': references/database-description#player-attributes-potential
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=7
  text: "column: potential\ndescription: potential of the player\ndata format: integer\nvalue description: commonsense reasoning: \nThe potential score is between 0-100 which is calculated by FIFA.\n Higher potential score means that the player has more potential"
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: b434c1abb3c4172dc9173e298c076b8b06f5352a775943d79e40de51780b61b9
  label: 'Database description files: player-attributes-potential'
- '@id': references/database-description#player-attributes-preferred-foot
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=8
  text: 'column: preferred_foot

    expanded name: preferred foot

    description: the player''s preferred foot when attacking

    data format: text

    value description: right/ left'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: 1944c4558d7e3f63d52cdf7c41e88aee6305948e3c88d506508fad55b860cfb6
  label: 'Database description files: player-attributes-preferred-foot'
- '@id': references/database-description#player-attributes-attacking-work-rate
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=9
  text: "column: attacking_work_rate\nexpanded name: attacking work rate\ndescription: the player's attacking work rate\ndata format: text\nvalue description: commonsense reasoning: \n• high: implies that the player is going to be in all of your attack moves\n• medium: implies that the player will select the attack actions he will join in\n• low: remain in his position while the team attacks"
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: 2c32ba685ca12bfbdcb62d7710c7d42bddd6c019153be4dc847f28ad0e0c8089
  label: 'Database description files: player-attributes-attacking-work-rate'
- '@id': references/database-description#player-attributes-defensive-work-rate
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=10
  text: "column: defensive_work_rate\ndescription: the player's defensive work rate\ndata format: text\nvalue description: commonsense reasoning: \n• high: remain in his position and defense while the team attacks \n• medium: implies that the player will select the defensive actions he will join in\n• low: implies that the player is going to be in all of your attack moves instead of defensing"
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: dbaffc43096474cab7cd850d99ca30c01f31abc28dd489b8485edf273be7655e
  label: 'Database description files: player-attributes-defensive-work-rate'
- '@id': references/database-description#player-attributes-crossing
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=11
  text: "column: crossing\ndescription: the player's crossing score\ndata format: integer\nvalue description: commonsense reasoning: \nCross is a long pass into the opponent's goal towards the header of sixth-yard teammate.\n The crossing score is between 0-100 which measures the tendency/frequency of crosses in the box.\n Higher potential score means that the player performs better in crossing actions."
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: da23cf5abb518fa81b14ebd537c3570e7cc4213dbe127517a080d1cbde071830
  label: 'Database description files: player-attributes-crossing'
- '@id': references/database-description#player-attributes-finishing
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=12
  text: 'column: finishing

    description: the player''s finishing rate

    data format: integer

    value description: 0-100 which is calculated by FIFA'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: 61bcbdadf8766d0024949f1daa5d75b9530aabd133006b8fdebda32feaaf6f5b
  label: 'Database description files: player-attributes-finishing'
- '@id': references/database-description#player-attributes-heading-accuracy
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=13
  text: 'column: heading_accuracy

    expanded name: heading accuracy

    description: the player''s heading accuracy

    data format: integer

    value description: 0-100 which is calculated by FIFA'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: 983172d3933ee2944916e9546c512a1cceb76e7b9edfbc1a605c4b1cce32a0f1
  label: 'Database description files: player-attributes-heading-accuracy'
- '@id': references/database-description#player-attributes-short-passing
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=14
  text: 'column: short_passing

    expanded name: short passing

    description: the player''s short passing score

    data format: integer

    value description: 0-100 which is calculated by FIFA'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: f25890b136ee9d4aa542a896608e72b25f88fa890acd5f4f57bc313a6f98dcc1
  label: 'Database description files: player-attributes-short-passing'
- '@id': references/database-description#player-attributes-volleys
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=15
  text: 'column: volleys

    description: the player''s volley score

    data format: integer

    value description: 0-100 which is calculated by FIFA'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: 428ec278cd6ead892c9c6d505615425cf2aa4f604aeae33101604dc5ca3e4640
  label: 'Database description files: player-attributes-volleys'
- '@id': references/database-description#player-attributes-dribbling
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=16
  text: 'column: dribbling

    description: the player''s dribbling score

    data format: integer

    value description: 0-100 which is calculated by FIFA'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: bbc2ea0fe9de461132d79eb19f03fa55e999811ae94bb9b023125a09c044b9c0
  label: 'Database description files: player-attributes-dribbling'
- '@id': references/database-description#player-attributes-curve
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=17
  text: 'column: curve

    description: the player''s curve score

    data format: integer

    value description: 0-100 which is calculated by FIFA'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: eb491949e30d02a85e6ff0bb76083ffeb2c27f50ccee8eba85e782eac73f7191
  label: 'Database description files: player-attributes-curve'
- '@id': references/database-description#player-attributes-free-kick-accuracy
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=18
  text: 'column: free_kick_accuracy

    expanded name: free kick accuracy

    description: the player''s free kick accuracy

    data format: integer

    value description: 0-100 which is calculated by FIFA'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: 24ce038a0ef83372dc5feb52776b5082452cc8190606056904b94a5ed15b63cb
  label: 'Database description files: player-attributes-free-kick-accuracy'
- '@id': references/database-description#player-attributes-long-passing
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=19
  text: 'column: long_passing

    expanded name: long passing

    description: the player''s long passing score

    data format: integer

    value description: 0-100 which is calculated by FIFA'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: 28b0a89d858af5412d8322384a603988ffc39a8516b4dedb710c05831fce7066
  label: 'Database description files: player-attributes-long-passing'
- '@id': references/database-description#player-attributes-ball-control
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=20
  text: 'column: ball_control

    expanded name: ball control

    description: the player''s ball control score

    data format: integer

    value description: 0-100 which is calculated by FIFA'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: a128be64d1d6ce988b70f55e4ac71ca373602504f62b21aaa0979c7a2d52549b
  label: 'Database description files: player-attributes-ball-control'
- '@id': references/database-description#player-attributes-acceleration
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=21
  text: 'column: acceleration

    description: the player''s acceleration score

    data format: integer

    value description: 0-100 which is calculated by FIFA'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: f787e37223c150c778fa4b9c14e262fc88dd8e550bf326c1c3a71ecd04b26496
  label: 'Database description files: player-attributes-acceleration'
- '@id': references/database-description#player-attributes-sprint-speed
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=22
  text: 'column: sprint_speed

    expanded name: sprint speed

    description: the player''s sprint speed

    data format: integer

    value description: 0-100 which is calculated by FIFA'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: aa99fb86ee5f9411392444b42d095a6d20e4bd7439fc018d7718fd3f187aca0b
  label: 'Database description files: player-attributes-sprint-speed'
- '@id': references/database-description#player-attributes-agility
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=23
  text: 'column: agility

    description: the player''s agility

    data format: integer

    value description: 0-100 which is calculated by FIFA'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: 695de12ba600b9d89af886bbb32bd0ec3aa290b6a21c59cfa745cfbaeb37a599
  label: 'Database description files: player-attributes-agility'
- '@id': references/database-description#player-attributes-reactions
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=24
  text: 'column: reactions

    description: the player''s reactions score

    data format: integer

    value description: 0-100 which is calculated by FIFA'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: 9aef6632f0b6da36ab7ebf42f307902599659532919170a2be575c31d93a7762
  label: 'Database description files: player-attributes-reactions'
- '@id': references/database-description#player-attributes-balance
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=25
  text: 'column: balance

    description: the player''s balance score

    data format: integer

    value description: 0-100 which is calculated by FIFA'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: a0c79d56d64b4f379a920e71dec0a5f41bceefa70b07521c1e760a0bf0f0b384
  label: 'Database description files: player-attributes-balance'
- '@id': references/database-description#player-attributes-shot-power
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=26
  text: 'column: shot_power

    expanded name: shot power

    description: the player''s shot power

    data format: integer

    value description: 0-100 which is calculated by FIFA'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: ceaa9cb312682f4af15abd0bdf2d5175406bc84f311299fe5b6aa7d024f7d4b5
  label: 'Database description files: player-attributes-shot-power'
- '@id': references/database-description#player-attributes-jumping
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=27
  text: 'column: jumping

    description: the player''s jumping score

    data format: integer

    value description: 0-100 which is calculated by FIFA'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: eaa6b7e2026cafe1c4675d8c5627814caf850dc8626508021b0da92bc95ccc52
  label: 'Database description files: player-attributes-jumping'
- '@id': references/database-description#player-attributes-stamina
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=28
  text: 'column: stamina

    description: the player''s stamina score

    data format: integer

    value description: 0-100 which is calculated by FIFA'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: b87f882dc91b2499e2754152c3d3e0481e44709dac25e2f95298b99714807620
  label: 'Database description files: player-attributes-stamina'
- '@id': references/database-description#player-attributes-strength
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=29
  text: 'column: strength

    description: the player''s strength score

    data format: integer

    value description: 0-100 which is calculated by FIFA'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: 82115828801ebb9418340dfe86edc8004ffd5c87b6a3358a49b521af32243c3e
  label: 'Database description files: player-attributes-strength'
- '@id': references/database-description#player-attributes-long-shots
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=30
  text: 'column: long_shots

    expanded name: long shots

    description: the player''s long shots score

    data format: integer

    value description: 0-100 which is calculated by FIFA'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: e680c7bc096d90f8dfa793f78b381b81596cd732ffeba2a4f7bcd9a975b217a8
  label: 'Database description files: player-attributes-long-shots'
- '@id': references/database-description#player-attributes-aggression
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=31
  text: 'column: aggression

    description: the player''s aggression score

    data format: integer

    value description: 0-100 which is calculated by FIFA'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: ca3e75f179c61b7228d4af305c9a757b7f37b8b03f0afc779b796a8d1c288d77
  label: 'Database description files: player-attributes-aggression'
- '@id': references/database-description#player-attributes-interceptions
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=32
  text: 'column: interceptions

    description: the player''s interceptions score

    data format: integer

    value description: 0-100 which is calculated by FIFA'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: fbcfd36ee4c1b6541ac31c2677adcad32fa1ed361ede08021e3b2579d1a836e6
  label: 'Database description files: player-attributes-interceptions'
- '@id': references/database-description#player-attributes-positioning
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=33
  text: "column: positioning\ndescription: the player's \npositioning score\ndata format: integer\nvalue description: 0-100 which is calculated by FIFA"
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: fd995b7db63bd70931f3f24230d079487ae88af2be11431c0bca4f4ab398dc27
  label: 'Database description files: player-attributes-positioning'
- '@id': references/database-description#player-attributes-vision
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=34
  text: 'column: vision

    description: the player''s vision score

    data format: integer

    value description: 0-100 which is calculated by FIFA'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: 78a717427c33264ecd14f8a84e701b31fc9d34229516928d20357e0dc185aafc
  label: 'Database description files: player-attributes-vision'
- '@id': references/database-description#player-attributes-penalties
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=35
  text: 'column: penalties

    description: the player''s penalties score

    data format: integer

    value description: 0-100 which is calculated by FIFA'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: 7ee71779de7c4b5db5178290cbdae6791b8f6bab14b24328fdc0259b192848f7
  label: 'Database description files: player-attributes-penalties'
- '@id': references/database-description#player-attributes-marking
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=36
  text: 'column: marking

    description: the player''s markingscore

    data format: integer

    value description: 0-100 which is calculated by FIFA'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: 5f21b24644b5bbc1ea8eda9864c164e42e58cd08d874ac99c3471c7553b80924
  label: 'Database description files: player-attributes-marking'
- '@id': references/database-description#player-attributes-standing-tackle
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=37
  text: 'column: standing_tackle

    expanded name: standing tackle

    description: the player''s standing tackle score

    data format: integer

    value description: 0-100 which is calculated by FIFA'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: 7749cb0eeaee479c0be4d6ae0d6586b5e171511f6779120027c3906e637d7e23
  label: 'Database description files: player-attributes-standing-tackle'
- '@id': references/database-description#player-attributes-sliding-tackle
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=38
  text: 'column: sliding_tackle

    expanded name: sliding tackle

    description: the player''s sliding tackle score

    data format: integer

    value description: 0-100 which is calculated by FIFA'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: 6ad01985559836067575b3ca0d7151d5260f11cc1e35d0be5deeb3918eb6e164
  label: 'Database description files: player-attributes-sliding-tackle'
- '@id': references/database-description#player-attributes-gk-diving
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=39
  text: 'column: gk_diving

    expanded name: goalkeep diving

    description: the player''s goalkeep diving score

    data format: integer

    value description: 0-100 which is calculated by FIFA'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: 64fabdfe51ddc5f7898dbae9d2aa926571770453ac2554e2143d8d03ed87a95c
  label: 'Database description files: player-attributes-gk-diving'
- '@id': references/database-description#player-attributes-gk-handling
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=40
  text: 'column: gk_handling

    expanded name: goalkeep handling

    description: the player''s goalkeep diving score

    data format: integer

    value description: 0-100 which is calculated by FIFA'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: fa46d1a38803fb4ec06eca8b1bde1a09e8eba782569d01a9a2dd50a873c860be
  label: 'Database description files: player-attributes-gk-handling'
- '@id': references/database-description#player-attributes-gk-kicking
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=41
  text: 'column: gk_kicking

    expanded name: goalkeep kicking

    description: the player''s goalkeep kicking score

    data format: integer

    value description: 0-100 which is calculated by FIFA'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: d605f8e316e0b14ec545a6d636e5fa0eb073613e31bce3b988e457253fa8c544
  label: 'Database description files: player-attributes-gk-kicking'
- '@id': references/database-description#player-attributes-gk-positioning
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=42
  text: 'column: gk_positioning

    expanded name: goalkeep positioning

    description: the player''s goalkeep positioning score

    data format: integer

    value description: 0-100 which is calculated by FIFA'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: c7a7520c83a404826a103a2542f6c66f593954a25916cd73e5e987fd68eef62d
  label: 'Database description files: player-attributes-gk-positioning'
- '@id': references/database-description#player-attributes-gk-reflexes
  '@type': Passage
  locator: database_description/Player_Attributes.csv#row=43
  text: 'column: gk_reflexes

    expanded name: goalkeep reflexes

    description: the player''s goalkeep reflexes score

    data format: integer

    value description: 0-100 which is calculated by FIFA'
  textKind: csv-row-fields
  sourceVersion: d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c
  passageSha256: b125fc47f521f4f13b8a2de6242b70a1c25a4394ebd4e0dc5f04d70716a35b52
  label: 'Database description files: player-attributes-gk-reflexes'
- '@id': references/database-description#team-id
  '@type': Passage
  locator: database_description/Team.csv#row=2
  text: 'column: id

    description: the unique id for teams

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 104e03607f09cb41deddcb24a96add08aa2e9d8fc169454c3091a792df9f81ef
  passageSha256: a6a5dc60820d5ef158b42b52254065b83b11eac7f2ea11af26a5611f173f1541
  label: 'Database description files: team-id'
- '@id': references/database-description#team-team-api-id
  '@type': Passage
  locator: database_description/Team.csv#row=3
  text: 'column: team_api_id

    expanded name: team api id

    description: the id of the team api

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 104e03607f09cb41deddcb24a96add08aa2e9d8fc169454c3091a792df9f81ef
  passageSha256: 8059e4b7029fd8d22adb0aeba326934de767e9a53ee8ef19f2fca02fe849f5e5
  label: 'Database description files: team-team-api-id'
- '@id': references/database-description#team-team-fifa-api-id
  '@type': Passage
  locator: database_description/Team.csv#row=4
  text: 'column: team_fifa_api_id

    expanded name: team federation international football association api id

    description: the id of the team fifa api

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 104e03607f09cb41deddcb24a96add08aa2e9d8fc169454c3091a792df9f81ef
  passageSha256: 7e9a72871df53548016ac1278d8f7f46a6c00fa9db570c2bf53bb052cea787e6
  label: 'Database description files: team-team-fifa-api-id'
- '@id': references/database-description#team-team-long-name
  '@type': Passage
  locator: database_description/Team.csv#row=5
  text: 'column: team_long_name

    expanded name: team long name

    description: the team''s long name

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 104e03607f09cb41deddcb24a96add08aa2e9d8fc169454c3091a792df9f81ef
  passageSha256: f3e787e43192725e588b3f4d39db6613ed508390d5914c1b76934407d366f6a9
  label: 'Database description files: team-team-long-name'
- '@id': references/database-description#team-team-short-name
  '@type': Passage
  locator: database_description/Team.csv#row=6
  text: 'column: team_short_name

    expanded name: team short name

    description: the team''s short name

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 104e03607f09cb41deddcb24a96add08aa2e9d8fc169454c3091a792df9f81ef
  passageSha256: 0db41b582996e33ad17e7e35b1db475329d369a5eeab207a3cfffdc5f3bbf762
  label: 'Database description files: team-team-short-name'
- '@id': references/database-description#team-attributes-id
  '@type': Passage
  locator: database_description/Team_Attributes.csv#row=2
  text: 'column: id

    description: the unique id for teams

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 3fbad7950903c65a467c291282ab90d773a9e517802e0fffad5c5abfa7390840
  passageSha256: a6a5dc60820d5ef158b42b52254065b83b11eac7f2ea11af26a5611f173f1541
  label: 'Database description files: team-attributes-id'
- '@id': references/database-description#team-attributes-team-fifa-api-id
  '@type': Passage
  locator: database_description/Team_Attributes.csv#row=3
  text: 'column: team_fifa_api_id

    expanded name: team federation international football association api id

    description: the id of the team fifa api

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 3fbad7950903c65a467c291282ab90d773a9e517802e0fffad5c5abfa7390840
  passageSha256: 7e9a72871df53548016ac1278d8f7f46a6c00fa9db570c2bf53bb052cea787e6
  label: 'Database description files: team-attributes-team-fifa-api-id'
- '@id': references/database-description#team-attributes-team-api-id
  '@type': Passage
  locator: database_description/Team_Attributes.csv#row=4
  text: 'column: team_api_id

    expanded name: team api id

    description: the id of the team api

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 3fbad7950903c65a467c291282ab90d773a9e517802e0fffad5c5abfa7390840
  passageSha256: 8059e4b7029fd8d22adb0aeba326934de767e9a53ee8ef19f2fca02fe849f5e5
  label: 'Database description files: team-attributes-team-api-id'
- '@id': references/database-description#team-attributes-date
  '@type': Passage
  locator: database_description/Team_Attributes.csv#row=5
  text: 'column: date

    description: Date

    data format: text

    value description: e.g. 2010-02-22 00:00:00'
  textKind: csv-row-fields
  sourceVersion: 3fbad7950903c65a467c291282ab90d773a9e517802e0fffad5c5abfa7390840
  passageSha256: 54c95dc7aa312ce26b76f58d4f21f617d6fed2af8a92b5ee7466cb9b01ac598e
  label: 'Database description files: team-attributes-date'
- '@id': references/database-description#team-attributes-buildupplayspeed
  '@type': Passage
  locator: database_description/Team_Attributes.csv#row=6
  text: 'column: buildUpPlaySpeed

    expanded name: build Up Play Speed

    description: the speed in which attacks are put together

    data format: integer

    value description: the score which is between 1-00 to measure the team''s attack speed'
  textKind: csv-row-fields
  sourceVersion: 3fbad7950903c65a467c291282ab90d773a9e517802e0fffad5c5abfa7390840
  passageSha256: f2d5d7673a3af0ea1776340d959ae2781a0d71d208cb638d8011115bb793818d
  label: 'Database description files: team-attributes-buildupplayspeed'
- '@id': references/database-description#team-attributes-buildupplayspeedclass
  '@type': Passage
  locator: database_description/Team_Attributes.csv#row=7
  text: "column: buildUpPlaySpeedClass\nexpanded name: build Up Play Speed Class\ndescription: the speed class\ndata format: text\nvalue description: commonsense reasoning: \n• Slow: 1-33\n• Balanced: 34-66\n• Fast: 66-100"
  textKind: csv-row-fields
  sourceVersion: 3fbad7950903c65a467c291282ab90d773a9e517802e0fffad5c5abfa7390840
  passageSha256: 4429c64b6c11a7ba70bec1f07616a895e6b7c3357f14b2f5ce3c80b716fd57c8
  label: 'Database description files: team-attributes-buildupplayspeedclass'
- '@id': references/database-description#team-attributes-buildupplaydribbling
  '@type': Passage
  locator: database_description/Team_Attributes.csv#row=8
  text: 'column: buildUpPlayDribbling

    expanded name: build Up Play Dribbling

    description: the tendency/ frequency of dribbling

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 3fbad7950903c65a467c291282ab90d773a9e517802e0fffad5c5abfa7390840
  passageSha256: 3dd90ee96690801102a0f25bf154072934c6794e16e06a9f19900d92257636c4
  label: 'Database description files: team-attributes-buildupplaydribbling'
- '@id': references/database-description#team-attributes-buildupplaydribblingclass
  '@type': Passage
  locator: database_description/Team_Attributes.csv#row=9
  text: "column: buildUpPlayDribblingClass\nexpanded name: build Up Play Dribbling Class\ndescription: the dribbling class\ndata format: text\nvalue description: commonsense reasoning: \n• Little: 1-33\n• Normal: 34-66\n• Lots: 66-100"
  textKind: csv-row-fields
  sourceVersion: 3fbad7950903c65a467c291282ab90d773a9e517802e0fffad5c5abfa7390840
  passageSha256: 10db93d1070106eb073147e0062585592a56247a34c39f9e4800cfb1340b8950
  label: 'Database description files: team-attributes-buildupplaydribblingclass'
- '@id': references/database-description#team-attributes-buildupplaypassing
  '@type': Passage
  locator: database_description/Team_Attributes.csv#row=10
  text: 'column: buildUpPlayPassing

    expanded name: build Up Play Passing

    description: affects passing distance and support from teammates

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 3fbad7950903c65a467c291282ab90d773a9e517802e0fffad5c5abfa7390840
  passageSha256: 3b1237ded432d1b9f13bf658e93b15261820891bee0649bf0ff5ef6435da407b
  label: 'Database description files: team-attributes-buildupplaypassing'
- '@id': references/database-description#team-attributes-buildupplaypassingclass
  '@type': Passage
  locator: database_description/Team_Attributes.csv#row=11
  text: "column: buildUpPlayPassingClass\nexpanded name: build Up Play Passing Class\ndescription: the passing class\ndata format: text\nvalue description: commonsense reasoning: \n• Short: 1-33\n• Mixed: 34-66\n• Long: 66-100"
  textKind: csv-row-fields
  sourceVersion: 3fbad7950903c65a467c291282ab90d773a9e517802e0fffad5c5abfa7390840
  passageSha256: 09dc649c4e6a8e3568ca07ba0a68ad5a4d7ec5f9d5d392e36b80f3a4ab24f630
  label: 'Database description files: team-attributes-buildupplaypassingclass'
- '@id': references/database-description#team-attributes-buildupplaypositioningclass
  '@type': Passage
  locator: database_description/Team_Attributes.csv#row=12
  text: 'column: buildUpPlayPositioningClass

    expanded name: build Up Play Positioning Class

    description: A team''s freedom of movement in the 1st two thirds of the pitch

    data format: text

    value description: Organised / Free Form'
  textKind: csv-row-fields
  sourceVersion: 3fbad7950903c65a467c291282ab90d773a9e517802e0fffad5c5abfa7390840
  passageSha256: 20642cbeb6543939eff5e615b5de479274b79d9ad8df5ef47413d88712f6e61f
  label: 'Database description files: team-attributes-buildupplaypositioningclass'
- '@id': references/database-description#team-attributes-chancecreationpassing
  '@type': Passage
  locator: database_description/Team_Attributes.csv#row=13
  text: 'column: chanceCreationPassing

    expanded name: chance Creation Passing

    description: Amount of risk in pass decision and run support

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 3fbad7950903c65a467c291282ab90d773a9e517802e0fffad5c5abfa7390840
  passageSha256: e05adcb3f61ce61488c4a033aa94fcca4b98275d5f1612fdd97fde43cf9e276b
  label: 'Database description files: team-attributes-chancecreationpassing'
- '@id': references/database-description#team-attributes-chancecreationpassingclass
  '@type': Passage
  locator: database_description/Team_Attributes.csv#row=14
  text: "column: chanceCreationPassingClass\nexpanded name: chance Creation Passing Class\ndescription: the chance creation passing class\ndata format: text\nvalue description: commonsense reasoning: \n• Safe: 1-33\n• Normal: 34-66\n• Risky: 66-100"
  textKind: csv-row-fields
  sourceVersion: 3fbad7950903c65a467c291282ab90d773a9e517802e0fffad5c5abfa7390840
  passageSha256: 6a2e5ad2e06b84056662eb443e0d624fa48a6921eecd60327c98b7337d31e39d
  label: 'Database description files: team-attributes-chancecreationpassingclass'
- '@id': references/database-description#team-attributes-chancecreationcrossing
  '@type': Passage
  locator: database_description/Team_Attributes.csv#row=15
  text: 'column: chanceCreationCrossing

    expanded name: chance Creation Crossing

    description: The tendency / frequency of crosses into the box

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 3fbad7950903c65a467c291282ab90d773a9e517802e0fffad5c5abfa7390840
  passageSha256: 0b02446aecf8277adeafa685e4864ce906d0766f2554ee3ccd6d47c4a90c1281
  label: 'Database description files: team-attributes-chancecreationcrossing'
- '@id': references/database-description#team-attributes-chancecreationcrossingclass
  '@type': Passage
  locator: database_description/Team_Attributes.csv#row=16
  text: "column: chanceCreationCrossingClass\nexpanded name: chance Creation Crossing Class\ndescription: the chance creation crossing class\ndata format: text\nvalue description: commonsense reasoning: \n• Little: 1-33\n• Normal: 34-66\n• Lots: 66-100"
  textKind: csv-row-fields
  sourceVersion: 3fbad7950903c65a467c291282ab90d773a9e517802e0fffad5c5abfa7390840
  passageSha256: a3dc60b0168c324e271cb494567013651265cbd57c832a336d069d6191b9a8c7
  label: 'Database description files: team-attributes-chancecreationcrossingclass'
- '@id': references/database-description#team-attributes-chancecreationshooting
  '@type': Passage
  locator: database_description/Team_Attributes.csv#row=17
  text: 'column: chanceCreationShooting

    expanded name: chance Creation Shooting

    description: The tendency / frequency of shots taken

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 3fbad7950903c65a467c291282ab90d773a9e517802e0fffad5c5abfa7390840
  passageSha256: 16d21f1d626712c79a6c41a585b097f980c16f2716935b418347baf4c63852aa
  label: 'Database description files: team-attributes-chancecreationshooting'
- '@id': references/database-description#team-attributes-chancecreationshootingclass
  '@type': Passage
  locator: database_description/Team_Attributes.csv#row=18
  text: "column: chanceCreationShootingClass\nexpanded name: chance Creation Shooting Class\ndescription: the chance creation shooting class\ndata format: text\nvalue description: commonsense reasoning: \n• Little: 1-33\n• Normal: 34-66\n• Lots: 66-100"
  textKind: csv-row-fields
  sourceVersion: 3fbad7950903c65a467c291282ab90d773a9e517802e0fffad5c5abfa7390840
  passageSha256: 1793241b98a1cefd9e721780c66c97d5c07e29988dbf9544885dbd4262e58dd9
  label: 'Database description files: team-attributes-chancecreationshootingclass'
- '@id': references/database-description#team-attributes-chancecreationpositioningclass
  '@type': Passage
  locator: database_description/Team_Attributes.csv#row=19
  text: 'column: chanceCreationPositioningClass

    expanded name: chance Creation Positioning Class

    description: A team’s freedom of movement in the final third of the pitch

    data format: text

    value description: Organised / Free Form'
  textKind: csv-row-fields
  sourceVersion: 3fbad7950903c65a467c291282ab90d773a9e517802e0fffad5c5abfa7390840
  passageSha256: 8da2edf171db600d6536f0f0f7d80224e9250c3c236846838481255a7d1d4f41
  label: 'Database description files: team-attributes-chancecreationpositioningclass'
- '@id': references/database-description#team-attributes-defencepressure
  '@type': Passage
  locator: database_description/Team_Attributes.csv#row=20
  text: 'column: defencePressure

    expanded name: defence Pressure

    description: Affects how high up the pitch the team will start pressuring

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 3fbad7950903c65a467c291282ab90d773a9e517802e0fffad5c5abfa7390840
  passageSha256: 785361007ba56b06610051d4045000270ad6276dc799fcbf662a81c803d12359
  label: 'Database description files: team-attributes-defencepressure'
- '@id': references/database-description#team-attributes-defencepressureclass
  '@type': Passage
  locator: database_description/Team_Attributes.csv#row=21
  text: "column: defencePressureClass\nexpanded name: defence Pressure Class\ndescription: the defence pressure class\ndata format: text\nvalue description: commonsense reasoning: \n• Deep: 1-33\n• Medium: 34-66\n• High: 66-100"
  textKind: csv-row-fields
  sourceVersion: 3fbad7950903c65a467c291282ab90d773a9e517802e0fffad5c5abfa7390840
  passageSha256: debf20596e0da23fe2c24d4d5e952ed435fbf6d66ac1818ea327cc4644643afd
  label: 'Database description files: team-attributes-defencepressureclass'
- '@id': references/database-description#team-attributes-defenceaggression
  '@type': Passage
  locator: database_description/Team_Attributes.csv#row=22
  text: 'column: defenceAggression

    expanded name: defence Aggression

    description: Affect the team’s approach to tackling the ball possessor

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 3fbad7950903c65a467c291282ab90d773a9e517802e0fffad5c5abfa7390840
  passageSha256: 039b48b2d8799aa3084c9d26a75cd070bba10712ad40eb62c0eead4e83c8c2d5
  label: 'Database description files: team-attributes-defenceaggression'
- '@id': references/database-description#team-attributes-defenceaggressionclass
  '@type': Passage
  locator: database_description/Team_Attributes.csv#row=23
  text: "column: defenceAggressionClass\nexpanded name: defence Aggression Class\ndescription: the defence aggression class\ndata format: text\nvalue description: commonsense reasoning: \n• Contain: 1-33\n• Press: 34-66\n• Double: 66-100"
  textKind: csv-row-fields
  sourceVersion: 3fbad7950903c65a467c291282ab90d773a9e517802e0fffad5c5abfa7390840
  passageSha256: 497f5275c1ea273144068b991027a65f82812ac76998a632cbff3108796c7593
  label: 'Database description files: team-attributes-defenceaggressionclass'
- '@id': references/database-description#team-attributes-defenceteamwidth
  '@type': Passage
  locator: database_description/Team_Attributes.csv#row=24
  text: 'column: defenceTeamWidth

    expanded name: defence Team Width

    description: Affects how much the team will shift to the ball side

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 3fbad7950903c65a467c291282ab90d773a9e517802e0fffad5c5abfa7390840
  passageSha256: e0c81b3a912023d966f91509ee65def24847983cf3068fbd5843d8c2824eed1b
  label: 'Database description files: team-attributes-defenceteamwidth'
- '@id': references/database-description#team-attributes-defenceteamwidthclass
  '@type': Passage
  locator: database_description/Team_Attributes.csv#row=25
  text: "column: defenceTeamWidthClass\nexpanded name: defence Team Width Class\ndescription: the defence team width class\ndata format: text\nvalue description: commonsense reasoning: \n• Narrow: 1-33\n• Normal: 34-66\n• Wide: 66-100"
  textKind: csv-row-fields
  sourceVersion: 3fbad7950903c65a467c291282ab90d773a9e517802e0fffad5c5abfa7390840
  passageSha256: 372285ee3310522a1ee3dc7918a0b34b7a196acd6adc0d4a9f8c04b01808477e
  label: 'Database description files: team-attributes-defenceteamwidthclass'
- '@id': references/database-description#team-attributes-defencedefenderlineclass
  '@type': Passage
  locator: database_description/Team_Attributes.csv#row=26
  text: 'column: defenceDefenderLineClass

    expanded name: defence Defender Line Class

    description: Affects the shape and strategy of the defence

    data format: text

    value description: Cover/ Offside Trap'
  textKind: csv-row-fields
  sourceVersion: 3fbad7950903c65a467c291282ab90d773a9e517802e0fffad5c5abfa7390840
  passageSha256: b3eb13fe23dfab538a551f8b9a86e25b7379657726f8bef625ff1925562af038
  label: 'Database description files: team-attributes-defencedefenderlineclass'
prov:wasDerivedFrom:
  '@id': https://drive.google.com/file/d/13VLWIwpw5E3d5DUkMvzw7hvHE67a4XkG/view
  label: BIRD Mini-Dev complete package minidev_0703.zip (2025-07-03)
  sourceFileSha256: aeb211c0e39010bbdae3838bb5e8bd27dc446ed77495b1709f85ccc9bf67f2be
  resource: minidev/MINIDEV/dev_databases/european_football_2/database_description
snapshot: references/database-snapshot
scopeNote: Description files taken unchanged from BIRD Mini-Dev complete package minidev_0703.zip (2025-07-03) (minidev/MINIDEV/dev_databases/european_football_2/database_description, archive SHA-256 aeb211c0e39010bbdae3838bb5e8bd27dc446ed77495b1709f85ccc9bf67f2be) and used with BIRD Mini-Dev 2026 SQLite snapshot (Mini-Dev 1024) (snapshot SHA-256 f72f5c9b990371417288a67b27a02e601ef904d45525c2c9f7931fb01001c536).
---

# Database description files

## Provenance

Description files taken unchanged from BIRD Mini-Dev complete package minidev_0703.zip (2025-07-03) (minidev/MINIDEV/dev_databases/european_football_2/database_description, archive SHA-256 aeb211c0e39010bbdae3838bb5e8bd27dc446ed77495b1709f85ccc9bf67f2be) and used with BIRD Mini-Dev 2026 SQLite snapshot (Mini-Dev 1024) (snapshot SHA-256 f72f5c9b990371417288a67b27a02e601ef904d45525c2c9f7931fb01001c536). Source: <https://drive.google.com/file/d/13VLWIwpw5E3d5DUkMvzw7hvHE67a4XkG/view>.

| File | SHA-256 |
|---|---|
| `Country.csv` | `e74aa65527321782a69ec5fdc68c3993aa6e1e5684426724776b81d12bcbe437` |
| `League.csv` | `d44bbef373f44c16dee4729012375c1bf901664f1097e3af4bb3dfc973067437` |
| `Match.csv` | `2facc86ec5e869e7bb61b67fa660591c0a4f6291da79125dc2777a2bdafdd4dd` |
| `Player.csv` | `a7a3cdc5c995227bbfcddf88d789f9244ffcfe0f6aed8aa69fcbef084149b92c` |
| `Player_Attributes.csv` | `d01a00206b4ec6e94435f3af7e5153abca01931c4e93a519bb86ca5bbd42b46c` |
| `Team.csv` | `104e03607f09cb41deddcb24a96add08aa2e9d8fc169454c3091a792df9f81ef` |
| `Team_Attributes.csv` | `3fbad7950903c65a467c291282ab90d773a9e517802e0fffad5c5abfa7390840` |

## country-id

Locator: `database_description/Country.csv#row=2`

```text
column: id
description: the unique id for countries
data format: integer
```

## country-name

Locator: `database_description/Country.csv#row=3`

```text
column: name
description: country name
data format: text
```

## league-id

Locator: `database_description/League.csv#row=2`

```text
column: id
description: the unique id for leagues
data format: integer
```

## league-country-id

Locator: `database_description/League.csv#row=3`

```text
column: country_id
expanded name: country id
description: the unique id for countries
data format: integer
```

## league-name

Locator: `database_description/League.csv#row=4`

```text
column: name
description: league name
data format: text
```

## match-id

Locator: `database_description/Match.csv#row=2`

```text
column: id
description: the unique id for matches
data format: integer
```

## match-country-id

Locator: `database_description/Match.csv#row=3`

```text
column: country_id
expanded name: country id
description: country id
data format: integer
```

## match-league-id

Locator: `database_description/Match.csv#row=4`

```text
column: league_id
expanded name: league id
description: league id
data format: integer
```

## match-season

Locator: `database_description/Match.csv#row=5`

```text
column: season
description: the season of the match
data format: text
```

## match-stage

Locator: `database_description/Match.csv#row=6`

```text
column: stage
description: the stage of the match
data format: integer
```

## match-date

Locator: `database_description/Match.csv#row=7`

```text
column: date
description: the date of the match
data format: text
value description: e.g. 2008-08-17 00:00:00
```

## match-match-api-id

Locator: `database_description/Match.csv#row=8`

```text
column: match_api_id
expanded name: match api id
description: the id of the match api
data format: integer
```

## match-home-team-api-id

Locator: `database_description/Match.csv#row=9`

```text
column: home_team_api_id
expanded name: home team api id
description: the id of the home team api
data format: integer
```

## match-away-team-api-id

Locator: `database_description/Match.csv#row=10`

```text
column: away_team_api_id
expanded name: away team api id
description: the id of the away team api
data format: integer
```

## match-home-team-goal

Locator: `database_description/Match.csv#row=11`

```text
column: home_team_goal
expanded name: home team goal
description: the goal of the home team
data format: integer
```

## match-away-team-goal

Locator: `database_description/Match.csv#row=12`

```text
column: away_team_goal
expanded name: away team goal
description: the goal of the away team
data format: integer
```

## match-home-player-x1

Locator: `database_description/Match.csv#row=13`

```text
column: home_player_X1
```

## match-home-player-x2

Locator: `database_description/Match.csv#row=14`

```text
column: home_player_X2
```

## match-home-player-x3

Locator: `database_description/Match.csv#row=15`

```text
column: home_player_X3
```

## match-home-player-x4

Locator: `database_description/Match.csv#row=16`

```text
column: home_player_X4
```

## match-home-player-x5

Locator: `database_description/Match.csv#row=17`

```text
column: home_player_X5
```

## match-home-player-x6

Locator: `database_description/Match.csv#row=18`

```text
column: home_player_X6
```

## match-home-player-x7

Locator: `database_description/Match.csv#row=19`

```text
column: home_player_X7
```

## match-home-player-x8

Locator: `database_description/Match.csv#row=20`

```text
column: home_player_X8
```

## match-home-player-x9

Locator: `database_description/Match.csv#row=21`

```text
column: home_player_X9
```

## match-home-player-x10

Locator: `database_description/Match.csv#row=22`

```text
column: home_player_X10
```

## match-home-player-x11

Locator: `database_description/Match.csv#row=23`

```text
column: home_player_X11
```

## match-away-player-x1

Locator: `database_description/Match.csv#row=24`

```text
column: away_player_X1
```

## match-away-player-x2

Locator: `database_description/Match.csv#row=25`

```text
column: away_player_X2
```

## match-away-player-x3

Locator: `database_description/Match.csv#row=26`

```text
column: away_player_X3
```

## match-away-player-x4

Locator: `database_description/Match.csv#row=27`

```text
column: away_player_X4
```

## match-away-player-x5

Locator: `database_description/Match.csv#row=28`

```text
column: away_player_X5
```

## match-away-player-x6

Locator: `database_description/Match.csv#row=29`

```text
column: away_player_X6
```

## match-away-player-x7

Locator: `database_description/Match.csv#row=30`

```text
column: away_player_X7
```

## match-away-player-x8

Locator: `database_description/Match.csv#row=31`

```text
column: away_player_X8
```

## match-away-player-x9

Locator: `database_description/Match.csv#row=32`

```text
column: away_player_X9
```

## match-away-player-x10

Locator: `database_description/Match.csv#row=33`

```text
column: away_player_X10
```

## match-away-player-x11

Locator: `database_description/Match.csv#row=34`

```text
column: away_player_X11
```

## match-home-player-y1

Locator: `database_description/Match.csv#row=35`

```text
column: home_player_Y1
```

## match-home-player-y2

Locator: `database_description/Match.csv#row=36`

```text
column: home_player_Y2
```

## match-home-player-y3

Locator: `database_description/Match.csv#row=37`

```text
column: home_player_Y3
```

## match-home-player-y4

Locator: `database_description/Match.csv#row=38`

```text
column: home_player_Y4
```

## match-home-player-y5

Locator: `database_description/Match.csv#row=39`

```text
column: home_player_Y5
```

## match-home-player-y6

Locator: `database_description/Match.csv#row=40`

```text
column: home_player_Y6
```

## match-home-player-y7

Locator: `database_description/Match.csv#row=41`

```text
column: home_player_Y7
```

## match-home-player-y8

Locator: `database_description/Match.csv#row=42`

```text
column: home_player_Y8
```

## match-home-player-y9

Locator: `database_description/Match.csv#row=43`

```text
column: home_player_Y9
```

## match-home-player-y10

Locator: `database_description/Match.csv#row=44`

```text
column: home_player_Y10
```

## match-home-player-y11

Locator: `database_description/Match.csv#row=45`

```text
column: home_player_Y11
```

## match-away-player-y1

Locator: `database_description/Match.csv#row=46`

```text
column: away_player_Y1
```

## match-away-player-y2

Locator: `database_description/Match.csv#row=47`

```text
column: away_player_Y2
```

## match-away-player-y3

Locator: `database_description/Match.csv#row=48`

```text
column: away_player_Y3
```

## match-away-player-y4

Locator: `database_description/Match.csv#row=49`

```text
column: away_player_Y4
```

## match-away-player-y5

Locator: `database_description/Match.csv#row=50`

```text
column: away_player_Y5
```

## match-away-player-y6

Locator: `database_description/Match.csv#row=51`

```text
column: away_player_Y6
```

## match-away-player-y7

Locator: `database_description/Match.csv#row=52`

```text
column: away_player_Y7
```

## match-away-player-y8

Locator: `database_description/Match.csv#row=53`

```text
column: away_player_Y8
```

## match-away-player-y9

Locator: `database_description/Match.csv#row=54`

```text
column: away_player_Y9
```

## match-away-player-y10

Locator: `database_description/Match.csv#row=55`

```text
column: away_player_Y10
```

## match-away-player-y11

Locator: `database_description/Match.csv#row=56`

```text
column: away_player_Y11
```

## match-home-player-1

Locator: `database_description/Match.csv#row=57`

```text
column: home_player_1
```

## match-home-player-2

Locator: `database_description/Match.csv#row=58`

```text
column: home_player_2
```

## match-home-player-3

Locator: `database_description/Match.csv#row=59`

```text
column: home_player_3
```

## match-home-player-4

Locator: `database_description/Match.csv#row=60`

```text
column: home_player_4
```

## match-home-player-5

Locator: `database_description/Match.csv#row=61`

```text
column: home_player_5
```

## match-home-player-6

Locator: `database_description/Match.csv#row=62`

```text
column: home_player_6
```

## match-home-player-7

Locator: `database_description/Match.csv#row=63`

```text
column: home_player_7
```

## match-home-player-8

Locator: `database_description/Match.csv#row=64`

```text
column: home_player_8
```

## match-home-player-9

Locator: `database_description/Match.csv#row=65`

```text
column: home_player_9
```

## match-home-player-10

Locator: `database_description/Match.csv#row=66`

```text
column: home_player_10
```

## match-home-player-11

Locator: `database_description/Match.csv#row=67`

```text
column: home_player_11
```

## match-away-player-1

Locator: `database_description/Match.csv#row=68`

```text
column: away_player_1
```

## match-away-player-2

Locator: `database_description/Match.csv#row=69`

```text
column: away_player_2
```

## match-away-player-3

Locator: `database_description/Match.csv#row=70`

```text
column: away_player_3
```

## match-away-player-4

Locator: `database_description/Match.csv#row=71`

```text
column: away_player_4
```

## match-away-player-5

Locator: `database_description/Match.csv#row=72`

```text
column: away_player_5
```

## match-away-player-6

Locator: `database_description/Match.csv#row=73`

```text
column: away_player_6
```

## match-away-player-7

Locator: `database_description/Match.csv#row=74`

```text
column: away_player_7
```

## match-away-player-8

Locator: `database_description/Match.csv#row=75`

```text
column: away_player_8
```

## match-away-player-9

Locator: `database_description/Match.csv#row=76`

```text
column: away_player_9
```

## match-away-player-10

Locator: `database_description/Match.csv#row=77`

```text
column: away_player_10
```

## match-away-player-11

Locator: `database_description/Match.csv#row=78`

```text
column: away_player_11
```

## match-goal

Locator: `database_description/Match.csv#row=79`

```text
column: goal
description: the goal of the match
data format: text
```

## match-shoton

Locator: `database_description/Match.csv#row=80`

```text
column: shoton
expanded name: shot on
description: the shot on goal of the match
data format: text
value description: commonsense reasoning: 
A shot on goal is a shot that enters the goal or would have entered the goal if it had not been blocked by the goalkeeper or another defensive player.
```

## match-shotoff

Locator: `database_description/Match.csv#row=81`

```text
column: shotoff
expanded name: shot off
description: the shot off goal of the match, which is the opposite of shot on
data format: text
```

## match-foulcommit

Locator: `database_description/Match.csv#row=82`

```text
column: foulcommit
expanded name: foul commit
description: the fouls occurred in the match
data format: text
```

## match-card

Locator: `database_description/Match.csv#row=83`

```text
column: card
description: the cards given in the match
data format: text
```

## match-cross

Locator: `database_description/Match.csv#row=84`

```text
column: cross
description: Balls sent into the opposition team's area from a wide position in the match
data format: text
```

## match-corner

Locator: `database_description/Match.csv#row=85`

```text
column: corner
description: Ball goes out of play for a corner kick in the match
data format: text
```

## match-possession

Locator: `database_description/Match.csv#row=86`

```text
column: possession
description: The duration from a player taking over the ball in the match
data format: text
```

## match-b365h

Locator: `database_description/Match.csv#row=87`

```text
column: B365H
```

## match-b365d

Locator: `database_description/Match.csv#row=88`

```text
column: B365D
```

## match-b365a

Locator: `database_description/Match.csv#row=89`

```text
column: B365A
```

## match-bwh

Locator: `database_description/Match.csv#row=90`

```text
column: BWH
```

## match-bwd

Locator: `database_description/Match.csv#row=91`

```text
column: BWD
```

## match-bwa

Locator: `database_description/Match.csv#row=92`

```text
column: BWA
```

## match-iwh

Locator: `database_description/Match.csv#row=93`

```text
column: IWH
```

## match-iwd

Locator: `database_description/Match.csv#row=94`

```text
column: IWD
```

## match-iwa

Locator: `database_description/Match.csv#row=95`

```text
column: IWA
```

## match-lbh

Locator: `database_description/Match.csv#row=96`

```text
column: LBH
```

## match-lbd

Locator: `database_description/Match.csv#row=97`

```text
column: LBD
```

## match-lba

Locator: `database_description/Match.csv#row=98`

```text
column: LBA
```

## match-psh

Locator: `database_description/Match.csv#row=99`

```text
column: PSH
```

## match-psd

Locator: `database_description/Match.csv#row=100`

```text
column: PSD
```

## match-psa

Locator: `database_description/Match.csv#row=101`

```text
column: PSA
```

## match-whh

Locator: `database_description/Match.csv#row=102`

```text
column: WHH
```

## match-whd

Locator: `database_description/Match.csv#row=103`

```text
column: WHD
```

## match-wha

Locator: `database_description/Match.csv#row=104`

```text
column: WHA
```

## match-sjh

Locator: `database_description/Match.csv#row=105`

```text
column: SJH
```

## match-sjd

Locator: `database_description/Match.csv#row=106`

```text
column: SJD
```

## match-sja

Locator: `database_description/Match.csv#row=107`

```text
column: SJA
```

## match-vch

Locator: `database_description/Match.csv#row=108`

```text
column: VCH
```

## match-vcd

Locator: `database_description/Match.csv#row=109`

```text
column: VCD
```

## match-vca

Locator: `database_description/Match.csv#row=110`

```text
column: VCA
```

## match-gbh

Locator: `database_description/Match.csv#row=111`

```text
column: GBH
```

## match-gbd

Locator: `database_description/Match.csv#row=112`

```text
column: GBD
```

## match-gba

Locator: `database_description/Match.csv#row=113`

```text
column: GBA
```

## match-bsh

Locator: `database_description/Match.csv#row=114`

```text
column: BSH
```

## match-bsd

Locator: `database_description/Match.csv#row=115`

```text
column: BSD
```

## match-bsa

Locator: `database_description/Match.csv#row=116`

```text
column: BSA
```

## player-id

Locator: `database_description/Player.csv#row=2`

```text
column: id
description: the unique id for players
data format: integer
```

## player-player-api-id

Locator: `database_description/Player.csv#row=3`

```text
column: player_api_id
expanded name: player api id
description: the id of the player api
data format: integer
```

## player-player-name

Locator: `database_description/Player.csv#row=4`

```text
column: player_name
expanded name: player name
description: player name
data format: text
```

## player-player-fifa-api-id

Locator: `database_description/Player.csv#row=5`

```text
column: player_fifa_api_id
expanded name: player federation international football association api id
description: the id of the player fifa api
data format: integer
```

## player-birthday

Locator: `database_description/Player.csv#row=6`

```text
column: birthday
description: the player's birthday
data format: text
value description: e.g. 1992-02-29 00:00:00 
commonsense reasoning: 
Player A is older than player B means that A's birthday is earlier than B's
```

## player-height

Locator: `database_description/Player.csv#row=7`

```text
column: height
description: the player's height
data format: integer
```

## player-weight

Locator: `database_description/Player.csv#row=8`

```text
column: weight
description: the player's weight
data format: integer
```

## player-attributes-id

Locator: `database_description/Player_Attributes.csv#row=2`

```text
column: id
description: the unique id for players
data format: integer
```

## player-attributes-player-fifa-api-id

Locator: `database_description/Player_Attributes.csv#row=3`

```text
column: player_fifa_api_id
expanded name: player federation international football association api id
description: the id of the player fifa api
data format: integer
```

## player-attributes-player-api-id

Locator: `database_description/Player_Attributes.csv#row=4`

```text
column: player_api_id
expanded name: player api id
description: the id of the player api
data format: integer
```

## player-attributes-date

Locator: `database_description/Player_Attributes.csv#row=5`

```text
column: date
description: date
data format: text
value description: e.g. 2016-02-18 00:00:00
```

## player-attributes-overall-rating

Locator: `database_description/Player_Attributes.csv#row=6`

```text
column: overall_rating
description: the overall rating of the player
data format: integer
value description: commonsense reasoning: 
The rating is between 0-100 which is calculated by FIFA.
 Higher overall rating means the player has a stronger overall strength.
```

## player-attributes-potential

Locator: `database_description/Player_Attributes.csv#row=7`

```text
column: potential
description: potential of the player
data format: integer
value description: commonsense reasoning: 
The potential score is between 0-100 which is calculated by FIFA.
 Higher potential score means that the player has more potential
```

## player-attributes-preferred-foot

Locator: `database_description/Player_Attributes.csv#row=8`

```text
column: preferred_foot
expanded name: preferred foot
description: the player's preferred foot when attacking
data format: text
value description: right/ left
```

## player-attributes-attacking-work-rate

Locator: `database_description/Player_Attributes.csv#row=9`

```text
column: attacking_work_rate
expanded name: attacking work rate
description: the player's attacking work rate
data format: text
value description: commonsense reasoning: 
• high: implies that the player is going to be in all of your attack moves
• medium: implies that the player will select the attack actions he will join in
• low: remain in his position while the team attacks
```

## player-attributes-defensive-work-rate

Locator: `database_description/Player_Attributes.csv#row=10`

```text
column: defensive_work_rate
description: the player's defensive work rate
data format: text
value description: commonsense reasoning: 
• high: remain in his position and defense while the team attacks 
• medium: implies that the player will select the defensive actions he will join in
• low: implies that the player is going to be in all of your attack moves instead of defensing
```

## player-attributes-crossing

Locator: `database_description/Player_Attributes.csv#row=11`

```text
column: crossing
description: the player's crossing score
data format: integer
value description: commonsense reasoning: 
Cross is a long pass into the opponent's goal towards the header of sixth-yard teammate.
 The crossing score is between 0-100 which measures the tendency/frequency of crosses in the box.
 Higher potential score means that the player performs better in crossing actions.
```

## player-attributes-finishing

Locator: `database_description/Player_Attributes.csv#row=12`

```text
column: finishing
description: the player's finishing rate
data format: integer
value description: 0-100 which is calculated by FIFA
```

## player-attributes-heading-accuracy

Locator: `database_description/Player_Attributes.csv#row=13`

```text
column: heading_accuracy
expanded name: heading accuracy
description: the player's heading accuracy
data format: integer
value description: 0-100 which is calculated by FIFA
```

## player-attributes-short-passing

Locator: `database_description/Player_Attributes.csv#row=14`

```text
column: short_passing
expanded name: short passing
description: the player's short passing score
data format: integer
value description: 0-100 which is calculated by FIFA
```

## player-attributes-volleys

Locator: `database_description/Player_Attributes.csv#row=15`

```text
column: volleys
description: the player's volley score
data format: integer
value description: 0-100 which is calculated by FIFA
```

## player-attributes-dribbling

Locator: `database_description/Player_Attributes.csv#row=16`

```text
column: dribbling
description: the player's dribbling score
data format: integer
value description: 0-100 which is calculated by FIFA
```

## player-attributes-curve

Locator: `database_description/Player_Attributes.csv#row=17`

```text
column: curve
description: the player's curve score
data format: integer
value description: 0-100 which is calculated by FIFA
```

## player-attributes-free-kick-accuracy

Locator: `database_description/Player_Attributes.csv#row=18`

```text
column: free_kick_accuracy
expanded name: free kick accuracy
description: the player's free kick accuracy
data format: integer
value description: 0-100 which is calculated by FIFA
```

## player-attributes-long-passing

Locator: `database_description/Player_Attributes.csv#row=19`

```text
column: long_passing
expanded name: long passing
description: the player's long passing score
data format: integer
value description: 0-100 which is calculated by FIFA
```

## player-attributes-ball-control

Locator: `database_description/Player_Attributes.csv#row=20`

```text
column: ball_control
expanded name: ball control
description: the player's ball control score
data format: integer
value description: 0-100 which is calculated by FIFA
```

## player-attributes-acceleration

Locator: `database_description/Player_Attributes.csv#row=21`

```text
column: acceleration
description: the player's acceleration score
data format: integer
value description: 0-100 which is calculated by FIFA
```

## player-attributes-sprint-speed

Locator: `database_description/Player_Attributes.csv#row=22`

```text
column: sprint_speed
expanded name: sprint speed
description: the player's sprint speed
data format: integer
value description: 0-100 which is calculated by FIFA
```

## player-attributes-agility

Locator: `database_description/Player_Attributes.csv#row=23`

```text
column: agility
description: the player's agility
data format: integer
value description: 0-100 which is calculated by FIFA
```

## player-attributes-reactions

Locator: `database_description/Player_Attributes.csv#row=24`

```text
column: reactions
description: the player's reactions score
data format: integer
value description: 0-100 which is calculated by FIFA
```

## player-attributes-balance

Locator: `database_description/Player_Attributes.csv#row=25`

```text
column: balance
description: the player's balance score
data format: integer
value description: 0-100 which is calculated by FIFA
```

## player-attributes-shot-power

Locator: `database_description/Player_Attributes.csv#row=26`

```text
column: shot_power
expanded name: shot power
description: the player's shot power
data format: integer
value description: 0-100 which is calculated by FIFA
```

## player-attributes-jumping

Locator: `database_description/Player_Attributes.csv#row=27`

```text
column: jumping
description: the player's jumping score
data format: integer
value description: 0-100 which is calculated by FIFA
```

## player-attributes-stamina

Locator: `database_description/Player_Attributes.csv#row=28`

```text
column: stamina
description: the player's stamina score
data format: integer
value description: 0-100 which is calculated by FIFA
```

## player-attributes-strength

Locator: `database_description/Player_Attributes.csv#row=29`

```text
column: strength
description: the player's strength score
data format: integer
value description: 0-100 which is calculated by FIFA
```

## player-attributes-long-shots

Locator: `database_description/Player_Attributes.csv#row=30`

```text
column: long_shots
expanded name: long shots
description: the player's long shots score
data format: integer
value description: 0-100 which is calculated by FIFA
```

## player-attributes-aggression

Locator: `database_description/Player_Attributes.csv#row=31`

```text
column: aggression
description: the player's aggression score
data format: integer
value description: 0-100 which is calculated by FIFA
```

## player-attributes-interceptions

Locator: `database_description/Player_Attributes.csv#row=32`

```text
column: interceptions
description: the player's interceptions score
data format: integer
value description: 0-100 which is calculated by FIFA
```

## player-attributes-positioning

Locator: `database_description/Player_Attributes.csv#row=33`

```text
column: positioning
description: the player's 
positioning score
data format: integer
value description: 0-100 which is calculated by FIFA
```

## player-attributes-vision

Locator: `database_description/Player_Attributes.csv#row=34`

```text
column: vision
description: the player's vision score
data format: integer
value description: 0-100 which is calculated by FIFA
```

## player-attributes-penalties

Locator: `database_description/Player_Attributes.csv#row=35`

```text
column: penalties
description: the player's penalties score
data format: integer
value description: 0-100 which is calculated by FIFA
```

## player-attributes-marking

Locator: `database_description/Player_Attributes.csv#row=36`

```text
column: marking
description: the player's markingscore
data format: integer
value description: 0-100 which is calculated by FIFA
```

## player-attributes-standing-tackle

Locator: `database_description/Player_Attributes.csv#row=37`

```text
column: standing_tackle
expanded name: standing tackle
description: the player's standing tackle score
data format: integer
value description: 0-100 which is calculated by FIFA
```

## player-attributes-sliding-tackle

Locator: `database_description/Player_Attributes.csv#row=38`

```text
column: sliding_tackle
expanded name: sliding tackle
description: the player's sliding tackle score
data format: integer
value description: 0-100 which is calculated by FIFA
```

## player-attributes-gk-diving

Locator: `database_description/Player_Attributes.csv#row=39`

```text
column: gk_diving
expanded name: goalkeep diving
description: the player's goalkeep diving score
data format: integer
value description: 0-100 which is calculated by FIFA
```

## player-attributes-gk-handling

Locator: `database_description/Player_Attributes.csv#row=40`

```text
column: gk_handling
expanded name: goalkeep handling
description: the player's goalkeep diving score
data format: integer
value description: 0-100 which is calculated by FIFA
```

## player-attributes-gk-kicking

Locator: `database_description/Player_Attributes.csv#row=41`

```text
column: gk_kicking
expanded name: goalkeep kicking
description: the player's goalkeep kicking score
data format: integer
value description: 0-100 which is calculated by FIFA
```

## player-attributes-gk-positioning

Locator: `database_description/Player_Attributes.csv#row=42`

```text
column: gk_positioning
expanded name: goalkeep positioning
description: the player's goalkeep positioning score
data format: integer
value description: 0-100 which is calculated by FIFA
```

## player-attributes-gk-reflexes

Locator: `database_description/Player_Attributes.csv#row=43`

```text
column: gk_reflexes
expanded name: goalkeep reflexes
description: the player's goalkeep reflexes score
data format: integer
value description: 0-100 which is calculated by FIFA
```

## team-id

Locator: `database_description/Team.csv#row=2`

```text
column: id
description: the unique id for teams
data format: integer
```

## team-team-api-id

Locator: `database_description/Team.csv#row=3`

```text
column: team_api_id
expanded name: team api id
description: the id of the team api
data format: integer
```

## team-team-fifa-api-id

Locator: `database_description/Team.csv#row=4`

```text
column: team_fifa_api_id
expanded name: team federation international football association api id
description: the id of the team fifa api
data format: integer
```

## team-team-long-name

Locator: `database_description/Team.csv#row=5`

```text
column: team_long_name
expanded name: team long name
description: the team's long name
data format: text
```

## team-team-short-name

Locator: `database_description/Team.csv#row=6`

```text
column: team_short_name
expanded name: team short name
description: the team's short name
data format: text
```

## team-attributes-id

Locator: `database_description/Team_Attributes.csv#row=2`

```text
column: id
description: the unique id for teams
data format: integer
```

## team-attributes-team-fifa-api-id

Locator: `database_description/Team_Attributes.csv#row=3`

```text
column: team_fifa_api_id
expanded name: team federation international football association api id
description: the id of the team fifa api
data format: integer
```

## team-attributes-team-api-id

Locator: `database_description/Team_Attributes.csv#row=4`

```text
column: team_api_id
expanded name: team api id
description: the id of the team api
data format: integer
```

## team-attributes-date

Locator: `database_description/Team_Attributes.csv#row=5`

```text
column: date
description: Date
data format: text
value description: e.g. 2010-02-22 00:00:00
```

## team-attributes-buildupplayspeed

Locator: `database_description/Team_Attributes.csv#row=6`

```text
column: buildUpPlaySpeed
expanded name: build Up Play Speed
description: the speed in which attacks are put together
data format: integer
value description: the score which is between 1-00 to measure the team's attack speed
```

## team-attributes-buildupplayspeedclass

Locator: `database_description/Team_Attributes.csv#row=7`

```text
column: buildUpPlaySpeedClass
expanded name: build Up Play Speed Class
description: the speed class
data format: text
value description: commonsense reasoning: 
• Slow: 1-33
• Balanced: 34-66
• Fast: 66-100
```

## team-attributes-buildupplaydribbling

Locator: `database_description/Team_Attributes.csv#row=8`

```text
column: buildUpPlayDribbling
expanded name: build Up Play Dribbling
description: the tendency/ frequency of dribbling
data format: integer
```

## team-attributes-buildupplaydribblingclass

Locator: `database_description/Team_Attributes.csv#row=9`

```text
column: buildUpPlayDribblingClass
expanded name: build Up Play Dribbling Class
description: the dribbling class
data format: text
value description: commonsense reasoning: 
• Little: 1-33
• Normal: 34-66
• Lots: 66-100
```

## team-attributes-buildupplaypassing

Locator: `database_description/Team_Attributes.csv#row=10`

```text
column: buildUpPlayPassing
expanded name: build Up Play Passing
description: affects passing distance and support from teammates
data format: integer
```

## team-attributes-buildupplaypassingclass

Locator: `database_description/Team_Attributes.csv#row=11`

```text
column: buildUpPlayPassingClass
expanded name: build Up Play Passing Class
description: the passing class
data format: text
value description: commonsense reasoning: 
• Short: 1-33
• Mixed: 34-66
• Long: 66-100
```

## team-attributes-buildupplaypositioningclass

Locator: `database_description/Team_Attributes.csv#row=12`

```text
column: buildUpPlayPositioningClass
expanded name: build Up Play Positioning Class
description: A team's freedom of movement in the 1st two thirds of the pitch
data format: text
value description: Organised / Free Form
```

## team-attributes-chancecreationpassing

Locator: `database_description/Team_Attributes.csv#row=13`

```text
column: chanceCreationPassing
expanded name: chance Creation Passing
description: Amount of risk in pass decision and run support
data format: integer
```

## team-attributes-chancecreationpassingclass

Locator: `database_description/Team_Attributes.csv#row=14`

```text
column: chanceCreationPassingClass
expanded name: chance Creation Passing Class
description: the chance creation passing class
data format: text
value description: commonsense reasoning: 
• Safe: 1-33
• Normal: 34-66
• Risky: 66-100
```

## team-attributes-chancecreationcrossing

Locator: `database_description/Team_Attributes.csv#row=15`

```text
column: chanceCreationCrossing
expanded name: chance Creation Crossing
description: The tendency / frequency of crosses into the box
data format: integer
```

## team-attributes-chancecreationcrossingclass

Locator: `database_description/Team_Attributes.csv#row=16`

```text
column: chanceCreationCrossingClass
expanded name: chance Creation Crossing Class
description: the chance creation crossing class
data format: text
value description: commonsense reasoning: 
• Little: 1-33
• Normal: 34-66
• Lots: 66-100
```

## team-attributes-chancecreationshooting

Locator: `database_description/Team_Attributes.csv#row=17`

```text
column: chanceCreationShooting
expanded name: chance Creation Shooting
description: The tendency / frequency of shots taken
data format: integer
```

## team-attributes-chancecreationshootingclass

Locator: `database_description/Team_Attributes.csv#row=18`

```text
column: chanceCreationShootingClass
expanded name: chance Creation Shooting Class
description: the chance creation shooting class
data format: text
value description: commonsense reasoning: 
• Little: 1-33
• Normal: 34-66
• Lots: 66-100
```

## team-attributes-chancecreationpositioningclass

Locator: `database_description/Team_Attributes.csv#row=19`

```text
column: chanceCreationPositioningClass
expanded name: chance Creation Positioning Class
description: A team’s freedom of movement in the final third of the pitch
data format: text
value description: Organised / Free Form
```

## team-attributes-defencepressure

Locator: `database_description/Team_Attributes.csv#row=20`

```text
column: defencePressure
expanded name: defence Pressure
description: Affects how high up the pitch the team will start pressuring
data format: integer
```

## team-attributes-defencepressureclass

Locator: `database_description/Team_Attributes.csv#row=21`

```text
column: defencePressureClass
expanded name: defence Pressure Class
description: the defence pressure class
data format: text
value description: commonsense reasoning: 
• Deep: 1-33
• Medium: 34-66
• High: 66-100
```

## team-attributes-defenceaggression

Locator: `database_description/Team_Attributes.csv#row=22`

```text
column: defenceAggression
expanded name: defence Aggression
description: Affect the team’s approach to tackling the ball possessor
data format: integer
```

## team-attributes-defenceaggressionclass

Locator: `database_description/Team_Attributes.csv#row=23`

```text
column: defenceAggressionClass
expanded name: defence Aggression Class
description: the defence aggression class
data format: text
value description: commonsense reasoning: 
• Contain: 1-33
• Press: 34-66
• Double: 66-100
```

## team-attributes-defenceteamwidth

Locator: `database_description/Team_Attributes.csv#row=24`

```text
column: defenceTeamWidth
expanded name: defence Team Width
description: Affects how much the team will shift to the ball side
data format: integer
```

## team-attributes-defenceteamwidthclass

Locator: `database_description/Team_Attributes.csv#row=25`

```text
column: defenceTeamWidthClass
expanded name: defence Team Width Class
description: the defence team width class
data format: text
value description: commonsense reasoning: 
• Narrow: 1-33
• Normal: 34-66
• Wide: 66-100
```

## team-attributes-defencedefenderlineclass

Locator: `database_description/Team_Attributes.csv#row=26`

```text
column: defenceDefenderLineClass
expanded name: defence Defender Line Class
description: Affects the shape and strategy of the defence
data format: text
value description: Cover/ Offside Trap
```
