---
type: table
title: sets
description: PostgreSQL table sets with 21 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/card-games/
'@id': tables/sets
'@type': Table
isPartOf: ./
page: tables/sets.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://card-games/sets
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/sets#col-id
    '@type': Column
    name: id
    belongsToTable: tables/sets
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: sets.id
    evidence: [references/database-schema#sets]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 551
      nullCount: 0
      distinctCount: 551
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 551
    claim:
    - '@id': tables/sets#col-id-description
      '@type': Claim
      statement: unique id identifying this set
      about: tables/sets#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sets-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/sets#col-basesetsize
    '@type': Column
    name: basesetsize
    belongsToTable: tables/sets
    sqlType: bigint
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: sets.basesetsize
    evidence: [references/database-schema#sets]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 551
      nullCount: 0
      distinctCount: 166
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 1694
    claim:
    - '@id': tables/sets#col-basesetsize-description
      '@type': Claim
      statement: The number of cards in the set.
      about: tables/sets#col-basesetsize
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sets-basesetsize]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/sets#col-basesetsize-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The number of cards in the set is a count that can be summed across sets to get a total number of cards.'
      about: tables/sets#col-basesetsize
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#sets, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/sets#col-block
    '@type': Column
    name: block
    belongsToTable: tables/sets
    sqlType: text
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: sets.block
    evidence: [references/database-schema#sets]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 551
      nullCount: 279
      distinctCount: 33
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Alara
      maxValue: Zendikar
      frequentValue:
      - {'@type': ValueCount, storedValue: Core Set, valueRowCount: 26}
      - {'@type': ValueCount, storedValue: Commander, valueRowCount: 23}
      - {'@type': ValueCount, storedValue: Judge Gift Cards, valueRowCount: 23}
      - {'@type': ValueCount, storedValue: Friday Night Magic, valueRowCount: 19}
      - {'@type': ValueCount, storedValue: Theros, valueRowCount: 12}
      - {'@type': ValueCount, storedValue: Magic Player Rewards, valueRowCount: 11}
      - {'@type': ValueCount, storedValue: Arena League, valueRowCount: 9}
      - {'@type': ValueCount, storedValue: Khans of Tarkir, valueRowCount: 9}
      - {'@type': ValueCount, storedValue: Guilds of Ravnica, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: Time Spiral, valueRowCount: 7}
      frequentValuesComplete: false
    claim:
    - '@id': tables/sets#col-block-description
      '@type': Claim
      statement: The block name the set was in.
      about: tables/sets#col-block
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sets-block]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/sets#col-booster
    '@type': Column
    name: booster
    belongsToTable: tables/sets
    sqlType: text
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: sets.booster
    evidence: [references/database-schema#sets]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 551
      nullCount: 413
      distinctCount: 85
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '{''arena'': {''boosters'': [{''contents'': {''basicOrCommonLand'': 1, ''nonlandCommon'': 10, ''rareMythic'': 1, ''uncommon'': 3}, ''weight'': 1}], ''boostersTotalWeight'': 1, ''name'': ''Core Set 2019 Arena Booster'', ''sheets'': {''basicOrCommonLand'': {''cards'': {''101bdef2-4bec-5'
      maxValue: '{''default'': {''boosters'': [{''contents'': {''pcCommon'': 8, ''pcCsCommon'': 3, ''pcCsUncommonRare'': 1, ''pcRare'': 1, ''pcUncommon'': 2}, ''weight'': 31}, {''contents'': {''foil'': 1, ''pcCommon'': 7, ''pcCsCommon'': 3, ''pcCsUncommonRare'': 1, ''pcRare'': 1, ''pcUncommon'': 2}, ''we'
    claim:
    - '@id': tables/sets#col-booster-description
      '@type': Claim
      statement: A breakdown of possibilities and weights of cards in a booster pack.
      about: tables/sets#col-booster
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sets-booster]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/sets#col-code
    '@type': Column
    name: code
    belongsToTable: tables/sets
    sqlType: text
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: sets.code
    evidence: [references/database-schema#sets]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 551
      nullCount: 0
      distinctCount: 551
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 10E
      maxValue: ZNR
    claim:
    - '@id': tables/sets#col-code-description
      '@type': Claim
      statement: The set code for the set.
      about: tables/sets#col-code
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sets-code]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/sets#col-isfoilonly
    '@type': Column
    name: isfoilonly
    belongsToTable: tables/sets
    sqlType: bigint
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: sets.isfoilonly
    evidence: [references/database-schema#sets]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 551
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 1
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 384}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 167}
      frequentValuesComplete: true
    claim:
    - '@id': tables/sets#col-isfoilonly-description
      '@type': Claim
      statement: If the set is only available in foil.
      about: tables/sets#col-isfoilonly
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sets-isfoilonly]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/sets#col-isforeignonly
    '@type': Column
    name: isforeignonly
    belongsToTable: tables/sets
    sqlType: bigint
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: sets.isforeignonly
    evidence: [references/database-schema#sets]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 551
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 1
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 535}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 16}
      frequentValuesComplete: true
    claim:
    - '@id': tables/sets#col-isforeignonly-description
      '@type': Claim
      statement: If the set is available only outside the United States of America.
      about: tables/sets#col-isforeignonly
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sets-isforeignonly]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/sets#col-isnonfoilonly
    '@type': Column
    name: isnonfoilonly
    belongsToTable: tables/sets
    sqlType: bigint
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: sets.isnonfoilonly
    evidence: [references/database-schema#sets]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 551
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 1
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 445}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 106}
      frequentValuesComplete: true
    claim:
    - '@id': tables/sets#col-isnonfoilonly-description
      '@type': Claim
      statement: If the set is only available in non-foil.
      about: tables/sets#col-isnonfoilonly
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sets-isnonfoilonly]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/sets#col-isonlineonly
    '@type': Column
    name: isonlineonly
    belongsToTable: tables/sets
    sqlType: bigint
    position: 9
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: sets.isonlineonly
    evidence: [references/database-schema#sets]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 551
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 1
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 525}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 26}
      frequentValuesComplete: true
    claim:
    - '@id': tables/sets#col-isonlineonly-description
      '@type': Claim
      statement: If the set is only available in online game variations.
      about: tables/sets#col-isonlineonly
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sets-isonlineonly]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/sets#col-ispartialpreview
    '@type': Column
    name: ispartialpreview
    belongsToTable: tables/sets
    sqlType: bigint
    position: 10
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: sets.ispartialpreview
    evidence: [references/database-schema#sets]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 551
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 1
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 550}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/sets#col-ispartialpreview-description
      '@type': Claim
      statement: If the set is still in preview (spoiled). Preview sets do not have complete data.
      about: tables/sets#col-ispartialpreview
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sets-ispartialpreview]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/sets#col-keyrunecode
    '@type': Column
    name: keyrunecode
    belongsToTable: tables/sets
    sqlType: text
    position: 11
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: sets.keyrunecode
    evidence: [references/database-schema#sets]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 551
      nullCount: 0
      distinctCount: 249
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 10E
      maxValue: ZNR
      frequentValue:
      - {'@type': ValueCount, storedValue: PMEI, valueRowCount: 45}
      - {'@type': ValueCount, storedValue: DEFAULT, valueRowCount: 44}
      - {'@type': ValueCount, storedValue: DCI, valueRowCount: 39}
      frequentValuesComplete: false
    claim:
    - '@id': tables/sets#col-keyrunecode-description
      '@type': Claim
      statement: The matching Keyrune code for set image icons.
      about: tables/sets#col-keyrunecode
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sets-keyrunecode]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/sets#col-mcmid
    '@type': Column
    name: mcmid
    belongsToTable: tables/sets
    sqlType: bigint
    position: 12
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: sets.mcmid
    evidence: [references/database-schema#sets]
    altLabel: magic card market id
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 551
      nullCount: 350
      distinctCount: 201
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 4
      maxValue: 3660
    claim:
    - '@id': tables/sets#col-mcmid-description
      '@type': Claim
      statement: The Magic Card Marketset identifier.
      about: tables/sets#col-mcmid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sets-mcmid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/sets#col-mcmidextras
    '@type': Column
    name: mcmidextras
    belongsToTable: tables/sets
    sqlType: bigint
    position: 13
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: sets.mcmidextras
    evidence: [references/database-schema#sets]
    altLabel: magic card market ID Extras
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 551
      nullCount: 541
      distinctCount: 10
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2371
      maxValue: 3680
      frequentValue:
      - {'@type': ValueCount, storedValue: 2371, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 2419, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 2451, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 2587, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 2961, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 3113, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 3209, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 3459, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 3474, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 3680, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/sets#col-mcmidextras-description
      '@type': Claim
      statement: The split Magic Card Market set identifier if a set is printed in two sets. This identifier represents the second set's identifier.
      about: tables/sets#col-mcmidextras
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sets-mcmidextras]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/sets#col-mcmname
    '@type': Column
    name: mcmname
    belongsToTable: tables/sets
    sqlType: text
    position: 14
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: sets.mcmname
    evidence: [references/database-schema#sets]
    altLabel: magic card market name
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 551
      nullCount: 350
      distinctCount: 201
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Aether Revolt
      maxValue: Zendikar Rising Expeditions
    claim:
    - '@id': tables/sets#col-mcmname-description
      '@type': Claim
      statement: The name of the set as used by Magic Card Market, based on the expanded name 'magic card market name'.
      about: tables/sets#col-mcmname
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sets-mcmname]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: magic card market name
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/sets#col-mtgocode
    '@type': Column
    name: mtgocode
    belongsToTable: tables/sets
    sqlType: text
    position: 15
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: sets.mtgocode
    evidence: [references/database-schema#sets]
    altLabel: magic the gathering online code
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 551
      nullCount: 391
      distinctCount: 160
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 10E
      maxValue: ZNR
    claim:
    - '@id': tables/sets#col-mtgocode-description
      '@type': Claim
      statement: 'The set code for the set as it appears on Magic: The Gathering Online'
      about: tables/sets#col-mtgocode
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sets-mtgocode]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/sets#col-mtgocode-missing-values
      '@type': Claim
      statement: 'Missing values (null or empty string): it doesn''t appear on Magic: The Gathering Online. Stored: 391 SQL NULL, 0 empty strings.'
      about: tables/sets#col-mtgocode
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sets-mtgocode]
      lifecycle: accepted
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: passed
      quote: 'if the value is null or empty, then it doesn''t appear on Magic: The Gathering Online'
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/sets#col-name
    '@type': Column
    name: name
    belongsToTable: tables/sets
    sqlType: text
    position: 16
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: sets.name
    evidence: [references/database-schema#sets]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 551
      nullCount: 0
      distinctCount: 551
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 15th Anniversary Cards
      maxValue: Zendikar Rising Substitute Cards
    claim:
    - '@id': tables/sets#col-name-description
      '@type': Claim
      statement: The name of the set.
      about: tables/sets#col-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sets-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/sets#col-parentcode
    '@type': Column
    name: parentcode
    belongsToTable: tables/sets
    sqlType: text
    position: 17
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: sets.parentcode
    evidence: [references/database-schema#sets]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 551
      nullCount: 397
      distinctCount: 117
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 10E
      maxValue: ZNR
    claim:
    - '@id': tables/sets#col-parentcode-description
      '@type': Claim
      statement: The parent set code for set variations like promotions, guild kits, etc.
      about: tables/sets#col-parentcode
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sets-parentcode]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/sets#col-releasedate
    '@type': Column
    name: releasedate
    belongsToTable: tables/sets
    sqlType: date
    position: 18
    required: false
    declaredNotNull: false
    datatype: xsd:date
    label: sets.releasedate
    evidence: [references/database-schema#sets]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 551
      nullCount: 0
      distinctCount: 342
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '1993-08-05'
      maxValue: '2021-03-19'
    claim:
    - '@id': tables/sets#col-releasedate-description
      '@type': Claim
      statement: The release date in ISO 8601 format for the set.
      about: tables/sets#col-releasedate
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sets-releasedate]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/sets#col-tcgplayergroupid
    '@type': Column
    name: tcgplayergroupid
    belongsToTable: tables/sets
    sqlType: bigint
    position: 19
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: sets.tcgplayergroupid
    evidence: [references/database-schema#sets]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 551
      nullCount: 291
      distinctCount: 238
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 2778
    claim:
    - '@id': tables/sets#col-tcgplayergroupid-description
      '@type': Claim
      statement: The group identifier of the set on TCGplayer
      about: tables/sets#col-tcgplayergroupid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sets-tcgplayergroupid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/sets#col-totalsetsize
    '@type': Column
    name: totalsetsize
    belongsToTable: tables/sets
    sqlType: bigint
    position: 20
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: sets.totalsetsize
    evidence: [references/database-schema#sets]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 551
      nullCount: 0
      distinctCount: 181
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 1694
    claim:
    - '@id': tables/sets#col-totalsetsize-description
      '@type': Claim
      statement: The total number of cards in the set, including promotional and related supplemental products but excluding Alchemy modifications - however those cards are included in the set itself.
      about: tables/sets#col-totalsetsize
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sets-totalsetsize]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/sets#col-totalsetsize-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The total number of cards in the set is a count that can be summed across sets to get a total number of cards.'
      about: tables/sets#col-totalsetsize
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#sets, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/sets#col-type
    '@type': Column
    name: type
    belongsToTable: tables/sets
    sqlType: text
    position: 21
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: sets.type
    evidence: [references/database-schema#sets]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 551
      nullCount: 0
      distinctCount: 20
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: archenemy
      maxValue: vanguard
      frequentValue:
      - {'@type': ValueCount, storedValue: promo, valueRowCount: 234}
      - {'@type': ValueCount, storedValue: expansion, valueRowCount: 87}
      - {'@type': ValueCount, storedValue: memorabilia, valueRowCount: 34}
      - {'@type': ValueCount, storedValue: box, valueRowCount: 27}
      - {'@type': ValueCount, storedValue: duel_deck, valueRowCount: 27}
      - {'@type': ValueCount, storedValue: core, valueRowCount: 24}
      - {'@type': ValueCount, storedValue: masters, valueRowCount: 23}
      - {'@type': ValueCount, storedValue: starter, valueRowCount: 16}
      - {'@type': ValueCount, storedValue: commander, valueRowCount: 14}
      - {'@type': ValueCount, storedValue: from_the_vault, valueRowCount: 11}
      frequentValuesComplete: false
    claim:
    - '@id': tables/sets#col-type-description
      '@type': Claim
      statement: The expansion type of the set.
      about: tables/sets#col-type
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sets-type]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [id]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 551
alternateKey:
- '@id': tables/sets#key-1
  '@type': Key
  label: Declared unique key code
  keyKind: alternate
  keyColumn: [tables/sets#col-code]
  declared: true
  evidence: [references/database-schema#sets]
claim:
- '@id': tables/sets#row-meaning
  '@type': Claim
  statement: A single row represents a card set (such as an expansion, core set, or promo) in the card game database, identified by a unique code and described by its size, release date, and various flags.
  about: tables/sets
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#sets, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/sets#table-description
  '@type': Claim
  statement: 'The table contains information about card sets, including their names, codes, sizes, release dates, and flags indicating special properties like foil-only or online-only. It also stores identifiers and codes used by external platforms such as Magic Card Market, TCGplayer, and Magic: The Gathering Online, as well as booster pack composition data.'
  about: tables/sets
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#sets, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/sets#gap-12
  '@type': KnowledgeGap
  label: Meaning of isFoilOnly values
  description: What do the integer values 0 and 1 in `sets.isfoilonly` mean?
  scope: scopes/snapshot-v1
  about: [tables/sets#col-isfoilonly]
- '@id': tables/sets#gap-13
  '@type': KnowledgeGap
  label: Meaning of isForeignOnly values
  description: What do the integer values 0 and 1 in `sets.isforeignonly` mean?
  scope: scopes/snapshot-v1
  about: [tables/sets#col-isforeignonly]
- '@id': tables/sets#gap-14
  '@type': KnowledgeGap
  label: Meaning of isNonFoilOnly values
  description: What do the integer values 0 and 1 in `sets.isnonfoilonly` mean?
  scope: scopes/snapshot-v1
  about: [tables/sets#col-isnonfoilonly]
- '@id': tables/sets#gap-15
  '@type': KnowledgeGap
  label: Meaning of isOnlineOnly values
  description: What do the integer values 0 and 1 in `sets.isonlineonly` mean?
  scope: scopes/snapshot-v1
  about: [tables/sets#col-isonlineonly]
- '@id': tables/sets#gap-16
  '@type': KnowledgeGap
  label: Meaning of isPartialPreview values
  description: What do the integer values 0 and 1 in `sets.ispartialpreview` mean?
  scope: scopes/snapshot-v1
  about: [tables/sets#col-ispartialpreview]
---

# Table `sets`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents a card set (such as an expansion, core set, or promo) in the card game database, identified by a unique code and described by its size, release date, and various flags.
- **table description** (candidate, hypothesized, model-proposal): The table contains information about card sets, including their names, codes, sizes, release dates, and flags indicating special properties like foil-only or online-only. It also stores identifiers and codes used by external platforms such as Magic Card Market, TCGplayer, and Magic: The Gathering Online, as well as booster pack composition data.

Each row is one [set](../concepts/set.md) (candidate): A card set (such as an expansion, core set, or promo) in the card game database, identified by a unique code and described by its size, release date, and various flags. Named by `name`.

Rows: 551.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | bigint | PK | 0 | 551 | 1 | 551 |  | unique id identifying this set (accepted, documented, verbatim) |
| `basesetsize` | bigint |  | 0 | 166 | 0 | 1694 |  | The number of cards in the set. (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The number of cards in the set is a count that can be summed across sets to get a total number of cards. (candidate, hypothesized, model-proposal, data check not-possible) |
| `block` | text |  | 279 | 33 | Alara | Zendikar | 10 most frequent of 33 values, 53% of the non-NULL rows: `Core Set` (26), `Commander` (23), `Judge Gift Cards` (23), `Friday Night Magic` (19), `Theros` (12), `Magic Player Rewards` (11), `Arena League` (9), `Khans of Tarkir` (9), `Guilds of Ravnica` (7), `Time Spiral` (7) | The block name the set was in. (accepted, documented, verbatim) |
| `booster` | text |  | 413 | 85 | {'arena': {'boosters': [{'contents': {'b… | {'default': {'boosters': [{'contents': {… |  | A breakdown of possibilities and weights of cards in a booster pack. (accepted, documented, verbatim) |
| `code` | text |  | 0 | 551 | 10E | ZNR |  | The set code for the set. (accepted, documented, verbatim) |
| `isfoilonly` | bigint |  | 0 | 2 | 0 | 1 | all 2 values: `0` (384), `1` (167) | If the set is only available in foil. (accepted, documented, verbatim) |
| `isforeignonly` | bigint |  | 0 | 2 | 0 | 1 | all 2 values: `0` (535), `1` (16) | If the set is available only outside the United States of America. (accepted, documented, verbatim) |
| `isnonfoilonly` | bigint |  | 0 | 2 | 0 | 1 | all 2 values: `0` (445), `1` (106) | If the set is only available in non-foil. (accepted, documented, verbatim) |
| `isonlineonly` | bigint |  | 0 | 2 | 0 | 1 | all 2 values: `0` (525), `1` (26) | If the set is only available in online game variations. (accepted, documented, verbatim) |
| `ispartialpreview` | bigint |  | 0 | 2 | 0 | 1 | all 2 values: `0` (550), `1` (1) | If the set is still in preview (spoiled). Preview sets do not have complete data. (accepted, documented, verbatim) |
| `keyrunecode` | text |  | 0 | 249 | 10E | ZNR | 3 most frequent of 249 values, 23% of the non-NULL rows: `PMEI` (45), `DEFAULT` (44), `DCI` (39) | The matching Keyrune code for set image icons. (accepted, documented, verbatim) |
| `mcmid` | bigint |  | 350 | 201 | 4 | 3660 |  | The Magic Card Marketset identifier. (accepted, documented, verbatim) |
| `mcmidextras` | bigint |  | 541 | 10 | 2371 | 3680 | all 10 values: `2371` (1), `2419` (1), `2451` (1), `2587` (1), `2961` (1), `3113` (1), `3209` (1), `3459` (1), `3474` (1), `3680` (1) | The split Magic Card Market set identifier if a set is printed in two sets. This identifier represents the second set's identifier. (accepted, documented, verbatim) |
| `mcmname` | text |  | 350 | 201 | Aether Revolt | Zendikar Rising Expeditions |  | The name of the set as used by Magic Card Market, based on the expanded name 'magic card market name'. (candidate, documented, model-extraction, data check not-possible) Quote: “magic card market name” |
| `mtgocode` | text |  | 391 | 160 | 10E | ZNR |  | The set code for the set as it appears on Magic: The Gathering Online (accepted, documented, verbatim) <br> missing-values: Missing values (null or empty string): it doesn't appear on Magic: The Gathering Online. Stored: 391 SQL NULL, 0 empty strings. (accepted, documented, model-extraction, data check passed) Quote: “if the value is null or empty, then it doesn't appear on Magic: The Gathering Online” |
| `name` | text |  | 0 | 551 | 15th Anniversary Cards | Zendikar Rising Substitute Cards |  | The name of the set. (accepted, documented, verbatim) <br> names concept [set](../concepts/set.md): Name of the set (candidate) |
| `parentcode` | text |  | 397 | 117 | 10E | ZNR |  | The parent set code for set variations like promotions, guild kits, etc. (accepted, documented, verbatim) |
| `releasedate` | date |  | 0 | 342 | 1993-08-05 | 2021-03-19 |  | The release date in ISO 8601 format for the set. (accepted, documented, verbatim) |
| `tcgplayergroupid` | bigint |  | 291 | 238 | 1 | 2778 |  | The group identifier of the set on TCGplayer (accepted, documented, verbatim) |
| `totalsetsize` | bigint |  | 0 | 181 | 0 | 1694 |  | The total number of cards in the set, including promotional and related supplemental products but excluding Alchemy modifications - however those cards are included in the set itself. (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The total number of cards in the set is a count that can be summed across sets to get a total number of cards. (candidate, hypothesized, model-proposal, data check not-possible) |
| `type` | text |  | 0 | 20 | archenemy | vanguard | 10 most frequent of 20 values, 90% of the non-NULL rows: `promo` (234), `expansion` (87), `memorabilia` (34), `box` (27), `duel_deck` (27), `core` (24), `masters` (23), `starter` (16), `commander` (14), `from_the_vault` (11) | The expansion type of the set. (accepted, documented, verbatim) <br> documented codes: `alchemy` (candidate); `archenemy`; `arsenal` (candidate); `box`; `commander`; `core`; `draft_innovation`; `duel_deck`; `expansion`; `from_the_vault`; `funny`; `masterpiece`; … 10 more ([all 22 codes](../values/sets-col-type.md)) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Documented alternative names: `mcmid`: magic card market id; `mcmidextras`: magic card market ID Extras; `mcmname`: magic card market name; `mtgocode`: magic the gathering online code

Declared unique keys: code

Keys from the original SQLite schema of the database, not declared by this server; the server's data hold them at this snapshot (no duplicate, and no NULL in a primary key): unique key `code` ([original schema](../references/original-schema.md)).

## Relationships

- [cards.setcode → sets.code](../mappings/cards-setcode-to-sets.md) (candidate, data-proposal): *set* (inverse *cards*), the `sets` row is the Set that the card is from ([set](../concepts/set.md))
- [set_translations.setcode → sets.code](../mappings/set-translations-setcode-to-sets.md) (accepted, declared): *set* (inverse *translations*), the `sets` row is the Set to which this translation applies ([set](../concepts/set.md))

## Open questions

Raised by the builder model; the documentation does not answer them.

- What do the integer values 0 and 1 in `sets.isfoilonly` mean? Affects: sets.isfoilonly.
- What do the integer values 0 and 1 in `sets.isforeignonly` mean? Affects: sets.isforeignonly.
- What do the integer values 0 and 1 in `sets.isnonfoilonly` mean? Affects: sets.isnonfoilonly.
- What do the integer values 0 and 1 in `sets.isonlineonly` mean? Affects: sets.isonlineonly.
- What do the integer values 0 and 1 in `sets.ispartialpreview` mean? Affects: sets.ispartialpreview.

## Values and rules

- Values: [Codes of sets.type](../values/sets-col-type.md)
