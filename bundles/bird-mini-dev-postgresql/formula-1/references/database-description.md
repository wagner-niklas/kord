---
type: reference
title: Database description files
description: The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/formula-1/
'@id': references/database-description
'@type': Reference
isPartOf: ./
page: references/database-description.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: benchmark-database-description
lifecycle: accepted
passage:
- '@id': references/database-description#circuits-circuitid
  '@type': Passage
  locator: database_description/circuits.csv#row=2
  text: 'column: circuitId

    expanded name: circuit Id

    description: unique identification number of the circuit

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: fd69591f97ae0cb3b36b2d35524f03e5ec250c52358a71b2e41d435f3b2b658d
  passageSha256: ac90002aa3b9636544571019e962bf38e3af1dc1251b8dc74a71bfe155b5da29
  label: 'Database description files: circuits-circuitid'
- '@id': references/database-description#circuits-circuitref
  '@type': Passage
  locator: database_description/circuits.csv#row=3
  text: 'column: circuitRef

    expanded name: circuit reference name

    description: circuit reference name

    data format: text'
  textKind: csv-row-fields
  sourceVersion: fd69591f97ae0cb3b36b2d35524f03e5ec250c52358a71b2e41d435f3b2b658d
  passageSha256: b0b8573c6456e97857c7d03134aa79e10f4b02d8cb821d7bfeff16b9be67b9dd
  label: 'Database description files: circuits-circuitref'
- '@id': references/database-description#circuits-name
  '@type': Passage
  locator: database_description/circuits.csv#row=4
  text: 'column: name

    description: full name of circuit

    data format: text'
  textKind: csv-row-fields
  sourceVersion: fd69591f97ae0cb3b36b2d35524f03e5ec250c52358a71b2e41d435f3b2b658d
  passageSha256: 0666c207c5b383d83ed6d97c73f749d9a748da52ed69386d24419604daf0fd11
  label: 'Database description files: circuits-name'
- '@id': references/database-description#circuits-location
  '@type': Passage
  locator: database_description/circuits.csv#row=5
  text: 'column: location

    description: location of circuit

    data format: text'
  textKind: csv-row-fields
  sourceVersion: fd69591f97ae0cb3b36b2d35524f03e5ec250c52358a71b2e41d435f3b2b658d
  passageSha256: 04e9088bfe06d826d24d77cba8e048bde52141445aaa8cceaaff71d0fbf70a29
  label: 'Database description files: circuits-location'
- '@id': references/database-description#circuits-country
  '@type': Passage
  locator: database_description/circuits.csv#row=6
  text: 'column: country

    description: country of circuit

    data format: text'
  textKind: csv-row-fields
  sourceVersion: fd69591f97ae0cb3b36b2d35524f03e5ec250c52358a71b2e41d435f3b2b658d
  passageSha256: f1aa706cd1fa4648f2735a5e612670f23012ddf11253a440d9dc65a7374c9139
  label: 'Database description files: circuits-country'
- '@id': references/database-description#circuits-lat
  '@type': Passage
  locator: database_description/circuits.csv#row=7
  text: 'column: lat

    expanded name: latitude

    description: latitude of location of circuit

    data format: real'
  textKind: csv-row-fields
  sourceVersion: fd69591f97ae0cb3b36b2d35524f03e5ec250c52358a71b2e41d435f3b2b658d
  passageSha256: 84e35a8061781ad65bb419c3443c64afd94de4309f349117ff4b6f1651fe71b6
  label: 'Database description files: circuits-lat'
- '@id': references/database-description#circuits-lng
  '@type': Passage
  locator: database_description/circuits.csv#row=8
  text: "column: lng\nexpanded name: longitude\ndescription: longitude of location of circuit\ndata format: real\nvalue description: commonsense evidence: \nLocation coordinates: (lat, lng)"
  textKind: csv-row-fields
  sourceVersion: fd69591f97ae0cb3b36b2d35524f03e5ec250c52358a71b2e41d435f3b2b658d
  passageSha256: a3c5bc3afffa61dc5025a1ea2f5f108c186f0e19d61f2b033da8e3a5ffe9bfbc
  label: 'Database description files: circuits-lng'
- '@id': references/database-description#circuits-alt
  '@type': Passage
  locator: database_description/circuits.csv#row=9
  text: 'column: alt

    data format: integer

    value description: not useful'
  textKind: csv-row-fields
  sourceVersion: fd69591f97ae0cb3b36b2d35524f03e5ec250c52358a71b2e41d435f3b2b658d
  passageSha256: 8a7b6b1d6138e4e97be95bf39e4c8f89bab037c8982633e031e22cd0c3fbd70d
  label: 'Database description files: circuits-alt'
- '@id': references/database-description#circuits-url
  '@type': Passage
  locator: database_description/circuits.csv#row=10
  text: 'column: url

    description: url

    data format: text'
  textKind: csv-row-fields
  sourceVersion: fd69591f97ae0cb3b36b2d35524f03e5ec250c52358a71b2e41d435f3b2b658d
  passageSha256: b8943058db2fe9a0cf0c30bb4665fa2fe5ee2acb7a7b0a907e7318cb52d470a8
  label: 'Database description files: circuits-url'
- '@id': references/database-description#constructorresults-constructorresultsid
  '@type': Passage
  locator: database_description/constructorResults.csv#row=2
  text: 'column: constructorResultsId

    expanded name: constructor Results Id

    description: constructor Results Id

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: b446078a76a422e9fbbb3246acf18a36bc75a441fac5f907555ac7031834f7d5
  passageSha256: 3d493f413b0846594ad62cd92f4e44a9f2b6087b772f4307b4492abdbc5211d2
  label: 'Database description files: constructorresults-constructorresultsid'
- '@id': references/database-description#constructorresults-raceid
  '@type': Passage
  locator: database_description/constructorResults.csv#row=3
  text: 'column: raceId

    expanded name: race Id

    description: race id

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: b446078a76a422e9fbbb3246acf18a36bc75a441fac5f907555ac7031834f7d5
  passageSha256: 6ad8a1c7d89139f074e2eb98474eb01de053bbc4226a536e4445a217f09410ab
  label: 'Database description files: constructorresults-raceid'
- '@id': references/database-description#constructorresults-constructorid
  '@type': Passage
  locator: database_description/constructorResults.csv#row=4
  text: 'column: constructorId

    expanded name: constructor Id

    description: constructor id

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: b446078a76a422e9fbbb3246acf18a36bc75a441fac5f907555ac7031834f7d5
  passageSha256: e37e00218dfac2360ed1b6732443e71ac6f8a04bc40f84285a8d562f1056d586
  label: 'Database description files: constructorresults-constructorid'
- '@id': references/database-description#constructorresults-points
  '@type': Passage
  locator: database_description/constructorResults.csv#row=5
  text: 'column: points

    description: points

    data format: real'
  textKind: csv-row-fields
  sourceVersion: b446078a76a422e9fbbb3246acf18a36bc75a441fac5f907555ac7031834f7d5
  passageSha256: fc9c03001df895feba027c8b2c822b6cd45edde28b96daa550c91d9f2c85bbd4
  label: 'Database description files: constructorresults-points'
- '@id': references/database-description#constructorresults-status
  '@type': Passage
  locator: database_description/constructorResults.csv#row=6
  text: 'column: status

    description: status

    data format: text'
  textKind: csv-row-fields
  sourceVersion: b446078a76a422e9fbbb3246acf18a36bc75a441fac5f907555ac7031834f7d5
  passageSha256: a1b0a0d82977bd241a4643dc0cbe9fb3660d11e9f209149a0da26b5bea9d6186
  label: 'Database description files: constructorresults-status'
- '@id': references/database-description#constructorstandings-constructorstandingsid
  '@type': Passage
  locator: database_description/constructorStandings.csv#row=2
  text: 'column: constructorStandingsId

    expanded name: constructor Standings Id

    description: unique identification of the constructor standing records

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: d7df8f78744b244375278bb092f8b6d05c9cf4964bdc9cd41eb60261678db861
  passageSha256: cb42f50e3cc9a841d38f19d1ea3e7395721e2478d819be58213ebe677c598a3c
  label: 'Database description files: constructorstandings-constructorstandingsid'
- '@id': references/database-description#constructorstandings-raceid
  '@type': Passage
  locator: database_description/constructorStandings.csv#row=3
  text: 'column: raceId

    expanded name: race id

    description: id number identifying which races

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: d7df8f78744b244375278bb092f8b6d05c9cf4964bdc9cd41eb60261678db861
  passageSha256: ba86b56cfee0774a98c47d9b31b3d853b416937c9e1d788df9348e8a4f488e52
  label: 'Database description files: constructorstandings-raceid'
- '@id': references/database-description#constructorstandings-constructorid
  '@type': Passage
  locator: database_description/constructorStandings.csv#row=4
  text: 'column: constructorId

    expanded name: constructor id

    description: id number identifying which id

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: d7df8f78744b244375278bb092f8b6d05c9cf4964bdc9cd41eb60261678db861
  passageSha256: 1ed2183ae714f49bf5bc78dbd48fa398f0039fb51340dbafb97b929565f05e79
  label: 'Database description files: constructorstandings-constructorid'
- '@id': references/database-description#constructorstandings-points
  '@type': Passage
  locator: database_description/constructorStandings.csv#row=5
  text: 'column: points

    description: how many points acquired in each race'
  textKind: csv-row-fields
  sourceVersion: d7df8f78744b244375278bb092f8b6d05c9cf4964bdc9cd41eb60261678db861
  passageSha256: 892403da1926423c987474f1ce7316b6a7bca18aeea7236b8e5804ec3d52d280
  label: 'Database description files: constructorstandings-points'
- '@id': references/database-description#constructorstandings-position
  '@type': Passage
  locator: database_description/constructorStandings.csv#row=6
  text: 'column: position

    description: position or track of circuits

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: d7df8f78744b244375278bb092f8b6d05c9cf4964bdc9cd41eb60261678db861
  passageSha256: d645f35812f981be32d0ff75d47b46d2b96c3fe7bd12779f1d266f36e900442b
  label: 'Database description files: constructorstandings-position'
- '@id': references/database-description#constructorstandings-positiontext
  '@type': Passage
  locator: database_description/constructorStandings.csv#row=7
  text: 'column: positionText

    expanded name: position text

    data format: text

    value description: same with position, not quite useful'
  textKind: csv-row-fields
  sourceVersion: d7df8f78744b244375278bb092f8b6d05c9cf4964bdc9cd41eb60261678db861
  passageSha256: fbcf1c7aad1d0a623d6e7c0ca7c586c82a47952386f17f5e345fbcf3b0fa5025
  label: 'Database description files: constructorstandings-positiontext'
- '@id': references/database-description#constructorstandings-wins
  '@type': Passage
  locator: database_description/constructorStandings.csv#row=8
  text: 'column: wins

    description: wins

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: d7df8f78744b244375278bb092f8b6d05c9cf4964bdc9cd41eb60261678db861
  passageSha256: 8dee3e67b00f20cbecb8febd38857b56bd2424baa76575f17a730cc72ee3a7f3
  label: 'Database description files: constructorstandings-wins'
- '@id': references/database-description#constructors-constructorid
  '@type': Passage
  locator: database_description/constructors.csv#row=2
  text: 'column: constructorId

    expanded name: constructor Id

    description: the unique identification number identifying constructors

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 79eb5ffde214702c1465ffa8584d59d3fc2e6a43fd8c41db91c02402af239dd4
  passageSha256: f2849873ceaa7ef1a49d3d146054394aad9e4485ad09ab221491084824ed12da
  label: 'Database description files: constructors-constructorid'
- '@id': references/database-description#constructors-constructorref
  '@type': Passage
  locator: database_description/constructors.csv#row=3
  text: 'column: constructorRef

    expanded name: Constructor Reference name

    description: Constructor Reference name

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 79eb5ffde214702c1465ffa8584d59d3fc2e6a43fd8c41db91c02402af239dd4
  passageSha256: 9268b930a9d68d734e6877c07cc1199f0f993d0d0ec778176cab2aa4e359efff
  label: 'Database description files: constructors-constructorref'
- '@id': references/database-description#constructors-name
  '@type': Passage
  locator: database_description/constructors.csv#row=4
  text: 'column: name

    description: full name of the constructor

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 79eb5ffde214702c1465ffa8584d59d3fc2e6a43fd8c41db91c02402af239dd4
  passageSha256: 66e1b4d3fe889e601235fe0b80222beb896210f61113f11f3308dc5958c5fb40
  label: 'Database description files: constructors-name'
- '@id': references/database-description#constructors-nationality
  '@type': Passage
  locator: database_description/constructors.csv#row=5
  text: 'column: nationality

    description: nationality of the constructor

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 79eb5ffde214702c1465ffa8584d59d3fc2e6a43fd8c41db91c02402af239dd4
  passageSha256: d3aa8797d7ba6a196cc98f7b88a498e35621846613c93bd8394c98e4e09d2aca
  label: 'Database description files: constructors-nationality'
- '@id': references/database-description#constructors-url
  '@type': Passage
  locator: database_description/constructors.csv#row=6
  text: "column: url\ndescription: the introduction website of the constructor\ndata format: text\nvalue description: commonsense evidence: \nHow to find out the detailed introduction of the constructor: through its url"
  textKind: csv-row-fields
  sourceVersion: 79eb5ffde214702c1465ffa8584d59d3fc2e6a43fd8c41db91c02402af239dd4
  passageSha256: 01b61a7b3bc18d251800810fca32b4188b8c1dceb41cea37cb1c6d83e7cdc473
  label: 'Database description files: constructors-url'
- '@id': references/database-description#driverstandings-driverstandingsid
  '@type': Passage
  locator: database_description/driverStandings.csv#row=2
  text: 'column: driverStandingsId

    expanded name: driver Standings Id

    description: the unique identification number identifying driver standing records

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 3cc467154abbf10dfc7f8ea5fdec512b5674f0683d36b893085a04de5d9aca5e
  passageSha256: 935a3c701b36b66f127034389eaeddf2df193e4366abbae90df22b637598b9e2
  label: 'Database description files: driverstandings-driverstandingsid'
- '@id': references/database-description#driverstandings-raceid
  '@type': Passage
  locator: database_description/driverStandings.csv#row=3
  text: 'column: raceId

    expanded name: constructor Reference name

    description: id number identifying which races

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 3cc467154abbf10dfc7f8ea5fdec512b5674f0683d36b893085a04de5d9aca5e
  passageSha256: f9c33f02c8d65bbd01cfad92b8305d4e418ee0931e5929b8ee6ccb794ec29e64
  label: 'Database description files: driverstandings-raceid'
- '@id': references/database-description#driverstandings-driverid
  '@type': Passage
  locator: database_description/driverStandings.csv#row=4
  text: 'column: driverId

    description: id number identifying which drivers

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 3cc467154abbf10dfc7f8ea5fdec512b5674f0683d36b893085a04de5d9aca5e
  passageSha256: c653687c4e9ed76d7c28bf49008c5054b5985bda971a96b252fb3b78db4c588e
  label: 'Database description files: driverstandings-driverid'
- '@id': references/database-description#driverstandings-points
  '@type': Passage
  locator: database_description/driverStandings.csv#row=5
  text: 'column: points

    description: how many points acquired in each race

    data format: real'
  textKind: csv-row-fields
  sourceVersion: 3cc467154abbf10dfc7f8ea5fdec512b5674f0683d36b893085a04de5d9aca5e
  passageSha256: b2ec5662505e73a3625b077884b7e32cb5d8fe24cfaf0b05cc79d0717f99bf6e
  label: 'Database description files: driverstandings-points'
- '@id': references/database-description#driverstandings-position
  '@type': Passage
  locator: database_description/driverStandings.csv#row=6
  text: 'column: position

    description: position or track of circuits

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 3cc467154abbf10dfc7f8ea5fdec512b5674f0683d36b893085a04de5d9aca5e
  passageSha256: d645f35812f981be32d0ff75d47b46d2b96c3fe7bd12779f1d266f36e900442b
  label: 'Database description files: driverstandings-position'
- '@id': references/database-description#driverstandings-positiontext
  '@type': Passage
  locator: database_description/driverStandings.csv#row=7
  text: 'column: positionText

    expanded name: position text

    data format: text

    value description: same with position, not quite useful'
  textKind: csv-row-fields
  sourceVersion: 3cc467154abbf10dfc7f8ea5fdec512b5674f0683d36b893085a04de5d9aca5e
  passageSha256: fbcf1c7aad1d0a623d6e7c0ca7c586c82a47952386f17f5e345fbcf3b0fa5025
  label: 'Database description files: driverstandings-positiontext'
- '@id': references/database-description#driverstandings-wins
  '@type': Passage
  locator: database_description/driverStandings.csv#row=8
  text: 'column: wins

    description: wins

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 3cc467154abbf10dfc7f8ea5fdec512b5674f0683d36b893085a04de5d9aca5e
  passageSha256: 8dee3e67b00f20cbecb8febd38857b56bd2424baa76575f17a730cc72ee3a7f3
  label: 'Database description files: driverstandings-wins'
- '@id': references/database-description#drivers-driverid
  '@type': Passage
  locator: database_description/drivers.csv#row=2
  text: 'column: driverId

    expanded name: driver ID

    description: the unique identification number identifying each driver

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 0444a1610c97dcc1cb1af25a8aed4dc3ca585a0b27f8326d1bb9ffaa6f4e8635
  passageSha256: d294e95a0051fcd1fde8e472b2cc9ce59fc87cca66238e8786800e23387c8dd0
  label: 'Database description files: drivers-driverid'
- '@id': references/database-description#drivers-driverref
  '@type': Passage
  locator: database_description/drivers.csv#row=3
  text: 'column: driverRef

    expanded name: driver reference name

    description: driver reference name

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 0444a1610c97dcc1cb1af25a8aed4dc3ca585a0b27f8326d1bb9ffaa6f4e8635
  passageSha256: 5cf13bb94e65ca8f7be323e5721d2dffbd8167ba21df33d435e43991a132ad0c
  label: 'Database description files: drivers-driverref'
- '@id': references/database-description#drivers-number
  '@type': Passage
  locator: database_description/drivers.csv#row=4
  text: 'column: number

    description: number

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 0444a1610c97dcc1cb1af25a8aed4dc3ca585a0b27f8326d1bb9ffaa6f4e8635
  passageSha256: 2271f5d39149097dadcb32862bd11a982f960b3a3f048ae155bf85e9faa8482b
  label: 'Database description files: drivers-number'
- '@id': references/database-description#drivers-code
  '@type': Passage
  locator: database_description/drivers.csv#row=5
  text: 'column: code

    description: abbreviated code for drivers

    data format: text

    value description: if "null" or empty, it means it doesn''t have code'
  textKind: csv-row-fields
  sourceVersion: 0444a1610c97dcc1cb1af25a8aed4dc3ca585a0b27f8326d1bb9ffaa6f4e8635
  passageSha256: 3f071ba93f36dd391d4dc33a9c7ae264bd67f1001e9c81c29ec03ddc31111826
  label: 'Database description files: drivers-code'
- '@id': references/database-description#drivers-forename
  '@type': Passage
  locator: database_description/drivers.csv#row=6
  text: 'column: forename

    description: forename

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 0444a1610c97dcc1cb1af25a8aed4dc3ca585a0b27f8326d1bb9ffaa6f4e8635
  passageSha256: 2a53adba33f2ee66a4e9bc4efdd0b63c3785d6c8c695fa824c1391820950df4c
  label: 'Database description files: drivers-forename'
- '@id': references/database-description#drivers-surname
  '@type': Passage
  locator: database_description/drivers.csv#row=7
  text: 'column: surname

    description: surname

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 0444a1610c97dcc1cb1af25a8aed4dc3ca585a0b27f8326d1bb9ffaa6f4e8635
  passageSha256: 90818d9b598e1a9e366ea198981392d043a250b7ecf3e5a0966ffbe573f9eba7
  label: 'Database description files: drivers-surname'
- '@id': references/database-description#drivers-dob
  '@type': Passage
  locator: database_description/drivers.csv#row=8
  text: 'column: dob

    expanded name: date of birth

    description: date of birth

    data format: date'
  textKind: csv-row-fields
  sourceVersion: 0444a1610c97dcc1cb1af25a8aed4dc3ca585a0b27f8326d1bb9ffaa6f4e8635
  passageSha256: 410743ac839ce95a53f383c67b17cad7c836be8c3d7f4f946cefa44831a11fee
  label: 'Database description files: drivers-dob'
- '@id': references/database-description#drivers-nationality
  '@type': Passage
  locator: database_description/drivers.csv#row=9
  text: 'column: nationality

    description: nationality of drivers

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 0444a1610c97dcc1cb1af25a8aed4dc3ca585a0b27f8326d1bb9ffaa6f4e8635
  passageSha256: 2b4676cb0aaf089c59349328eff3b2c173d9ac964acb8446a30f368ce68e4bff
  label: 'Database description files: drivers-nationality'
- '@id': references/database-description#drivers-url
  '@type': Passage
  locator: database_description/drivers.csv#row=10
  text: 'column: url

    description: the introduction website of the drivers

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 0444a1610c97dcc1cb1af25a8aed4dc3ca585a0b27f8326d1bb9ffaa6f4e8635
  passageSha256: c270acbe928a8a1669cdb9eb9b58a74c99ea1f0f41028b76cb0bbfc4105fd747
  label: 'Database description files: drivers-url'
- '@id': references/database-description#laptimes-raceid
  '@type': Passage
  locator: database_description/lapTimes.csv#row=2
  text: 'column: raceId

    expanded name: race ID

    description: the identification number identifying race

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 6fc86f0867ca9fc350b8583c18a74784d7a2e78afb1bc6462f83e3b7cddf5573
  passageSha256: a034e672fe44028cc4c94213921133b184e7ff719ff8e6980d3a82c5ef78bbda
  label: 'Database description files: laptimes-raceid'
- '@id': references/database-description#laptimes-driverid
  '@type': Passage
  locator: database_description/lapTimes.csv#row=3
  text: 'column: driverId

    expanded name: driver ID

    description: the identification number identifying each driver

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 6fc86f0867ca9fc350b8583c18a74784d7a2e78afb1bc6462f83e3b7cddf5573
  passageSha256: 2db56fb934951de874d31354d3276b8e3d6ed02fd4a5ea744fab97d9d676c3b0
  label: 'Database description files: laptimes-driverid'
- '@id': references/database-description#laptimes-lap
  '@type': Passage
  locator: database_description/lapTimes.csv#row=4
  text: 'column: lap

    description: lap number

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 6fc86f0867ca9fc350b8583c18a74784d7a2e78afb1bc6462f83e3b7cddf5573
  passageSha256: 4802de29a5ed91d80f191ad91d99d511d96c9418fd8ec970bf15f28c8cb4519e
  label: 'Database description files: laptimes-lap'
- '@id': references/database-description#laptimes-position
  '@type': Passage
  locator: database_description/lapTimes.csv#row=5
  text: 'column: position

    description: position or track of circuits

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 6fc86f0867ca9fc350b8583c18a74784d7a2e78afb1bc6462f83e3b7cddf5573
  passageSha256: d645f35812f981be32d0ff75d47b46d2b96c3fe7bd12779f1d266f36e900442b
  label: 'Database description files: laptimes-position'
- '@id': references/database-description#laptimes-time
  '@type': Passage
  locator: database_description/lapTimes.csv#row=6
  text: 'column: time

    description: lap time

    data format: text

    value description: in minutes / seconds / ...'
  textKind: csv-row-fields
  sourceVersion: 6fc86f0867ca9fc350b8583c18a74784d7a2e78afb1bc6462f83e3b7cddf5573
  passageSha256: 053de7198692c22ce271a2893b58c88b117aa723de0c707764286a6cce86fe1e
  label: 'Database description files: laptimes-time'
- '@id': references/database-description#laptimes-milliseconds
  '@type': Passage
  locator: database_description/lapTimes.csv#row=7
  text: 'column: milliseconds

    description: milliseconds

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 6fc86f0867ca9fc350b8583c18a74784d7a2e78afb1bc6462f83e3b7cddf5573
  passageSha256: 4a6a9814c207e1057382d7d98f879be52da266e70ffc53de254655c5374092e6
  label: 'Database description files: laptimes-milliseconds'
- '@id': references/database-description#pitstops-raceid
  '@type': Passage
  locator: database_description/pitStops.csv#row=2
  text: 'column: raceId

    expanded name: race ID

    description: the identification number identifying race

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 6c1c7eb14a445b617710ac286e1f5a303e8b808062fa760c2054c276b2b79fab
  passageSha256: a034e672fe44028cc4c94213921133b184e7ff719ff8e6980d3a82c5ef78bbda
  label: 'Database description files: pitstops-raceid'
- '@id': references/database-description#pitstops-driverid
  '@type': Passage
  locator: database_description/pitStops.csv#row=3
  text: 'column: driverId

    expanded name: driver ID

    description: the identification number identifying each driver

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 6c1c7eb14a445b617710ac286e1f5a303e8b808062fa760c2054c276b2b79fab
  passageSha256: 2db56fb934951de874d31354d3276b8e3d6ed02fd4a5ea744fab97d9d676c3b0
  label: 'Database description files: pitstops-driverid'
- '@id': references/database-description#pitstops-stop
  '@type': Passage
  locator: database_description/pitStops.csv#row=4
  text: 'column: stop

    description: stop number

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 6c1c7eb14a445b617710ac286e1f5a303e8b808062fa760c2054c276b2b79fab
  passageSha256: 6287ca726fb0af082fc07838dcaae626a17aecba842999619e107f5453bf12f8
  label: 'Database description files: pitstops-stop'
- '@id': references/database-description#pitstops-lap
  '@type': Passage
  locator: database_description/pitStops.csv#row=5
  text: 'column: lap

    description: lap number

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 6c1c7eb14a445b617710ac286e1f5a303e8b808062fa760c2054c276b2b79fab
  passageSha256: 4802de29a5ed91d80f191ad91d99d511d96c9418fd8ec970bf15f28c8cb4519e
  label: 'Database description files: pitstops-lap'
- '@id': references/database-description#pitstops-time
  '@type': Passage
  locator: database_description/pitStops.csv#row=6
  text: 'column: time

    description: time

    data format: text

    value description: exact time'
  textKind: csv-row-fields
  sourceVersion: 6c1c7eb14a445b617710ac286e1f5a303e8b808062fa760c2054c276b2b79fab
  passageSha256: 393f49f6823415a559b6c2ffa8c976856c5bd55b86406609bbc47db3823cb89a
  label: 'Database description files: pitstops-time'
- '@id': references/database-description#pitstops-duration
  '@type': Passage
  locator: database_description/pitStops.csv#row=7
  text: 'column: duration

    description: duration time

    data format: text

    value description: seconds/'
  textKind: csv-row-fields
  sourceVersion: 6c1c7eb14a445b617710ac286e1f5a303e8b808062fa760c2054c276b2b79fab
  passageSha256: 3b333d741c3c7df1a4d77161f9c692c54203a8d7fb8762b6910d41d2bb72f3ab
  label: 'Database description files: pitstops-duration'
- '@id': references/database-description#pitstops-milliseconds
  '@type': Passage
  locator: database_description/pitStops.csv#row=8
  text: 'column: milliseconds

    description: milliseconds

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 6c1c7eb14a445b617710ac286e1f5a303e8b808062fa760c2054c276b2b79fab
  passageSha256: 4a6a9814c207e1057382d7d98f879be52da266e70ffc53de254655c5374092e6
  label: 'Database description files: pitstops-milliseconds'
- '@id': references/database-description#qualifying-qualifyid
  '@type': Passage
  locator: database_description/qualifying.csv#row=2
  text: 'column: qualifyId

    expanded name: qualify Id

    description: the unique identification number identifying qualifying

    data format: integer

    value description: How does F1 Sprint qualifying work? Sprint qualifying is essentially a short-form Grand Prix – a race that is one-third the number of laps of the main event on Sunday. However, the drivers are battling for positions on the grid for the start of Sunday''s race.'
  textKind: csv-row-fields
  sourceVersion: 35b7e1ce9def76a653407a54f2b18901768392d92d1ef2484d24c20077c77e0e
  passageSha256: 4f02f972fa19557d776d7a2ee601209e2bc5b3993b7db45b20327fc76401ce3d
  label: 'Database description files: qualifying-qualifyid'
- '@id': references/database-description#qualifying-raceid
  '@type': Passage
  locator: database_description/qualifying.csv#row=3
  text: 'column: raceId

    expanded name: race Id

    description: the identification number identifying each race

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 35b7e1ce9def76a653407a54f2b18901768392d92d1ef2484d24c20077c77e0e
  passageSha256: fb5a1a522a186d9d67241f2a324d098bbf54b300762bf483e860b43baa36193e
  label: 'Database description files: qualifying-raceid'
- '@id': references/database-description#qualifying-driverid
  '@type': Passage
  locator: database_description/qualifying.csv#row=4
  text: 'column: driverId

    expanded name: driver Id

    description: the identification number identifying each driver

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 35b7e1ce9def76a653407a54f2b18901768392d92d1ef2484d24c20077c77e0e
  passageSha256: ee0dcd79b0ed7bfbe17e603f3890f482a6f2db522c3e8756461452bd1d1a88a7
  label: 'Database description files: qualifying-driverid'
- '@id': references/database-description#qualifying-constructorid
  '@type': Passage
  locator: database_description/qualifying.csv#row=5
  text: 'column: constructorId

    expanded name: constructor id

    description: constructor Id

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 35b7e1ce9def76a653407a54f2b18901768392d92d1ef2484d24c20077c77e0e
  passageSha256: de13761265be8b0c2ed89289040cc069b0bcdf9ab2784cd615955077b1effd8d
  label: 'Database description files: qualifying-constructorid'
- '@id': references/database-description#qualifying-number
  '@type': Passage
  locator: database_description/qualifying.csv#row=6
  text: 'column: number

    description: number

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 35b7e1ce9def76a653407a54f2b18901768392d92d1ef2484d24c20077c77e0e
  passageSha256: 2271f5d39149097dadcb32862bd11a982f960b3a3f048ae155bf85e9faa8482b
  label: 'Database description files: qualifying-number'
- '@id': references/database-description#qualifying-position
  '@type': Passage
  locator: database_description/qualifying.csv#row=7
  text: 'column: position

    description: position or track of circuit

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 35b7e1ce9def76a653407a54f2b18901768392d92d1ef2484d24c20077c77e0e
  passageSha256: ef372a9e96667490e4560e4c5139966bf49389eef8b0aa7d1e4163681c4b3bd3
  label: 'Database description files: qualifying-position'
- '@id': references/database-description#qualifying-q1
  '@type': Passage
  locator: database_description/qualifying.csv#row=8
  text: "column: q1\nexpanded name: qualifying 1\ndescription: time in qualifying 1\ndata format: text\nvalue description: in minutes / seconds / ... \ncommonsense evidence: \nQ1 lap times determine pole position and the order of the front 10 positions on the grid. The slowest driver in Q1 starts 10th, the next starts ninth and so on. \nAll 20 F1 drivers participate in the first period, called Q1, with each trying to set the fastest time possible. Those in the top 15 move on to the next period of qualifying, called Q2. The five slowest drivers are eliminated and will start the race in the last five positions on the grid."
  textKind: csv-row-fields
  sourceVersion: 35b7e1ce9def76a653407a54f2b18901768392d92d1ef2484d24c20077c77e0e
  passageSha256: fd86f797aa19609dc67ba6d1dd8df622e56ff08f375a2fbb5339cb2a6242ff51
  label: 'Database description files: qualifying-q1'
- '@id': references/database-description#qualifying-q2
  '@type': Passage
  locator: database_description/qualifying.csv#row=9
  text: "column: q2\nexpanded name: qualifying 2\ndescription: time in qualifying 2\ndata format: text\nvalue description: in minutes / seconds / ... \ncommonsense evidence: \nonly top 15 in the q1 has the record of q2 \nQ2 is slightly shorter but follows the same format. Drivers try to put down their best times to move on to Q1 as one of the 10 fastest cars. The five outside of the top 10 are eliminated and start the race from 11th to 15th based on their best lap time."
  textKind: csv-row-fields
  sourceVersion: 35b7e1ce9def76a653407a54f2b18901768392d92d1ef2484d24c20077c77e0e
  passageSha256: f85539e4c2905753544fcc003fd82bb9902ed0c52e5a44eb7b08deda506e1797
  label: 'Database description files: qualifying-q2'
- '@id': references/database-description#qualifying-q3
  '@type': Passage
  locator: database_description/qualifying.csv#row=10
  text: "column: q3\nexpanded name: qualifying 3\ndescription: time in qualifying 3\ndata format: text\nvalue description: in minutes / seconds / ... \ncommonsense evidence: \nonly top 10 in the q2 has the record of q3"
  textKind: csv-row-fields
  sourceVersion: 35b7e1ce9def76a653407a54f2b18901768392d92d1ef2484d24c20077c77e0e
  passageSha256: a48168b736ce7dd13fb0d15b4a509e054573f0dc5049461f51e47e663dcb5654
  label: 'Database description files: qualifying-q3'
- '@id': references/database-description#races-raceid
  '@type': Passage
  locator: database_description/races.csv#row=2
  text: 'column: raceId

    expanded name: race ID

    description: the unique identification number identifying the race

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: a8e61de0c7e966c5198c701475d80276065f3a1cf96c3b79051c3541d8fd60d3
  passageSha256: f6f3706064f4ac99f5baa061b55ade50576243f88ce8ac9dfeb5bc3cf4c39d81
  label: 'Database description files: races-raceid'
- '@id': references/database-description#races-year
  '@type': Passage
  locator: database_description/races.csv#row=3
  text: 'column: year

    description: year

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: a8e61de0c7e966c5198c701475d80276065f3a1cf96c3b79051c3541d8fd60d3
  passageSha256: 44ad3371e6edae2a2768de0b31d88491132d117d17edcb0463b3c64e764d9028
  label: 'Database description files: races-year'
- '@id': references/database-description#races-round
  '@type': Passage
  locator: database_description/races.csv#row=4
  text: 'column: round

    description: round

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: a8e61de0c7e966c5198c701475d80276065f3a1cf96c3b79051c3541d8fd60d3
  passageSha256: 387cdc763f9db0d48c09b868fc1d3ecf26e0d85ca86f5b26a9b041818f2c06f6
  label: 'Database description files: races-round'
- '@id': references/database-description#races-circuitid
  '@type': Passage
  locator: database_description/races.csv#row=5
  text: 'column: circuitId

    expanded name: Circuit Id

    description: circuit Id

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: a8e61de0c7e966c5198c701475d80276065f3a1cf96c3b79051c3541d8fd60d3
  passageSha256: 2f5bfca6a84abd62e1fcafda6515c1e2bda5ca0fbc269c5b4b56e80f0ce3bc54
  label: 'Database description files: races-circuitid'
- '@id': references/database-description#races-name
  '@type': Passage
  locator: database_description/races.csv#row=6
  text: 'column: name

    description: name of the race

    data format: text'
  textKind: csv-row-fields
  sourceVersion: a8e61de0c7e966c5198c701475d80276065f3a1cf96c3b79051c3541d8fd60d3
  passageSha256: 79a367a93d6c65faff7d4604fef17ac54a8e9bfb4d20ee41cdea35d0b8828fe1
  label: 'Database description files: races-name'
- '@id': references/database-description#races-date
  '@type': Passage
  locator: database_description/races.csv#row=7
  text: 'column: date

    description: duration time

    data format: date'
  textKind: csv-row-fields
  sourceVersion: a8e61de0c7e966c5198c701475d80276065f3a1cf96c3b79051c3541d8fd60d3
  passageSha256: b18b41a947f2c1f76879cb918fae70983e829750104154d911380e66f98fa8c4
  label: 'Database description files: races-date'
- '@id': references/database-description#races-time
  '@type': Passage
  locator: database_description/races.csv#row=8
  text: 'column: time

    description: time of the location

    data format: text'
  textKind: csv-row-fields
  sourceVersion: a8e61de0c7e966c5198c701475d80276065f3a1cf96c3b79051c3541d8fd60d3
  passageSha256: ae30d565b1229151018570760d417f5a17773e08addb28c4dd1cd59ee0049da8
  label: 'Database description files: races-time'
- '@id': references/database-description#races-url
  '@type': Passage
  locator: database_description/races.csv#row=9
  text: 'column: url

    description: introduction of races

    data format: text'
  textKind: csv-row-fields
  sourceVersion: a8e61de0c7e966c5198c701475d80276065f3a1cf96c3b79051c3541d8fd60d3
  passageSha256: 982750af7c1006d988d6d2f406446bbd88f6edfb19b399a926f67fdaace20dcb
  label: 'Database description files: races-url'
- '@id': references/database-description#results-resultid
  '@type': Passage
  locator: database_description/results.csv#row=2
  text: 'column: resultId

    expanded name: Result ID

    description: the unique identification number identifying race result

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 7f7cde75b468b8ea135c6ed0872ef30ff715fda691786ca58e70d783b0a23b5d
  passageSha256: 820158376b9c6858b18ee11e84a9584233f960e10cdf33b34fbde94937f56052
  label: 'Database description files: results-resultid'
- '@id': references/database-description#results-raceid
  '@type': Passage
  locator: database_description/results.csv#row=3
  text: 'column: raceId

    expanded name: race ID

    description: the identification number identifying the race

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 7f7cde75b468b8ea135c6ed0872ef30ff715fda691786ca58e70d783b0a23b5d
  passageSha256: c26f6c89280b792f6e5af7f14afccfaccad22bf1feca03d5ab55c2cff8c11dde
  label: 'Database description files: results-raceid'
- '@id': references/database-description#results-driverid
  '@type': Passage
  locator: database_description/results.csv#row=4
  text: 'column: driverId

    expanded name: driver ID

    description: the identification number identifying the driver

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 7f7cde75b468b8ea135c6ed0872ef30ff715fda691786ca58e70d783b0a23b5d
  passageSha256: db9cc251ce764f4126677a4a0fec37cc1a56284de5e8baabcddb576dd004d358
  label: 'Database description files: results-driverid'
- '@id': references/database-description#results-constructorid
  '@type': Passage
  locator: database_description/results.csv#row=5
  text: 'column: constructorId

    expanded name: constructor Id

    description: the identification number identifying which constructors

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 7f7cde75b468b8ea135c6ed0872ef30ff715fda691786ca58e70d783b0a23b5d
  passageSha256: df64a82230138cee11b0e48557e8b2ab12631eebb87ee177eb506ca9a124f336
  label: 'Database description files: results-constructorid'
- '@id': references/database-description#results-number
  '@type': Passage
  locator: database_description/results.csv#row=6
  text: 'column: number

    description: number

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 7f7cde75b468b8ea135c6ed0872ef30ff715fda691786ca58e70d783b0a23b5d
  passageSha256: 2271f5d39149097dadcb32862bd11a982f960b3a3f048ae155bf85e9faa8482b
  label: 'Database description files: results-number'
- '@id': references/database-description#results-grid
  '@type': Passage
  locator: database_description/results.csv#row=7
  text: 'column: grid

    description: the number identifying the area where cars are set into a grid formation in order to start the race.

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 7f7cde75b468b8ea135c6ed0872ef30ff715fda691786ca58e70d783b0a23b5d
  passageSha256: e011336ef2e610141c08797d1de9553a6598e7d1856b12c71296564536e5eacb
  label: 'Database description files: results-grid'
- '@id': references/database-description#results-position
  '@type': Passage
  locator: database_description/results.csv#row=8
  text: 'column: position

    description: The finishing position or track of circuits

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 7f7cde75b468b8ea135c6ed0872ef30ff715fda691786ca58e70d783b0a23b5d
  passageSha256: 5fa616a83197b096f462580eefb29479aa2fdaf8c8068cd3240dec5c960af554
  label: 'Database description files: results-position'
- '@id': references/database-description#results-positiontext
  '@type': Passage
  locator: database_description/results.csv#row=9
  text: 'column: positionText

    expanded name: position text

    data format: text

    value description: not quite useful'
  textKind: csv-row-fields
  sourceVersion: 7f7cde75b468b8ea135c6ed0872ef30ff715fda691786ca58e70d783b0a23b5d
  passageSha256: a73730e815f3d175a5380a45bdec9bef496f209fbc220f1d3c7bceb4a4fab8a3
  label: 'Database description files: results-positiontext'
- '@id': references/database-description#results-positionorder
  '@type': Passage
  locator: database_description/results.csv#row=10
  text: 'column: positionOrder

    expanded name: position order

    description: the finishing order of positions

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 7f7cde75b468b8ea135c6ed0872ef30ff715fda691786ca58e70d783b0a23b5d
  passageSha256: 3d692cfd3e4fa298b329ce5730c7b3240e61b1f7975fe0ff429406754b8e4346
  label: 'Database description files: results-positionorder'
- '@id': references/database-description#results-points
  '@type': Passage
  locator: database_description/results.csv#row=11
  text: 'column: points

    description: points

    data format: real'
  textKind: csv-row-fields
  sourceVersion: 7f7cde75b468b8ea135c6ed0872ef30ff715fda691786ca58e70d783b0a23b5d
  passageSha256: fc9c03001df895feba027c8b2c822b6cd45edde28b96daa550c91d9f2c85bbd4
  label: 'Database description files: results-points'
- '@id': references/database-description#results-laps
  '@type': Passage
  locator: database_description/results.csv#row=12
  text: 'column: laps

    description: lap number

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 7f7cde75b468b8ea135c6ed0872ef30ff715fda691786ca58e70d783b0a23b5d
  passageSha256: 81c358ebf303d2f4db0f855ee2e66aaa8d51421ec93ceccc738acb94ec592e82
  label: 'Database description files: results-laps'
- '@id': references/database-description#results-time
  '@type': Passage
  locator: database_description/results.csv#row=13
  text: "column: time\ndescription: finish time\ndata format: text\nvalue description: commonsense evidence: \n1. if the value exists, it means the driver finished the race. \n2. Only the time of the champion shows in the format of \"minutes: seconds.millionsecond\", the time of the other drivers shows as \"seconds.millionsecond\" , which means their actual time is the time of the champion adding the value in this cell."
  textKind: csv-row-fields
  sourceVersion: 7f7cde75b468b8ea135c6ed0872ef30ff715fda691786ca58e70d783b0a23b5d
  passageSha256: da493140f70ae96a931a70948156ae41d14ffcaedeb1e5e45f5c886288fc4512
  label: 'Database description files: results-time'
- '@id': references/database-description#results-milliseconds
  '@type': Passage
  locator: database_description/results.csv#row=14
  text: 'column: milliseconds

    description: the actual finishing time of drivers in milliseconds

    data format: integer

    value description: the actual finishing time of drivers'
  textKind: csv-row-fields
  sourceVersion: 7f7cde75b468b8ea135c6ed0872ef30ff715fda691786ca58e70d783b0a23b5d
  passageSha256: 1a367040c87e1af91b701cdc3e84222a68bf64346beda85569eb46fd8827eaf1
  label: 'Database description files: results-milliseconds'
- '@id': references/database-description#results-fastestlap
  '@type': Passage
  locator: database_description/results.csv#row=15
  text: 'column: fastestLap

    expanded name: fastest lap

    description: fastest lap number

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 7f7cde75b468b8ea135c6ed0872ef30ff715fda691786ca58e70d783b0a23b5d
  passageSha256: 05fe72e11d6be1702a6236f6ef1baa37868e6c932afca1ffe857832a395e067c
  label: 'Database description files: results-fastestlap'
- '@id': references/database-description#results-rank
  '@type': Passage
  locator: database_description/results.csv#row=16
  text: 'column: rank

    description: starting rank positioned by fastest lap speed

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 7f7cde75b468b8ea135c6ed0872ef30ff715fda691786ca58e70d783b0a23b5d
  passageSha256: 4d3ba2ea12d44923b8fb535d155fb7c7a8fe3203be1cb1734a3f0f7b7249d3a6
  label: 'Database description files: results-rank'
- '@id': references/database-description#results-fastestlaptime
  '@type': Passage
  locator: database_description/results.csv#row=17
  text: 'column: fastestLapTime

    expanded name: fastest Lap Time

    description: fastest Lap Time

    data format: text

    value description: faster (smaller in the value) "fastestLapTime" leads to higher rank (smaller is higher rank)'
  textKind: csv-row-fields
  sourceVersion: 7f7cde75b468b8ea135c6ed0872ef30ff715fda691786ca58e70d783b0a23b5d
  passageSha256: 05e42bfcd31af0503ddbca99158b5ea9c4ce0bb463abbf9641e06966dd0f72a7
  label: 'Database description files: results-fastestlaptime'
- '@id': references/database-description#results-fastestlapspeed
  '@type': Passage
  locator: database_description/results.csv#row=18
  text: 'column: fastestLapSpeed

    expanded name: fastest Lap Speed

    description: fastest Lap Speed

    data format: text

    value description: (km / h)'
  textKind: csv-row-fields
  sourceVersion: 7f7cde75b468b8ea135c6ed0872ef30ff715fda691786ca58e70d783b0a23b5d
  passageSha256: 29b388d1f15fc079311fbef96a0af03acbd4392d727450be97f430fa9874cdd4
  label: 'Database description files: results-fastestlapspeed'
- '@id': references/database-description#results-statusid
  '@type': Passage
  locator: database_description/results.csv#row=19
  text: 'column: statusId

    expanded name: status Id

    description: status ID

    data format: integer

    value description: its category description appear in the table status'
  textKind: csv-row-fields
  sourceVersion: 7f7cde75b468b8ea135c6ed0872ef30ff715fda691786ca58e70d783b0a23b5d
  passageSha256: d8fc154dbdb68f033c0ff3d21629915d115fab3263565502818e4da5d2c1fe96
  label: 'Database description files: results-statusid'
- '@id': references/database-description#seasons-year
  '@type': Passage
  locator: database_description/seasons.csv#row=2
  text: 'column: year

    expanded name: race ID

    description: the unique identification number identifying the race

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 6a87681dcc94db3f6c81879c8569ec29a966eccc7277aa1d9ad59b16e314e5c9
  passageSha256: 36fc400be129ab4fb3c8145c84e4ac351367d1e790a005731aa2eddfab2ebf30
  label: 'Database description files: seasons-year'
- '@id': references/database-description#seasons-url
  '@type': Passage
  locator: database_description/seasons.csv#row=3
  text: 'column: url

    description: website link of season race introduction

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 6a87681dcc94db3f6c81879c8569ec29a966eccc7277aa1d9ad59b16e314e5c9
  passageSha256: 87a9dd76e48b4c03022ad4118d23e5a4b6ec8547204028a1a7fb0401bd703e35
  label: 'Database description files: seasons-url'
- '@id': references/database-description#status-statusid
  '@type': Passage
  locator: database_description/status.csv#row=2
  text: 'column: statusId

    expanded name: status ID

    description: the unique identification number identifying status

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 78725236cee342600f862cea296e87a4ea2e047d64d365f594526363f8acde57
  passageSha256: ac0c9daabdf2fc6e5d1cf1a081dfb1f9f83d323bf58e58e4361e74d9567e1654
  label: 'Database description files: status-statusid'
- '@id': references/database-description#status-status
  '@type': Passage
  locator: database_description/status.csv#row=3
  text: 'column: status

    description: full name of status

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 78725236cee342600f862cea296e87a4ea2e047d64d365f594526363f8acde57
  passageSha256: f436bbfe2fc4b45ec40c5473d9afc55deeeb114538fe411d082e7a38bfb698aa
  label: 'Database description files: status-status'
prov:wasDerivedFrom:
  '@id': https://drive.google.com/file/d/13VLWIwpw5E3d5DUkMvzw7hvHE67a4XkG/view
  label: BIRD Mini-Dev complete package minidev_0703.zip (2025-07-03)
  sourceFileSha256: aeb211c0e39010bbdae3838bb5e8bd27dc446ed77495b1709f85ccc9bf67f2be
  resource: minidev/MINIDEV/dev_databases/formula_1/database_description
snapshot: references/database-snapshot
scopeNote: Description files taken unchanged from BIRD Mini-Dev complete package minidev_0703.zip (2025-07-03) (minidev/MINIDEV/dev_databases/formula_1/database_description, archive SHA-256 aeb211c0e39010bbdae3838bb5e8bd27dc446ed77495b1709f85ccc9bf67f2be) and used with BIRD Mini-Dev 2026 SQLite snapshot (Mini-Dev 1024) (snapshot SHA-256 79770caf966707e35516fa566e24b40ae515c74ec1ec4631235245645b87b24d).
---

# Database description files

## Provenance

Description files taken unchanged from BIRD Mini-Dev complete package minidev_0703.zip (2025-07-03) (minidev/MINIDEV/dev_databases/formula_1/database_description, archive SHA-256 aeb211c0e39010bbdae3838bb5e8bd27dc446ed77495b1709f85ccc9bf67f2be) and used with BIRD Mini-Dev 2026 SQLite snapshot (Mini-Dev 1024) (snapshot SHA-256 79770caf966707e35516fa566e24b40ae515c74ec1ec4631235245645b87b24d). Source: <https://drive.google.com/file/d/13VLWIwpw5E3d5DUkMvzw7hvHE67a4XkG/view>.

| File | SHA-256 |
|---|---|
| `circuits.csv` | `fd69591f97ae0cb3b36b2d35524f03e5ec250c52358a71b2e41d435f3b2b658d` |
| `constructorResults.csv` | `b446078a76a422e9fbbb3246acf18a36bc75a441fac5f907555ac7031834f7d5` |
| `constructorStandings.csv` | `d7df8f78744b244375278bb092f8b6d05c9cf4964bdc9cd41eb60261678db861` |
| `constructors.csv` | `79eb5ffde214702c1465ffa8584d59d3fc2e6a43fd8c41db91c02402af239dd4` |
| `driverStandings.csv` | `3cc467154abbf10dfc7f8ea5fdec512b5674f0683d36b893085a04de5d9aca5e` |
| `drivers.csv` | `0444a1610c97dcc1cb1af25a8aed4dc3ca585a0b27f8326d1bb9ffaa6f4e8635` |
| `lapTimes.csv` | `6fc86f0867ca9fc350b8583c18a74784d7a2e78afb1bc6462f83e3b7cddf5573` |
| `pitStops.csv` | `6c1c7eb14a445b617710ac286e1f5a303e8b808062fa760c2054c276b2b79fab` |
| `qualifying.csv` | `35b7e1ce9def76a653407a54f2b18901768392d92d1ef2484d24c20077c77e0e` |
| `races.csv` | `a8e61de0c7e966c5198c701475d80276065f3a1cf96c3b79051c3541d8fd60d3` |
| `results.csv` | `7f7cde75b468b8ea135c6ed0872ef30ff715fda691786ca58e70d783b0a23b5d` |
| `seasons.csv` | `6a87681dcc94db3f6c81879c8569ec29a966eccc7277aa1d9ad59b16e314e5c9` |
| `status.csv` | `78725236cee342600f862cea296e87a4ea2e047d64d365f594526363f8acde57` |

## circuits-circuitid

Locator: `database_description/circuits.csv#row=2`

```text
column: circuitId
expanded name: circuit Id
description: unique identification number of the circuit
data format: integer
```

## circuits-circuitref

Locator: `database_description/circuits.csv#row=3`

```text
column: circuitRef
expanded name: circuit reference name
description: circuit reference name
data format: text
```

## circuits-name

Locator: `database_description/circuits.csv#row=4`

```text
column: name
description: full name of circuit
data format: text
```

## circuits-location

Locator: `database_description/circuits.csv#row=5`

```text
column: location
description: location of circuit
data format: text
```

## circuits-country

Locator: `database_description/circuits.csv#row=6`

```text
column: country
description: country of circuit
data format: text
```

## circuits-lat

Locator: `database_description/circuits.csv#row=7`

```text
column: lat
expanded name: latitude
description: latitude of location of circuit
data format: real
```

## circuits-lng

Locator: `database_description/circuits.csv#row=8`

```text
column: lng
expanded name: longitude
description: longitude of location of circuit
data format: real
value description: commonsense evidence: 
Location coordinates: (lat, lng)
```

## circuits-alt

Locator: `database_description/circuits.csv#row=9`

```text
column: alt
data format: integer
value description: not useful
```

## circuits-url

Locator: `database_description/circuits.csv#row=10`

```text
column: url
description: url
data format: text
```

## constructorresults-constructorresultsid

Locator: `database_description/constructorResults.csv#row=2`

```text
column: constructorResultsId
expanded name: constructor Results Id
description: constructor Results Id
data format: integer
```

## constructorresults-raceid

Locator: `database_description/constructorResults.csv#row=3`

```text
column: raceId
expanded name: race Id
description: race id
data format: integer
```

## constructorresults-constructorid

Locator: `database_description/constructorResults.csv#row=4`

```text
column: constructorId
expanded name: constructor Id
description: constructor id
data format: integer
```

## constructorresults-points

Locator: `database_description/constructorResults.csv#row=5`

```text
column: points
description: points
data format: real
```

## constructorresults-status

Locator: `database_description/constructorResults.csv#row=6`

```text
column: status
description: status
data format: text
```

## constructorstandings-constructorstandingsid

Locator: `database_description/constructorStandings.csv#row=2`

```text
column: constructorStandingsId
expanded name: constructor Standings Id
description: unique identification of the constructor standing records
data format: integer
```

## constructorstandings-raceid

Locator: `database_description/constructorStandings.csv#row=3`

```text
column: raceId
expanded name: race id
description: id number identifying which races
data format: integer
```

## constructorstandings-constructorid

Locator: `database_description/constructorStandings.csv#row=4`

```text
column: constructorId
expanded name: constructor id
description: id number identifying which id
data format: integer
```

## constructorstandings-points

Locator: `database_description/constructorStandings.csv#row=5`

```text
column: points
description: how many points acquired in each race
```

## constructorstandings-position

Locator: `database_description/constructorStandings.csv#row=6`

```text
column: position
description: position or track of circuits
data format: integer
```

## constructorstandings-positiontext

Locator: `database_description/constructorStandings.csv#row=7`

```text
column: positionText
expanded name: position text
data format: text
value description: same with position, not quite useful
```

## constructorstandings-wins

Locator: `database_description/constructorStandings.csv#row=8`

```text
column: wins
description: wins
data format: integer
```

## constructors-constructorid

Locator: `database_description/constructors.csv#row=2`

```text
column: constructorId
expanded name: constructor Id
description: the unique identification number identifying constructors
data format: integer
```

## constructors-constructorref

Locator: `database_description/constructors.csv#row=3`

```text
column: constructorRef
expanded name: Constructor Reference name
description: Constructor Reference name
data format: text
```

## constructors-name

Locator: `database_description/constructors.csv#row=4`

```text
column: name
description: full name of the constructor
data format: text
```

## constructors-nationality

Locator: `database_description/constructors.csv#row=5`

```text
column: nationality
description: nationality of the constructor
data format: text
```

## constructors-url

Locator: `database_description/constructors.csv#row=6`

```text
column: url
description: the introduction website of the constructor
data format: text
value description: commonsense evidence: 
How to find out the detailed introduction of the constructor: through its url
```

## driverstandings-driverstandingsid

Locator: `database_description/driverStandings.csv#row=2`

```text
column: driverStandingsId
expanded name: driver Standings Id
description: the unique identification number identifying driver standing records
data format: integer
```

## driverstandings-raceid

Locator: `database_description/driverStandings.csv#row=3`

```text
column: raceId
expanded name: constructor Reference name
description: id number identifying which races
data format: integer
```

## driverstandings-driverid

Locator: `database_description/driverStandings.csv#row=4`

```text
column: driverId
description: id number identifying which drivers
data format: integer
```

## driverstandings-points

Locator: `database_description/driverStandings.csv#row=5`

```text
column: points
description: how many points acquired in each race
data format: real
```

## driverstandings-position

Locator: `database_description/driverStandings.csv#row=6`

```text
column: position
description: position or track of circuits
data format: integer
```

## driverstandings-positiontext

Locator: `database_description/driverStandings.csv#row=7`

```text
column: positionText
expanded name: position text
data format: text
value description: same with position, not quite useful
```

## driverstandings-wins

Locator: `database_description/driverStandings.csv#row=8`

```text
column: wins
description: wins
data format: integer
```

## drivers-driverid

Locator: `database_description/drivers.csv#row=2`

```text
column: driverId
expanded name: driver ID
description: the unique identification number identifying each driver
data format: integer
```

## drivers-driverref

Locator: `database_description/drivers.csv#row=3`

```text
column: driverRef
expanded name: driver reference name
description: driver reference name
data format: text
```

## drivers-number

Locator: `database_description/drivers.csv#row=4`

```text
column: number
description: number
data format: integer
```

## drivers-code

Locator: `database_description/drivers.csv#row=5`

```text
column: code
description: abbreviated code for drivers
data format: text
value description: if "null" or empty, it means it doesn't have code
```

## drivers-forename

Locator: `database_description/drivers.csv#row=6`

```text
column: forename
description: forename
data format: text
```

## drivers-surname

Locator: `database_description/drivers.csv#row=7`

```text
column: surname
description: surname
data format: text
```

## drivers-dob

Locator: `database_description/drivers.csv#row=8`

```text
column: dob
expanded name: date of birth
description: date of birth
data format: date
```

## drivers-nationality

Locator: `database_description/drivers.csv#row=9`

```text
column: nationality
description: nationality of drivers
data format: text
```

## drivers-url

Locator: `database_description/drivers.csv#row=10`

```text
column: url
description: the introduction website of the drivers
data format: text
```

## laptimes-raceid

Locator: `database_description/lapTimes.csv#row=2`

```text
column: raceId
expanded name: race ID
description: the identification number identifying race
data format: integer
```

## laptimes-driverid

Locator: `database_description/lapTimes.csv#row=3`

```text
column: driverId
expanded name: driver ID
description: the identification number identifying each driver
data format: integer
```

## laptimes-lap

Locator: `database_description/lapTimes.csv#row=4`

```text
column: lap
description: lap number
data format: integer
```

## laptimes-position

Locator: `database_description/lapTimes.csv#row=5`

```text
column: position
description: position or track of circuits
data format: integer
```

## laptimes-time

Locator: `database_description/lapTimes.csv#row=6`

```text
column: time
description: lap time
data format: text
value description: in minutes / seconds / ...
```

## laptimes-milliseconds

Locator: `database_description/lapTimes.csv#row=7`

```text
column: milliseconds
description: milliseconds
data format: integer
```

## pitstops-raceid

Locator: `database_description/pitStops.csv#row=2`

```text
column: raceId
expanded name: race ID
description: the identification number identifying race
data format: integer
```

## pitstops-driverid

Locator: `database_description/pitStops.csv#row=3`

```text
column: driverId
expanded name: driver ID
description: the identification number identifying each driver
data format: integer
```

## pitstops-stop

Locator: `database_description/pitStops.csv#row=4`

```text
column: stop
description: stop number
data format: integer
```

## pitstops-lap

Locator: `database_description/pitStops.csv#row=5`

```text
column: lap
description: lap number
data format: integer
```

## pitstops-time

Locator: `database_description/pitStops.csv#row=6`

```text
column: time
description: time
data format: text
value description: exact time
```

## pitstops-duration

Locator: `database_description/pitStops.csv#row=7`

```text
column: duration
description: duration time
data format: text
value description: seconds/
```

## pitstops-milliseconds

Locator: `database_description/pitStops.csv#row=8`

```text
column: milliseconds
description: milliseconds
data format: integer
```

## qualifying-qualifyid

Locator: `database_description/qualifying.csv#row=2`

```text
column: qualifyId
expanded name: qualify Id
description: the unique identification number identifying qualifying
data format: integer
value description: How does F1 Sprint qualifying work? Sprint qualifying is essentially a short-form Grand Prix – a race that is one-third the number of laps of the main event on Sunday. However, the drivers are battling for positions on the grid for the start of Sunday's race.
```

## qualifying-raceid

Locator: `database_description/qualifying.csv#row=3`

```text
column: raceId
expanded name: race Id
description: the identification number identifying each race
data format: integer
```

## qualifying-driverid

Locator: `database_description/qualifying.csv#row=4`

```text
column: driverId
expanded name: driver Id
description: the identification number identifying each driver
data format: integer
```

## qualifying-constructorid

Locator: `database_description/qualifying.csv#row=5`

```text
column: constructorId
expanded name: constructor id
description: constructor Id
data format: integer
```

## qualifying-number

Locator: `database_description/qualifying.csv#row=6`

```text
column: number
description: number
data format: integer
```

## qualifying-position

Locator: `database_description/qualifying.csv#row=7`

```text
column: position
description: position or track of circuit
data format: integer
```

## qualifying-q1

Locator: `database_description/qualifying.csv#row=8`

```text
column: q1
expanded name: qualifying 1
description: time in qualifying 1
data format: text
value description: in minutes / seconds / ... 
commonsense evidence: 
Q1 lap times determine pole position and the order of the front 10 positions on the grid. The slowest driver in Q1 starts 10th, the next starts ninth and so on. 
All 20 F1 drivers participate in the first period, called Q1, with each trying to set the fastest time possible. Those in the top 15 move on to the next period of qualifying, called Q2. The five slowest drivers are eliminated and will start the race in the last five positions on the grid.
```

## qualifying-q2

Locator: `database_description/qualifying.csv#row=9`

```text
column: q2
expanded name: qualifying 2
description: time in qualifying 2
data format: text
value description: in minutes / seconds / ... 
commonsense evidence: 
only top 15 in the q1 has the record of q2 
Q2 is slightly shorter but follows the same format. Drivers try to put down their best times to move on to Q1 as one of the 10 fastest cars. The five outside of the top 10 are eliminated and start the race from 11th to 15th based on their best lap time.
```

## qualifying-q3

Locator: `database_description/qualifying.csv#row=10`

```text
column: q3
expanded name: qualifying 3
description: time in qualifying 3
data format: text
value description: in minutes / seconds / ... 
commonsense evidence: 
only top 10 in the q2 has the record of q3
```

## races-raceid

Locator: `database_description/races.csv#row=2`

```text
column: raceId
expanded name: race ID
description: the unique identification number identifying the race
data format: integer
```

## races-year

Locator: `database_description/races.csv#row=3`

```text
column: year
description: year
data format: integer
```

## races-round

Locator: `database_description/races.csv#row=4`

```text
column: round
description: round
data format: integer
```

## races-circuitid

Locator: `database_description/races.csv#row=5`

```text
column: circuitId
expanded name: Circuit Id
description: circuit Id
data format: integer
```

## races-name

Locator: `database_description/races.csv#row=6`

```text
column: name
description: name of the race
data format: text
```

## races-date

Locator: `database_description/races.csv#row=7`

```text
column: date
description: duration time
data format: date
```

## races-time

Locator: `database_description/races.csv#row=8`

```text
column: time
description: time of the location
data format: text
```

## races-url

Locator: `database_description/races.csv#row=9`

```text
column: url
description: introduction of races
data format: text
```

## results-resultid

Locator: `database_description/results.csv#row=2`

```text
column: resultId
expanded name: Result ID
description: the unique identification number identifying race result
data format: integer
```

## results-raceid

Locator: `database_description/results.csv#row=3`

```text
column: raceId
expanded name: race ID
description: the identification number identifying the race
data format: integer
```

## results-driverid

Locator: `database_description/results.csv#row=4`

```text
column: driverId
expanded name: driver ID
description: the identification number identifying the driver
data format: integer
```

## results-constructorid

Locator: `database_description/results.csv#row=5`

```text
column: constructorId
expanded name: constructor Id
description: the identification number identifying which constructors
data format: integer
```

## results-number

Locator: `database_description/results.csv#row=6`

```text
column: number
description: number
data format: integer
```

## results-grid

Locator: `database_description/results.csv#row=7`

```text
column: grid
description: the number identifying the area where cars are set into a grid formation in order to start the race.
data format: integer
```

## results-position

Locator: `database_description/results.csv#row=8`

```text
column: position
description: The finishing position or track of circuits
data format: integer
```

## results-positiontext

Locator: `database_description/results.csv#row=9`

```text
column: positionText
expanded name: position text
data format: text
value description: not quite useful
```

## results-positionorder

Locator: `database_description/results.csv#row=10`

```text
column: positionOrder
expanded name: position order
description: the finishing order of positions
data format: integer
```

## results-points

Locator: `database_description/results.csv#row=11`

```text
column: points
description: points
data format: real
```

## results-laps

Locator: `database_description/results.csv#row=12`

```text
column: laps
description: lap number
data format: integer
```

## results-time

Locator: `database_description/results.csv#row=13`

```text
column: time
description: finish time
data format: text
value description: commonsense evidence: 
1. if the value exists, it means the driver finished the race. 
2. Only the time of the champion shows in the format of "minutes: seconds.millionsecond", the time of the other drivers shows as "seconds.millionsecond" , which means their actual time is the time of the champion adding the value in this cell.
```

## results-milliseconds

Locator: `database_description/results.csv#row=14`

```text
column: milliseconds
description: the actual finishing time of drivers in milliseconds
data format: integer
value description: the actual finishing time of drivers
```

## results-fastestlap

Locator: `database_description/results.csv#row=15`

```text
column: fastestLap
expanded name: fastest lap
description: fastest lap number
data format: integer
```

## results-rank

Locator: `database_description/results.csv#row=16`

```text
column: rank
description: starting rank positioned by fastest lap speed
data format: integer
```

## results-fastestlaptime

Locator: `database_description/results.csv#row=17`

```text
column: fastestLapTime
expanded name: fastest Lap Time
description: fastest Lap Time
data format: text
value description: faster (smaller in the value) "fastestLapTime" leads to higher rank (smaller is higher rank)
```

## results-fastestlapspeed

Locator: `database_description/results.csv#row=18`

```text
column: fastestLapSpeed
expanded name: fastest Lap Speed
description: fastest Lap Speed
data format: text
value description: (km / h)
```

## results-statusid

Locator: `database_description/results.csv#row=19`

```text
column: statusId
expanded name: status Id
description: status ID
data format: integer
value description: its category description appear in the table status
```

## seasons-year

Locator: `database_description/seasons.csv#row=2`

```text
column: year
expanded name: race ID
description: the unique identification number identifying the race
data format: integer
```

## seasons-url

Locator: `database_description/seasons.csv#row=3`

```text
column: url
description: website link of season race introduction
data format: text
```

## status-statusid

Locator: `database_description/status.csv#row=2`

```text
column: statusId
expanded name: status ID
description: the unique identification number identifying status
data format: integer
```

## status-status

Locator: `database_description/status.csv#row=3`

```text
column: status
description: full name of status
data format: text
```
