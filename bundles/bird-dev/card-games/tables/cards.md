---
type: table
title: cards
description: SQLite table cards with 74 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/card-games/
'@id': tables/cards
'@type': Table
isPartOf: ./
page: tables/cards.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://card-games/cards
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/cards#col-id
    '@type': Column
    name: id
    belongsToTable: tables/cards
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: cards.id
    evidence: [references/database-schema#cards]
    primaryKeyPosition: 1
    semanticRole: identifier
    altLabel: unique id number identifying the cards
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 0
      distinctCount: 56822
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 56832
    claim:
    - '@id': tables/cards#col-id-description
      '@type': Claim
      statement: A unique integer identifier for each card row, used as the primary key.
      about: tables/cards#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-id]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: unique id number identifying the cards
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-artist
    '@type': Column
    name: artist
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.artist
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 3
      distinctCount: 991
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: Aaron Boyd
      maxValue: 羽山晃平
      frequentValue:
      - {'@type': ValueCount, storedValue: John Avon, valueRowCount: 1128}
      - {'@type': ValueCount, storedValue: Kev Walker, valueRowCount: 997}
      - {'@type': ValueCount, storedValue: Dan Frazier, valueRowCount: 682}
      frequentValuesComplete: false
    claim:
    - '@id': tables/cards#col-artist-description
      '@type': Claim
      statement: The name of the artist that illustrated the card art.
      about: tables/cards#col-artist
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-artist]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-asciiname
    '@type': Column
    name: asciiName
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.asciiName
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 56755
      distinctCount: 26
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: Bosium Strip
      maxValue: The Ultimate Nightmare of Wizards of the Coast Customer Service
    claim:
    - '@id': tables/cards#col-asciiname-description
      '@type': Claim
      statement: The ASCII(opens new window) (Basic/128) code formatted card name with no special unicode characters.
      about: tables/cards#col-asciiname
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-asciiname]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-availability
    '@type': Column
    name: availability
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.availability
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 1
      distinctCount: 9
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: arena
      maxValue: shandalar
      frequentValue:
      - {'@type': ValueCount, storedValue: 'mtgo,paper', valueRowCount: 25459}
      - {'@type': ValueCount, storedValue: paper, valueRowCount: 21531}
      - {'@type': ValueCount, storedValue: 'arena,mtgo,paper', valueRowCount: 4609}
      - {'@type': ValueCount, storedValue: mtgo, valueRowCount: 3697}
      - {'@type': ValueCount, storedValue: arena, valueRowCount: 999}
      - {'@type': ValueCount, storedValue: 'arena,paper', valueRowCount: 490}
      - {'@type': ValueCount, storedValue: 'arena,mtgo', valueRowCount: 14}
      - {'@type': ValueCount, storedValue: shandalar, valueRowCount: 12}
      - {'@type': ValueCount, storedValue: dreamcast, valueRowCount: 10}
      frequentValuesComplete: true
    claim:
    - '@id': tables/cards#col-availability-description
      '@type': Claim
      statement: A list of the card's available printing types.
      about: tables/cards#col-availability
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-availability]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-bordercolor
    '@type': Column
    name: borderColor
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.borderColor
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 0
      distinctCount: 5
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: black
      maxValue: white
      frequentValue:
      - {'@type': ValueCount, storedValue: black, valueRowCount: 49729}
      - {'@type': ValueCount, storedValue: white, valueRowCount: 5017}
      - {'@type': ValueCount, storedValue: gold, valueRowCount: 1244}
      - {'@type': ValueCount, storedValue: silver, valueRowCount: 591}
      - {'@type': ValueCount, storedValue: borderless, valueRowCount: 241}
      frequentValuesComplete: true
    claim:
    - '@id': tables/cards#col-bordercolor-description
      '@type': Claim
      statement: The color of the card border.
      about: tables/cards#col-bordercolor
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-bordercolor]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-cardkingdomfoilid
    '@type': Column
    name: cardKingdomFoilId
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.cardKingdomFoilId
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 27910
      distinctCount: 28912
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '110299'
      maxValue: '73290'
      description: 'Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
    claim:
    - '@id': tables/cards#col-cardkingdomfoilid-description
      '@type': Claim
      statement: The identifier for the foil version of the card on Card Kingdom, useful when paired with the non-foil identifier.
      about: tables/cards#col-cardkingdomfoilid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-cardkingdomfoilid]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: cardKingdomFoilId, when paired with cardKingdomId that is not Null, is incredibly powerful.
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-cardkingdomid
    '@type': Column
    name: cardKingdomId
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.cardKingdomId
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 13622
      distinctCount: 43200
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '10000'
      maxValue: '72285'
      description: 'Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
    claim:
    - '@id': tables/cards#col-cardkingdomid-description
      '@type': Claim
      statement: The identifier for the card on Card Kingdom, likely for the non-foil version.
      about: tables/cards#col-cardkingdomid
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#cards, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/cards#col-coloridentity
    '@type': Column
    name: colorIdentity
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.colorIdentity
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 6224
      distinctCount: 31
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: B
      maxValue: W
      frequentValue:
      - {'@type': ValueCount, storedValue: G, valueRowCount: 8802}
      - {'@type': ValueCount, storedValue: B, valueRowCount: 8565}
      - {'@type': ValueCount, storedValue: R, valueRowCount: 8485}
      - {'@type': ValueCount, storedValue: U, valueRowCount: 8375}
      - {'@type': ValueCount, storedValue: W, valueRowCount: 8327}
      - {'@type': ValueCount, storedValue: 'G,W', valueRowCount: 784}
      - {'@type': ValueCount, storedValue: 'G,R', valueRowCount: 752}
      - {'@type': ValueCount, storedValue: 'B,R', valueRowCount: 733}
      - {'@type': ValueCount, storedValue: 'B,U', valueRowCount: 724}
      - {'@type': ValueCount, storedValue: 'U,W', valueRowCount: 722}
      frequentValuesComplete: false
    claim:
    - '@id': tables/cards#col-coloridentity-description
      '@type': Claim
      statement: A list of all the colors found in manaCost, colorIndicator, and text
      about: tables/cards#col-coloridentity
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-coloridentity]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-colorindicator
    '@type': Column
    name: colorIndicator
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 9
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.colorIndicator
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 56655
      distinctCount: 9
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: B
      maxValue: W
      frequentValue:
      - {'@type': ValueCount, storedValue: R, valueRowCount: 41}
      - {'@type': ValueCount, storedValue: G, valueRowCount: 36}
      - {'@type': ValueCount, storedValue: U, valueRowCount: 34}
      - {'@type': ValueCount, storedValue: B, valueRowCount: 29}
      - {'@type': ValueCount, storedValue: W, valueRowCount: 14}
      - {'@type': ValueCount, storedValue: 'G,R', valueRowCount: 7}
      - {'@type': ValueCount, storedValue: 'B,R,U', valueRowCount: 3}
      - {'@type': ValueCount, storedValue: 'B,G', valueRowCount: 2}
      - {'@type': ValueCount, storedValue: 'G,R,W', valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/cards#col-colorindicator-description
      '@type': Claim
      statement: A list of all the colors in the color indicator (The symbol prefixed to a card's types).
      about: tables/cards#col-colorindicator
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-colorindicator]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-colors
    '@type': Column
    name: colors
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 10
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.colors
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 12540
      distinctCount: 39
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: B
      maxValue: W,U
      frequentValue:
      - {'@type': ValueCount, storedValue: G, valueRowCount: 8066}
      - {'@type': ValueCount, storedValue: B, valueRowCount: 7807}
      - {'@type': ValueCount, storedValue: R, valueRowCount: 7793}
      - {'@type': ValueCount, storedValue: W, valueRowCount: 7681}
      - {'@type': ValueCount, storedValue: U, valueRowCount: 7630}
      - {'@type': ValueCount, storedValue: 'G,W', valueRowCount: 505}
      - {'@type': ValueCount, storedValue: 'G,R', valueRowCount: 492}
      - {'@type': ValueCount, storedValue: 'U,W', valueRowCount: 471}
      - {'@type': ValueCount, storedValue: 'B,R', valueRowCount: 468}
      - {'@type': ValueCount, storedValue: 'B,U', valueRowCount: 458}
      frequentValuesComplete: false
    claim:
    - '@id': tables/cards#col-colors-description
      '@type': Claim
      statement: A list of all the colors in manaCost and colorIndicator.
      about: tables/cards#col-colors
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-colors]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-convertedmanacost
    '@type': Column
    name: convertedManaCost
    belongsToTable: tables/cards
    sqlType: REAL
    position: 11
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: cards.convertedManaCost
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 0
      distinctCount: 19
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '1000000.0', '@type': 'xsd:decimal'}
      frequentValue:
      - {'@type': ValueCount, storedValue: {'@value': '3.0', '@type': 'xsd:decimal'}, valueRowCount: 11776}
      - {'@type': ValueCount, storedValue: {'@value': '2.0', '@type': 'xsd:decimal'}, valueRowCount: 10760}
      - {'@type': ValueCount, storedValue: {'@value': '4.0', '@type': 'xsd:decimal'}, valueRowCount: 9174}
      - {'@type': ValueCount, storedValue: {'@value': '0.0', '@type': 'xsd:decimal'}, valueRowCount: 7327}
      - {'@type': ValueCount, storedValue: {'@value': '1.0', '@type': 'xsd:decimal'}, valueRowCount: 6223}
      - {'@type': ValueCount, storedValue: {'@value': '5.0', '@type': 'xsd:decimal'}, valueRowCount: 5674}
      - {'@type': ValueCount, storedValue: {'@value': '6.0', '@type': 'xsd:decimal'}, valueRowCount: 3431}
      - {'@type': ValueCount, storedValue: {'@value': '7.0', '@type': 'xsd:decimal'}, valueRowCount: 1515}
      - {'@type': ValueCount, storedValue: {'@value': '8.0', '@type': 'xsd:decimal'}, valueRowCount: 555}
      - {'@type': ValueCount, storedValue: {'@value': '9.0', '@type': 'xsd:decimal'}, valueRowCount: 203}
      frequentValuesComplete: false
    claim:
    - '@id': tables/cards#col-convertedmanacost-description
      '@type': Claim
      statement: The converted mana cost of the card. Use the manaValue property.
      about: tables/cards#col-convertedmanacost
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-convertedmanacost]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/cards#col-convertedmanacost-scale
      '@type': Claim
      statement: 'Scale: if value is higher, it means that this card cost more converted mana'
      about: tables/cards#col-convertedmanacost
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-convertedmanacost]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: if value is higher, it means that this card cost more converted mana
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/cards#col-convertedmanacost-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The converted mana cost is a quantity of mana that can be summed over cards, though the maximum value 1000000.0 appears to be a placeholder or special value.'
      about: tables/cards#col-convertedmanacost
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#cards, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/cards#col-dueldeck
    '@type': Column
    name: duelDeck
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 12
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.duelDeck
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 55228
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: a
      maxValue: b
      frequentValue:
      - {'@type': ValueCount, storedValue: a, valueRowCount: 804}
      - {'@type': ValueCount, storedValue: b, valueRowCount: 790}
      frequentValuesComplete: true
    claim:
    - '@id': tables/cards#col-dueldeck-description
      '@type': Claim
      statement: The indicator for which duel deck the card is in.
      about: tables/cards#col-dueldeck
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-dueldeck]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-edhrecrank
    '@type': Column
    name: edhrecRank
    belongsToTable: tables/cards
    sqlType: INTEGER
    position: 13
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: cards.edhrecRank
    evidence: [references/database-schema#cards]
    altLabel: rec Rank in edh
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 4761
      distinctCount: 20660
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 20900
    claim:
    - '@id': tables/cards#col-edhrecrank-description
      '@type': Claim
      statement: The card rank on EDHRec
      about: tables/cards#col-edhrecrank
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-edhrecrank]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/cards#col-edhrecrank-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The EDHRec rank is a rank or position, so summing it is not meaningful.'
      about: tables/cards#col-edhrecrank
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#cards, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/cards#col-faceconvertedmanacost
    '@type': Column
    name: faceConvertedManaCost
    belongsToTable: tables/cards
    sqlType: REAL
    position: 14
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: cards.faceConvertedManaCost
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 55867
      distinctCount: 8
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '7.0', '@type': 'xsd:decimal'}
      frequentValue:
      - {'@type': ValueCount, storedValue: {'@value': '2.0', '@type': 'xsd:decimal'}, valueRowCount: 239}
      - {'@type': ValueCount, storedValue: {'@value': '3.0', '@type': 'xsd:decimal'}, valueRowCount: 189}
      - {'@type': ValueCount, storedValue: {'@value': '0.0', '@type': 'xsd:decimal'}, valueRowCount: 182}
      - {'@type': ValueCount, storedValue: {'@value': '4.0', '@type': 'xsd:decimal'}, valueRowCount: 132}
      - {'@type': ValueCount, storedValue: {'@value': '1.0', '@type': 'xsd:decimal'}, valueRowCount: 110}
      - {'@type': ValueCount, storedValue: {'@value': '5.0', '@type': 'xsd:decimal'}, valueRowCount: 50}
      - {'@type': ValueCount, storedValue: {'@value': '6.0', '@type': 'xsd:decimal'}, valueRowCount: 31}
      - {'@type': ValueCount, storedValue: {'@value': '7.0', '@type': 'xsd:decimal'}, valueRowCount: 22}
      frequentValuesComplete: true
    claim:
    - '@id': tables/cards#col-faceconvertedmanacost-description
      '@type': Claim
      statement: The converted mana cost or mana value for the face for either half or part of the card.
      about: tables/cards#col-faceconvertedmanacost
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-faceconvertedmanacost]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/cards#col-faceconvertedmanacost-scale
      '@type': Claim
      statement: 'Scale: if value is higher, it means that this card cost more converted mana for the face'
      about: tables/cards#col-faceconvertedmanacost
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-faceconvertedmanacost]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: if value is higher, it means that this card cost more converted mana for the face
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/cards#col-faceconvertedmanacost-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The face converted mana cost is a quantity of mana that can be summed over cards, though it is mostly null and only applies to certain card faces.'
      about: tables/cards#col-faceconvertedmanacost
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#cards, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/cards#col-facename
    '@type': Column
    name: faceName
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 15
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.faceName
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 55455
      distinctCount: 607
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: Aberrant Researcher
      maxValue: Zof Consumption
      frequentValue:
      - {'@type': ValueCount, storedValue: Fire, valueRowCount: 12}
      - {'@type': ValueCount, storedValue: Ice, valueRowCount: 11}
      - {'@type': ValueCount, storedValue: Nezumi Graverobber, valueRowCount: 9}
      frequentValuesComplete: false
    claim:
    - '@id': tables/cards#col-facename-description
      '@type': Claim
      statement: The name on the face of the card.
      about: tables/cards#col-facename
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-facename]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-flavorname
    '@type': Column
    name: flavorName
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 16
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.flavorName
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 56801
      distinctCount: 21
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: Anguirus, Armored Killer
      maxValue: Spacegodzilla, Void Invader
    claim:
    - '@id': tables/cards#col-flavorname-description
      '@type': Claim
      statement: The promotional card name printed above the true card name on special cards that has no game function.
      about: tables/cards#col-flavorname
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-flavorname]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-flavortext
    '@type': Column
    name: flavorText
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 17
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.flavorText
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 26020
      distinctCount: 17295
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '" . . . And the third little boar built his house out of rootwalla plates . . . ."

        —Skyshroud children''s story'
      maxValue: 天使は過去の自分を夢のように思い出していた。自分の歌が牧草地を支えたこと。自分の刃が闇を追い返したこと。自分の翼がずっと自分を運んでいたことを。
      frequentValue:
      - {'@type': ValueCount, storedValue: 'All seeds share a common bond, calling to each other across infinity.', valueRowCount: 20}
      frequentValuesComplete: false
      foldedDistinctCount: 17065
    claim:
    - '@id': tables/cards#col-flavortext-description
      '@type': Claim
      statement: The italicized text found below the rules text that has no game function.
      about: tables/cards#col-flavortext
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-flavortext]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-frameeffects
    '@type': Column
    name: frameEffects
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 18
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.frameEffects
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 53864
      distinctCount: 36
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: colorshifted
      maxValue: tombstone
      frequentValue:
      - {'@type': ValueCount, storedValue: legendary, valueRowCount: 1102}
      - {'@type': ValueCount, storedValue: extendedart, valueRowCount: 383}
      - {'@type': ValueCount, storedValue: nyxtouched, valueRowCount: 193}
      - {'@type': ValueCount, storedValue: sunmoondfc, valueRowCount: 188}
      - {'@type': ValueCount, storedValue: showcase, valueRowCount: 154}
      - {'@type': ValueCount, storedValue: devoid, valueRowCount: 134}
      - {'@type': ValueCount, storedValue: tombstone, valueRowCount: 111}
      - {'@type': ValueCount, storedValue: compasslanddfc, valueRowCount: 90}
      - {'@type': ValueCount, storedValue: 'legendary,etched', valueRowCount: 68}
      - {'@type': ValueCount, storedValue: 'legendary,extendedart', valueRowCount: 64}
      frequentValuesComplete: false
    claim:
    - '@id': tables/cards#col-frameeffects-description
      '@type': Claim
      statement: The visual frame effects.
      about: tables/cards#col-frameeffects
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-frameeffects]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-frameversion
    '@type': Column
    name: frameVersion
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 19
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.frameVersion
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 0
      distinctCount: 5
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '1993'
      maxValue: future
      description: 'Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
      frequentValue:
      - {'@type': ValueCount, storedValue: '2015', valueRowCount: 25500}
      - {'@type': ValueCount, storedValue: '2003', valueRowCount: 16462}
      - {'@type': ValueCount, storedValue: '1997', valueRowCount: 9257}
      - {'@type': ValueCount, storedValue: '1993', valueRowCount: 5510}
      - {'@type': ValueCount, storedValue: future, valueRowCount: 93}
      frequentValuesComplete: true
    claim:
    - '@id': tables/cards#col-frameversion-description
      '@type': Claim
      statement: The version of the card frame style.
      about: tables/cards#col-frameversion
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-frameversion]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-hand
    '@type': Column
    name: hand
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 20
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.hand
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 56704
      distinctCount: 8
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '-1'
      maxValue: '3'
      description: 'Stored as text: number stored as text; in the first 118 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
      frequentValue:
      - {'@type': ValueCount, storedValue: '0', valueRowCount: 45}
      - {'@type': ValueCount, storedValue: '1', valueRowCount: 29}
      - {'@type': ValueCount, storedValue: '-1', valueRowCount: 23}
      - {'@type': ValueCount, storedValue: '-2', valueRowCount: 8}
      - {'@type': ValueCount, storedValue: '2', valueRowCount: 7}
      - {'@type': ValueCount, storedValue: '3', valueRowCount: 4}
      - {'@type': ValueCount, storedValue: '-3', valueRowCount: 1}
      - {'@type': ValueCount, storedValue: '-4', valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/cards#col-hand-description
      '@type': Claim
      statement: The starting maximum hand size total modifier.
      about: tables/cards#col-hand
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-hand]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/cards#col-hand-format
      '@type': Claim
      statement: 'Format: A + or - character precedes an integer.'
      about: tables/cards#col-hand
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-hand]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: A + or - character precedes an integer.
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-hasalternativedecklimit
    '@type': Column
    name: hasAlternativeDeckLimit
    belongsToTable: tables/cards
    sqlType: INTEGER
    position: 21
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: cards.hasAlternativeDeckLimit
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 1
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 56810}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 12}
      frequentValuesComplete: true
    claim:
    - '@id': tables/cards#col-hasalternativedecklimit-description
      '@type': Claim
      statement: If the card allows a value other than 4 copies in a deck.
      about: tables/cards#col-hasalternativedecklimit
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-hasalternativedecklimit]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-hascontentwarning
    '@type': Column
    name: hasContentWarning
    belongsToTable: tables/cards
    sqlType: INTEGER
    position: 22
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: cards.hasContentWarning
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 1
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 56793}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 29}
      frequentValuesComplete: true
    claim:
    - '@id': tables/cards#col-hascontentwarning-description
      '@type': Claim
      statement: If the card marked by Wizards of the Coast (opens new window) for having sensitive content. See this official article (opens new window) for more information.
      about: tables/cards#col-hascontentwarning
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-hascontentwarning]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-hasfoil
    '@type': Column
    name: hasFoil
    belongsToTable: tables/cards
    sqlType: INTEGER
    position: 23
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: cards.hasFoil
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 1
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 34618}
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 22204}
      frequentValuesComplete: true
    claim:
    - '@id': tables/cards#col-hasfoil-description
      '@type': Claim
      statement: If the card can be found in foil
      about: tables/cards#col-hasfoil
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-hasfoil]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-hasnonfoil
    '@type': Column
    name: hasNonFoil
    belongsToTable: tables/cards
    sqlType: INTEGER
    position: 24
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: cards.hasNonFoil
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 1
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 51413}
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 5409}
      frequentValuesComplete: true
    claim:
    - '@id': tables/cards#col-hasnonfoil-description
      '@type': Claim
      statement: If the card can be found in non-foil
      about: tables/cards#col-hasnonfoil
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-hasnonfoil]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-isalternative
    '@type': Column
    name: isAlternative
    belongsToTable: tables/cards
    sqlType: INTEGER
    position: 25
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: cards.isAlternative
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 1
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 56534}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 288}
      frequentValuesComplete: true
    claim:
    - '@id': tables/cards#col-isalternative-description
      '@type': Claim
      statement: If the card is an alternate variation to an original printing
      about: tables/cards#col-isalternative
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-isalternative]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-isfullart
    '@type': Column
    name: isFullArt
    belongsToTable: tables/cards
    sqlType: INTEGER
    position: 26
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: cards.isFullArt
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 1
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 56336}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 486}
      frequentValuesComplete: true
    claim:
    - '@id': tables/cards#col-isfullart-description
      '@type': Claim
      statement: If the card has full artwork.
      about: tables/cards#col-isfullart
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-isfullart]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-isonlineonly
    '@type': Column
    name: isOnlineOnly
    belongsToTable: tables/cards
    sqlType: INTEGER
    position: 27
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: cards.isOnlineOnly
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 1
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 52089}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 4733}
      frequentValuesComplete: true
    claim:
    - '@id': tables/cards#col-isonlineonly-description
      '@type': Claim
      statement: If the card is only available in online game variations.
      about: tables/cards#col-isonlineonly
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-isonlineonly]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-isoversized
    '@type': Column
    name: isOversized
    belongsToTable: tables/cards
    sqlType: INTEGER
    position: 28
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: cards.isOversized
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 1
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 56420}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 402}
      frequentValuesComplete: true
    claim:
    - '@id': tables/cards#col-isoversized-description
      '@type': Claim
      statement: If the card is oversized.
      about: tables/cards#col-isoversized
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-isoversized]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-ispromo
    '@type': Column
    name: isPromo
    belongsToTable: tables/cards
    sqlType: INTEGER
    position: 29
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: cards.isPromo
    evidence: [references/database-schema#cards]
    altLabel: is Promotion
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 1
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 51234}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 5588}
      frequentValuesComplete: true
    claim:
    - '@id': tables/cards#col-ispromo-description
      '@type': Claim
      statement: If the card is a promotional printing.
      about: tables/cards#col-ispromo
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-ispromo]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-isreprint
    '@type': Column
    name: isReprint
    belongsToTable: tables/cards
    sqlType: INTEGER
    position: 30
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: cards.isReprint
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 1
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 33657}
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 23165}
      frequentValuesComplete: true
    claim:
    - '@id': tables/cards#col-isreprint-description
      '@type': Claim
      statement: If the card has been reprinted.
      about: tables/cards#col-isreprint
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-isreprint]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The passage''s value description says ''0: has not 1: has not been'', which is contradictory and does not match the description ''If the card has been reprinted.'' The record reproduces this contradictory text.'}
  - '@id': tables/cards#col-isreserved
    '@type': Column
    name: isReserved
    belongsToTable: tables/cards
    sqlType: INTEGER
    position: 31
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: cards.isReserved
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 1
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 55489}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 1333}
      frequentValuesComplete: true
    claim:
    - '@id': tables/cards#col-isreserved-description
      '@type': Claim
      statement: 'If the card is on the Magic: The Gathering Reserved List (opens new window)'
      about: tables/cards#col-isreserved
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-isreserved]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The passage''s value description says ''If the card is on the Magic, it will appear in The Gathering Reserved List'', which is garbled and contradicts the description ''If the card is on the Magic: The Gathering Reserved List''. The record''s text matches the description, but the passage itself contains an error.'}
  - '@id': tables/cards#col-isstarter
    '@type': Column
    name: isStarter
    belongsToTable: tables/cards
    sqlType: INTEGER
    position: 32
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: cards.isStarter
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 1
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 40865}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 15957}
      frequentValuesComplete: true
    claim:
    - '@id': tables/cards#col-isstarter-description
      '@type': Claim
      statement: If the card is found in a starter deck such as Planeswalker/Brawl decks.
      about: tables/cards#col-isstarter
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-isstarter]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-isstoryspotlight
    '@type': Column
    name: isStorySpotlight
    belongsToTable: tables/cards
    sqlType: INTEGER
    position: 33
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: cards.isStorySpotlight
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 1
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 56718}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 104}
      frequentValuesComplete: true
    claim:
    - '@id': tables/cards#col-isstoryspotlight-description
      '@type': Claim
      statement: If the card is a Story Spotlight card.
      about: tables/cards#col-isstoryspotlight
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-isstoryspotlight]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-istextless
    '@type': Column
    name: isTextless
    belongsToTable: tables/cards
    sqlType: INTEGER
    position: 34
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: cards.isTextless
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 1
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 56707}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 115}
      frequentValuesComplete: true
    claim:
    - '@id': tables/cards#col-istextless-description
      '@type': Claim
      statement: If the card does not have a text box.
      about: tables/cards#col-istextless
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-istextless]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-istimeshifted
    '@type': Column
    name: isTimeshifted
    belongsToTable: tables/cards
    sqlType: INTEGER
    position: 35
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: cards.isTimeshifted
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 1
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 56607}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 215}
      frequentValuesComplete: true
    claim:
    - '@id': tables/cards#col-istimeshifted-description
      '@type': Claim
      statement: If the card is time shifted
      about: tables/cards#col-istimeshifted
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-istimeshifted]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-keywords
    '@type': Column
    name: keywords
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 36
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.keywords
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 36183
      distinctCount: 1157
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: Adamant
      maxValue: Wither
      frequentValue:
      - {'@type': ValueCount, storedValue: Flying, valueRowCount: 3088}
      - {'@type': ValueCount, storedValue: Enchant, valueRowCount: 2193}
      - {'@type': ValueCount, storedValue: Trample, valueRowCount: 610}
      frequentValuesComplete: false
    claim:
    - '@id': tables/cards#col-keywords-description
      '@type': Claim
      statement: A list of keywords found on the card.
      about: tables/cards#col-keywords
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-keywords]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-layout
    '@type': Column
    name: layout
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 37
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.layout
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 0
      distinctCount: 15
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: adventure
      maxValue: vanguard
      frequentValue:
      - {'@type': ValueCount, storedValue: normal, valueRowCount: 54906}
      - {'@type': ValueCount, storedValue: transform, valueRowCount: 360}
      - {'@type': ValueCount, storedValue: modal_dfc, valueRowCount: 322}
      - {'@type': ValueCount, storedValue: adventure, valueRowCount: 228}
      - {'@type': ValueCount, storedValue: split, valueRowCount: 221}
      - {'@type': ValueCount, storedValue: planar, valueRowCount: 178}
      - {'@type': ValueCount, storedValue: aftermath, valueRowCount: 146}
      - {'@type': ValueCount, storedValue: vanguard, valueRowCount: 118}
      - {'@type': ValueCount, storedValue: saga, valueRowCount: 92}
      - {'@type': ValueCount, storedValue: flip, valueRowCount: 72}
      frequentValuesComplete: false
    claim:
    - '@id': tables/cards#col-layout-description
      '@type': Claim
      statement: The type of card layout. For a token card, this will be "token"
      about: tables/cards#col-layout
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-layout]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-leadershipskills
    '@type': Column
    name: leadershipSkills
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 38
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.leadershipSkills
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 53072
      distinctCount: 5
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '{''brawl'': False, ''commander'': False, ''oathbreaker'': True}'
      maxValue: '{''brawl'': True, ''commander'': True, ''oathbreaker'': False}'
      frequentValue:
      - {'@type': ValueCount, storedValue: '{''brawl'': False, ''commander'': True, ''oathbreaker'': False}', valueRowCount: 2660}
      - {'@type': ValueCount, storedValue: '{''brawl'': False, ''commander'': False, ''oathbreaker'': True}', valueRowCount: 724}
      - {'@type': ValueCount, storedValue: '{''brawl'': True, ''commander'': True, ''oathbreaker'': False}', valueRowCount: 255}
      - {'@type': ValueCount, storedValue: '{''brawl'': True, ''commander'': False, ''oathbreaker'': True}', valueRowCount: 66}
      - {'@type': ValueCount, storedValue: '{''brawl'': False, ''commander'': True, ''oathbreaker'': True}', valueRowCount: 45}
      frequentValuesComplete: true
    claim:
    - '@id': tables/cards#col-leadershipskills-description
      '@type': Claim
      statement: A list of formats the card is legal to be a commander in
      about: tables/cards#col-leadershipskills
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-leadershipskills]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-life
    '@type': Column
    name: life
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 39
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.life
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 56704
      distinctCount: 23
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '-1'
      maxValue: '9'
      description: 'Stored as text: number stored as text; in the first 118 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
      frequentValue:
      - {'@type': ValueCount, storedValue: '-2', valueRowCount: 14}
      - {'@type': ValueCount, storedValue: '-3', valueRowCount: 14}
      - {'@type': ValueCount, storedValue: '-5', valueRowCount: 9}
      - {'@type': ValueCount, storedValue: '-4', valueRowCount: 8}
      - {'@type': ValueCount, storedValue: '3', valueRowCount: 8}
      - {'@type': ValueCount, storedValue: '4', valueRowCount: 8}
      - {'@type': ValueCount, storedValue: '2', valueRowCount: 7}
      - {'@type': ValueCount, storedValue: '5', valueRowCount: 7}
      - {'@type': ValueCount, storedValue: '0', valueRowCount: 6}
      - {'@type': ValueCount, storedValue: '1', valueRowCount: 6}
      frequentValuesComplete: false
    claim:
    - '@id': tables/cards#col-life-description
      '@type': Claim
      statement: The starting life total modifier. A plus or minus character precedes an integer.
      about: tables/cards#col-life
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-life]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-loyalty
    '@type': Column
    name: loyalty
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 40
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.loyalty
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 55992
      distinctCount: 11
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '*'
      maxValue: X
      frequentValue:
      - {'@type': ValueCount, storedValue: '5', valueRowCount: 265}
      - {'@type': ValueCount, storedValue: '4', valueRowCount: 253}
      - {'@type': ValueCount, storedValue: '3', valueRowCount: 205}
      - {'@type': ValueCount, storedValue: '6', valueRowCount: 42}
      - {'@type': ValueCount, storedValue: '7', valueRowCount: 42}
      - {'@type': ValueCount, storedValue: '2', valueRowCount: 12}
      - {'@type': ValueCount, storedValue: X, valueRowCount: 5}
      - {'@type': ValueCount, storedValue: '*', valueRowCount: 2}
      - {'@type': ValueCount, storedValue: '0', valueRowCount: 2}
      frequentValuesComplete: false
    claim:
    - '@id': tables/cards#col-loyalty-description
      '@type': Claim
      statement: The starting loyalty value of the card.
      about: tables/cards#col-loyalty
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-loyalty]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/cards#col-loyalty-missing-values
      '@type': Claim
      statement: 'Missing values (empty string): unknown. Stored: 55992 SQL NULL, 0 empty strings.'
      about: tables/cards#col-loyalty
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-loyalty]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: empty means unkown
      assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The passage says ''empty means unkown'' but the measured data shows 55992 SQL NULL and 0 empty strings, so the documentation''s claim that empty strings indicate unknown is contradicted by the actual stored values.'}
  - '@id': tables/cards#col-manacost
    '@type': Column
    name: manaCost
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 41
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.manaCost
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 7323
      distinctCount: 696
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '{0}'
      maxValue: '{X}{Y}{Z}{R}{R}'
      frequentValue:
      - {'@type': ValueCount, storedValue: '{1}{W}', valueRowCount: 1649}
      - {'@type': ValueCount, storedValue: '{1}{G}', valueRowCount: 1507}
      - {'@type': ValueCount, storedValue: '{1}{U}', valueRowCount: 1452}
      frequentValuesComplete: false
    claim:
    - '@id': tables/cards#col-manacost-description
      '@type': Claim
      statement: The mana cost of the card wrapped in brackets for each value.
      about: tables/cards#col-manacost
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-manacost]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/cards#col-manacost-format
      '@type': Claim
      statement: 'Format: wrapped in brackets for each value'
      about: tables/cards#col-manacost
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-manacost]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: The mana cost of the card wrapped in brackets for each value.
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-mcmid
    '@type': Column
    name: mcmId
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 42
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.mcmId
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 8024
      distinctCount: 47971
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '1'
      maxValue: '9999'
      description: 'Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
    claim:
    - '@id': tables/cards#col-mcmid-description
      '@type': Claim
      statement: An identifier for the card on Magic Card Market (MCM), but the documentation marks it as not useful.
      about: tables/cards#col-mcmid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-mcmid]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: NOT USEFUL
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-mcmmetaid
    '@type': Column
    name: mcmMetaId
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 43
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.mcmMetaId
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 17906
      distinctCount: 20902
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '1'
      maxValue: '9999'
      description: 'Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
    claim:
    - '@id': tables/cards#col-mcmmetaid-description
      '@type': Claim
      statement: An identifier for the card's metadata on Magic Card Market, but the documentation marks it as not useful.
      about: tables/cards#col-mcmmetaid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-mcmmetaid]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: NOT USEFUL
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-mtgarenaid
    '@type': Column
    name: mtgArenaId
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 44
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.mtgArenaId
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 50975
      distinctCount: 5654
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '13491'
      maxValue: '9135'
      description: 'Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
    claim:
    - '@id': tables/cards#col-mtgarenaid-description
      '@type': Claim
      statement: 'An identifier for the card in Magic: The Gathering Arena, but the documentation marks it as not useful.'
      about: tables/cards#col-mtgarenaid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-mtgarenaid]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: NOT USEFUL
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-mtgjsonv4id
    '@type': Column
    name: mtgjsonV4Id
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 45
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.mtgjsonV4Id
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 0
      distinctCount: 56822
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 000031ff-f095-52c5-98a1-35bdb5e18a5b
      maxValue: fffcc2f5-28c7-5ba2-bb78-a4c4d3adc9f9
    claim:
    - '@id': tables/cards#col-mtgjsonv4id-description
      '@type': Claim
      statement: A unique identifier for the card in the MTGJSON v4 dataset, but the documentation marks it as not useful.
      about: tables/cards#col-mtgjsonv4id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-mtgjsonv4id]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: NOT USEFUL
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-mtgofoilid
    '@type': Column
    name: mtgoFoilId
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 46
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.mtgoFoilId
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 32462
      distinctCount: 24242
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '10000'
      maxValue: '9998'
      description: 'Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
    claim:
    - '@id': tables/cards#col-mtgofoilid-description
      '@type': Claim
      statement: 'An identifier for the foil version of the card on Magic: The Gathering Online, but the documentation marks it as not useful.'
      about: tables/cards#col-mtgofoilid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-mtgofoilid]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: NOT USEFUL
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-mtgoid
    '@type': Column
    name: mtgoId
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 47
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.mtgoId
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 24684
      distinctCount: 31811
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '10'
      maxValue: '9999'
      description: 'Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
    claim:
    - '@id': tables/cards#col-mtgoid-description
      '@type': Claim
      statement: 'An identifier for the card on Magic: The Gathering Online, but the documentation marks it as not useful.'
      about: tables/cards#col-mtgoid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-mtgoid]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: NOT USEFUL
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-multiverseid
    '@type': Column
    name: multiverseId
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 48
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.multiverseId
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 14753
      distinctCount: 41871
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '1'
      maxValue: '999'
      description: 'Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
    claim:
    - '@id': tables/cards#col-multiverseid-description
      '@type': Claim
      statement: An identifier for the card in the Gatherer database, but the documentation marks it as not useful.
      about: tables/cards#col-multiverseid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-multiverseid]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: NOT USEFUL
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-name
    '@type': Column
    name: name
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 49
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.name
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 0
      distinctCount: 21738
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '"Ach! Hans, Run!"'
      maxValue: capital offense
      frequentValue:
      - {'@type': ValueCount, storedValue: Forest, valueRowCount: 693}
      - {'@type': ValueCount, storedValue: Swamp, valueRowCount: 659}
      - {'@type': ValueCount, storedValue: Island, valueRowCount: 649}
      frequentValuesComplete: false
    claim:
    - '@id': tables/cards#col-name-description
      '@type': Claim
      statement: The name of the card.
      about: tables/cards#col-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-number
    '@type': Column
    name: number
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 50
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.number
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 0
      distinctCount: 6621
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '*112'
      maxValue: we97
      description: 'Stored as text in 4 forms (of 56822 non-NULL rows): like `1` (50840 rows), like `179s` (3156 rows), like `A10` (1895 rows), like `1★` (392 rows). Min and Max compare these values as text, not by size.'
      frequentValue:
      - {'@type': ValueCount, storedValue: '1', valueRowCount: 365}
      - {'@type': ValueCount, storedValue: '2', valueRowCount: 351}
      - {'@type': ValueCount, storedValue: '3', valueRowCount: 342}
      frequentValuesComplete: false
      foldedDistinctCount: 6620
    claim:
    - '@id': tables/cards#col-number-description
      '@type': Claim
      statement: The number of the card
      about: tables/cards#col-number
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-number]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-originalreleasedate
    '@type': Column
    name: originalReleaseDate
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 51
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.originalReleaseDate
    evidence: [references/database-schema#cards]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 54757
      distinctCount: 383
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1993/11/1
      maxValue: 2021/3/5
      description: Stored as text in the date format YYYY/M/D; in the first 1000 non-NULL values.
    claim:
    - '@id': tables/cards#col-originalreleasedate-description
      '@type': Claim
      statement: The original release date of the card, typically for promotional cards printed outside a normal set release.
      about: tables/cards#col-originalreleasedate
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#cards, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/cards#col-originalreleasedate-format
      '@type': Claim
      statement: 'Format: ISO 8601'
      about: tables/cards#col-originalreleasedate
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-originalreleasedate]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: The original release date in ISO 8601(opens new window) format for a promotional card printed outside of a cycle window, such as Secret Lair Drop promotions.
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-originaltext
    '@type': Column
    name: originalText
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 52
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.originalText
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 15616
      distinctCount: 27607
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '"Until end of turn" and "this turn" effects don''t end.'
      maxValue: '−1: Up to two target creatures you control each get +2/+1 until end of turn.

        −2: Create two 1/1 white Human Soldier creature tokens.

        −3: You gain 5 life.

        Escape—{4}{W}{W}, Exile four other cards from your graveyard. (You may cast this card from your grave'
      frequentValue:
      - {'@type': ValueCount, storedValue: G, valueRowCount: 378}
      - {'@type': ValueCount, storedValue: R, valueRowCount: 375}
      - {'@type': ValueCount, storedValue: B, valueRowCount: 370}
      frequentValuesComplete: false
      foldedDistinctCount: 27578
    claim:
    - '@id': tables/cards#col-originaltext-description
      '@type': Claim
      statement: The rules text of the card as originally printed.
      about: tables/cards#col-originaltext
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-originaltext]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: The text on the card as originally printed.
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-originaltype
    '@type': Column
    name: originalType
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 53
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.originalType
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 14766
      distinctCount: 2992
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: (none)
      maxValue: 基本 土地 — 沼
      frequentValue:
      - {'@type': ValueCount, storedValue: Instant, valueRowCount: 4745}
      - {'@type': ValueCount, storedValue: Sorcery, valueRowCount: 4576}
      - {'@type': ValueCount, storedValue: Land, valueRowCount: 2432}
      frequentValuesComplete: false
      foldedDistinctCount: 2991
    claim:
    - '@id': tables/cards#col-originaltype-description
      '@type': Claim
      statement: The type line of the card as originally printed, including supertypes and subtypes.
      about: tables/cards#col-originaltype
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-originaltype]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: The type of the card as originally printed. Includes any supertypes and subtypes.
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-otherfaceids
    '@type': Column
    name: otherFaceIds
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 54
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.otherFaceIds
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 55455
      distinctCount: 1361
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 000a85b2-d96c-5a74-81de-5d0a3a0357b3
      maxValue: ff9c45c0-c955-50f0-bfbe-ab4164676c37
    claim:
    - '@id': tables/cards#col-otherfaceids-description
      '@type': Claim
      statement: A list of UUIDs for other faces of the same card, such as transformed or melded faces.
      about: tables/cards#col-otherfaceids
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-otherfaceids]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: A list of card UUID's to this card's counterparts, such as transformed or melded faces.
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-power
    '@type': Column
    name: power
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 55
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.power
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 30624
      distinctCount: 28
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '*'
      maxValue: ∞
      frequentValue:
      - {'@type': ValueCount, storedValue: '2', valueRowCount: 7815}
      - {'@type': ValueCount, storedValue: '1', valueRowCount: 5579}
      - {'@type': ValueCount, storedValue: '3', valueRowCount: 4414}
      - {'@type': ValueCount, storedValue: '4', valueRowCount: 2855}
      - {'@type': ValueCount, storedValue: '5', valueRowCount: 1744}
      - {'@type': ValueCount, storedValue: '0', valueRowCount: 1442}
      - {'@type': ValueCount, storedValue: '6', valueRowCount: 1083}
      - {'@type': ValueCount, storedValue: '*', valueRowCount: 429}
      - {'@type': ValueCount, storedValue: '7', valueRowCount: 384}
      - {'@type': ValueCount, storedValue: '8', valueRowCount: 190}
      frequentValuesComplete: false
    claim:
    - '@id': tables/cards#col-power-description
      '@type': Claim
      statement: The power of the card.
      about: tables/cards#col-power
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-power]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/cards#col-power-missing-values
      '@type': Claim
      statement: 'Missing values (null or empty string): unknown power. Stored: 30624 SQL NULL, 0 empty strings.'
      about: tables/cards#col-power
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-power]
      lifecycle: accepted
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: passed
      quote: null or * refers to unknown power
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-printings
    '@type': Column
    name: printings
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 56
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.printings
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 0
      distinctCount: 6231
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 10E,2ED,2XM,3ED,4BB,4ED,5ED,6ED,7ED,8ED,9ED,AKH,AKR,ALA,ANA,ANB,ARC,ARN,ATH,AVR,BBD,BFZ,BRB,BTD,C13,C14,C15,C16,C17,C18,C19,CED,CEI,CHK,CM2,CMA,CMD,CMR,CST,DD1,DD2,DDE,DDG,DDH,DDI,DDJ,DDK,DDL,DDN,DDP,DDS,DDT,DDU,DKM,DOM,DPA,DTK,E01,ELD,EVG,FBB,FRF,G17,GK1
      maxValue: ZNR
    claim:
    - '@id': tables/cards#col-printings-description
      '@type': Claim
      statement: A list of set printing codes the card was printed in, formatted in uppercase.
      about: tables/cards#col-printings
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-printings]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-promotypes
    '@type': Column
    name: promoTypes
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 57
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.promoTypes
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 50685
      distinctCount: 64
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: arenaleague
      maxValue: wizardsplaynetwork
      frequentValue:
      - {'@type': ValueCount, storedValue: mediainsert, valueRowCount: 1075}
      - {'@type': ValueCount, storedValue: 'setpromo,prerelease,datestamped', valueRowCount: 1059}
      - {'@type': ValueCount, storedValue: boosterfun, valueRowCount: 810}
      - {'@type': ValueCount, storedValue: 'prerelease,datestamped', valueRowCount: 550}
      - {'@type': ValueCount, storedValue: 'promostamped,promopack,planeswalkerstamped', valueRowCount: 511}
      - {'@type': ValueCount, storedValue: 'promostamped,setpromo,promopack,planeswalkerstamped', valueRowCount: 276}
      - {'@type': ValueCount, storedValue: 'tourney,fnm', valueRowCount: 210}
      - {'@type': ValueCount, storedValue: 'setpromo,datestamped,prerelease', valueRowCount: 181}
      - {'@type': ValueCount, storedValue: instore, valueRowCount: 172}
      - {'@type': ValueCount, storedValue: judgegift, valueRowCount: 144}
      frequentValuesComplete: false
    claim:
    - '@id': tables/cards#col-promotypes-description
      '@type': Claim
      statement: A list of promotional types for a card.
      about: tables/cards#col-promotypes
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-promotypes]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-purchaseurls
    '@type': Column
    name: purchaseUrls
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 58
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.purchaseUrls
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 6371
      distinctCount: 50451
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '{''cardKingdom'': ''https://mtgjson.com/links/000088042e46f4b8'', ''cardKingdomFoil'': ''https://mtgjson.com/links/aef77f5fc5f86cb0'', ''cardmarket'': ''https://mtgjson.com/links/7955e2b8eb46acc4'', ''tcgplayer'': ''https://mtgjson.com/links/7eb5260246f5ed39''}'
      maxValue: '{''tcgplayer'': ''https://mtgjson.com/links/fff8c4b4a52dab67''}'
    claim:
    - '@id': tables/cards#col-purchaseurls-description
      '@type': Claim
      statement: Links that navigate to websites where the card can be purchased.
      about: tables/cards#col-purchaseurls
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-purchaseurls]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-rarity
    '@type': Column
    name: rarity
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 59
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.rarity
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 0
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: common
      maxValue: uncommon
      frequentValue:
      - {'@type': ValueCount, storedValue: common, valueRowCount: 20745}
      - {'@type': ValueCount, storedValue: rare, valueRowCount: 17626}
      - {'@type': ValueCount, storedValue: uncommon, valueRowCount: 15251}
      - {'@type': ValueCount, storedValue: mythic, valueRowCount: 3200}
      frequentValuesComplete: true
    claim:
    - '@id': tables/cards#col-rarity-description
      '@type': Claim
      statement: The card printing rarity.
      about: tables/cards#col-rarity
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-rarity]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-scryfallid
    '@type': Column
    name: scryfallId
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 60
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.scryfallId
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 0
      distinctCount: 56144
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0000579f-7b35-4ed3-b44c-db2a538066fe
      maxValue: fffe7b2b-22c3-4e6a-9b1b-c6d7b29b9f86
    claim:
    - '@id': tables/cards#col-scryfallid-description
      '@type': Claim
      statement: A unique identifier for the card on Scryfall, but the documentation marks it as not useful.
      about: tables/cards#col-scryfallid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-scryfallid]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: NOT USEFUL
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-scryfallillustrationid
    '@type': Column
    name: scryfallIllustrationId
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 61
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.scryfallIllustrationId
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 2
      distinctCount: 27250
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 000098db-2a02-4926-b0af-d76d12167e2a
      maxValue: ffff24c5-05b4-48e7-88d9-534efede500f
      frequentValue:
      - {'@type': ValueCount, storedValue: c6230ffb-dd2c-4a2c-aeaf-13ba42c89472, valueRowCount: 35}
      - {'@type': ValueCount, storedValue: 78034c44-88d3-47ab-8cc5-2c211c5ded76, valueRowCount: 34}
      - {'@type': ValueCount, storedValue: 49e42a5f-3347-4aa4-a600-dad810304420, valueRowCount: 32}
      frequentValuesComplete: false
    claim:
    - '@id': tables/cards#col-scryfallillustrationid-description
      '@type': Claim
      statement: A unique identifier for the card's illustration on Scryfall, but the documentation marks it as not useful.
      about: tables/cards#col-scryfallillustrationid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-scryfallillustrationid]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: NOT USEFUL
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-scryfalloracleid
    '@type': Column
    name: scryfallOracleId
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 62
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.scryfallOracleId
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 0
      distinctCount: 21769
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0004ebd0-dfd6-4276-b4a6-de0003e94237
      maxValue: ffff90c3-63c4-4dee-a21d-6b2b113f4f80
      frequentValue:
      - {'@type': ValueCount, storedValue: b34bb2dc-c1af-4d77-b0b3-a0fb342a5fc6, valueRowCount: 693}
      - {'@type': ValueCount, storedValue: 56719f6a-1a6c-4c0a-8d21-18f7d7350b68, valueRowCount: 659}
      - {'@type': ValueCount, storedValue: b2c6aa39-2d2a-459c-a555-fb48ba993373, valueRowCount: 649}
      frequentValuesComplete: false
    claim:
    - '@id': tables/cards#col-scryfalloracleid-description
      '@type': Claim
      statement: A unique identifier for the card's oracle text on Scryfall, but the documentation marks it as not useful.
      about: tables/cards#col-scryfalloracleid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-scryfalloracleid]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: NOT USEFUL
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-setcode
    '@type': Column
    name: setCode
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 63
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.setCode
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 0
      distinctCount: 536
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 10E
      maxValue: ZNR
    claim:
    - '@id': tables/cards#col-setcode-description
      '@type': Claim
      statement: The set printing code that the card is from.
      about: tables/cards#col-setcode
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-setcode]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-side
    '@type': Column
    name: side
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 64
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.side
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 55455
      distinctCount: 5
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: a
      maxValue: e
      frequentValue:
      - {'@type': ValueCount, storedValue: a, valueRowCount: 683}
      - {'@type': ValueCount, storedValue: b, valueRowCount: 677}
      - {'@type': ValueCount, storedValue: c, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: d, valueRowCount: 2}
      - {'@type': ValueCount, storedValue: e, valueRowCount: 2}
      frequentValuesComplete: true
    claim:
    - '@id': tables/cards#col-side-description
      '@type': Claim
      statement: The identifier of the card side.
      about: tables/cards#col-side
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-side]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/cards#col-side-missing-values
      '@type': Claim
      statement: 'Missing values (null or empty string): this card doesn''t have multiple faces on the same card. Stored: 55455 SQL NULL, 0 empty strings.'
      about: tables/cards#col-side
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-side]
      lifecycle: accepted
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: passed
      quote: if this value is empty, then it means this card doesn't have multiple faces on the same card.
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-subtypes
    '@type': Column
    name: subtypes
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 65
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.subtypes
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 22228
      distinctCount: 1505
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: Abian
      maxValue: Zubera,Spirit
      frequentValue:
      - {'@type': ValueCount, storedValue: Aura, valueRowCount: 2308}
      - {'@type': ValueCount, storedValue: 'Human,Wizard', valueRowCount: 912}
      - {'@type': ValueCount, storedValue: Elemental, valueRowCount: 838}
      frequentValuesComplete: false
    claim:
    - '@id': tables/cards#col-subtypes-description
      '@type': Claim
      statement: A list of card subtypes found after em-dash.
      about: tables/cards#col-subtypes
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-subtypes]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-supertypes
    '@type': Column
    name: supertypes
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 66
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.supertypes
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 48982
      distinctCount: 8
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: Basic
      maxValue: World
      frequentValue:
      - {'@type': ValueCount, storedValue: Legendary, valueRowCount: 4286}
      - {'@type': ValueCount, storedValue: Basic, valueRowCount: 3269}
      - {'@type': ValueCount, storedValue: Snow, valueRowCount: 142}
      - {'@type': ValueCount, storedValue: World, valueRowCount: 47}
      - {'@type': ValueCount, storedValue: 'Basic,Snow', valueRowCount: 35}
      - {'@type': ValueCount, storedValue: Host, valueRowCount: 28}
      - {'@type': ValueCount, storedValue: 'Legendary,Snow', valueRowCount: 21}
      - {'@type': ValueCount, storedValue: Ongoing, valueRowCount: 12}
      frequentValuesComplete: true
    claim:
    - '@id': tables/cards#col-supertypes-description
      '@type': Claim
      statement: A list of card supertypes found before em-dash.
      about: tables/cards#col-supertypes
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-supertypes]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-tcgplayerproductid
    '@type': Column
    name: tcgplayerProductId
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 67
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.tcgplayerProductId
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 6600
      distinctCount: 49470
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '100'
      maxValue: '99958'
      description: 'Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
    claim:
    - '@id': tables/cards#col-tcgplayerproductid-description
      '@type': Claim
      statement: The product identifier for the card on TCGplayer, used for purchasing and market data.
      about: tables/cards#col-tcgplayerproductid
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#cards, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/cards#col-text
    '@type': Column
    name: text
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 68
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.text
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 955
      distinctCount: 20592
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '"Until end of turn" and "this turn" effects don''t end.'
      maxValue: '{X}{X}{R}, {T}, Sacrifice Orcish Settlers: Destroy X target lands.'
      frequentValue:
      - {'@type': ValueCount, storedValue: '({T}: Add {G}.)', valueRowCount: 700}
      - {'@type': ValueCount, storedValue: '({T}: Add {B}.)', valueRowCount: 666}
      - {'@type': ValueCount, storedValue: '({T}: Add {U}.)', valueRowCount: 656}
      frequentValuesComplete: false
    claim:
    - '@id': tables/cards#col-text-description
      '@type': Claim
      statement: The rules text of the card.
      about: tables/cards#col-text
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-text]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-toughness
    '@type': Column
    name: toughness
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 69
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.toughness
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 30624
      distinctCount: 32
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '*'
      maxValue: '?'
      frequentValue:
      - {'@type': ValueCount, storedValue: '2', valueRowCount: 6453}
      - {'@type': ValueCount, storedValue: '1', valueRowCount: 6134}
      - {'@type': ValueCount, storedValue: '3', valueRowCount: 4937}
      - {'@type': ValueCount, storedValue: '4', valueRowCount: 3688}
      - {'@type': ValueCount, storedValue: '5', valueRowCount: 2017}
      - {'@type': ValueCount, storedValue: '6', valueRowCount: 1169}
      - {'@type': ValueCount, storedValue: '0', valueRowCount: 481}
      - {'@type': ValueCount, storedValue: '7', valueRowCount: 451}
      - {'@type': ValueCount, storedValue: '*', valueRowCount: 362}
      - {'@type': ValueCount, storedValue: '8', valueRowCount: 215}
      frequentValuesComplete: false
    claim:
    - '@id': tables/cards#col-toughness-description
      '@type': Claim
      statement: The toughness of the card.
      about: tables/cards#col-toughness
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-toughness]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-type
    '@type': Column
    name: type
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 70
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.type
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 0
      distinctCount: 2022
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: Artifact
      maxValue: instant
      frequentValue:
      - {'@type': ValueCount, storedValue: Instant, valueRowCount: 6546}
      - {'@type': ValueCount, storedValue: Sorcery, valueRowCount: 6180}
      - {'@type': ValueCount, storedValue: Artifact, valueRowCount: 3046}
      frequentValuesComplete: false
      foldedDistinctCount: 2021
    claim:
    - '@id': tables/cards#col-type-description
      '@type': Claim
      statement: The type of the card as visible, including any supertypes and subtypes.
      about: tables/cards#col-type
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-type]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-types
    '@type': Column
    name: types
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 71
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.types
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 0
      distinctCount: 37
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: Artifact
      maxValue: instant
      frequentValue:
      - {'@type': ValueCount, storedValue: Creature, valueRowCount: 24229}
      - {'@type': ValueCount, storedValue: Instant, valueRowCount: 6739}
      - {'@type': ValueCount, storedValue: Land, valueRowCount: 6573}
      - {'@type': ValueCount, storedValue: Sorcery, valueRowCount: 6328}
      - {'@type': ValueCount, storedValue: Enchantment, valueRowCount: 5652}
      - {'@type': ValueCount, storedValue: Artifact, valueRowCount: 3986}
      - {'@type': ValueCount, storedValue: 'Artifact,Creature', valueRowCount: 1617}
      - {'@type': ValueCount, storedValue: Planeswalker, valueRowCount: 835}
      - {'@type': ValueCount, storedValue: 'Enchantment,Creature', valueRowCount: 256}
      - {'@type': ValueCount, storedValue: Plane, valueRowCount: 162}
      frequentValuesComplete: false
      foldedDistinctCount: 36
    claim:
    - '@id': tables/cards#col-types-description
      '@type': Claim
      statement: A list of all card types of the card, including Un‑sets and gameplay variants.
      about: tables/cards#col-types
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-types]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-uuid
    '@type': Column
    name: uuid
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 72
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: cards.uuid
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 0
      distinctCount: 56822
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 00010d56-fe38-5e35-8aed-518019aa36a5
      maxValue: fffdd333-3789-5104-a8be-37be199a2cb1
    claim:
    - '@id': tables/cards#col-uuid-description
      '@type': Claim
      statement: The universal unique identifier (v5) generated by MTGJSON. Each entry is unique.
      about: tables/cards#col-uuid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-uuid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/cards#col-variations
    '@type': Column
    name: variations
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 73
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.variations
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 48186
      distinctCount: 8256
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 000e097b-ff5f-5a34-b4fc-a1c76e899e4f
      maxValue: fffa9242-6444-567c-a45b-da2b45249232
    claim:
    - '@id': tables/cards#col-variations-description
      '@type': Claim
      statement: A list of UUIDs for other printings or variations of the same card.
      about: tables/cards#col-variations
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#cards, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/cards#col-watermark
    '@type': Column
    name: watermark
    belongsToTable: tables/cards
    sqlType: TEXT
    position: 74
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: cards.watermark
    evidence: [references/database-schema#cards]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 56822
      nullCount: 52373
      distinctCount: 161
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: abzan
      maxValue: wpn
      frequentValue:
      - {'@type': ValueCount, storedValue: mirran, valueRowCount: 349}
      - {'@type': ValueCount, storedValue: phyrexian, valueRowCount: 333}
      - {'@type': ValueCount, storedValue: golgari, valueRowCount: 188}
      frequentValuesComplete: false
    claim:
    - '@id': tables/cards#col-watermark-description
      '@type': Claim
      statement: The name of the watermark on the card.
      about: tables/cards#col-watermark
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#cards-watermark]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [id]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 56822
alternateKey:
- '@id': tables/cards#key-1
  '@type': Key
  label: Declared unique key uuid
  keyKind: alternate
  keyColumn: [tables/cards#col-uuid]
  declared: true
  evidence: [references/database-schema#cards]
claim:
- '@id': tables/cards#row-meaning
  '@type': Claim
  statement: 'Each row represents a single printing of a Magic: The Gathering card, including its game attributes, identifiers, and availability.'
  about: tables/cards
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#cards, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/cards#table-description
  '@type': Claim
  statement: The table contains detailed information about individual card printings, such as name, mana cost, type, rarity, and various identifiers. It also includes flags for special properties like foil availability, promo status, and alternative versions. The data appears to be sourced from MTGJSON and covers a wide range of sets and printings.
  about: tables/cards
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#cards, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/cards#gap-1
  '@type': KnowledgeGap
  label: Unit of converted mana cost
  description: What unit does `cards.convertedManaCost` use?
  scope: scopes/snapshot-v1
  about: [tables/cards#col-convertedmanacost]
- '@id': tables/cards#gap-2
  '@type': KnowledgeGap
  label: Unit of face converted mana cost
  description: What unit does `cards.faceConvertedManaCost` use?
  scope: scopes/snapshot-v1
  about: [tables/cards#col-faceconvertedmanacost]
- '@id': tables/cards#gap-3
  '@type': KnowledgeGap
  label: Meaning of colorIndicator codes
  description: What do the single-letter values in `cards.colorIndicator` (R, G, U, B, W) stand for?
  scope: scopes/snapshot-v1
  about: [tables/cards#col-colorindicator]
- '@id': tables/cards#gap-4
  '@type': KnowledgeGap
  label: Meaning of duelDeck codes
  description: What do the values 'a' and 'b' in `cards.duelDeck` represent?
  scope: scopes/snapshot-v1
  about: [tables/cards#col-dueldeck]
- '@id': tables/cards#gap-5
  '@type': KnowledgeGap
  label: Meaning of hand values
  description: What does the integer in `cards.hand` represent exactly (e.g., the modifier itself or a scaled value)?
  scope: scopes/snapshot-v1
  about: [tables/cards#col-hand]
- '@id': tables/cards#gap-6
  '@type': KnowledgeGap
  label: Meaning of isReserved values
  description: What do the integer values 0 and 1 in `cards.isReserved` mean?
  scope: scopes/snapshot-v1
  about: [tables/cards#col-isreserved]
- '@id': tables/cards#gap-7
  '@type': KnowledgeGap
  label: Meaning of isTimeshifted values
  description: What do the integer values 0 and 1 in `cards.isTimeshifted` mean?
  scope: scopes/snapshot-v1
  about: [tables/cards#col-istimeshifted]
- '@id': tables/cards#gap-8
  '@type': KnowledgeGap
  label: Meaning of loyalty values
  description: What does the text value in `cards.loyalty` represent (e.g., the starting loyalty number or a code)?
  scope: scopes/snapshot-v1
  about: [tables/cards#col-loyalty]
- '@id': tables/cards#gap-9
  '@type': KnowledgeGap
  label: Meaning of side codes
  description: What do the values 'a', 'b', 'c', 'd', 'e' in `cards.side` represent?
  scope: scopes/snapshot-v1
  about: [tables/cards#col-side]
- '@id': tables/cards#gap-10
  '@type': KnowledgeGap
  label: Meaning of tcgplayerProductId
  description: What does the value in `cards.tcgplayerProductId` represent?
  scope: scopes/snapshot-v1
  about: [tables/cards#col-tcgplayerproductid]
- '@id': tables/cards#gap-11
  '@type': KnowledgeGap
  label: Meaning of variations
  description: What does the comma-separated list in `cards.variations` represent?
  scope: scopes/snapshot-v1
  about: [tables/cards#col-variations]
---

# Table `cards`

- **row meaning** (candidate, hypothesized, model-proposal): Each row represents a single printing of a Magic: The Gathering card, including its game attributes, identifiers, and availability.
- **table description** (candidate, hypothesized, model-proposal): The table contains detailed information about individual card printings, such as name, mana cost, type, rarity, and various identifiers. It also includes flags for special properties like foil availability, promo status, and alternative versions. The data appears to be sourced from MTGJSON and covers a wide range of sets and printings.

Each row is one [card](../concepts/card.md) (candidate): A single printing of a Magic: The Gathering card, identified by its uuid, with translations, legalities, and rulings in other tables referring to it. Named by `name`.

Rows: 56822.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | INTEGER | PK | 0 | 56822 | 1 | 56832 |  | A unique integer identifier for each card row, used as the primary key. (candidate, documented, model-extraction, data check not-possible) Quote: “unique id number identifying the cards” |
| `artist` | TEXT |  | 3 | 991 | Aaron Boyd | 羽山晃平 | 3 most frequent of 991 values, 4% of the non-NULL rows: `John Avon` (1128), `Kev Walker` (997), `Dan Frazier` (682) | The name of the artist that illustrated the card art. (accepted, documented, verbatim) |
| `asciiName` | TEXT |  | 56755 | 26 | Bosium Strip | The Ultimate Nightmare of Wizards of the… |  | The ASCII(opens new window) (Basic/128) code formatted card name with no special unicode characters. (accepted, documented, verbatim) |
| `availability` | TEXT |  | 1 | 9 | arena | shandalar | all 9 values: `mtgo,paper` (25459), `paper` (21531), `arena,mtgo,paper` (4609), `mtgo` (3697), `arena` (999), `arena,paper` (490), `arena,mtgo` (14), `shandalar` (12), `dreamcast` (10) | A list of the card's available printing types. (accepted, documented, verbatim) <br> documented codes: `arena`; `dreamcast`; `mtgo`; `paper`; `shandalar` ([codes with quotes](../values/cards-col-availability.md)) |
| `borderColor` | TEXT |  | 0 | 5 | black | white | all 5 values: `black` (49729), `white` (5017), `gold` (1244), `silver` (591), `borderless` (241) | The color of the card border. (accepted, documented, verbatim) <br> documented codes: `black`; `borderless`; `gold`; `silver`; `white` ([codes with quotes](../values/cards-col-bordercolor.md)) |
| `cardKingdomFoilId` | TEXT |  | 27910 | 28912 | 110299 (as text) | 73290 (as text) |  | The identifier for the foil version of the card on Card Kingdom, useful when paired with the non-foil identifier. (candidate, documented, model-extraction, data check not-possible) Quote: “cardKingdomFoilId, when paired with cardKingdomId that is not Null, is incredibly powerful.” |
| `cardKingdomId` | TEXT |  | 13622 | 43200 | 10000 (as text) | 72285 (as text) |  | The identifier for the card on Card Kingdom, likely for the non-foil version. (candidate, hypothesized, model-proposal) |
| `colorIdentity` | TEXT |  | 6224 | 31 | B | W | 10 most frequent of 31 values, 91% of the non-NULL rows: `G` (8802), `B` (8565), `R` (8485), `U` (8375), `W` (8327), `G,W` (784), `G,R` (752), `B,R` (733), `B,U` (724), `U,W` (722) | A list of all the colors found in manaCost, colorIndicator, and text (accepted, documented, verbatim) |
| `colorIndicator` | TEXT |  | 56655 | 9 | B | W | all 9 values: `R` (41), `G` (36), `U` (34), `B` (29), `W` (14), `G,R` (7), `B,R,U` (3), `B,G` (2), `G,R,W` (1) | A list of all the colors in the color indicator (The symbol prefixed to a card's types). (accepted, documented, verbatim) |
| `colors` | TEXT |  | 12540 | 39 | B | W,U | 10 most frequent of 39 values, 93% of the non-NULL rows: `G` (8066), `B` (7807), `R` (7793), `W` (7681), `U` (7630), `G,W` (505), `G,R` (492), `U,W` (471), `B,R` (468), `B,U` (458) | A list of all the colors in manaCost and colorIndicator. (accepted, documented, verbatim) |
| `convertedManaCost` | REAL |  | 0 | 19 | 0.0 | 1000000.0 | 10 most frequent of 19 values, 99% of the non-NULL rows: `3.0` (11776), `2.0` (10760), `4.0` (9174), `0.0` (7327), `1.0` (6223), `5.0` (5674), `6.0` (3431), `7.0` (1515), `8.0` (555), `9.0` (203) | The converted mana cost of the card. Use the manaValue property. (accepted, documented, verbatim) <br> Scale: if value is higher, it means that this card cost more converted mana (candidate, documented, model-extraction, data check not-possible) Quote: “if value is higher, it means that this card cost more converted mana” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The converted mana cost is a quantity of mana that can be summed over cards, though the maximum value 1000000.0 appears to be a placeholder or special value. (candidate, hypothesized, model-proposal, data check not-possible) |
| `duelDeck` | TEXT |  | 55228 | 2 | a | b | all 2 values: `a` (804), `b` (790) | The indicator for which duel deck the card is in. (accepted, documented, verbatim) |
| `edhrecRank` | INTEGER |  | 4761 | 20660 | 1 | 20900 |  | The card rank on EDHRec (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The EDHRec rank is a rank or position, so summing it is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `faceConvertedManaCost` | REAL |  | 55867 | 8 | 0.0 | 7.0 | all 8 values: `2.0` (239), `3.0` (189), `0.0` (182), `4.0` (132), `1.0` (110), `5.0` (50), `6.0` (31), `7.0` (22) | The converted mana cost or mana value for the face for either half or part of the card. (accepted, documented, verbatim) <br> Scale: if value is higher, it means that this card cost more converted mana for the face (candidate, documented, model-extraction, data check not-possible) Quote: “if value is higher, it means that this card cost more converted mana for the face” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The face converted mana cost is a quantity of mana that can be summed over cards, though it is mostly null and only applies to certain card faces. (candidate, hypothesized, model-proposal, data check not-possible) |
| `faceName` | TEXT |  | 55455 | 607 | Aberrant Researcher | Zof Consumption | 3 most frequent of 607 values, 2% of the non-NULL rows: `Fire` (12), `Ice` (11), `Nezumi Graverobber` (9) | The name on the face of the card. (accepted, documented, verbatim) |
| `flavorName` | TEXT |  | 56801 | 21 | Anguirus, Armored Killer | Spacegodzilla, Void Invader |  | The promotional card name printed above the true card name on special cards that has no game function. (accepted, documented, verbatim) |
| `flavorText` | TEXT |  | 26020 | 17295 | " . . . And the third little boar built… | 天使は過去の自分を夢のように思い出していた。自分の歌が牧草地を支えたこと。自分の… | the most frequent of 17295 values, under 1% of the non-NULL rows: `All seeds share a common bond, calling to each other across infinity.` (20) | The italicized text found below the rules text that has no game function. (accepted, documented, verbatim) <br> names concept [card flavor text](../concepts/card-flavor-text.md): The card's flavor text in its original language (candidate) |
| `frameEffects` | TEXT |  | 53864 | 36 | colorshifted | tombstone | 10 most frequent of 36 values, 84% of the non-NULL rows: `legendary` (1102), `extendedart` (383), `nyxtouched` (193), `sunmoondfc` (188), `showcase` (154), `devoid` (134), `tombstone` (111), `compasslanddfc` (90), `legendary,etched` (68), `legendary,extendedart` (64) | The visual frame effects. (accepted, documented, verbatim) <br> documented codes: `colorshifted`; `companion`; `compasslanddfc`; `devoid`; `draft`; `etched`; `extendedart`; `fullart`; `inverted`; `legendary`; `lesson` (candidate); `miracle`; … 9 more ([all 21 codes](../values/cards-col-frameeffects.md)) |
| `frameVersion` | TEXT |  | 0 | 5 | 1993 (as text) | future (as text) | all 5 values: `2015` (25500), `2003` (16462), `1997` (9257), `1993` (5510), `future` (93) | The version of the card frame style. (accepted, documented, verbatim) <br> documented codes: `1993`; `1997`; `2003`; `2015`; `future` ([codes with quotes](../values/cards-col-frameversion.md)) |
| `hand` | TEXT |  | 56704 | 8 | -1 (as text) | 3 (as text) | all 8 values: `0` (45), `1` (29), `-1` (23), `-2` (8), `2` (7), `3` (4), `-3` (1), `-4` (1) | The starting maximum hand size total modifier. (accepted, documented, verbatim) <br> Format: A + or - character precedes an integer. (candidate, documented, model-extraction, data check not-possible) Quote: “A + or - character precedes an integer.” |
| `hasAlternativeDeckLimit` | INTEGER |  | 0 | 2 | 0 | 1 | all 2 values: `0` (56810), `1` (12) | If the card allows a value other than 4 copies in a deck. (accepted, documented, verbatim) <br> documented codes: `0` = disallow; `1` = allow ([codes with quotes](../values/cards-col-hasalternativedecklimit.md)) |
| `hasContentWarning` | INTEGER |  | 0 | 2 | 0 | 1 | all 2 values: `0` (56793), `1` (29) | If the card marked by Wizards of the Coast (opens new window) for having sensitive content. See this official article (opens new window) for more information. (accepted, documented, verbatim) <br> documented codes: `0` = doesn't have; `1` = has sensitve content or Wizards of the Coast ([codes with quotes](../values/cards-col-hascontentwarning.md)) |
| `hasFoil` | INTEGER |  | 0 | 2 | 0 | 1 | all 2 values: `1` (34618), `0` (22204) | If the card can be found in foil (accepted, documented, verbatim) <br> documented codes: `0` = cannot be found; `1` = can be found ([codes with quotes](../values/cards-col-hasfoil.md)) |
| `hasNonFoil` | INTEGER |  | 0 | 2 | 0 | 1 | all 2 values: `1` (51413), `0` (5409) | If the card can be found in non-foil (accepted, documented, verbatim) <br> documented codes: `0` = cannot be found; `1` = can be found ([codes with quotes](../values/cards-col-hasnonfoil.md)) |
| `isAlternative` | INTEGER |  | 0 | 2 | 0 | 1 | all 2 values: `0` (56534), `1` (288) | If the card is an alternate variation to an original printing (accepted, documented, verbatim) <br> documented codes: `0` = is not; `1` = is ([codes with quotes](../values/cards-col-isalternative.md)) |
| `isFullArt` | INTEGER |  | 0 | 2 | 0 | 1 | all 2 values: `0` (56336), `1` (486) | If the card has full artwork. (accepted, documented, verbatim) <br> documented codes: `0` = doesn't have; `1` = has full artwork ([codes with quotes](../values/cards-col-isfullart.md)) |
| `isOnlineOnly` | INTEGER |  | 0 | 2 | 0 | 1 | all 2 values: `0` (52089), `1` (4733) | If the card is only available in online game variations. (accepted, documented, verbatim) <br> documented codes: `0` = is not; `1` = is ([codes with quotes](../values/cards-col-isonlineonly.md)) |
| `isOversized` | INTEGER |  | 0 | 2 | 0 | 1 | all 2 values: `0` (56420), `1` (402) | If the card is oversized. (accepted, documented, verbatim) <br> documented codes: `0` = is not; `1` = is ([codes with quotes](../values/cards-col-isoversized.md)) |
| `isPromo` | INTEGER |  | 0 | 2 | 0 | 1 | all 2 values: `0` (51234), `1` (5588) | If the card is a promotional printing. (accepted, documented, verbatim) <br> documented codes: `0` = is not; `1` = is ([codes with quotes](../values/cards-col-ispromo.md)) |
| `isReprint` | INTEGER |  | 0 | 2 | 0 | 1 | all 2 values: `1` (33657), `0` (23165) | If the card has been reprinted. (accepted, documented, verbatim) Note: Critic: The passage's value description says '0: has not 1: has not been', which is contradictory and does not match the description 'If the card has been reprinted.' The record reproduces this contradictory text. <br> documented codes: `0` = has not; `1` = has not been ([codes with quotes](../values/cards-col-isreprint.md)) |
| `isReserved` | INTEGER |  | 0 | 2 | 0 | 1 | all 2 values: `0` (55489), `1` (1333) | If the card is on the Magic: The Gathering Reserved List (opens new window) (accepted, documented, verbatim) Note: Critic: The passage's value description says 'If the card is on the Magic, it will appear in The Gathering Reserved List', which is garbled and contradicts the description 'If the card is on the Magic: The Gathering Reserved List'. The record's text matches the description, but the passage itself contains an error. |
| `isStarter` | INTEGER |  | 0 | 2 | 0 | 1 | all 2 values: `0` (40865), `1` (15957) | If the card is found in a starter deck such as Planeswalker/Brawl decks. (accepted, documented, verbatim) <br> documented codes: `0` = is not; `1` = is ([codes with quotes](../values/cards-col-isstarter.md)) |
| `isStorySpotlight` | INTEGER |  | 0 | 2 | 0 | 1 | all 2 values: `0` (56718), `1` (104) | If the card is a Story Spotlight card. (accepted, documented, verbatim) <br> documented codes: `0` = is not; `1` = is ([codes with quotes](../values/cards-col-isstoryspotlight.md)) |
| `isTextless` | INTEGER |  | 0 | 2 | 0 | 1 | all 2 values: `0` (56707), `1` (115) | If the card does not have a text box. (accepted, documented, verbatim) <br> documented codes: `0` = has a text box; `1` = doesn't have a text box ([codes with quotes](../values/cards-col-istextless.md)) |
| `isTimeshifted` | INTEGER |  | 0 | 2 | 0 | 1 | all 2 values: `0` (56607), `1` (215) | If the card is time shifted (accepted, documented, verbatim) |
| `keywords` | TEXT |  | 36183 | 1157 | Adamant | Wither | 3 most frequent of 1157 values, 28% of the non-NULL rows: `Flying` (3088), `Enchant` (2193), `Trample` (610) | A list of keywords found on the card. (accepted, documented, verbatim) |
| `layout` | TEXT |  | 0 | 15 | adventure | vanguard | 10 most frequent of 15 values, 99% of the non-NULL rows: `normal` (54906), `transform` (360), `modal_dfc` (322), `adventure` (228), `split` (221), `planar` (178), `aftermath` (146), `vanguard` (118), `saga` (92), `flip` (72) | The type of card layout. For a token card, this will be "token" (accepted, documented, verbatim) |
| `leadershipSkills` | TEXT |  | 53072 | 5 | {'brawl': False, 'commander': False, 'oa… | {'brawl': True, 'commander': True, 'oath… | all 5 values: `{'brawl': False, 'commander': True, 'oathbreaker': False}` (2660), `{'brawl': False, 'commander': False, 'oathbreaker': True}` (724), `{'brawl': True, 'commander': True, 'oathbreaker': False}` (255), `{'brawl': True, 'commander': False, 'oathbreaker': True}` (66), `{'brawl': False, 'commander': True, 'oathbreaker': True}` (45) | A list of formats the card is legal to be a commander in (accepted, documented, verbatim) |
| `life` | TEXT |  | 56704 | 23 | -1 (as text) | 9 (as text) | 10 most frequent of 23 values, 73% of the non-NULL rows: `-2` (14), `-3` (14), `-5` (9), `-4` (8), `3` (8), `4` (8), `2` (7), `5` (7), `0` (6), `1` (6) | The starting life total modifier. A plus or minus character precedes an integer. (accepted, documented, verbatim) |
| `loyalty` | TEXT |  | 55992 | 11 | * | X | 9 most frequent of 11 values, 99% of the non-NULL rows: `5` (265), `4` (253), `3` (205), `6` (42), `7` (42), `2` (12), `X` (5), `*` (2), `0` (2) | The starting loyalty value of the card. (accepted, documented, verbatim) <br> missing-values: Missing values (empty string): unknown. Stored: 55992 SQL NULL, 0 empty strings. (candidate, documented, model-extraction, data check not-possible) Quote: “empty means unkown” Note: Critic: The passage says 'empty means unkown' but the measured data shows 55992 SQL NULL and 0 empty strings, so the documentation's claim that empty strings indicate unknown is contradicted by the actual stored values. |
| `manaCost` | TEXT |  | 7323 | 696 | {0} | {X}{Y}{Z}{R}{R} | 3 most frequent of 696 values, 9% of the non-NULL rows: `{1}{W}` (1649), `{1}{G}` (1507), `{1}{U}` (1452) | The mana cost of the card wrapped in brackets for each value. (accepted, documented, verbatim) <br> Format: wrapped in brackets for each value (candidate, documented, model-extraction, data check not-possible) Quote: “The mana cost of the card wrapped in brackets for each value.” |
| `mcmId` | TEXT |  | 8024 | 47971 | 1 (as text) | 9999 (as text) |  | An identifier for the card on Magic Card Market (MCM), but the documentation marks it as not useful. (candidate, documented, model-extraction, data check not-possible) Quote: “NOT USEFUL” |
| `mcmMetaId` | TEXT |  | 17906 | 20902 | 1 (as text) | 9999 (as text) |  | An identifier for the card's metadata on Magic Card Market, but the documentation marks it as not useful. (candidate, documented, model-extraction, data check not-possible) Quote: “NOT USEFUL” |
| `mtgArenaId` | TEXT |  | 50975 | 5654 | 13491 (as text) | 9135 (as text) |  | An identifier for the card in Magic: The Gathering Arena, but the documentation marks it as not useful. (candidate, documented, model-extraction, data check not-possible) Quote: “NOT USEFUL” |
| `mtgjsonV4Id` | TEXT |  | 0 | 56822 | 000031ff-f095-52c5-98a1-35bdb5e18a5b | fffcc2f5-28c7-5ba2-bb78-a4c4d3adc9f9 |  | A unique identifier for the card in the MTGJSON v4 dataset, but the documentation marks it as not useful. (candidate, documented, model-extraction, data check not-possible) Quote: “NOT USEFUL” |
| `mtgoFoilId` | TEXT |  | 32462 | 24242 | 10000 (as text) | 9998 (as text) |  | An identifier for the foil version of the card on Magic: The Gathering Online, but the documentation marks it as not useful. (candidate, documented, model-extraction, data check not-possible) Quote: “NOT USEFUL” |
| `mtgoId` | TEXT |  | 24684 | 31811 | 10 (as text) | 9999 (as text) |  | An identifier for the card on Magic: The Gathering Online, but the documentation marks it as not useful. (candidate, documented, model-extraction, data check not-possible) Quote: “NOT USEFUL” |
| `multiverseId` | TEXT |  | 14753 | 41871 | 1 (as text) | 999 (as text) |  | An identifier for the card in the Gatherer database, but the documentation marks it as not useful. (candidate, documented, model-extraction, data check not-possible) Quote: “NOT USEFUL” |
| `name` | TEXT |  | 0 | 21738 | "Ach! Hans, Run!" | capital offense | 3 most frequent of 21738 values, 3% of the non-NULL rows: `Forest` (693), `Swamp` (659), `Island` (649) | The name of the card. (accepted, documented, verbatim) <br> names concept [card](../concepts/card.md): The card's name (candidate) <br> names concept [card name](../concepts/card-name.md): The card's name in its original language (candidate) |
| `number` | TEXT |  | 0 | 6621 | *112 (as text) | we97 (as text) | 3 most frequent of 6621 values, 1% of the non-NULL rows: `1` (365), `2` (351), `3` (342) | The number of the card (accepted, documented, verbatim) |
| `originalReleaseDate` | TEXT |  | 54757 | 383 | 1993/11/1 | 2021/3/5 |  | The original release date of the card, typically for promotional cards printed outside a normal set release. (candidate, hypothesized, model-proposal) <br> Format: ISO 8601 (candidate, documented, model-extraction, data check not-possible) Quote: “The original release date in ISO 8601(opens new window) format for a promotional card printed outside of a cycle window, such as Secret Lair Drop promotions.” |
| `originalText` | TEXT |  | 15616 | 27607 | "Until end of turn" and "this turn" effe… | −1: Up to two target creatures you contr… | 3 most frequent of 27607 values, 2% of the non-NULL rows: `G` (378), `R` (375), `B` (370) | The rules text of the card as originally printed. (candidate, documented, model-extraction, data check not-possible) Quote: “The text on the card as originally printed.” |
| `originalType` | TEXT |  | 14766 | 2992 | (none) | 基本 土地 — 沼 | 3 most frequent of 2992 values, 27% of the non-NULL rows: `Instant` (4745), `Sorcery` (4576), `Land` (2432) | The type line of the card as originally printed, including supertypes and subtypes. (candidate, documented, model-extraction, data check not-possible) Quote: “The type of the card as originally printed. Includes any supertypes and subtypes.” |
| `otherFaceIds` | TEXT |  | 55455 | 1361 | 000a85b2-d96c-5a74-81de-5d0a3a0357b3 | ff9c45c0-c955-50f0-bfbe-ab4164676c37 |  | A list of UUIDs for other faces of the same card, such as transformed or melded faces. (candidate, documented, model-extraction, data check not-possible) Quote: “A list of card UUID's to this card's counterparts, such as transformed or melded faces.” |
| `power` | TEXT |  | 30624 | 28 | * | ∞ | 10 most frequent of 28 values, 98% of the non-NULL rows: `2` (7815), `1` (5579), `3` (4414), `4` (2855), `5` (1744), `0` (1442), `6` (1083), `*` (429), `7` (384), `8` (190) | The power of the card. (accepted, documented, verbatim) <br> missing-values: Missing values (null or empty string): unknown power. Stored: 30624 SQL NULL, 0 empty strings. (accepted, documented, model-extraction, data check passed) Quote: “null or * refers to unknown power” <br> documented codes: `∞` = infinite power; `*` = unknown power ([codes with quotes](../values/cards-col-power.md)) |
| `printings` | TEXT |  | 0 | 6231 | 10E,2ED,2XM,3ED,4BB,4ED,5ED,6ED,7ED,8ED,… | ZNR |  | A list of set printing codes the card was printed in, formatted in uppercase. (accepted, documented, verbatim) |
| `promoTypes` | TEXT |  | 50685 | 64 | arenaleague | wizardsplaynetwork | 10 most frequent of 64 values, 81% of the non-NULL rows: `mediainsert` (1075), `setpromo,prerelease,datestamped` (1059), `boosterfun` (810), `prerelease,datestamped` (550), `promostamped,promopack,planeswalkerstamped` (511), `promostamped,setpromo,promopack,planeswalkerstamped` (276), `tourney,fnm` (210), `setpromo,datestamped,prerelease` (181), `instore` (172), `judgegift` (144) | A list of promotional types for a card. (accepted, documented, verbatim) <br> documented codes: `arenaleague`; `boosterfun`; `boxtopper`; `brawldeck`; `bundle`; `buyabox`; `convention`; `datestamped`; `draculaseries` (candidate); `draftweekend`; `duels`; `event`; … 28 more ([all 40 codes](../values/cards-col-promotypes.md)) |
| `purchaseUrls` | TEXT |  | 6371 | 50451 | {'cardKingdom': 'https://mtgjson.com/lin… | {'tcgplayer': 'https://mtgjson.com/links… |  | Links that navigate to websites where the card can be purchased. (accepted, documented, verbatim) |
| `rarity` | TEXT |  | 0 | 4 | common | uncommon | all 4 values: `common` (20745), `rare` (17626), `uncommon` (15251), `mythic` (3200) | The card printing rarity. (accepted, documented, verbatim) |
| `scryfallId` | TEXT |  | 0 | 56144 | 0000579f-7b35-4ed3-b44c-db2a538066fe | fffe7b2b-22c3-4e6a-9b1b-c6d7b29b9f86 |  | A unique identifier for the card on Scryfall, but the documentation marks it as not useful. (candidate, documented, model-extraction, data check not-possible) Quote: “NOT USEFUL” |
| `scryfallIllustrationId` | TEXT |  | 2 | 27250 | 000098db-2a02-4926-b0af-d76d12167e2a | ffff24c5-05b4-48e7-88d9-534efede500f | 3 most frequent of 27250 values, under 1% of the non-NULL rows: `c6230ffb-dd2c-4a2c-aeaf-13ba42c89472` (35), `78034c44-88d3-47ab-8cc5-2c211c5ded76` (34), `49e42a5f-3347-4aa4-a600-dad810304420` (32) | A unique identifier for the card's illustration on Scryfall, but the documentation marks it as not useful. (candidate, documented, model-extraction, data check not-possible) Quote: “NOT USEFUL” |
| `scryfallOracleId` | TEXT |  | 0 | 21769 | 0004ebd0-dfd6-4276-b4a6-de0003e94237 | ffff90c3-63c4-4dee-a21d-6b2b113f4f80 | 3 most frequent of 21769 values, 3% of the non-NULL rows: `b34bb2dc-c1af-4d77-b0b3-a0fb342a5fc6` (693), `56719f6a-1a6c-4c0a-8d21-18f7d7350b68` (659), `b2c6aa39-2d2a-459c-a555-fb48ba993373` (649) | A unique identifier for the card's oracle text on Scryfall, but the documentation marks it as not useful. (candidate, documented, model-extraction, data check not-possible) Quote: “NOT USEFUL” |
| `setCode` | TEXT | ref | 0 | 536 | 10E | ZNR |  | The set printing code that the card is from. (accepted, documented, verbatim) <br> refers to concept [card set](../concepts/card-set.md): The set in which this card printing appears (candidate); a card set is named by `sets.name` |
| `side` | TEXT |  | 55455 | 5 | a | e | all 5 values: `a` (683), `b` (677), `c` (3), `d` (2), `e` (2) | The identifier of the card side. (accepted, documented, verbatim) <br> missing-values: Missing values (null or empty string): this card doesn't have multiple faces on the same card. Stored: 55455 SQL NULL, 0 empty strings. (accepted, documented, model-extraction, data check passed) Quote: “if this value is empty, then it means this card doesn't have multiple faces on the same card.” |
| `subtypes` | TEXT |  | 22228 | 1505 | Abian | Zubera,Spirit | 3 most frequent of 1505 values, 11% of the non-NULL rows: `Aura` (2308), `Human,Wizard` (912), `Elemental` (838) | A list of card subtypes found after em-dash. (accepted, documented, verbatim) |
| `supertypes` | TEXT |  | 48982 | 8 | Basic | World | all 8 values: `Legendary` (4286), `Basic` (3269), `Snow` (142), `World` (47), `Basic,Snow` (35), `Host` (28), `Legendary,Snow` (21), `Ongoing` (12) | A list of card supertypes found before em-dash. (accepted, documented, verbatim) |
| `tcgplayerProductId` | TEXT |  | 6600 | 49470 | 100 (as text) | 99958 (as text) |  | The product identifier for the card on TCGplayer, used for purchasing and market data. (candidate, hypothesized, model-proposal) |
| `text` | TEXT |  | 955 | 20592 | "Until end of turn" and "this turn" effe… | {X}{X}{R}, {T}, Sacrifice Orcish Settler… | 3 most frequent of 20592 values, 3% of the non-NULL rows: `({T}: Add {G}.)` (700), `({T}: Add {B}.)` (666), `({T}: Add {U}.)` (656) | The rules text of the card. (accepted, documented, verbatim) <br> names concept [card rules text](../concepts/card-rules-text.md): The card's rules text in its original language (candidate) |
| `toughness` | TEXT |  | 30624 | 32 | * | ? | 10 most frequent of 32 values, 98% of the non-NULL rows: `2` (6453), `1` (6134), `3` (4937), `4` (3688), `5` (2017), `6` (1169), `0` (481), `7` (451), `*` (362), `8` (215) | The toughness of the card. (accepted, documented, verbatim) |
| `type` | TEXT |  | 0 | 2022 | Artifact | instant | 3 most frequent of 2022 values, 27% of the non-NULL rows: `Instant` (6546), `Sorcery` (6180), `Artifact` (3046) | The type of the card as visible, including any supertypes and subtypes. (accepted, documented, verbatim) <br> documented codes: `Artifact`; `Card` (candidate); `Conspiracy`; `Creature`; `Dragon` (candidate); `Dungeon` (candidate); `Eaturecray` (candidate); `Elemental` (candidate); `Elite` (candidate); `Emblem` (candidate); `Enchantment`; `Ever` (candidate) (meaning disputed, see the values page); … 21 more ([all 33 codes](../values/cards-col-type.md)) <br> names concept [card type](../concepts/card-type.md): The card's type line in its original language (candidate) |
| `types` | TEXT |  | 0 | 37 | Artifact | instant | 10 most frequent of 37 values, 99% of the non-NULL rows: `Creature` (24229), `Instant` (6739), `Land` (6573), `Sorcery` (6328), `Enchantment` (5652), `Artifact` (3986), `Artifact,Creature` (1617), `Planeswalker` (835), `Enchantment,Creature` (256), `Plane` (162) | A list of all card types of the card, including Un‑sets and gameplay variants. (accepted, documented, verbatim) |
| `uuid` | TEXT |  | 0 | 56822 | 00010d56-fe38-5e35-8aed-518019aa36a5 | fffdd333-3789-5104-a8be-37be199a2cb1 |  | The universal unique identifier (v5) generated by MTGJSON. Each entry is unique. (accepted, documented, verbatim) |
| `variations` | TEXT |  | 48186 | 8256 | 000e097b-ff5f-5a34-b4fc-a1c76e899e4f | fffa9242-6444-567c-a45b-da2b45249232 |  | A list of UUIDs for other printings or variations of the same card. (candidate, hypothesized, model-proposal) |
| `watermark` | TEXT |  | 52373 | 161 | abzan | wpn | 3 most frequent of 161 values, 19% of the non-NULL rows: `mirran` (349), `phyrexian` (333), `golgari` (188) | The name of the watermark on the card. (accepted, documented, verbatim) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `cardKingdomFoilId`: Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`). `cardKingdomId`: Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`). `frameVersion`: Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`). `hand`: Stored as text: number stored as text; in the first 118 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`). `life`: Stored as text: number stored as text; in the first 118 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`). `mcmId`: Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`). `mcmMetaId`: Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`). `mtgArenaId`: Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`). `mtgoFoilId`: Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`). `mtgoId`: Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`). `multiverseId`: Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`). `number`: Stored as text in 4 forms (of 56822 non-NULL rows): like `1` (50840 rows), like `179s` (3156 rows), like `A10` (1895 rows), like `1★` (392 rows). Min and Max compare these values as text, not by size. `originalReleaseDate`: Stored as text in the date format YYYY/M/D; in the first 1000 non-NULL values. `tcgplayerProductId`: Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).

Documented alternative names: `id`: unique id number identifying the cards; `edhrecRank`: rec Rank in edh; `isPromo`: is Promotion

Declared unique keys: uuid

Values that differ only in case or surrounding spaces: `flavorText` has 17295 distinct values, 17065 when case and surrounding spaces are ignored; `number` has 6621 distinct values, 6620 when case and surrounding spaces are ignored; `originalText` has 27607 distinct values, 27578 when case and surrounding spaces are ignored; `originalType` has 2992 distinct values, 2991 when case and surrounding spaces are ignored; `type` has 2022 distinct values, 2021 when case and surrounding spaces are ignored; `types` has 37 distinct values, 36 when case and surrounding spaces are ignored. SQL compares the stored strings, so a filter or GROUP BY treats them as different values; that they mean the same is not documented.

## Relationships

- [cards.setCode → sets.code](../mappings/cards-setcode-to-sets.md) (candidate, data-proposal): *set* (inverse *cards*), the `sets` row is the The set in which this card printing appears ([card set](../concepts/card-set.md))
- [foreign_data.uuid → cards.uuid](../mappings/foreign-data-uuid-to-cards.md) (accepted, declared): *card* (inverse *foreign translations*), the `cards` row is the The card that this foreign-language version translates ([card](../concepts/card.md))
- [legalities.uuid → cards.uuid](../mappings/legalities-uuid-to-cards.md) (accepted, declared): *card* (inverse *legalities*), the `cards` row is the The card whose legality in a format is recorded ([card](../concepts/card.md))
- [rulings.uuid → cards.uuid](../mappings/rulings-uuid-to-cards.md) (accepted, declared): *card* (inverse *rulings*), the `cards` row is the The card to which this ruling applies ([card](../concepts/card.md))

## Open questions

Raised by the builder model; the documentation does not answer them.

- What unit does `cards.convertedManaCost` use? Affects: cards.convertedManaCost.
- What unit does `cards.faceConvertedManaCost` use? Affects: cards.faceConvertedManaCost.
- What do the single-letter values in `cards.colorIndicator` (R, G, U, B, W) stand for? Affects: cards.colorIndicator.
- What do the values 'a' and 'b' in `cards.duelDeck` represent? Affects: cards.duelDeck.
- What does the integer in `cards.hand` represent exactly (e.g., the modifier itself or a scaled value)? Affects: cards.hand.
- What do the integer values 0 and 1 in `cards.isReserved` mean? Affects: cards.isReserved.
- What do the integer values 0 and 1 in `cards.isTimeshifted` mean? Affects: cards.isTimeshifted.
- What does the text value in `cards.loyalty` represent (e.g., the starting loyalty number or a code)? Affects: cards.loyalty.
- What do the values 'a', 'b', 'c', 'd', 'e' in `cards.side` represent? Affects: cards.side.
- What does the value in `cards.tcgplayerProductId` represent? Affects: cards.tcgplayerProductId.
- What does the comma-separated list in `cards.variations` represent? Affects: cards.variations.

## Values and rules

- Values: [Codes of cards.availability](../values/cards-col-availability.md)
- Values: [Codes of cards.borderColor](../values/cards-col-bordercolor.md)
- Values: [Codes of cards.frameEffects](../values/cards-col-frameeffects.md)
- Values: [Codes of cards.frameVersion](../values/cards-col-frameversion.md)
- Values: [Codes of cards.hasAlternativeDeckLimit](../values/cards-col-hasalternativedecklimit.md)
- Values: [Codes of cards.hasContentWarning](../values/cards-col-hascontentwarning.md)
- Values: [Codes of cards.hasFoil](../values/cards-col-hasfoil.md)
- Values: [Codes of cards.hasNonFoil](../values/cards-col-hasnonfoil.md)
- Values: [Codes of cards.isAlternative](../values/cards-col-isalternative.md)
- Values: [Codes of cards.isFullArt](../values/cards-col-isfullart.md)
- Values: [Codes of cards.isOnlineOnly](../values/cards-col-isonlineonly.md)
- Values: [Codes of cards.isOversized](../values/cards-col-isoversized.md)
- Values: [Codes of cards.isPromo](../values/cards-col-ispromo.md)
- Values: [Codes of cards.isReprint](../values/cards-col-isreprint.md)
- Values: [Codes of cards.isStarter](../values/cards-col-isstarter.md)
- Values: [Codes of cards.isStorySpotlight](../values/cards-col-isstoryspotlight.md)
- Values: [Codes of cards.isTextless](../values/cards-col-istextless.md)
- Values: [Codes of cards.power](../values/cards-col-power.md)
- Values: [Codes of cards.promoTypes](../values/cards-col-promotypes.md)
- Values: [Codes of cards.type](../values/cards-col-type.md)
- Rule: [hand value format](../rules/hand-value-format.md)
