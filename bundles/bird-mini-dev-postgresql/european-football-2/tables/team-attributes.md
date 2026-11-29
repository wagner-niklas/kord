---
type: table
title: team_attributes
description: PostgreSQL table team_attributes with 25 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/european-football-2/
'@id': tables/team-attributes
'@type': Table
isPartOf: ./
page: tables/team-attributes.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://european-football-2/team_attributes
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/team-attributes#col-id
    '@type': Column
    name: id
    belongsToTable: tables/team-attributes
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: team_attributes.id
    evidence: [references/database-schema#team-attributes]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1458
      nullCount: 0
      distinctCount: 1458
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 1458
    claim:
    - '@id': tables/team-attributes#col-id-description
      '@type': Claim
      statement: the unique id for teams
      about: tables/team-attributes#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#team-attributes-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/team-attributes#col-team-fifa-api-id
    '@type': Column
    name: team_fifa_api_id
    belongsToTable: tables/team-attributes
    sqlType: bigint
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: team_attributes.team_fifa_api_id
    evidence: [references/database-schema#team-attributes]
    altLabel: team federation international football association api id
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1458
      nullCount: 0
      distinctCount: 285
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 112513
    claim:
    - '@id': tables/team-attributes#col-team-fifa-api-id-description
      '@type': Claim
      statement: the id of the team fifa api
      about: tables/team-attributes#col-team-fifa-api-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#team-attributes-team-fifa-api-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/team-attributes#col-team-api-id
    '@type': Column
    name: team_api_id
    belongsToTable: tables/team-attributes
    sqlType: bigint
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: team_attributes.team_api_id
    evidence: [references/database-schema#team-attributes]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1458
      nullCount: 0
      distinctCount: 288
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1601
      maxValue: 274581
    claim:
    - '@id': tables/team-attributes#col-team-api-id-description
      '@type': Claim
      statement: the id of the team api
      about: tables/team-attributes#col-team-api-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#team-attributes-team-api-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/team-attributes#col-date
    '@type': Column
    name: date
    belongsToTable: tables/team-attributes
    sqlType: text
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: team_attributes.date
    evidence: [references/database-schema#team-attributes]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1458
      nullCount: 0
      distinctCount: 6
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '2010-02-22 00:00:00'
      maxValue: '2015-09-10 00:00:00'
      description: Stored as text in the date format YYYY-MM-DD hh:mm[:ss]; in the first 1000 non-NULL values.
      frequentValue:
      - {'@type': ValueCount, storedValue: '2015-09-10 00:00:00', valueRowCount: 245}
      - {'@type': ValueCount, storedValue: '2011-02-22 00:00:00', valueRowCount: 244}
      - {'@type': ValueCount, storedValue: '2014-09-19 00:00:00', valueRowCount: 244}
      - {'@type': ValueCount, storedValue: '2012-02-22 00:00:00', valueRowCount: 242}
      - {'@type': ValueCount, storedValue: '2013-09-20 00:00:00', valueRowCount: 242}
      - {'@type': ValueCount, storedValue: '2010-02-22 00:00:00', valueRowCount: 241}
      frequentValuesComplete: true
    claim:
    - '@id': tables/team-attributes#col-date-description
      '@type': Claim
      statement: The date on which the team's attribute snapshot was recorded, formatted as a timestamp.
      about: tables/team-attributes#col-date
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#team-attributes-date]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: e.g. 2010-02-22 00:00:00
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/team-attributes#col-buildupplayspeed
    '@type': Column
    name: buildupplayspeed
    belongsToTable: tables/team-attributes
    sqlType: bigint
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: team_attributes.buildupplayspeed
    evidence: [references/database-schema#team-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1458
      nullCount: 0
      distinctCount: 57
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 20
      maxValue: 80
    claim:
    - '@id': tables/team-attributes#col-buildupplayspeed-description
      '@type': Claim
      statement: the speed in which attacks are put together
      about: tables/team-attributes#col-buildupplayspeed
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#team-attributes-buildupplayspeed]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/team-attributes#col-buildupplayspeed-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. It is a tactical attribute score on a fixed scale, so summing over rows is not meaningful.'
      about: tables/team-attributes#col-buildupplayspeed
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#team-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/team-attributes#col-buildupplayspeedclass
    '@type': Column
    name: buildupplayspeedclass
    belongsToTable: tables/team-attributes
    sqlType: text
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: team_attributes.buildupplayspeedclass
    evidence: [references/database-schema#team-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1458
      nullCount: 0
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Balanced
      maxValue: Slow
      frequentValue:
      - {'@type': ValueCount, storedValue: Balanced, valueRowCount: 1184}
      - {'@type': ValueCount, storedValue: Fast, valueRowCount: 172}
      - {'@type': ValueCount, storedValue: Slow, valueRowCount: 102}
      frequentValuesComplete: true
    claim:
    - '@id': tables/team-attributes#col-buildupplayspeedclass-description
      '@type': Claim
      statement: the speed class
      about: tables/team-attributes#col-buildupplayspeedclass
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#team-attributes-buildupplayspeedclass]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/team-attributes#col-buildupplaydribbling
    '@type': Column
    name: buildupplaydribbling
    belongsToTable: tables/team-attributes
    sqlType: bigint
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: team_attributes.buildupplaydribbling
    evidence: [references/database-schema#team-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1458
      nullCount: 969
      distinctCount: 49
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 24
      maxValue: 77
    claim:
    - '@id': tables/team-attributes#col-buildupplaydribbling-description
      '@type': Claim
      statement: the tendency/ frequency of dribbling
      about: tables/team-attributes#col-buildupplaydribbling
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#team-attributes-buildupplaydribbling]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/team-attributes#col-buildupplaydribbling-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. It is a tactical attribute score on a fixed scale, so summing over rows is not meaningful.'
      about: tables/team-attributes#col-buildupplaydribbling
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#team-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/team-attributes#col-buildupplaydribblingclass
    '@type': Column
    name: buildupplaydribblingclass
    belongsToTable: tables/team-attributes
    sqlType: text
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: team_attributes.buildupplaydribblingclass
    evidence: [references/database-schema#team-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1458
      nullCount: 0
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Little
      maxValue: Normal
      frequentValue:
      - {'@type': ValueCount, storedValue: Little, valueRowCount: 1004}
      - {'@type': ValueCount, storedValue: Normal, valueRowCount: 433}
      - {'@type': ValueCount, storedValue: Lots, valueRowCount: 21}
      frequentValuesComplete: true
    claim:
    - '@id': tables/team-attributes#col-buildupplaydribblingclass-description
      '@type': Claim
      statement: the dribbling class
      about: tables/team-attributes#col-buildupplaydribblingclass
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#team-attributes-buildupplaydribblingclass]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/team-attributes#col-buildupplaypassing
    '@type': Column
    name: buildupplaypassing
    belongsToTable: tables/team-attributes
    sqlType: bigint
    position: 9
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: team_attributes.buildupplaypassing
    evidence: [references/database-schema#team-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1458
      nullCount: 0
      distinctCount: 58
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 20
      maxValue: 80
    claim:
    - '@id': tables/team-attributes#col-buildupplaypassing-description
      '@type': Claim
      statement: affects passing distance and support from teammates
      about: tables/team-attributes#col-buildupplaypassing
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#team-attributes-buildupplaypassing]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/team-attributes#col-buildupplaypassing-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. It is a tactical attribute score on a fixed scale, so summing over rows is not meaningful.'
      about: tables/team-attributes#col-buildupplaypassing
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#team-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/team-attributes#col-buildupplaypassingclass
    '@type': Column
    name: buildupplaypassingclass
    belongsToTable: tables/team-attributes
    sqlType: text
    position: 10
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: team_attributes.buildupplaypassingclass
    evidence: [references/database-schema#team-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1458
      nullCount: 0
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Long
      maxValue: Short
      frequentValue:
      - {'@type': ValueCount, storedValue: Mixed, valueRowCount: 1236}
      - {'@type': ValueCount, storedValue: Short, valueRowCount: 128}
      - {'@type': ValueCount, storedValue: Long, valueRowCount: 94}
      frequentValuesComplete: true
    claim:
    - '@id': tables/team-attributes#col-buildupplaypassingclass-description
      '@type': Claim
      statement: the passing class
      about: tables/team-attributes#col-buildupplaypassingclass
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#team-attributes-buildupplaypassingclass]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/team-attributes#col-buildupplaypositioningclass
    '@type': Column
    name: buildupplaypositioningclass
    belongsToTable: tables/team-attributes
    sqlType: text
    position: 11
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: team_attributes.buildupplaypositioningclass
    evidence: [references/database-schema#team-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1458
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Free Form
      maxValue: Organised
      frequentValue:
      - {'@type': ValueCount, storedValue: Organised, valueRowCount: 1386}
      - {'@type': ValueCount, storedValue: Free Form, valueRowCount: 72}
      frequentValuesComplete: true
    claim:
    - '@id': tables/team-attributes#col-buildupplaypositioningclass-description
      '@type': Claim
      statement: A team's freedom of movement in the 1st two thirds of the pitch
      about: tables/team-attributes#col-buildupplaypositioningclass
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#team-attributes-buildupplaypositioningclass]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/team-attributes#col-chancecreationpassing
    '@type': Column
    name: chancecreationpassing
    belongsToTable: tables/team-attributes
    sqlType: bigint
    position: 12
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: team_attributes.chancecreationpassing
    evidence: [references/database-schema#team-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1458
      nullCount: 0
      distinctCount: 50
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 21
      maxValue: 80
    claim:
    - '@id': tables/team-attributes#col-chancecreationpassing-description
      '@type': Claim
      statement: Amount of risk in pass decision and run support
      about: tables/team-attributes#col-chancecreationpassing
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#team-attributes-chancecreationpassing]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/team-attributes#col-chancecreationpassing-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. It is a tactical attribute score on a fixed scale, so summing over rows is not meaningful.'
      about: tables/team-attributes#col-chancecreationpassing
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#team-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/team-attributes#col-chancecreationpassingclass
    '@type': Column
    name: chancecreationpassingclass
    belongsToTable: tables/team-attributes
    sqlType: text
    position: 13
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: team_attributes.chancecreationpassingclass
    evidence: [references/database-schema#team-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1458
      nullCount: 0
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Normal
      maxValue: Safe
      frequentValue:
      - {'@type': ValueCount, storedValue: Normal, valueRowCount: 1231}
      - {'@type': ValueCount, storedValue: Risky, valueRowCount: 171}
      - {'@type': ValueCount, storedValue: Safe, valueRowCount: 56}
      frequentValuesComplete: true
    claim:
    - '@id': tables/team-attributes#col-chancecreationpassingclass-description
      '@type': Claim
      statement: the chance creation passing class
      about: tables/team-attributes#col-chancecreationpassingclass
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#team-attributes-chancecreationpassingclass]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/team-attributes#col-chancecreationcrossing
    '@type': Column
    name: chancecreationcrossing
    belongsToTable: tables/team-attributes
    sqlType: bigint
    position: 14
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: team_attributes.chancecreationcrossing
    evidence: [references/database-schema#team-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1458
      nullCount: 0
      distinctCount: 56
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 20
      maxValue: 80
    claim:
    - '@id': tables/team-attributes#col-chancecreationcrossing-description
      '@type': Claim
      statement: The tendency / frequency of crosses into the box
      about: tables/team-attributes#col-chancecreationcrossing
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#team-attributes-chancecreationcrossing]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/team-attributes#col-chancecreationcrossing-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. It is a tactical attribute score on a fixed scale, so summing over rows is not meaningful.'
      about: tables/team-attributes#col-chancecreationcrossing
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#team-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/team-attributes#col-chancecreationcrossingclass
    '@type': Column
    name: chancecreationcrossingclass
    belongsToTable: tables/team-attributes
    sqlType: text
    position: 15
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: team_attributes.chancecreationcrossingclass
    evidence: [references/database-schema#team-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1458
      nullCount: 0
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Little
      maxValue: Normal
      frequentValue:
      - {'@type': ValueCount, storedValue: Normal, valueRowCount: 1195}
      - {'@type': ValueCount, storedValue: Lots, valueRowCount: 211}
      - {'@type': ValueCount, storedValue: Little, valueRowCount: 52}
      frequentValuesComplete: true
    claim:
    - '@id': tables/team-attributes#col-chancecreationcrossingclass-description
      '@type': Claim
      statement: the chance creation crossing class
      about: tables/team-attributes#col-chancecreationcrossingclass
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#team-attributes-chancecreationcrossingclass]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/team-attributes#col-chancecreationshooting
    '@type': Column
    name: chancecreationshooting
    belongsToTable: tables/team-attributes
    sqlType: bigint
    position: 16
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: team_attributes.chancecreationshooting
    evidence: [references/database-schema#team-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1458
      nullCount: 0
      distinctCount: 57
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 22
      maxValue: 80
      frequentValue:
      - {'@type': ValueCount, storedValue: 50, valueRowCount: 127}
      - {'@type': ValueCount, storedValue: 70, valueRowCount: 98}
      - {'@type': ValueCount, storedValue: 52, valueRowCount: 95}
      - {'@type': ValueCount, storedValue: 55, valueRowCount: 91}
      - {'@type': ValueCount, storedValue: 60, valueRowCount: 82}
      - {'@type': ValueCount, storedValue: 53, valueRowCount: 74}
      - {'@type': ValueCount, storedValue: 65, valueRowCount: 67}
      - {'@type': ValueCount, storedValue: 54, valueRowCount: 65}
      - {'@type': ValueCount, storedValue: 48, valueRowCount: 47}
      - {'@type': ValueCount, storedValue: 46, valueRowCount: 44}
      frequentValuesComplete: false
    claim:
    - '@id': tables/team-attributes#col-chancecreationshooting-description
      '@type': Claim
      statement: The tendency / frequency of shots taken
      about: tables/team-attributes#col-chancecreationshooting
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#team-attributes-chancecreationshooting]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/team-attributes#col-chancecreationshooting-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. It is a tactical attribute score on a fixed scale, so summing over rows is not meaningful.'
      about: tables/team-attributes#col-chancecreationshooting
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#team-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/team-attributes#col-chancecreationshootingclass
    '@type': Column
    name: chancecreationshootingclass
    belongsToTable: tables/team-attributes
    sqlType: text
    position: 17
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: team_attributes.chancecreationshootingclass
    evidence: [references/database-schema#team-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1458
      nullCount: 0
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Little
      maxValue: Normal
      frequentValue:
      - {'@type': ValueCount, storedValue: Normal, valueRowCount: 1224}
      - {'@type': ValueCount, storedValue: Lots, valueRowCount: 197}
      - {'@type': ValueCount, storedValue: Little, valueRowCount: 37}
      frequentValuesComplete: true
    claim:
    - '@id': tables/team-attributes#col-chancecreationshootingclass-description
      '@type': Claim
      statement: the chance creation shooting class
      about: tables/team-attributes#col-chancecreationshootingclass
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#team-attributes-chancecreationshootingclass]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/team-attributes#col-chancecreationpositioningclass
    '@type': Column
    name: chancecreationpositioningclass
    belongsToTable: tables/team-attributes
    sqlType: text
    position: 18
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: team_attributes.chancecreationpositioningclass
    evidence: [references/database-schema#team-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1458
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Free Form
      maxValue: Organised
      frequentValue:
      - {'@type': ValueCount, storedValue: Organised, valueRowCount: 1309}
      - {'@type': ValueCount, storedValue: Free Form, valueRowCount: 149}
      frequentValuesComplete: true
    claim:
    - '@id': tables/team-attributes#col-chancecreationpositioningclass-description
      '@type': Claim
      statement: A team’s freedom of movement in the final third of the pitch
      about: tables/team-attributes#col-chancecreationpositioningclass
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#team-attributes-chancecreationpositioningclass]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/team-attributes#col-defencepressure
    '@type': Column
    name: defencepressure
    belongsToTable: tables/team-attributes
    sqlType: bigint
    position: 19
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: team_attributes.defencepressure
    evidence: [references/database-schema#team-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1458
      nullCount: 0
      distinctCount: 48
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 23
      maxValue: 72
    claim:
    - '@id': tables/team-attributes#col-defencepressure-description
      '@type': Claim
      statement: Affects how high up the pitch the team will start pressuring
      about: tables/team-attributes#col-defencepressure
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#team-attributes-defencepressure]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/team-attributes#col-defencepressure-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. It is a tactical attribute score on a fixed scale, so summing over rows is not meaningful.'
      about: tables/team-attributes#col-defencepressure
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#team-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/team-attributes#col-defencepressureclass
    '@type': Column
    name: defencepressureclass
    belongsToTable: tables/team-attributes
    sqlType: text
    position: 20
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: team_attributes.defencepressureclass
    evidence: [references/database-schema#team-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1458
      nullCount: 0
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Deep
      maxValue: Medium
      frequentValue:
      - {'@type': ValueCount, storedValue: Medium, valueRowCount: 1243}
      - {'@type': ValueCount, storedValue: Deep, valueRowCount: 154}
      - {'@type': ValueCount, storedValue: High, valueRowCount: 61}
      frequentValuesComplete: true
    claim:
    - '@id': tables/team-attributes#col-defencepressureclass-description
      '@type': Claim
      statement: the defence pressure class
      about: tables/team-attributes#col-defencepressureclass
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#team-attributes-defencepressureclass]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/team-attributes#col-defenceaggression
    '@type': Column
    name: defenceaggression
    belongsToTable: tables/team-attributes
    sqlType: bigint
    position: 21
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: team_attributes.defenceaggression
    evidence: [references/database-schema#team-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1458
      nullCount: 0
      distinctCount: 47
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 24
      maxValue: 72
      frequentValue:
      - {'@type': ValueCount, storedValue: 45, valueRowCount: 130}
      - {'@type': ValueCount, storedValue: 47, valueRowCount: 88}
      - {'@type': ValueCount, storedValue: 50, valueRowCount: 85}
      - {'@type': ValueCount, storedValue: 70, valueRowCount: 85}
      - {'@type': ValueCount, storedValue: 55, valueRowCount: 73}
      - {'@type': ValueCount, storedValue: 44, valueRowCount: 70}
      - {'@type': ValueCount, storedValue: 48, valueRowCount: 68}
      - {'@type': ValueCount, storedValue: 30, valueRowCount: 62}
      - {'@type': ValueCount, storedValue: 60, valueRowCount: 61}
      - {'@type': ValueCount, storedValue: 43, valueRowCount: 60}
      frequentValuesComplete: false
    claim:
    - '@id': tables/team-attributes#col-defenceaggression-description
      '@type': Claim
      statement: Affect the team’s approach to tackling the ball possessor
      about: tables/team-attributes#col-defenceaggression
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#team-attributes-defenceaggression]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/team-attributes#col-defenceaggression-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. It is a tactical attribute score on a fixed scale, so summing over rows is not meaningful.'
      about: tables/team-attributes#col-defenceaggression
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#team-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/team-attributes#col-defenceaggressionclass
    '@type': Column
    name: defenceaggressionclass
    belongsToTable: tables/team-attributes
    sqlType: text
    position: 22
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: team_attributes.defenceaggressionclass
    evidence: [references/database-schema#team-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1458
      nullCount: 0
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Contain
      maxValue: Press
      frequentValue:
      - {'@type': ValueCount, storedValue: Press, valueRowCount: 1274}
      - {'@type': ValueCount, storedValue: Double, valueRowCount: 99}
      - {'@type': ValueCount, storedValue: Contain, valueRowCount: 85}
      frequentValuesComplete: true
    claim:
    - '@id': tables/team-attributes#col-defenceaggressionclass-description
      '@type': Claim
      statement: the defence aggression class
      about: tables/team-attributes#col-defenceaggressionclass
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#team-attributes-defenceaggressionclass]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/team-attributes#col-defenceteamwidth
    '@type': Column
    name: defenceteamwidth
    belongsToTable: tables/team-attributes
    sqlType: bigint
    position: 23
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: team_attributes.defenceteamwidth
    evidence: [references/database-schema#team-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1458
      nullCount: 0
      distinctCount: 43
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 29
      maxValue: 73
      frequentValue:
      - {'@type': ValueCount, storedValue: 50, valueRowCount: 142}
      - {'@type': ValueCount, storedValue: 52, valueRowCount: 100}
      - {'@type': ValueCount, storedValue: 53, valueRowCount: 76}
      - {'@type': ValueCount, storedValue: 55, valueRowCount: 75}
      - {'@type': ValueCount, storedValue: 65, valueRowCount: 71}
      - {'@type': ValueCount, storedValue: 70, valueRowCount: 71}
      - {'@type': ValueCount, storedValue: 49, valueRowCount: 62}
      - {'@type': ValueCount, storedValue: 51, valueRowCount: 61}
      - {'@type': ValueCount, storedValue: 54, valueRowCount: 58}
      - {'@type': ValueCount, storedValue: 48, valueRowCount: 57}
      frequentValuesComplete: false
    claim:
    - '@id': tables/team-attributes#col-defenceteamwidth-description
      '@type': Claim
      statement: Affects how much the team will shift to the ball side
      about: tables/team-attributes#col-defenceteamwidth
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#team-attributes-defenceteamwidth]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/team-attributes#col-defenceteamwidth-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. It is a tactical attribute score on a fixed scale, so summing over rows is not meaningful.'
      about: tables/team-attributes#col-defenceteamwidth
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#team-attributes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/team-attributes#col-defenceteamwidthclass
    '@type': Column
    name: defenceteamwidthclass
    belongsToTable: tables/team-attributes
    sqlType: text
    position: 24
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: team_attributes.defenceteamwidthclass
    evidence: [references/database-schema#team-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1458
      nullCount: 0
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Narrow
      maxValue: Wide
      frequentValue:
      - {'@type': ValueCount, storedValue: Normal, valueRowCount: 1286}
      - {'@type': ValueCount, storedValue: Wide, valueRowCount: 111}
      - {'@type': ValueCount, storedValue: Narrow, valueRowCount: 61}
      frequentValuesComplete: true
    claim:
    - '@id': tables/team-attributes#col-defenceteamwidthclass-description
      '@type': Claim
      statement: the defence team width class
      about: tables/team-attributes#col-defenceteamwidthclass
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#team-attributes-defenceteamwidthclass]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/team-attributes#col-defencedefenderlineclass
    '@type': Column
    name: defencedefenderlineclass
    belongsToTable: tables/team-attributes
    sqlType: text
    position: 25
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: team_attributes.defencedefenderlineclass
    evidence: [references/database-schema#team-attributes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1458
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Cover
      maxValue: Offside Trap
      frequentValue:
      - {'@type': ValueCount, storedValue: Cover, valueRowCount: 1362}
      - {'@type': ValueCount, storedValue: Offside Trap, valueRowCount: 96}
      frequentValuesComplete: true
    claim:
    - '@id': tables/team-attributes#col-defencedefenderlineclass-description
      '@type': Claim
      statement: Affects the shape and strategy of the defence
      about: tables/team-attributes#col-defencedefenderlineclass
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#team-attributes-defencedefenderlineclass]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [id]
foreignKey: [mappings/team-attributes-team-api-id-to-team]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 1458
claim:
- '@id': tables/team-attributes#row-meaning
  '@type': Claim
  statement: A row represents a snapshot of a team's tactical attributes (e.g., build-up play, chance creation, and defence settings) as recorded on a specific date.
  about: tables/team-attributes
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#team-attributes, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/team-attributes#table-description
  '@type': Claim
  statement: This table stores periodic attribute ratings for teams, capturing various tactical parameters such as build-up play speed, dribbling, passing, chance creation crossing and shooting, and defensive pressure, aggression, and width. Each row is associated with a team via team_api_id and team_fifa_api_id, and the date indicates when the attribute snapshot was taken. The attributes are likely derived from a football video game or simulation, with numeric scores and corresponding categorical classes.
  about: tables/team-attributes
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#team-attributes, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `team_attributes`

- **row meaning** (candidate, hypothesized, model-proposal): A row represents a snapshot of a team's tactical attributes (e.g., build-up play, chance creation, and defence settings) as recorded on a specific date.
- **table description** (candidate, hypothesized, model-proposal): This table stores periodic attribute ratings for teams, capturing various tactical parameters such as build-up play speed, dribbling, passing, chance creation crossing and shooting, and defensive pressure, aggression, and width. Each row is associated with a team via team_api_id and team_fifa_api_id, and the date indicates when the attribute snapshot was taken. The attributes are likely derived from a football video game or simulation, with numeric scores and corresponding categorical classes.

Each row is one [team attribute snapshot](../concepts/team-attribute-snapshot.md) (candidate): A team attribute snapshot is the tactical attributes of a team recorded on a specific date.

Rows: 1458.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | bigint | PK | 0 | 1458 | 1 | 1458 |  | the unique id for teams (accepted, documented, verbatim) |
| `team_fifa_api_id` | bigint | ref | 0 | 285 | 1 | 112513 |  | the id of the team fifa api (accepted, documented, verbatim) <br> refers to concept [team](../concepts/team.md): team whose attributes are recorded (FIFA API id) (candidate); a team is named by `team.team_long_name`, `team.team_short_name` |
| `team_api_id` | bigint | FK | 0 | 288 | 1601 | 274581 |  | the id of the team api (accepted, documented, verbatim) <br> refers to concept [team](../concepts/team.md): team whose attributes are recorded (API id) (candidate); a team is named by `team.team_long_name`, `team.team_short_name` |
| `date` | text |  | 0 | 6 | 2010-02-22 00:00:00 | 2015-09-10 00:00:00 | all 6 values: `2015-09-10 00:00:00` (245), `2011-02-22 00:00:00` (244), `2014-09-19 00:00:00` (244), `2012-02-22 00:00:00` (242), `2013-09-20 00:00:00` (242), `2010-02-22 00:00:00` (241) | The date on which the team's attribute snapshot was recorded, formatted as a timestamp. (candidate, documented, model-extraction, data check not-possible) Quote: “e.g. 2010-02-22 00:00:00” |
| `buildupplayspeed` | bigint |  | 0 | 57 | 20 | 80 |  | the speed in which attacks are put together (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. It is a tactical attribute score on a fixed scale, so summing over rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `buildupplayspeedclass` | text |  | 0 | 3 | Balanced | Slow | all 3 values: `Balanced` (1184), `Fast` (172), `Slow` (102) | the speed class (accepted, documented, verbatim) <br> documented codes: `Slow` = 1-33; `Balanced` = 34-66; `Fast` = 66-100 ([codes with quotes](../values/team-attributes-col-buildupplayspeedclass.md)) |
| `buildupplaydribbling` | bigint |  | 969 | 49 | 24 | 77 |  | the tendency/ frequency of dribbling (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. It is a tactical attribute score on a fixed scale, so summing over rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `buildupplaydribblingclass` | text |  | 0 | 3 | Little | Normal | all 3 values: `Little` (1004), `Normal` (433), `Lots` (21) | the dribbling class (accepted, documented, verbatim) <br> documented codes: `Little` = 1-33; `Normal` = 34-66; `Lots` = 66-100 ([codes with quotes](../values/team-attributes-col-buildupplaydribblingclass.md)) |
| `buildupplaypassing` | bigint |  | 0 | 58 | 20 | 80 |  | affects passing distance and support from teammates (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. It is a tactical attribute score on a fixed scale, so summing over rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `buildupplaypassingclass` | text |  | 0 | 3 | Long | Short | all 3 values: `Mixed` (1236), `Short` (128), `Long` (94) | the passing class (accepted, documented, verbatim) <br> documented codes: `Short` = 1-33; `Mixed` = 34-66; `Long` = 66-100 ([codes with quotes](../values/team-attributes-col-buildupplaypassingclass.md)) |
| `buildupplaypositioningclass` | text |  | 0 | 2 | Free Form | Organised | all 2 values: `Organised` (1386), `Free Form` (72) | A team's freedom of movement in the 1st two thirds of the pitch (accepted, documented, verbatim) <br> documented codes: `Organised`; `Free Form` ([codes with quotes](../values/team-attributes-col-buildupplaypositioningclass.md)) |
| `chancecreationpassing` | bigint |  | 0 | 50 | 21 | 80 |  | Amount of risk in pass decision and run support (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. It is a tactical attribute score on a fixed scale, so summing over rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `chancecreationpassingclass` | text |  | 0 | 3 | Normal | Safe | all 3 values: `Normal` (1231), `Risky` (171), `Safe` (56) | the chance creation passing class (accepted, documented, verbatim) <br> documented codes: `Safe` = 1-33; `Normal` = 34-66; `Risky` = 66-100 ([codes with quotes](../values/team-attributes-col-chancecreationpassingclass.md)) |
| `chancecreationcrossing` | bigint |  | 0 | 56 | 20 | 80 |  | The tendency / frequency of crosses into the box (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. It is a tactical attribute score on a fixed scale, so summing over rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `chancecreationcrossingclass` | text |  | 0 | 3 | Little | Normal | all 3 values: `Normal` (1195), `Lots` (211), `Little` (52) | the chance creation crossing class (accepted, documented, verbatim) <br> documented codes: `Little` = 1-33; `Normal` = 34-66; `Lots` = 66-100 (meaning disputed, see the values page) ([codes with quotes](../values/team-attributes-col-chancecreationcrossingclass.md)) |
| `chancecreationshooting` | bigint |  | 0 | 57 | 22 | 80 | 10 most frequent of 57 values, 54% of the non-NULL rows: `50` (127), `70` (98), `52` (95), `55` (91), `60` (82), `53` (74), `65` (67), `54` (65), `48` (47), `46` (44) | The tendency / frequency of shots taken (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. It is a tactical attribute score on a fixed scale, so summing over rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `chancecreationshootingclass` | text |  | 0 | 3 | Little | Normal | all 3 values: `Normal` (1224), `Lots` (197), `Little` (37) | the chance creation shooting class (accepted, documented, verbatim) <br> documented codes: `Little` = 1-33; `Normal` = 34-66; `Lots` = 66-100 (meaning disputed, see the values page) ([codes with quotes](../values/team-attributes-col-chancecreationshootingclass.md)) |
| `chancecreationpositioningclass` | text |  | 0 | 2 | Free Form | Organised | all 2 values: `Organised` (1309), `Free Form` (149) | A team’s freedom of movement in the final third of the pitch (accepted, documented, verbatim) <br> documented codes: `Organised`; `Free Form` ([codes with quotes](../values/team-attributes-col-chancecreationpositioningclass.md)) |
| `defencepressure` | bigint |  | 0 | 48 | 23 | 72 |  | Affects how high up the pitch the team will start pressuring (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. It is a tactical attribute score on a fixed scale, so summing over rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `defencepressureclass` | text |  | 0 | 3 | Deep | Medium | all 3 values: `Medium` (1243), `Deep` (154), `High` (61) | the defence pressure class (accepted, documented, verbatim) <br> documented codes: `Deep` = 1-33; `Medium` = 34-66; `High` = 66-100 (meaning disputed, see the values page) ([codes with quotes](../values/team-attributes-col-defencepressureclass.md)) |
| `defenceaggression` | bigint |  | 0 | 47 | 24 | 72 | 10 most frequent of 47 values, 53% of the non-NULL rows: `45` (130), `47` (88), `50` (85), `70` (85), `55` (73), `44` (70), `48` (68), `30` (62), `60` (61), `43` (60) | Affect the team’s approach to tackling the ball possessor (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. It is a tactical attribute score on a fixed scale, so summing over rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `defenceaggressionclass` | text |  | 0 | 3 | Contain | Press | all 3 values: `Press` (1274), `Double` (99), `Contain` (85) | the defence aggression class (accepted, documented, verbatim) <br> documented codes: `Contain` = 1-33; `Press` = 34-66; `Double` = 66-100 (meaning disputed, see the values page) ([codes with quotes](../values/team-attributes-col-defenceaggressionclass.md)) |
| `defenceteamwidth` | bigint |  | 0 | 43 | 29 | 73 | 10 most frequent of 43 values, 53% of the non-NULL rows: `50` (142), `52` (100), `53` (76), `55` (75), `65` (71), `70` (71), `49` (62), `51` (61), `54` (58), `48` (57) | Affects how much the team will shift to the ball side (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. It is a tactical attribute score on a fixed scale, so summing over rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `defenceteamwidthclass` | text |  | 0 | 3 | Narrow | Wide | all 3 values: `Normal` (1286), `Wide` (111), `Narrow` (61) | the defence team width class (accepted, documented, verbatim) <br> documented codes: `Narrow` = 1-33; `Normal` = 34-66; `Wide` = 66-100 (meaning disputed, see the values page) ([codes with quotes](../values/team-attributes-col-defenceteamwidthclass.md)) |
| `defencedefenderlineclass` | text |  | 0 | 2 | Cover | Offside Trap | all 2 values: `Cover` (1362), `Offside Trap` (96) | Affects the shape and strategy of the defence (accepted, documented, verbatim) <br> documented codes: `Cover`; `Offside Trap` ([codes with quotes](../values/team-attributes-col-defencedefenderlineclass.md)) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `date`: Stored as text in the date format YYYY-MM-DD hh:mm[:ss]; in the first 1000 non-NULL values.

Documented alternative names: `team_fifa_api_id`: team federation international football association api id

## Relationships

- [team_attributes.team_api_id → team.team_api_id](../mappings/team-attributes-team-api-id-to-team.md) (accepted, declared): *team (API id)* (inverse *attribute snapshots*), the `team` row is the team whose attributes are recorded (API id) ([team](../concepts/team.md))
- [team_attributes.team_fifa_api_id → team.team_fifa_api_id](../mappings/team-attributes-team-fifa-api-id-to-team.md) (accepted, original-schema): *team (FIFA API id)* (inverse *attribute snapshots*), the `team` row is the team whose attributes are recorded (FIFA API id) ([team](../concepts/team.md))

## Values and rules

- Values: [Codes of team_attributes.buildupplaydribblingclass](../values/team-attributes-col-buildupplaydribblingclass.md)
- Values: [Codes of team_attributes.buildupplaypassingclass](../values/team-attributes-col-buildupplaypassingclass.md)
- Values: [Codes of team_attributes.buildupplaypositioningclass](../values/team-attributes-col-buildupplaypositioningclass.md)
- Values: [Codes of team_attributes.buildupplayspeedclass](../values/team-attributes-col-buildupplayspeedclass.md)
- Values: [Codes of team_attributes.chancecreationcrossingclass](../values/team-attributes-col-chancecreationcrossingclass.md)
- Values: [Codes of team_attributes.chancecreationpassingclass](../values/team-attributes-col-chancecreationpassingclass.md)
- Values: [Codes of team_attributes.chancecreationpositioningclass](../values/team-attributes-col-chancecreationpositioningclass.md)
- Values: [Codes of team_attributes.chancecreationshootingclass](../values/team-attributes-col-chancecreationshootingclass.md)
- Values: [Codes of team_attributes.defenceaggressionclass](../values/team-attributes-col-defenceaggressionclass.md)
- Values: [Codes of team_attributes.defencedefenderlineclass](../values/team-attributes-col-defencedefenderlineclass.md)
- Values: [Codes of team_attributes.defencepressureclass](../values/team-attributes-col-defencepressureclass.md)
- Values: [Codes of team_attributes.defenceteamwidthclass](../values/team-attributes-col-defenceteamwidthclass.md)
- Rule: [buildUpPlayDribblingClass range classification](../rules/buildupplaydribblingclass-range-classification.md)
- Rule: [buildUpPlayPassingClass range classification](../rules/buildupplaypassingclass-range-classification.md)
- Rule: [buildUpPlaySpeedClass range classification](../rules/buildupplayspeedclass-range-classification.md)
- Rule: [chance creation crossing class](../rules/chance-creation-crossing-class.md)
- Rule: [chance creation passing class ranges](../rules/chance-creation-passing-class-ranges.md)
- Rule: [chance creation shooting class ranges](../rules/chance-creation-shooting-class-ranges.md)
- Rule: [defence aggression class](../rules/defence-aggression-class.md)
- Rule: [defence pressure class ranges](../rules/defence-pressure-class-ranges.md)
- Rule: [defence team width class](../rules/defence-team-width-class.md)
