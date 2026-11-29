---
type: table
title: Player_Attributes
description: SQLite table Player_Attributes with 42 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/european-football-2/
'@id': tables/player-attributes
'@type': Table
isPartOf: ./
page: tables/player-attributes.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://european-football-2/Player_Attributes
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/player-attributes#col-id
    '@type': Column
    name: id
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.id
    evidence: [references/database-schema#player-attributes]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 0
      distinctCount: 183978
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 183978
    claim:
    - '@id': tables/player-attributes#col-id-description
      '@type': Claim
      statement: the unique id for players
      about: tables/player-attributes#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/player-attributes#col-player-fifa-api-id
    '@type': Column
    name: player_fifa_api_id
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.player_fifa_api_id
    evidence: [references/database-schema#player-attributes]
    semanticRole: reference
    altLabel: player federation international football association api id
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 0
      distinctCount: 11062
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 2
      maxValue: 234141
    claim:
    - '@id': tables/player-attributes#col-player-fifa-api-id-description
      '@type': Claim
      statement: the id of the player fifa api
      about: tables/player-attributes#col-player-fifa-api-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-player-fifa-api-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/player-attributes#col-player-api-id
    '@type': Column
    name: player_api_id
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.player_api_id
    evidence: [references/database-schema#player-attributes]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 0
      distinctCount: 11060
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 2625
      maxValue: 750584
    claim:
    - '@id': tables/player-attributes#col-player-api-id-description
      '@type': Claim
      statement: the id of the player api
      about: tables/player-attributes#col-player-api-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-player-api-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/player-attributes#col-date
    '@type': Column
    name: date
    belongsToTable: tables/player-attributes
    sqlType: TEXT
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: Player_Attributes.date
    evidence: [references/database-schema#player-attributes]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 0
      distinctCount: 197
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '2007-02-22 00:00:00'
      maxValue: '2016-07-07 00:00:00'
      description: Stored as text in the date format YYYY-MM-DD hh:mm[:ss]; in the first 1000 non-NULL values.
    claim:
    - '@id': tables/player-attributes#col-date-description
      '@type': Claim
      statement: The date on which the player's attribute snapshot was recorded.
      about: tables/player-attributes#col-date
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-date]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: e.g. 2016-02-18 00:00:00
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/player-attributes#col-overall-rating
    '@type': Column
    name: overall_rating
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.overall_rating
    evidence: [references/database-schema#player-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 836
      distinctCount: 61
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 33
      maxValue: 94
      frequentValue:
      - {'@type': ValueCount, storedValue: 68, valueRowCount: 10492}
      - {'@type': ValueCount, storedValue: 69, valueRowCount: 10281}
      - {'@type': ValueCount, storedValue: 67, valueRowCount: 10198}
      - {'@type': ValueCount, storedValue: 66, valueRowCount: 10112}
      - {'@type': ValueCount, storedValue: 70, valueRowCount: 10028}
      - {'@type': ValueCount, storedValue: 72, valueRowCount: 9740}
      - {'@type': ValueCount, storedValue: 71, valueRowCount: 9354}
      - {'@type': ValueCount, storedValue: 65, valueRowCount: 9336}
      - {'@type': ValueCount, storedValue: 73, valueRowCount: 9044}
      - {'@type': ValueCount, storedValue: 64, valueRowCount: 9030}
      frequentValuesComplete: false
    claim:
    - '@id': tables/player-attributes#col-overall-rating-description
      '@type': Claim
      statement: the overall rating of the player
      about: tables/player-attributes#col-overall-rating
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-overall-rating]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-overall-rating-scale
      '@type': Claim
      statement: 'Scale: Higher overall rating means the player has a stronger overall strength.'
      about: tables/player-attributes#col-overall-rating
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-overall-rating]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: Higher overall rating means the player has a stronger overall strength.
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-overall-rating-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The overall rating is a score on a scale, so summing ratings across players or dates is not meaningful.'
      about: tables/player-attributes#col-overall-rating
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/player-attributes#col-potential
    '@type': Column
    name: potential
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.potential
    evidence: [references/database-schema#player-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 836
      distinctCount: 56
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 39
      maxValue: 97
      frequentValue:
      - {'@type': ValueCount, storedValue: 75, valueRowCount: 11270}
      - {'@type': ValueCount, storedValue: 74, valueRowCount: 11140}
      - {'@type': ValueCount, storedValue: 76, valueRowCount: 10794}
      - {'@type': ValueCount, storedValue: 72, valueRowCount: 10287}
      - {'@type': ValueCount, storedValue: 73, valueRowCount: 10128}
      - {'@type': ValueCount, storedValue: 70, valueRowCount: 9459}
      - {'@type': ValueCount, storedValue: 78, valueRowCount: 9360}
      - {'@type': ValueCount, storedValue: 77, valueRowCount: 8947}
      - {'@type': ValueCount, storedValue: 71, valueRowCount: 8765}
      - {'@type': ValueCount, storedValue: 69, valueRowCount: 8506}
      frequentValuesComplete: false
    claim:
    - '@id': tables/player-attributes#col-potential-description
      '@type': Claim
      statement: potential of the player
      about: tables/player-attributes#col-potential
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-potential]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-potential-scale
      '@type': Claim
      statement: 'Scale: Higher potential score means that the player has more potential'
      about: tables/player-attributes#col-potential
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-potential]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: Higher potential score means that the player has more potential
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-potential-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Potential is a score on a scale, so summing potentials across players or dates is not meaningful.'
      about: tables/player-attributes#col-potential
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/player-attributes#col-preferred-foot
    '@type': Column
    name: preferred_foot
    belongsToTable: tables/player-attributes
    sqlType: TEXT
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: Player_Attributes.preferred_foot
    evidence: [references/database-schema#player-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 836
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: left
      maxValue: right
      frequentValue:
      - {'@type': ValueCount, storedValue: right, valueRowCount: 138409}
      - {'@type': ValueCount, storedValue: left, valueRowCount: 44733}
      frequentValuesComplete: true
    claim:
    - '@id': tables/player-attributes#col-preferred-foot-description
      '@type': Claim
      statement: the player's preferred foot when attacking
      about: tables/player-attributes#col-preferred-foot
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-preferred-foot]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/player-attributes#col-attacking-work-rate
    '@type': Column
    name: attacking_work_rate
    belongsToTable: tables/player-attributes
    sqlType: TEXT
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: Player_Attributes.attacking_work_rate
    evidence: [references/database-schema#player-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 3230
      distinctCount: 8
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: None
      maxValue: y
      frequentValue:
      - {'@type': ValueCount, storedValue: medium, valueRowCount: 125070}
      - {'@type': ValueCount, storedValue: high, valueRowCount: 42823}
      - {'@type': ValueCount, storedValue: low, valueRowCount: 8569}
      - {'@type': ValueCount, storedValue: None, valueRowCount: 3639}
      - {'@type': ValueCount, storedValue: norm, valueRowCount: 348}
      - {'@type': ValueCount, storedValue: y, valueRowCount: 106}
      - {'@type': ValueCount, storedValue: le, valueRowCount: 104}
      - {'@type': ValueCount, storedValue: stoc, valueRowCount: 89}
      frequentValuesComplete: true
    claim:
    - '@id': tables/player-attributes#col-attacking-work-rate-description
      '@type': Claim
      statement: the player's attacking work rate
      about: tables/player-attributes#col-attacking-work-rate
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-attacking-work-rate]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/player-attributes#col-defensive-work-rate
    '@type': Column
    name: defensive_work_rate
    belongsToTable: tables/player-attributes
    sqlType: TEXT
    position: 9
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: Player_Attributes.defensive_work_rate
    evidence: [references/database-schema#player-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 836
      distinctCount: 19
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '0'
      maxValue: tocky
      frequentValue:
      - {'@type': ValueCount, storedValue: medium, valueRowCount: 130846}
      - {'@type': ValueCount, storedValue: high, valueRowCount: 27041}
      - {'@type': ValueCount, storedValue: low, valueRowCount: 18432}
      - {'@type': ValueCount, storedValue: _0, valueRowCount: 2394}
      - {'@type': ValueCount, storedValue: o, valueRowCount: 1550}
      - {'@type': ValueCount, storedValue: '1', valueRowCount: 441}
      - {'@type': ValueCount, storedValue: ormal, valueRowCount: 348}
      - {'@type': ValueCount, storedValue: '2', valueRowCount: 342}
      - {'@type': ValueCount, storedValue: '3', valueRowCount: 258}
      - {'@type': ValueCount, storedValue: '5', valueRowCount: 234}
      frequentValuesComplete: false
    claim:
    - '@id': tables/player-attributes#col-defensive-work-rate-description
      '@type': Claim
      statement: the player's defensive work rate
      about: tables/player-attributes#col-defensive-work-rate
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-defensive-work-rate]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/player-attributes#col-crossing
    '@type': Column
    name: crossing
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 10
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.crossing
    evidence: [references/database-schema#player-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 836
      distinctCount: 95
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 95
    claim:
    - '@id': tables/player-attributes#col-crossing-description
      '@type': Claim
      statement: the player's crossing score
      about: tables/player-attributes#col-crossing
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-crossing]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-crossing-scale
      '@type': Claim
      statement: 'Scale: Higher potential score means that the player performs better in crossing actions.'
      about: tables/player-attributes#col-crossing
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-crossing]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: Higher potential score means that the player performs better in crossing actions.
      assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The passage says ''Higher potential score means that the player performs better in crossing actions'', but the record''s text says ''Higher potential score means that the player performs better in crossing actions.'' The passage does not define a scale for the crossing column; it only describes a relationship between potential score and crossing performance, which is not a scale of the crossing column itself.'}
    - '@id': tables/player-attributes#col-crossing-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Crossing is a skill score on a scale, so summing scores across players or dates is not meaningful.'
      about: tables/player-attributes#col-crossing
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/player-attributes#col-finishing
    '@type': Column
    name: finishing
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 11
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.finishing
    evidence: [references/database-schema#player-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 836
      distinctCount: 97
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 97
    claim:
    - '@id': tables/player-attributes#col-finishing-description
      '@type': Claim
      statement: the player's finishing rate
      about: tables/player-attributes#col-finishing
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-finishing]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-finishing-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Finishing is a skill score on a scale, so summing scores across players or dates is not meaningful.'
      about: tables/player-attributes#col-finishing
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/player-attributes#col-heading-accuracy
    '@type': Column
    name: heading_accuracy
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 12
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.heading_accuracy
    evidence: [references/database-schema#player-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 836
      distinctCount: 96
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 98
    claim:
    - '@id': tables/player-attributes#col-heading-accuracy-description
      '@type': Claim
      statement: the player's heading accuracy
      about: tables/player-attributes#col-heading-accuracy
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-heading-accuracy]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-heading-accuracy-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Heading accuracy is a skill score on a scale, so summing scores across players or dates is not meaningful.'
      about: tables/player-attributes#col-heading-accuracy
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/player-attributes#col-short-passing
    '@type': Column
    name: short_passing
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 13
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.short_passing
    evidence: [references/database-schema#player-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 836
      distinctCount: 95
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 3
      maxValue: 97
    claim:
    - '@id': tables/player-attributes#col-short-passing-description
      '@type': Claim
      statement: the player's short passing score
      about: tables/player-attributes#col-short-passing
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-short-passing]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-short-passing-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Short passing is a skill score on a scale, so summing scores across players or dates is not meaningful.'
      about: tables/player-attributes#col-short-passing
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/player-attributes#col-volleys
    '@type': Column
    name: volleys
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 14
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.volleys
    evidence: [references/database-schema#player-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 2713
      distinctCount: 93
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 93
    claim:
    - '@id': tables/player-attributes#col-volleys-description
      '@type': Claim
      statement: the player's volley score
      about: tables/player-attributes#col-volleys
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-volleys]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-volleys-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Volleys is a skill score on a scale, so summing scores across players or dates is not meaningful.'
      about: tables/player-attributes#col-volleys
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/player-attributes#col-dribbling
    '@type': Column
    name: dribbling
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 15
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.dribbling
    evidence: [references/database-schema#player-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 836
      distinctCount: 97
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 97
    claim:
    - '@id': tables/player-attributes#col-dribbling-description
      '@type': Claim
      statement: the player's dribbling score
      about: tables/player-attributes#col-dribbling
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-dribbling]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-dribbling-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Dribbling is a skill score on a scale, so summing scores across players or dates is not meaningful.'
      about: tables/player-attributes#col-dribbling
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/player-attributes#col-curve
    '@type': Column
    name: curve
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 16
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.curve
    evidence: [references/database-schema#player-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 2713
      distinctCount: 92
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 2
      maxValue: 94
    claim:
    - '@id': tables/player-attributes#col-curve-description
      '@type': Claim
      statement: the player's curve score
      about: tables/player-attributes#col-curve
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-curve]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-curve-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Curve is a skill score on a scale, so summing scores across players or dates is not meaningful.'
      about: tables/player-attributes#col-curve
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/player-attributes#col-free-kick-accuracy
    '@type': Column
    name: free_kick_accuracy
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 17
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.free_kick_accuracy
    evidence: [references/database-schema#player-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 836
      distinctCount: 97
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 97
    claim:
    - '@id': tables/player-attributes#col-free-kick-accuracy-description
      '@type': Claim
      statement: the player's free kick accuracy
      about: tables/player-attributes#col-free-kick-accuracy
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-free-kick-accuracy]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-free-kick-accuracy-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Free kick accuracy is a skill score on a scale, so summing scores across players or dates is not meaningful.'
      about: tables/player-attributes#col-free-kick-accuracy
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/player-attributes#col-long-passing
    '@type': Column
    name: long_passing
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 18
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.long_passing
    evidence: [references/database-schema#player-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 836
      distinctCount: 95
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 3
      maxValue: 97
    claim:
    - '@id': tables/player-attributes#col-long-passing-description
      '@type': Claim
      statement: the player's long passing score
      about: tables/player-attributes#col-long-passing
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-long-passing]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-long-passing-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Long passing is a skill score on a scale, so summing scores across players or dates is not meaningful.'
      about: tables/player-attributes#col-long-passing
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/player-attributes#col-ball-control
    '@type': Column
    name: ball_control
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 19
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.ball_control
    evidence: [references/database-schema#player-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 836
      distinctCount: 93
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 5
      maxValue: 97
    claim:
    - '@id': tables/player-attributes#col-ball-control-description
      '@type': Claim
      statement: the player's ball control score
      about: tables/player-attributes#col-ball-control
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-ball-control]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-ball-control-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Ball control is a skill score on a scale, so summing scores across players or dates is not meaningful.'
      about: tables/player-attributes#col-ball-control
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/player-attributes#col-acceleration
    '@type': Column
    name: acceleration
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 20
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.acceleration
    evidence: [references/database-schema#player-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 836
      distinctCount: 86
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 10
      maxValue: 97
    claim:
    - '@id': tables/player-attributes#col-acceleration-description
      '@type': Claim
      statement: the player's acceleration score
      about: tables/player-attributes#col-acceleration
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-acceleration]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-acceleration-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player''s acceleration score on a scale, so summing scores across rows is not meaningful.'
      about: tables/player-attributes#col-acceleration
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/player-attributes#col-sprint-speed
    '@type': Column
    name: sprint_speed
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 21
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.sprint_speed
    evidence: [references/database-schema#player-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 836
      distinctCount: 85
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 12
      maxValue: 97
    claim:
    - '@id': tables/player-attributes#col-sprint-speed-description
      '@type': Claim
      statement: the player's sprint speed
      about: tables/player-attributes#col-sprint-speed
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-sprint-speed]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-sprint-speed-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player''s sprint speed score on a scale, so summing scores across rows is not meaningful.'
      about: tables/player-attributes#col-sprint-speed
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/player-attributes#col-agility
    '@type': Column
    name: agility
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 22
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.agility
    evidence: [references/database-schema#player-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 2713
      distinctCount: 81
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 11
      maxValue: 96
    claim:
    - '@id': tables/player-attributes#col-agility-description
      '@type': Claim
      statement: the player's agility
      about: tables/player-attributes#col-agility
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-agility]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-agility-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player''s agility score on a scale, so summing scores across rows is not meaningful.'
      about: tables/player-attributes#col-agility
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/player-attributes#col-reactions
    '@type': Column
    name: reactions
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 23
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.reactions
    evidence: [references/database-schema#player-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 836
      distinctCount: 78
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 17
      maxValue: 96
    claim:
    - '@id': tables/player-attributes#col-reactions-description
      '@type': Claim
      statement: the player's reactions score
      about: tables/player-attributes#col-reactions
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-reactions]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-reactions-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player''s reactions score on a scale, so summing scores across rows is not meaningful.'
      about: tables/player-attributes#col-reactions
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/player-attributes#col-balance
    '@type': Column
    name: balance
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 24
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.balance
    evidence: [references/database-schema#player-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 2713
      distinctCount: 81
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 12
      maxValue: 96
    claim:
    - '@id': tables/player-attributes#col-balance-description
      '@type': Claim
      statement: the player's balance score
      about: tables/player-attributes#col-balance
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-balance]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-balance-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player''s balance score on a scale, so summing scores across rows is not meaningful.'
      about: tables/player-attributes#col-balance
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/player-attributes#col-shot-power
    '@type': Column
    name: shot_power
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 25
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.shot_power
    evidence: [references/database-schema#player-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 836
      distinctCount: 96
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 2
      maxValue: 97
    claim:
    - '@id': tables/player-attributes#col-shot-power-description
      '@type': Claim
      statement: the player's shot power
      about: tables/player-attributes#col-shot-power
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-shot-power]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-shot-power-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player''s shot power score on a scale, so summing scores across rows is not meaningful.'
      about: tables/player-attributes#col-shot-power
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/player-attributes#col-jumping
    '@type': Column
    name: jumping
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 26
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.jumping
    evidence: [references/database-schema#player-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 2713
      distinctCount: 79
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 14
      maxValue: 96
    claim:
    - '@id': tables/player-attributes#col-jumping-description
      '@type': Claim
      statement: the player's jumping score
      about: tables/player-attributes#col-jumping
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-jumping]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-jumping-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player''s jumping score on a scale, so summing scores across rows is not meaningful.'
      about: tables/player-attributes#col-jumping
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/player-attributes#col-stamina
    '@type': Column
    name: stamina
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 27
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.stamina
    evidence: [references/database-schema#player-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 836
      distinctCount: 84
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 10
      maxValue: 96
    claim:
    - '@id': tables/player-attributes#col-stamina-description
      '@type': Claim
      statement: the player's stamina score
      about: tables/player-attributes#col-stamina
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-stamina]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-stamina-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player''s stamina score on a scale, so summing scores across rows is not meaningful.'
      about: tables/player-attributes#col-stamina
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/player-attributes#col-strength
    '@type': Column
    name: strength
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 28
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.strength
    evidence: [references/database-schema#player-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 836
      distinctCount: 82
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 10
      maxValue: 96
    claim:
    - '@id': tables/player-attributes#col-strength-description
      '@type': Claim
      statement: the player's strength score
      about: tables/player-attributes#col-strength
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-strength]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-strength-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player''s strength score on a scale, so summing scores across rows is not meaningful.'
      about: tables/player-attributes#col-strength
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/player-attributes#col-long-shots
    '@type': Column
    name: long_shots
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 29
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.long_shots
    evidence: [references/database-schema#player-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 836
      distinctCount: 96
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 96
    claim:
    - '@id': tables/player-attributes#col-long-shots-description
      '@type': Claim
      statement: the player's long shots score
      about: tables/player-attributes#col-long-shots
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-long-shots]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-long-shots-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player''s long shots score on a scale, so summing scores across rows is not meaningful.'
      about: tables/player-attributes#col-long-shots
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/player-attributes#col-aggression
    '@type': Column
    name: aggression
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 30
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.aggression
    evidence: [references/database-schema#player-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 836
      distinctCount: 91
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 6
      maxValue: 97
    claim:
    - '@id': tables/player-attributes#col-aggression-description
      '@type': Claim
      statement: the player's aggression score
      about: tables/player-attributes#col-aggression
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-aggression]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-aggression-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player''s aggression score on a scale, so summing scores across rows is not meaningful.'
      about: tables/player-attributes#col-aggression
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/player-attributes#col-interceptions
    '@type': Column
    name: interceptions
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 31
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.interceptions
    evidence: [references/database-schema#player-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 836
      distinctCount: 96
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 96
    claim:
    - '@id': tables/player-attributes#col-interceptions-description
      '@type': Claim
      statement: the player's interceptions score
      about: tables/player-attributes#col-interceptions
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-interceptions]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-interceptions-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player''s interceptions score on a scale, so summing scores across rows is not meaningful.'
      about: tables/player-attributes#col-interceptions
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/player-attributes#col-positioning
    '@type': Column
    name: positioning
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 32
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.positioning
    evidence: [references/database-schema#player-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 836
      distinctCount: 95
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 2
      maxValue: 96
    claim:
    - '@id': tables/player-attributes#col-positioning-description
      '@type': Claim
      statement: "the player's \npositioning score"
      about: tables/player-attributes#col-positioning
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-positioning]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-positioning-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player''s positioning score on a scale, so summing scores across rows is not meaningful.'
      about: tables/player-attributes#col-positioning
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/player-attributes#col-vision
    '@type': Column
    name: vision
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 33
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.vision
    evidence: [references/database-schema#player-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 2713
      distinctCount: 97
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 97
    claim:
    - '@id': tables/player-attributes#col-vision-description
      '@type': Claim
      statement: the player's vision score
      about: tables/player-attributes#col-vision
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-vision]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-vision-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player''s vision score on a scale, so summing scores across rows is not meaningful.'
      about: tables/player-attributes#col-vision
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/player-attributes#col-penalties
    '@type': Column
    name: penalties
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 34
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.penalties
    evidence: [references/database-schema#player-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 836
      distinctCount: 94
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 2
      maxValue: 96
    claim:
    - '@id': tables/player-attributes#col-penalties-description
      '@type': Claim
      statement: the player's penalties score
      about: tables/player-attributes#col-penalties
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-penalties]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-penalties-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player''s penalties score on a scale, so summing scores across rows is not meaningful.'
      about: tables/player-attributes#col-penalties
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/player-attributes#col-marking
    '@type': Column
    name: marking
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 35
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.marking
    evidence: [references/database-schema#player-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 836
      distinctCount: 95
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 96
    claim:
    - '@id': tables/player-attributes#col-marking-description
      '@type': Claim
      statement: the player's markingscore
      about: tables/player-attributes#col-marking
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-marking]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-marking-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player''s marking score on a scale, so summing scores across rows is not meaningful.'
      about: tables/player-attributes#col-marking
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/player-attributes#col-standing-tackle
    '@type': Column
    name: standing_tackle
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 36
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.standing_tackle
    evidence: [references/database-schema#player-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 836
      distinctCount: 95
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 95
    claim:
    - '@id': tables/player-attributes#col-standing-tackle-description
      '@type': Claim
      statement: the player's standing tackle score
      about: tables/player-attributes#col-standing-tackle
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-standing-tackle]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-standing-tackle-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player''s standing tackle score on a scale, so summing scores across rows is not meaningful.'
      about: tables/player-attributes#col-standing-tackle
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/player-attributes#col-sliding-tackle
    '@type': Column
    name: sliding_tackle
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 37
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.sliding_tackle
    evidence: [references/database-schema#player-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 2713
      distinctCount: 94
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 2
      maxValue: 95
    claim:
    - '@id': tables/player-attributes#col-sliding-tackle-description
      '@type': Claim
      statement: the player's sliding tackle score
      about: tables/player-attributes#col-sliding-tackle
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-sliding-tackle]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-sliding-tackle-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player''s sliding tackle score on a scale, so summing scores across rows is not meaningful.'
      about: tables/player-attributes#col-sliding-tackle
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/player-attributes#col-gk-diving
    '@type': Column
    name: gk_diving
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 38
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.gk_diving
    evidence: [references/database-schema#player-attributes]
    altLabel: goalkeep diving
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 836
      distinctCount: 93
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 94
      frequentValue:
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 16887}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 15874}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 15566}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 15495}
      - {'@type': ValueCount, storedValue: 11, valueRowCount: 15287}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 14896}
      - {'@type': ValueCount, storedValue: 12, valueRowCount: 14771}
      - {'@type': ValueCount, storedValue: 13, valueRowCount: 14495}
      - {'@type': ValueCount, storedValue: 14, valueRowCount: 14494}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 11490}
      frequentValuesComplete: false
    claim:
    - '@id': tables/player-attributes#col-gk-diving-description
      '@type': Claim
      statement: the player's goalkeep diving score
      about: tables/player-attributes#col-gk-diving
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-gk-diving]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-gk-diving-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player''s goalkeeping diving score on a scale, so summing scores across rows is not meaningful.'
      about: tables/player-attributes#col-gk-diving
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/player-attributes#col-gk-handling
    '@type': Column
    name: gk_handling
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 39
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.gk_handling
    evidence: [references/database-schema#player-attributes]
    altLabel: goalkeep handling
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 836
      distinctCount: 90
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 93
      frequentValue:
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 14339}
      - {'@type': ValueCount, storedValue: 11, valueRowCount: 14103}
      - {'@type': ValueCount, storedValue: 14, valueRowCount: 13618}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 13574}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 13476}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 13403}
      - {'@type': ValueCount, storedValue: 12, valueRowCount: 13345}
      - {'@type': ValueCount, storedValue: 13, valueRowCount: 12981}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 12630}
      - {'@type': ValueCount, storedValue: 15, valueRowCount: 11295}
      frequentValuesComplete: false
    claim:
    - '@id': tables/player-attributes#col-gk-handling-description
      '@type': Claim
      statement: the player's goalkeep diving score
      about: tables/player-attributes#col-gk-handling
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-gk-handling]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The description text says ''the player''s goalkeep diving score'' but the column is gk_handling and the passage''s expanded name is ''goalkeep handling'', so the description contradicts the column and passage.'}
    - '@id': tables/player-attributes#col-gk-handling-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player''s goalkeeping handling score on a scale, so summing scores across rows is not meaningful.'
      about: tables/player-attributes#col-gk-handling
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/player-attributes#col-gk-kicking
    '@type': Column
    name: gk_kicking
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 40
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.gk_kicking
    evidence: [references/database-schema#player-attributes]
    altLabel: goalkeep kicking
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 836
      distinctCount: 97
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 97
      frequentValue:
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 13820}
      - {'@type': ValueCount, storedValue: 12, valueRowCount: 13495}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 13395}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 13297}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 13252}
      - {'@type': ValueCount, storedValue: 11, valueRowCount: 13137}
      - {'@type': ValueCount, storedValue: 13, valueRowCount: 13029}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 12392}
      - {'@type': ValueCount, storedValue: 14, valueRowCount: 12339}
      - {'@type': ValueCount, storedValue: 15, valueRowCount: 11677}
      frequentValuesComplete: false
    claim:
    - '@id': tables/player-attributes#col-gk-kicking-description
      '@type': Claim
      statement: the player's goalkeep kicking score
      about: tables/player-attributes#col-gk-kicking
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-gk-kicking]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-gk-kicking-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player''s goalkeeping kicking score on a scale, so summing scores across rows is not meaningful.'
      about: tables/player-attributes#col-gk-kicking
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/player-attributes#col-gk-positioning
    '@type': Column
    name: gk_positioning
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 41
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.gk_positioning
    evidence: [references/database-schema#player-attributes]
    altLabel: goalkeep positioning
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 836
      distinctCount: 94
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 96
      frequentValue:
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 14325}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 14276}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 14123}
      - {'@type': ValueCount, storedValue: 14, valueRowCount: 13713}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 13389}
      - {'@type': ValueCount, storedValue: 13, valueRowCount: 13359}
      - {'@type': ValueCount, storedValue: 11, valueRowCount: 13134}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 12775}
      - {'@type': ValueCount, storedValue: 12, valueRowCount: 12379}
      - {'@type': ValueCount, storedValue: 15, valueRowCount: 11619}
      frequentValuesComplete: false
    claim:
    - '@id': tables/player-attributes#col-gk-positioning-description
      '@type': Claim
      statement: the player's goalkeep positioning score
      about: tables/player-attributes#col-gk-positioning
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-gk-positioning]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-gk-positioning-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player''s goalkeeping positioning score on a scale, so summing scores across rows is not meaningful.'
      about: tables/player-attributes#col-gk-positioning
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/player-attributes#col-gk-reflexes
    '@type': Column
    name: gk_reflexes
    belongsToTable: tables/player-attributes
    sqlType: INTEGER
    position: 42
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Player_Attributes.gk_reflexes
    evidence: [references/database-schema#player-attributes]
    altLabel: goalkeep reflexes
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 183978
      nullCount: 836
      distinctCount: 92
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 96
      frequentValue:
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 14156}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 14026}
      - {'@type': ValueCount, storedValue: 14, valueRowCount: 13908}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 13886}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 13721}
      - {'@type': ValueCount, storedValue: 13, valueRowCount: 13277}
      - {'@type': ValueCount, storedValue: 12, valueRowCount: 13043}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 12706}
      - {'@type': ValueCount, storedValue: 11, valueRowCount: 12704}
      - {'@type': ValueCount, storedValue: 15, valueRowCount: 10594}
      frequentValuesComplete: false
    claim:
    - '@id': tables/player-attributes#col-gk-reflexes-description
      '@type': Claim
      statement: the player's goalkeep reflexes score
      about: tables/player-attributes#col-gk-reflexes
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#player-attributes-gk-reflexes]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/player-attributes#col-gk-reflexes-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player''s goalkeeping reflexes score on a scale, so summing scores across rows is not meaningful.'
      about: tables/player-attributes#col-gk-reflexes
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#player-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [id]
foreignKey: [mappings/player-attributes-player-api-id-to-player, mappings/player-attributes-player-fifa-api-id-to-player]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 183978
claim:
- '@id': tables/player-attributes#row-meaning
  '@type': Claim
  statement: A row records the FIFA attributes of a player at a specific date, identified by the player's API IDs.
  about: tables/player-attributes
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#player-attributes, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/player-attributes#table-description
  '@type': Claim
  statement: This table stores time-varying player attribute snapshots, with each row containing ratings for various skills and physical attributes, as well as overall rating and potential. The table is linked to the Player table via player_fifa_api_id and player_api_id, and multiple rows per player represent updates over time.
  about: tables/player-attributes
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#player-attributes, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `Player_Attributes`

- **row meaning** (candidate, hypothesized, model-proposal): A row records the FIFA attributes of a player at a specific date, identified by the player's API IDs.
- **table description** (candidate, hypothesized, model-proposal): This table stores time-varying player attribute snapshots, with each row containing ratings for various skills and physical attributes, as well as overall rating and potential. The table is linked to the Player table via player_fifa_api_id and player_api_id, and multiple rows per player represent updates over time.

Each row is one [player attribute snapshot](../concepts/player-attribute-snapshot.md) (candidate): A player attribute snapshot is a set of FIFA attributes recorded for a player on a specific date.

Rows: 183978.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | INTEGER | PK | 0 | 183978 | 1 | 183978 |  | the unique id for players (accepted, documented, verbatim) |
| `player_fifa_api_id` | INTEGER | FK | 0 | 11062 | 2 | 234141 |  | the id of the player fifa api (accepted, documented, verbatim) <br> refers to concept [player](../concepts/player.md): player whose attributes are recorded (FIFA API identifier) (candidate); a player is named by `Player.player_name` |
| `player_api_id` | INTEGER | FK | 0 | 11060 | 2625 | 750584 |  | the id of the player api (accepted, documented, verbatim) <br> refers to concept [player](../concepts/player.md): player whose attributes are recorded (API identifier) (candidate); a player is named by `Player.player_name` |
| `date` | TEXT |  | 0 | 197 | 2007-02-22 00:00:00 | 2016-07-07 00:00:00 |  | The date on which the player's attribute snapshot was recorded. (candidate, documented, model-extraction, data check not-possible) Quote: “e.g. 2016-02-18 00:00:00” |
| `overall_rating` | INTEGER |  | 836 | 61 | 33 | 94 | 10 most frequent of 61 values, 53% of the non-NULL rows: `68` (10492), `69` (10281), `67` (10198), `66` (10112), `70` (10028), `72` (9740), `71` (9354), `65` (9336), `73` (9044), `64` (9030) | the overall rating of the player (accepted, documented, verbatim) <br> Scale: Higher overall rating means the player has a stronger overall strength. (candidate, documented, model-extraction, data check not-possible) Quote: “Higher overall rating means the player has a stronger overall strength.” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The overall rating is a score on a scale, so summing ratings across players or dates is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `potential` | INTEGER |  | 836 | 56 | 39 | 97 | 10 most frequent of 56 values, 53% of the non-NULL rows: `75` (11270), `74` (11140), `76` (10794), `72` (10287), `73` (10128), `70` (9459), `78` (9360), `77` (8947), `71` (8765), `69` (8506) | potential of the player (accepted, documented, verbatim) <br> Scale: Higher potential score means that the player has more potential (candidate, documented, model-extraction, data check not-possible) Quote: “Higher potential score means that the player has more potential” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Potential is a score on a scale, so summing potentials across players or dates is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `preferred_foot` | TEXT |  | 836 | 2 | left | right | all 2 values: `right` (138409), `left` (44733) | the player's preferred foot when attacking (accepted, documented, verbatim) <br> documented codes: `right`; `left` ([codes with quotes](../values/player-attributes-col-preferred-foot.md)) |
| `attacking_work_rate` | TEXT |  | 3230 | 8 | None | y | all 8 values: `medium` (125070), `high` (42823), `low` (8569), `None` (3639), `norm` (348), `y` (106), `le` (104), `stoc` (89) | the player's attacking work rate (accepted, documented, verbatim) <br> documented codes: `high` = implies that the player is going to be in all of your attack moves; `medium` = implies that the player will select the attack actions he will join in; `low` = remain in his position while the team attacks ([codes with quotes](../values/player-attributes-col-attacking-work-rate.md)) |
| `defensive_work_rate` | TEXT |  | 836 | 19 | 0 | tocky | 10 most frequent of 19 values, 99% of the non-NULL rows: `medium` (130846), `high` (27041), `low` (18432), `_0` (2394), `o` (1550), `1` (441), `ormal` (348), `2` (342), `3` (258), `5` (234) | the player's defensive work rate (accepted, documented, verbatim) <br> documented codes: `high` = remain in his position and defense while the team attacks; `medium` = implies that the player will select the defensive actions he will join in; `low` = implies that the player is going to be in all of your attack moves instead of defensing ([codes with quotes](../values/player-attributes-col-defensive-work-rate.md)) |
| `crossing` | INTEGER |  | 836 | 95 | 1 | 95 |  | the player's crossing score (accepted, documented, verbatim) <br> Scale: Higher potential score means that the player performs better in crossing actions. (candidate, documented, model-extraction, data check not-possible) Quote: “Higher potential score means that the player performs better in crossing actions.” Note: Critic: The passage says 'Higher potential score means that the player performs better in crossing actions', but the record's text says 'Higher potential score means that the player performs better in crossing actions.' The passage does not define a scale for the crossing column; it only describes a relationship between potential score and crossing performance, which is not a scale of the crossing column itself. <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Crossing is a skill score on a scale, so summing scores across players or dates is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `finishing` | INTEGER |  | 836 | 97 | 1 | 97 |  | the player's finishing rate (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Finishing is a skill score on a scale, so summing scores across players or dates is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `heading_accuracy` | INTEGER |  | 836 | 96 | 1 | 98 |  | the player's heading accuracy (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Heading accuracy is a skill score on a scale, so summing scores across players or dates is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `short_passing` | INTEGER |  | 836 | 95 | 3 | 97 |  | the player's short passing score (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Short passing is a skill score on a scale, so summing scores across players or dates is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `volleys` | INTEGER |  | 2713 | 93 | 1 | 93 |  | the player's volley score (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Volleys is a skill score on a scale, so summing scores across players or dates is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `dribbling` | INTEGER |  | 836 | 97 | 1 | 97 |  | the player's dribbling score (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Dribbling is a skill score on a scale, so summing scores across players or dates is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `curve` | INTEGER |  | 2713 | 92 | 2 | 94 |  | the player's curve score (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Curve is a skill score on a scale, so summing scores across players or dates is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `free_kick_accuracy` | INTEGER |  | 836 | 97 | 1 | 97 |  | the player's free kick accuracy (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Free kick accuracy is a skill score on a scale, so summing scores across players or dates is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `long_passing` | INTEGER |  | 836 | 95 | 3 | 97 |  | the player's long passing score (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Long passing is a skill score on a scale, so summing scores across players or dates is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `ball_control` | INTEGER |  | 836 | 93 | 5 | 97 |  | the player's ball control score (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Ball control is a skill score on a scale, so summing scores across players or dates is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `acceleration` | INTEGER |  | 836 | 86 | 10 | 97 |  | the player's acceleration score (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player's acceleration score on a scale, so summing scores across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `sprint_speed` | INTEGER |  | 836 | 85 | 12 | 97 |  | the player's sprint speed (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player's sprint speed score on a scale, so summing scores across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `agility` | INTEGER |  | 2713 | 81 | 11 | 96 |  | the player's agility (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player's agility score on a scale, so summing scores across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `reactions` | INTEGER |  | 836 | 78 | 17 | 96 |  | the player's reactions score (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player's reactions score on a scale, so summing scores across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `balance` | INTEGER |  | 2713 | 81 | 12 | 96 |  | the player's balance score (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player's balance score on a scale, so summing scores across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `shot_power` | INTEGER |  | 836 | 96 | 2 | 97 |  | the player's shot power (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player's shot power score on a scale, so summing scores across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `jumping` | INTEGER |  | 2713 | 79 | 14 | 96 |  | the player's jumping score (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player's jumping score on a scale, so summing scores across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `stamina` | INTEGER |  | 836 | 84 | 10 | 96 |  | the player's stamina score (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player's stamina score on a scale, so summing scores across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `strength` | INTEGER |  | 836 | 82 | 10 | 96 |  | the player's strength score (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player's strength score on a scale, so summing scores across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `long_shots` | INTEGER |  | 836 | 96 | 1 | 96 |  | the player's long shots score (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player's long shots score on a scale, so summing scores across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `aggression` | INTEGER |  | 836 | 91 | 6 | 97 |  | the player's aggression score (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player's aggression score on a scale, so summing scores across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `interceptions` | INTEGER |  | 836 | 96 | 1 | 96 |  | the player's interceptions score (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player's interceptions score on a scale, so summing scores across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `positioning` | INTEGER |  | 836 | 95 | 2 | 96 |  | the player's  positioning score (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player's positioning score on a scale, so summing scores across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `vision` | INTEGER |  | 2713 | 97 | 1 | 97 |  | the player's vision score (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player's vision score on a scale, so summing scores across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `penalties` | INTEGER |  | 836 | 94 | 2 | 96 |  | the player's penalties score (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player's penalties score on a scale, so summing scores across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `marking` | INTEGER |  | 836 | 95 | 1 | 96 |  | the player's markingscore (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player's marking score on a scale, so summing scores across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `standing_tackle` | INTEGER |  | 836 | 95 | 1 | 95 |  | the player's standing tackle score (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player's standing tackle score on a scale, so summing scores across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `sliding_tackle` | INTEGER |  | 2713 | 94 | 2 | 95 |  | the player's sliding tackle score (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player's sliding tackle score on a scale, so summing scores across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `gk_diving` | INTEGER |  | 836 | 93 | 1 | 94 | 10 most frequent of 93 values, 81% of the non-NULL rows: `8` (16887), `9` (15874), `7` (15566), `6` (15495), `11` (15287), `10` (14896), `12` (14771), `13` (14495), `14` (14494), `5` (11490) | the player's goalkeep diving score (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player's goalkeeping diving score on a scale, so summing scores across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `gk_handling` | INTEGER |  | 836 | 90 | 1 | 93 | 10 most frequent of 90 values, 72% of the non-NULL rows: `7` (14339), `11` (14103), `14` (13618), `8` (13574), `9` (13476), `10` (13403), `12` (13345), `13` (12981), `6` (12630), `15` (11295) | the player's goalkeep diving score (accepted, documented, verbatim) Note: Critic: The description text says 'the player's goalkeep diving score' but the column is gk_handling and the passage's expanded name is 'goalkeep handling', so the description contradicts the column and passage. <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player's goalkeeping handling score on a scale, so summing scores across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `gk_kicking` | INTEGER |  | 836 | 97 | 1 | 97 | 10 most frequent of 97 values, 70% of the non-NULL rows: `7` (13820), `12` (13495), `10` (13395), `9` (13297), `8` (13252), `11` (13137), `13` (13029), `6` (12392), `14` (12339), `15` (11677) | the player's goalkeep kicking score (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player's goalkeeping kicking score on a scale, so summing scores across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `gk_positioning` | INTEGER |  | 836 | 94 | 1 | 96 | 10 most frequent of 94 values, 72% of the non-NULL rows: `9` (14325), `7` (14276), `8` (14123), `14` (13713), `10` (13389), `13` (13359), `11` (13134), `6` (12775), `12` (12379), `15` (11619) | the player's goalkeep positioning score (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player's goalkeeping positioning score on a scale, so summing scores across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `gk_reflexes` | INTEGER |  | 836 | 92 | 1 | 96 | 10 most frequent of 92 values, 72% of the non-NULL rows: `8` (14156), `10` (14026), `14` (13908), `7` (13886), `9` (13721), `13` (13277), `12` (13043), `6` (12706), `11` (12704), `15` (10594) | the player's goalkeep reflexes score (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The value is a player's goalkeeping reflexes score on a scale, so summing scores across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `date`: Stored as text in the date format YYYY-MM-DD hh:mm[:ss]; in the first 1000 non-NULL values.

Documented alternative names: `player_fifa_api_id`: player federation international football association api id; `gk_diving`: goalkeep diving; `gk_handling`: goalkeep handling; `gk_kicking`: goalkeep kicking; `gk_positioning`: goalkeep positioning; `gk_reflexes`: goalkeep reflexes

## Relationships

- [Player_Attributes.player_api_id → Player.player_api_id](../mappings/player-attributes-player-api-id-to-player.md) (accepted, declared): *player by API id* (inverse *attribute records by API id*), the `Player` row is the player whose attributes are recorded (API identifier) ([player](../concepts/player.md))
- [Player_Attributes.player_fifa_api_id → Player.player_fifa_api_id](../mappings/player-attributes-player-fifa-api-id-to-player.md) (accepted, declared): *player by FIFA API id* (inverse *attribute records by FIFA API id*), the `Player` row is the player whose attributes are recorded (FIFA API identifier) ([player](../concepts/player.md))

## Values and rules

- Values: [Codes of Player_Attributes.attacking_work_rate](../values/player-attributes-col-attacking-work-rate.md)
- Values: [Codes of Player_Attributes.defensive_work_rate](../values/player-attributes-col-defensive-work-rate.md)
- Values: [Codes of Player_Attributes.preferred_foot](../values/player-attributes-col-preferred-foot.md)
- Rule: [crossing score range](../rules/crossing-score-range.md)
- Rule: [overall rating range](../rules/overall-rating-range.md)
- Rule: [potential score range](../rules/potential-score-range.md)
