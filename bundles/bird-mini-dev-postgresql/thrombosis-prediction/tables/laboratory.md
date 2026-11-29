---
type: table
title: laboratory
description: PostgreSQL table laboratory with 44 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': tables/laboratory
'@type': Table
isPartOf: ./
page: tables/laboratory.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://thrombosis-prediction/laboratory
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/laboratory#col-id
    '@type': Column
    name: id
    belongsToTable: tables/laboratory
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: false
    datatype: xsd:integer
    label: laboratory.id
    evidence: [references/database-schema#laboratory]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 0
      distinctCount: 302
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 27654
      maxValue: 5452747
    claim:
    - '@id': tables/laboratory#col-id-description
      '@type': Claim
      statement: identification of the patient
      about: tables/laboratory#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/laboratory#col-date
    '@type': Column
    name: date
    belongsToTable: tables/laboratory
    sqlType: date
    position: 2
    required: true
    declaredNotNull: false
    datatype: xsd:date
    label: laboratory.date
    evidence: [references/database-schema#laboratory]
    primaryKeyPosition: 2
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 0
      distinctCount: 3723
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '1981-01-27'
      maxValue: '1999-03-04'
    claim:
    - '@id': tables/laboratory#col-date-description
      '@type': Claim
      statement: Date of the laboratory tests (YYMMDD)
      about: tables/laboratory#col-date
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-date]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/laboratory#col-got
    '@type': Column
    name: got
    belongsToTable: tables/laboratory
    sqlType: bigint
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: laboratory.got
    evidence: [references/database-schema#laboratory]
    altLabel: AST glutamic oxaloacetic transaminase
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 2630
      distinctCount: 218
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 3
      maxValue: 21480
      frequentValue:
      - {'@type': ValueCount, storedValue: 16, valueRowCount: 712}
      - {'@type': ValueCount, storedValue: 18, valueRowCount: 698}
      - {'@type': ValueCount, storedValue: 15, valueRowCount: 657}
      - {'@type': ValueCount, storedValue: 17, valueRowCount: 650}
      - {'@type': ValueCount, storedValue: 19, valueRowCount: 650}
      - {'@type': ValueCount, storedValue: 20, valueRowCount: 648}
      - {'@type': ValueCount, storedValue: 14, valueRowCount: 573}
      - {'@type': ValueCount, storedValue: 21, valueRowCount: 552}
      - {'@type': ValueCount, storedValue: 22, valueRowCount: 502}
      - {'@type': ValueCount, storedValue: 23, valueRowCount: 442}
      frequentValuesComplete: false
    claim:
    - '@id': tables/laboratory#col-got-description
      '@type': Claim
      statement: AST glutamic oxaloacetic transaminase, an enzyme measured in blood; normal range is less than 60.
      about: tables/laboratory#col-got
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-got]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: AST glutamic oxaloacetic transaminase
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/laboratory#col-got-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. GOT is an enzyme concentration in blood; summing concentrations across rows is not meaningful.'
      about: tables/laboratory#col-got
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laboratory, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/laboratory#col-gpt
    '@type': Column
    name: gpt
    belongsToTable: tables/laboratory
    sqlType: bigint
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: laboratory.gpt
    evidence: [references/database-schema#laboratory]
    altLabel: ALT glutamic pyruvic transaminase
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 2634
      distinctCount: 302
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 4780
    claim:
    - '@id': tables/laboratory#col-gpt-description
      '@type': Claim
      statement: ALT glutamic pyruvic transaminase, an enzyme measured in blood; normal range is less than 60.
      about: tables/laboratory#col-gpt
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-gpt]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: ALT glutamic pyruvic transaminase
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/laboratory#col-gpt-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. GPT is an enzyme concentration in blood; summing concentrations across rows is not meaningful.'
      about: tables/laboratory#col-gpt
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laboratory, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/laboratory#col-ldh
    '@type': Column
    name: ldh
    belongsToTable: tables/laboratory
    sqlType: bigint
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: laboratory.ldh
    evidence: [references/database-schema#laboratory]
    altLabel: lactate dehydrogenase
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 2603
      distinctCount: 917
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 25
      maxValue: 67080
    claim:
    - '@id': tables/laboratory#col-ldh-description
      '@type': Claim
      statement: Lactate dehydrogenase, an enzyme; normal range is less than 500.
      about: tables/laboratory#col-ldh
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-ldh]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: lactate dehydrogenase
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/laboratory#col-ldh-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. LDH is an enzyme concentration in blood; summing concentrations across rows is not meaningful.'
      about: tables/laboratory#col-ldh
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laboratory, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/laboratory#col-alp
    '@type': Column
    name: alp
    belongsToTable: tables/laboratory
    sqlType: bigint
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: laboratory.alp
    evidence: [references/database-schema#laboratory]
    altLabel: alkaliphophatase
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 2757
      distinctCount: 532
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 11
      maxValue: 1308
    claim:
    - '@id': tables/laboratory#col-alp-description
      '@type': Claim
      statement: Alkaliphophatase (alkaline phosphatase), an enzyme; normal range is less than 300.
      about: tables/laboratory#col-alp
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-alp]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: alkaliphophatase
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/laboratory#col-alp-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. ALP is an enzyme concentration in blood; summing concentrations across rows is not meaningful.'
      about: tables/laboratory#col-alp
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laboratory, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/laboratory#col-tp
    '@type': Column
    name: tp
    belongsToTable: tables/laboratory
    sqlType: real
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: laboratory.tp
    evidence: [references/database-schema#laboratory]
    altLabel: total protein
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 2790
      distinctCount: 62
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '9.9', '@type': 'xsd:decimal'}
      frequentValue:
      - {'@type': ValueCount, storedValue: {'@value': '7.1', '@type': 'xsd:decimal'}, valueRowCount: 754}
      - {'@type': ValueCount, storedValue: {'@value': '7.0', '@type': 'xsd:decimal'}, valueRowCount: 692}
      - {'@type': ValueCount, storedValue: {'@value': '7.2', '@type': 'xsd:decimal'}, valueRowCount: 692}
      - {'@type': ValueCount, storedValue: {'@value': '7.3', '@type': 'xsd:decimal'}, valueRowCount: 655}
      - {'@type': ValueCount, storedValue: {'@value': '6.9', '@type': 'xsd:decimal'}, valueRowCount: 636}
      - {'@type': ValueCount, storedValue: {'@value': '6.8', '@type': 'xsd:decimal'}, valueRowCount: 630}
      - {'@type': ValueCount, storedValue: {'@value': '7.4', '@type': 'xsd:decimal'}, valueRowCount: 586}
      - {'@type': ValueCount, storedValue: {'@value': '7.5', '@type': 'xsd:decimal'}, valueRowCount: 569}
      - {'@type': ValueCount, storedValue: {'@value': '6.7', '@type': 'xsd:decimal'}, valueRowCount: 536}
      - {'@type': ValueCount, storedValue: {'@value': '7.6', '@type': 'xsd:decimal'}, valueRowCount: 499}
      frequentValuesComplete: false
    claim:
    - '@id': tables/laboratory#col-tp-description
      '@type': Claim
      statement: Total protein; normal range is between 6.0 and 8.5.
      about: tables/laboratory#col-tp
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-tp]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: total protein
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/laboratory#col-tp-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. TP is a protein concentration in blood; summing concentrations across rows is not meaningful.'
      about: tables/laboratory#col-tp
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laboratory, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/laboratory#col-alb
    '@type': Column
    name: alb
    belongsToTable: tables/laboratory
    sqlType: real
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: laboratory.alb
    evidence: [references/database-schema#laboratory]
    altLabel: albumin
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 2840
      distinctCount: 39
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '5.8', '@type': 'xsd:decimal'}
      frequentValue:
      - {'@type': ValueCount, storedValue: {'@value': '4.2', '@type': 'xsd:decimal'}, valueRowCount: 1058}
      - {'@type': ValueCount, storedValue: {'@value': '4.3', '@type': 'xsd:decimal'}, valueRowCount: 1047}
      - {'@type': ValueCount, storedValue: {'@value': '4.1', '@type': 'xsd:decimal'}, valueRowCount: 976}
      - {'@type': ValueCount, storedValue: {'@value': '4.0', '@type': 'xsd:decimal'}, valueRowCount: 926}
      - {'@type': ValueCount, storedValue: {'@value': '4.4', '@type': 'xsd:decimal'}, valueRowCount: 912}
      - {'@type': ValueCount, storedValue: {'@value': '3.9', '@type': 'xsd:decimal'}, valueRowCount: 846}
      - {'@type': ValueCount, storedValue: {'@value': '4.5', '@type': 'xsd:decimal'}, valueRowCount: 835}
      - {'@type': ValueCount, storedValue: {'@value': '4.6', '@type': 'xsd:decimal'}, valueRowCount: 663}
      - {'@type': ValueCount, storedValue: {'@value': '3.8', '@type': 'xsd:decimal'}, valueRowCount: 572}
      - {'@type': ValueCount, storedValue: {'@value': '4.7', '@type': 'xsd:decimal'}, valueRowCount: 544}
      frequentValuesComplete: false
    claim:
    - '@id': tables/laboratory#col-alb-description
      '@type': Claim
      statement: Albumin; normal range is between 3.5 and 5.5.
      about: tables/laboratory#col-alb
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-alb]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: albumin
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/laboratory#col-alb-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. ALB is a protein concentration in blood; summing concentrations across rows is not meaningful.'
      about: tables/laboratory#col-alb
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laboratory, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/laboratory#col-ua
    '@type': Column
    name: ua
    belongsToTable: tables/laboratory
    sqlType: real
    position: 9
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: laboratory.ua
    evidence: [references/database-schema#laboratory]
    altLabel: uric acid
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 2805
      distinctCount: 132
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '0.4', '@type': 'xsd:decimal'}
      maxValue: {'@value': '17.3', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/laboratory#col-ua-description
      '@type': Claim
      statement: Uric acid; normal range is greater than 8.0 for males and greater than 6.5 for females.
      about: tables/laboratory#col-ua
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-ua]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: uric acid
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/laboratory#col-ua-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. UA is a concentration of uric acid in blood; summing concentrations across rows is not meaningful.'
      about: tables/laboratory#col-ua
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laboratory, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/laboratory#col-un
    '@type': Column
    name: un
    belongsToTable: tables/laboratory
    sqlType: bigint
    position: 10
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: laboratory.un
    evidence: [references/database-schema#laboratory]
    altLabel: urea nitrogen
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 2670
      distinctCount: 108
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 152
      frequentValue:
      - {'@type': ValueCount, storedValue: 12, valueRowCount: 1112}
      - {'@type': ValueCount, storedValue: 13, valueRowCount: 1112}
      - {'@type': ValueCount, storedValue: 14, valueRowCount: 1050}
      - {'@type': ValueCount, storedValue: 11, valueRowCount: 1001}
      - {'@type': ValueCount, storedValue: 15, valueRowCount: 941}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 831}
      - {'@type': ValueCount, storedValue: 16, valueRowCount: 814}
      - {'@type': ValueCount, storedValue: 17, valueRowCount: 682}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 583}
      - {'@type': ValueCount, storedValue: 18, valueRowCount: 507}
      frequentValuesComplete: false
    claim:
    - '@id': tables/laboratory#col-un-description
      '@type': Claim
      statement: Urea nitrogen; normal range is less than 30.
      about: tables/laboratory#col-un
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-un]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: urea nitrogen
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/laboratory#col-un-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. UN is a concentration of urea nitrogen in blood; summing concentrations across rows is not meaningful.'
      about: tables/laboratory#col-un
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laboratory, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/laboratory#col-cre
    '@type': Column
    name: cre
    belongsToTable: tables/laboratory
    sqlType: real
    position: 11
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: laboratory.cre
    evidence: [references/database-schema#laboratory]
    altLabel: creatinine
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 2655
      distinctCount: 65
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '0.1', '@type': 'xsd:decimal'}
      maxValue: {'@value': '17.1', '@type': 'xsd:decimal'}
      frequentValue:
      - {'@type': ValueCount, storedValue: {'@value': '0.6', '@type': 'xsd:decimal'}, valueRowCount: 2325}
      - {'@type': ValueCount, storedValue: {'@value': '0.7', '@type': 'xsd:decimal'}, valueRowCount: 2253}
      - {'@type': ValueCount, storedValue: {'@value': '0.5', '@type': 'xsd:decimal'}, valueRowCount: 1542}
      - {'@type': ValueCount, storedValue: {'@value': '0.8', '@type': 'xsd:decimal'}, valueRowCount: 1515}
      - {'@type': ValueCount, storedValue: {'@value': '0.9', '@type': 'xsd:decimal'}, valueRowCount: 1073}
      - {'@type': ValueCount, storedValue: {'@value': '1.0', '@type': 'xsd:decimal'}, valueRowCount: 699}
      - {'@type': ValueCount, storedValue: {'@value': '0.4', '@type': 'xsd:decimal'}, valueRowCount: 488}
      - {'@type': ValueCount, storedValue: {'@value': '1.1', '@type': 'xsd:decimal'}, valueRowCount: 455}
      - {'@type': ValueCount, storedValue: {'@value': '1.2', '@type': 'xsd:decimal'}, valueRowCount: 216}
      - {'@type': ValueCount, storedValue: {'@value': '1.3', '@type': 'xsd:decimal'}, valueRowCount: 128}
      frequentValuesComplete: false
    claim:
    - '@id': tables/laboratory#col-cre-description
      '@type': Claim
      statement: Creatinine; normal range is less than 1.5.
      about: tables/laboratory#col-cre
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-cre]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: creatinine
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/laboratory#col-cre-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. CRE is a concentration of creatinine in blood; summing concentrations across rows is not meaningful.'
      about: tables/laboratory#col-cre
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laboratory, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/laboratory#col-t-bil
    '@type': Column
    name: T-BIL
    belongsToTable: tables/laboratory
    sqlType: real
    position: 12
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: laboratory.T-BIL
    evidence: [references/database-schema#laboratory]
    altLabel: total bilirubin
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 4287
      distinctCount: 40
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '0.1', '@type': 'xsd:decimal'}
      maxValue: {'@value': '7.9', '@type': 'xsd:decimal'}
      frequentValue:
      - {'@type': ValueCount, storedValue: {'@value': '0.4', '@type': 'xsd:decimal'}, valueRowCount: 2486}
      - {'@type': ValueCount, storedValue: {'@value': '0.5', '@type': 'xsd:decimal'}, valueRowCount: 1901}
      - {'@type': ValueCount, storedValue: {'@value': '0.3', '@type': 'xsd:decimal'}, valueRowCount: 1668}
      - {'@type': ValueCount, storedValue: {'@value': '0.6', '@type': 'xsd:decimal'}, valueRowCount: 1226}
      - {'@type': ValueCount, storedValue: {'@value': '0.7', '@type': 'xsd:decimal'}, valueRowCount: 742}
      - {'@type': ValueCount, storedValue: {'@value': '0.8', '@type': 'xsd:decimal'}, valueRowCount: 491}
      - {'@type': ValueCount, storedValue: {'@value': '0.2', '@type': 'xsd:decimal'}, valueRowCount: 308}
      - {'@type': ValueCount, storedValue: {'@value': '0.9', '@type': 'xsd:decimal'}, valueRowCount: 255}
      - {'@type': ValueCount, storedValue: {'@value': '1.0', '@type': 'xsd:decimal'}, valueRowCount: 179}
      - {'@type': ValueCount, storedValue: {'@value': '1.1', '@type': 'xsd:decimal'}, valueRowCount: 97}
      frequentValuesComplete: false
    claim:
    - '@id': tables/laboratory#col-t-bil-description
      '@type': Claim
      statement: Total bilirubin; normal range is less than 2.0.
      about: tables/laboratory#col-t-bil
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-t-bil]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: total bilirubin
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/laboratory#col-t-bil-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. T-BIL is a concentration of bilirubin in blood; summing concentrations across rows is not meaningful.'
      about: tables/laboratory#col-t-bil
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laboratory, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/laboratory#col-t-cho
    '@type': Column
    name: T-CHO
    belongsToTable: tables/laboratory
    sqlType: bigint
    position: 13
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: laboratory.T-CHO
    evidence: [references/database-schema#laboratory]
    altLabel: total cholesterol
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 3244
      distinctCount: 325
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 37
      maxValue: 568
    claim:
    - '@id': tables/laboratory#col-t-cho-description
      '@type': Claim
      statement: Total cholesterol; normal range is less than 250.
      about: tables/laboratory#col-t-cho
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-t-cho]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: total cholesterol
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/laboratory#col-t-cho-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. T-CHO is a concentration of cholesterol in blood; summing concentrations across rows is not meaningful.'
      about: tables/laboratory#col-t-cho
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laboratory, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/laboratory#col-tg
    '@type': Column
    name: tg
    belongsToTable: tables/laboratory
    sqlType: bigint
    position: 14
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: laboratory.tg
    evidence: [references/database-schema#laboratory]
    altLabel: triglyceride
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 7471
      distinctCount: 392
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 867
    claim:
    - '@id': tables/laboratory#col-tg-description
      '@type': Claim
      statement: Triglyceride; normal range is less than 200.
      about: tables/laboratory#col-tg
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-tg]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: triglyceride
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/laboratory#col-tg-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. TG is a concentration of triglycerides in blood; summing concentrations across rows is not meaningful.'
      about: tables/laboratory#col-tg
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laboratory, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/laboratory#col-cpk
    '@type': Column
    name: cpk
    belongsToTable: tables/laboratory
    sqlType: bigint
    position: 15
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: laboratory.cpk
    evidence: [references/database-schema#laboratory]
    altLabel: creatinine phosphokinase
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 8892
      distinctCount: 463
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 10835
    claim:
    - '@id': tables/laboratory#col-cpk-description
      '@type': Claim
      statement: Creatinine phosphokinase; normal range is less than 250.
      about: tables/laboratory#col-cpk
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-cpk]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: creatinine phosphokinase
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/laboratory#col-cpk-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. CPK is a laboratory concentration value measured per patient per date, so summing across rows is meaningful if the same unit applies.'
      about: tables/laboratory#col-cpk
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laboratory, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/laboratory#col-glu
    '@type': Column
    name: glu
    belongsToTable: tables/laboratory
    sqlType: bigint
    position: 16
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: laboratory.glu
    evidence: [references/database-schema#laboratory]
    altLabel: blood glucose
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 12203
      distinctCount: 208
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 62
      maxValue: 499
    claim:
    - '@id': tables/laboratory#col-glu-description
      '@type': Claim
      statement: Blood glucose; normal range is less than 180.
      about: tables/laboratory#col-glu
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-glu]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: blood glucose
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/laboratory#col-glu-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. GLU is a blood glucose concentration measured per patient per date, so summing across rows is meaningful if the same unit applies.'
      about: tables/laboratory#col-glu
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laboratory, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/laboratory#col-wbc
    '@type': Column
    name: wbc
    belongsToTable: tables/laboratory
    sqlType: real
    position: 17
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: laboratory.wbc
    evidence: [references/database-schema#laboratory]
    altLabel: White blood cell
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 1827
      distinctCount: 217
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '0.9', '@type': 'xsd:decimal'}
      maxValue: {'@value': '35.2', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/laboratory#col-wbc-description
      '@type': Claim
      statement: White blood cell count; normal range is between 3.5 and 9.0.
      about: tables/laboratory#col-wbc
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-wbc]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: White blood cell
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/laboratory#col-wbc-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. WBC is a white blood cell count measured per patient per date, so summing across rows is meaningful if the same unit applies.'
      about: tables/laboratory#col-wbc
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laboratory, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/laboratory#col-rbc
    '@type': Column
    name: rbc
    belongsToTable: tables/laboratory
    sqlType: real
    position: 18
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: laboratory.rbc
    evidence: [references/database-schema#laboratory]
    altLabel: Red blood cell
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 1827
      distinctCount: 56
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '0.4', '@type': 'xsd:decimal'}
      maxValue: {'@value': '6.6', '@type': 'xsd:decimal'}
      frequentValue:
      - {'@type': ValueCount, storedValue: {'@value': '4.4', '@type': 'xsd:decimal'}, valueRowCount: 1016}
      - {'@type': ValueCount, storedValue: {'@value': '4.2', '@type': 'xsd:decimal'}, valueRowCount: 891}
      - {'@type': ValueCount, storedValue: {'@value': '4.5', '@type': 'xsd:decimal'}, valueRowCount: 871}
      - {'@type': ValueCount, storedValue: {'@value': '4.3', '@type': 'xsd:decimal'}, valueRowCount: 840}
      - {'@type': ValueCount, storedValue: {'@value': '4.6', '@type': 'xsd:decimal'}, valueRowCount: 833}
      - {'@type': ValueCount, storedValue: {'@value': '4.1', '@type': 'xsd:decimal'}, valueRowCount: 801}
      - {'@type': ValueCount, storedValue: {'@value': '4.7', '@type': 'xsd:decimal'}, valueRowCount: 695}
      - {'@type': ValueCount, storedValue: {'@value': '4.0', '@type': 'xsd:decimal'}, valueRowCount: 688}
      - {'@type': ValueCount, storedValue: {'@value': '3.9', '@type': 'xsd:decimal'}, valueRowCount: 634}
      - {'@type': ValueCount, storedValue: {'@value': '4.8', '@type': 'xsd:decimal'}, valueRowCount: 629}
      frequentValuesComplete: false
    claim:
    - '@id': tables/laboratory#col-rbc-description
      '@type': Claim
      statement: Red blood cell count; normal range is between 3.5 and 6.0.
      about: tables/laboratory#col-rbc
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-rbc]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: Red blood cell
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/laboratory#col-rbc-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. RBC is a red blood cell count measured per patient per date, so summing across rows is meaningful if the same unit applies.'
      about: tables/laboratory#col-rbc
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laboratory, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/laboratory#col-hgb
    '@type': Column
    name: hgb
    belongsToTable: tables/laboratory
    sqlType: real
    position: 19
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: laboratory.hgb
    evidence: [references/database-schema#laboratory]
    altLabel: Hemoglobin
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 1827
      distinctCount: 138
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.3', '@type': 'xsd:decimal'}
      maxValue: {'@value': '18.9', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/laboratory#col-hgb-description
      '@type': Claim
      statement: Hemoglobin; normal range is between 10 and 17.
      about: tables/laboratory#col-hgb
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-hgb]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: Hemoglobin
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/laboratory#col-hgb-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. HGB is a hemoglobin concentration measured per patient per date, so summing across rows is meaningful if the same unit applies.'
      about: tables/laboratory#col-hgb
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laboratory, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/laboratory#col-hct
    '@type': Column
    name: hct
    belongsToTable: tables/laboratory
    sqlType: real
    position: 20
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: laboratory.hct
    evidence: [references/database-schema#laboratory]
    altLabel: Hematoclit
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 1827
      distinctCount: 363
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '3.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '56.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/laboratory#col-hct-description
      '@type': Claim
      statement: Hematoclit (hematocrit); normal range is between 29 and 52.
      about: tables/laboratory#col-hct
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-hct]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: Hematoclit
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/laboratory#col-hct-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. HCT is a hematocrit percentage measured per patient per date, so summing across rows is meaningful if the same unit applies.'
      about: tables/laboratory#col-hct
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laboratory, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/laboratory#col-plt
    '@type': Column
    name: plt
    belongsToTable: tables/laboratory
    sqlType: bigint
    position: 21
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: laboratory.plt
    evidence: [references/database-schema#laboratory]
    altLabel: platelet
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 2621
      distinctCount: 657
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 5
      maxValue: 5844
    claim:
    - '@id': tables/laboratory#col-plt-description
      '@type': Claim
      statement: Platelet count; normal range is between 100 and 400.
      about: tables/laboratory#col-plt
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-plt]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: platelet
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/laboratory#col-plt-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. PLT is a platelet count measured per patient per date, so summing across rows is meaningful if the same unit applies.'
      about: tables/laboratory#col-plt
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laboratory, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/laboratory#col-pt
    '@type': Column
    name: pt
    belongsToTable: tables/laboratory
    sqlType: real
    position: 22
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: laboratory.pt
    evidence: [references/database-schema#laboratory]
    altLabel: prothrombin time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 13287
      distinctCount: 104
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '10.1', '@type': 'xsd:decimal'}
      maxValue: {'@value': '27.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/laboratory#col-pt-description
      '@type': Claim
      statement: Prothrombin time; normal range is less than 14.
      about: tables/laboratory#col-pt
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-pt]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: prothrombin time
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/laboratory#col-pt-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. PT is a prothrombin time measured per patient per date, so summing across rows is meaningful if the same unit applies.'
      about: tables/laboratory#col-pt
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laboratory, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/laboratory#col-aptt
    '@type': Column
    name: aptt
    belongsToTable: tables/laboratory
    sqlType: bigint
    position: 23
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: laboratory.aptt
    evidence: [references/database-schema#laboratory]
    altLabel: activated partial prothrombin time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 13857
      distinctCount: 27
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 57
      maxValue: 146
    claim:
    - '@id': tables/laboratory#col-aptt-description
      '@type': Claim
      statement: Activated partial prothrombin time; normal range is less than 45.
      about: tables/laboratory#col-aptt
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-aptt]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: activated partial prothrombin time
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/laboratory#col-aptt-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. APTT is an activated partial prothrombin time measured per patient per date, so summing across rows is meaningful if the same unit applies.'
      about: tables/laboratory#col-aptt
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laboratory, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/laboratory#col-fg
    '@type': Column
    name: fg
    belongsToTable: tables/laboratory
    sqlType: real
    position: 24
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: laboratory.fg
    evidence: [references/database-schema#laboratory]
    altLabel: fibrinogen
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 13453
      distinctCount: 279
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '23.8', '@type': 'xsd:decimal'}
      maxValue: {'@value': '106.5', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/laboratory#col-fg-description
      '@type': Claim
      statement: Fibrinogen; normal range is between 150 and 450.
      about: tables/laboratory#col-fg
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-fg]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: fibrinogen
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/laboratory#col-fg-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. FG is a fibrinogen concentration measured per patient per date, so summing across rows is meaningful if the same unit applies.'
      about: tables/laboratory#col-fg
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laboratory, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/laboratory#col-pic
    '@type': Column
    name: pic
    belongsToTable: tables/laboratory
    sqlType: bigint
    position: 25
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: laboratory.pic
    evidence: [references/database-schema#laboratory]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 13832
      distinctCount: 63
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 114
      maxValue: 700
    claim:
    - '@id': tables/laboratory#col-pic-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. PIC is a laboratory value measured per patient per date, so summing across rows is meaningful if the same unit applies.'
      about: tables/laboratory#col-pic
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laboratory, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/laboratory#col-tat
    '@type': Column
    name: tat
    belongsToTable: tables/laboratory
    sqlType: bigint
    position: 26
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: laboratory.tat
    evidence: [references/database-schema#laboratory]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 13766
      distinctCount: 82
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 63
      maxValue: 183
    claim:
    - '@id': tables/laboratory#col-tat-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. TAT is a laboratory value measured per patient per date, so summing across rows is meaningful if the same unit applies.'
      about: tables/laboratory#col-tat
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laboratory, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/laboratory#col-tat2
    '@type': Column
    name: tat2
    belongsToTable: tables/laboratory
    sqlType: bigint
    position: 27
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: laboratory.tat2
    evidence: [references/database-schema#laboratory]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 13789
      distinctCount: 60
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 59
      maxValue: 155
    claim:
    - '@id': tables/laboratory#col-tat2-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. TAT2 is a laboratory test result value, a quantity that can be summed over rows of the same test.'
      about: tables/laboratory#col-tat2
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laboratory, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/laboratory#col-u-pro
    '@type': Column
    name: U-PRO
    belongsToTable: tables/laboratory
    sqlType: text
    position: 28
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: laboratory.U-PRO
    evidence: [references/database-schema#laboratory]
    altLabel: proteinuria
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 4241
      distinctCount: 16
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '%%'
      maxValue: TR
      frequentValue:
      - {'@type': ValueCount, storedValue: '-', valueRowCount: 4579}
      - {'@type': ValueCount, storedValue: '0', valueRowCount: 2748}
      - {'@type': ValueCount, storedValue: TR, valueRowCount: 866}
      - {'@type': ValueCount, storedValue: '30', valueRowCount: 398}
      - {'@type': ValueCount, storedValue: '1', valueRowCount: 319}
      - {'@type': ValueCount, storedValue: '2', valueRowCount: 313}
      - {'@type': ValueCount, storedValue: '3', valueRowCount: 148}
      - {'@type': ValueCount, storedValue: '100', valueRowCount: 138}
      - {'@type': ValueCount, storedValue: '300', valueRowCount: 57}
      - {'@type': ValueCount, storedValue: '-15', valueRowCount: 37}
      frequentValuesComplete: false
    claim:
    - '@id': tables/laboratory#col-u-pro-description
      '@type': Claim
      statement: Proteinuria; normal range is between 0 and 30.
      about: tables/laboratory#col-u-pro
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-u-pro]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: proteinuria
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/laboratory#col-igg
    '@type': Column
    name: igg
    belongsToTable: tables/laboratory
    sqlType: bigint
    position: 29
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: laboratory.igg
    evidence: [references/database-schema#laboratory]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 11228
      distinctCount: 1516
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 3
      maxValue: 6510
    claim:
    - '@id': tables/laboratory#col-igg-description
      '@type': Claim
      statement: Ig G (immunoglobulin G); normal range is between 900 and 2000.
      about: tables/laboratory#col-igg
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laboratory, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/laboratory#col-igg-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. IGG is a laboratory test result value, a quantity that can be summed over rows of the same test.'
      about: tables/laboratory#col-igg
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laboratory, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/laboratory#col-iga
    '@type': Column
    name: iga
    belongsToTable: tables/laboratory
    sqlType: bigint
    position: 30
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: laboratory.iga
    evidence: [references/database-schema#laboratory]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 11228
      distinctCount: 682
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 1765
    claim:
    - '@id': tables/laboratory#col-iga-description
      '@type': Claim
      statement: Ig A (immunoglobulin A); normal range is between 80 and 500.
      about: tables/laboratory#col-iga
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laboratory, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/laboratory#col-iga-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. IGA is a laboratory test result value, a quantity that can be summed over rows of the same test.'
      about: tables/laboratory#col-iga
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laboratory, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/laboratory#col-igm
    '@type': Column
    name: igm
    belongsToTable: tables/laboratory
    sqlType: bigint
    position: 31
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: laboratory.igm
    evidence: [references/database-schema#laboratory]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 11230
      distinctCount: 487
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 1573
    claim:
    - '@id': tables/laboratory#col-igm-description
      '@type': Claim
      statement: Ig M (immunoglobulin M); normal range is between 40 and 400.
      about: tables/laboratory#col-igm
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laboratory, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/laboratory#col-igm-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. IGM is a laboratory test result value, a quantity that can be summed over rows of the same test.'
      about: tables/laboratory#col-igm
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laboratory, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/laboratory#col-crp
    '@type': Column
    name: crp
    belongsToTable: tables/laboratory
    sqlType: text
    position: 32
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: laboratory.crp
    evidence: [references/database-schema#laboratory]
    altLabel: C-reactive protein
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 2453
      distinctCount: 211
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: +
      maxValue: M
      frequentValue:
      - {'@type': ValueCount, storedValue: '-', valueRowCount: 2991}
      - {'@type': ValueCount, storedValue: <0.3, valueRowCount: 2355}
      - {'@type': ValueCount, storedValue: <0.2, valueRowCount: 1224}
      - {'@type': ValueCount, storedValue: +, valueRowCount: 693}
      - {'@type': ValueCount, storedValue: 2+, valueRowCount: 476}
      - {'@type': ValueCount, storedValue: <0.002, valueRowCount: 277}
      - {'@type': ValueCount, storedValue: '0.4', valueRowCount: 231}
      - {'@type': ValueCount, storedValue: '0.3', valueRowCount: 226}
      - {'@type': ValueCount, storedValue: <0.1, valueRowCount: 216}
      - {'@type': ValueCount, storedValue: 3+, valueRowCount: 184}
      frequentValuesComplete: false
    claim:
    - '@id': tables/laboratory#col-crp-description
      '@type': Claim
      statement: C-reactive protein; normal range is negative, +-, or less than 1.0.
      about: tables/laboratory#col-crp
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-crp]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: C-reactive protein
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/laboratory#col-ra
    '@type': Column
    name: ra
    belongsToTable: tables/laboratory
    sqlType: text
    position: 33
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: laboratory.ra
    evidence: [references/database-schema#laboratory]
    altLabel: Rhuematoid Factor
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 11053
      distinctCount: 5
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: +
      maxValue: 7-
      frequentValue:
      - {'@type': ValueCount, storedValue: '-', valueRowCount: 1684}
      - {'@type': ValueCount, storedValue: +, valueRowCount: 658}
      - {'@type': ValueCount, storedValue: 2+, valueRowCount: 323}
      - {'@type': ValueCount, storedValue: +-, valueRowCount: 189}
      - {'@type': ValueCount, storedValue: 7-, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/laboratory#col-ra-description
      '@type': Claim
      statement: Rhuematoid Factor (rheumatoid factor); normal range is negative or +-.
      about: tables/laboratory#col-ra
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-ra]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: Rhuematoid Factor
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/laboratory#col-rf
    '@type': Column
    name: rf
    belongsToTable: tables/laboratory
    sqlType: text
    position: 34
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: laboratory.rf
    evidence: [references/database-schema#laboratory]
    altLabel: RAHA
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 10571
      distinctCount: 903
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: <10
      maxValue: '999'
      description: 'Stored as text in 4 forms (of 3337 non-NULL rows): like `<20.5` (1144 rows), like `<40` (791 rows), like `26.8` (754 rows), like `40` (646 rows). Min and Max compare these values as text, not by size.'
      frequentValue:
      - {'@type': ValueCount, storedValue: <40, valueRowCount: 606}
      - {'@type': ValueCount, storedValue: <20.5, valueRowCount: 187}
      - {'@type': ValueCount, storedValue: <19.5, valueRowCount: 163}
      frequentValuesComplete: false
    claim:
    - '@id': tables/laboratory#col-rf-description
      '@type': Claim
      statement: RAHA (rheumatoid arthritis hemagglutination assay); normal range is less than 20.
      about: tables/laboratory#col-rf
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-rf]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: RAHA
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/laboratory#col-c3
    '@type': Column
    name: c3
    belongsToTable: tables/laboratory
    sqlType: bigint
    position: 35
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: laboratory.c3
    evidence: [references/database-schema#laboratory]
    altLabel: complement 3
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 8447
      distinctCount: 151
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 15
      maxValue: 196
    claim:
    - '@id': tables/laboratory#col-c3-description
      '@type': Claim
      statement: Complement 3; normal range is greater than 35.
      about: tables/laboratory#col-c3
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-c3]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: complement 3
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/laboratory#col-c3-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. C3 is a laboratory test result value, a quantity that can be summed over rows of the same test.'
      about: tables/laboratory#col-c3
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laboratory, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/laboratory#col-c4
    '@type': Column
    name: c4
    belongsToTable: tables/laboratory
    sqlType: bigint
    position: 36
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: laboratory.c4
    evidence: [references/database-schema#laboratory]
    altLabel: complement 4
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 8447
      distinctCount: 62
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 3
      maxValue: 80
    claim:
    - '@id': tables/laboratory#col-c4-description
      '@type': Claim
      statement: Complement 4; normal range is greater than 10.
      about: tables/laboratory#col-c4
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-c4]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: complement 4
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/laboratory#col-c4-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. C4 is a laboratory test result value, a quantity that can be summed over rows of the same test.'
      about: tables/laboratory#col-c4
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laboratory, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/laboratory#col-rnp
    '@type': Column
    name: rnp
    belongsToTable: tables/laboratory
    sqlType: text
    position: 37
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: laboratory.rnp
    evidence: [references/database-schema#laboratory]
    altLabel: anti-ribonuclear protein
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 13765
      distinctCount: 8
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '0'
      maxValue: negative
      frequentValue:
      - {'@type': ValueCount, storedValue: '0', valueRowCount: 72}
      - {'@type': ValueCount, storedValue: negative, valueRowCount: 22}
      - {'@type': ValueCount, storedValue: '4', valueRowCount: 14}
      - {'@type': ValueCount, storedValue: '1', valueRowCount: 10}
      - {'@type': ValueCount, storedValue: '16', valueRowCount: 10}
      - {'@type': ValueCount, storedValue: '64', valueRowCount: 8}
      - {'@type': ValueCount, storedValue: '256', valueRowCount: 6}
      - {'@type': ValueCount, storedValue: '15', valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/laboratory#col-rnp-description
      '@type': Claim
      statement: Anti-ribonuclear protein; normal range is negative or +-.
      about: tables/laboratory#col-rnp
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-rnp]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: anti-ribonuclear protein
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/laboratory#col-sm
    '@type': Column
    name: sm
    belongsToTable: tables/laboratory
    sqlType: text
    position: 38
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: laboratory.sm
    evidence: [references/database-schema#laboratory]
    altLabel: anti-SM
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 13780
      distinctCount: 5
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '0'
      maxValue: negative
      frequentValue:
      - {'@type': ValueCount, storedValue: '0', valueRowCount: 102}
      - {'@type': ValueCount, storedValue: negative, valueRowCount: 20}
      - {'@type': ValueCount, storedValue: '1', valueRowCount: 4}
      - {'@type': ValueCount, storedValue: '2', valueRowCount: 1}
      - {'@type': ValueCount, storedValue: '8', valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/laboratory#col-sm-description
      '@type': Claim
      statement: Anti-SM; normal range is negative or +-.
      about: tables/laboratory#col-sm
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-sm]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: anti-SM
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/laboratory#col-sc170
    '@type': Column
    name: sc170
    belongsToTable: tables/laboratory
    sqlType: text
    position: 39
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: laboratory.sc170
    evidence: [references/database-schema#laboratory]
    altLabel: anti-scl70
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 13880
      distinctCount: 5
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '0'
      maxValue: negative
      frequentValue:
      - {'@type': ValueCount, storedValue: '0', valueRowCount: 12}
      - {'@type': ValueCount, storedValue: negative, valueRowCount: 12}
      - {'@type': ValueCount, storedValue: '4', valueRowCount: 2}
      - {'@type': ValueCount, storedValue: '1', valueRowCount: 1}
      - {'@type': ValueCount, storedValue: '16', valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/laboratory#col-sc170-description
      '@type': Claim
      statement: Anti-scl70; normal range is negative or +-.
      about: tables/laboratory#col-sc170
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-sc170]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: anti-scl70
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/laboratory#col-ssa
    '@type': Column
    name: ssa
    belongsToTable: tables/laboratory
    sqlType: text
    position: 40
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: laboratory.ssa
    evidence: [references/database-schema#laboratory]
    altLabel: anti-SSA
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 13809
      distinctCount: 7
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '0'
      maxValue: negative
      frequentValue:
      - {'@type': ValueCount, storedValue: '0', valueRowCount: 41}
      - {'@type': ValueCount, storedValue: negative, valueRowCount: 27}
      - {'@type': ValueCount, storedValue: '16', valueRowCount: 11}
      - {'@type': ValueCount, storedValue: '64', valueRowCount: 8}
      - {'@type': ValueCount, storedValue: '1', valueRowCount: 5}
      - {'@type': ValueCount, storedValue: '4', valueRowCount: 5}
      - {'@type': ValueCount, storedValue: '256', valueRowCount: 2}
      frequentValuesComplete: true
    claim:
    - '@id': tables/laboratory#col-ssa-description
      '@type': Claim
      statement: Anti-SSA; normal range is negative or +-.
      about: tables/laboratory#col-ssa
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-ssa]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: anti-SSA
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/laboratory#col-ssb
    '@type': Column
    name: ssb
    belongsToTable: tables/laboratory
    sqlType: text
    position: 41
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: laboratory.ssb
    evidence: [references/database-schema#laboratory]
    altLabel: anti-SSB
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 13815
      distinctCount: 6
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '0'
      maxValue: negative
      frequentValue:
      - {'@type': ValueCount, storedValue: '0', valueRowCount: 58}
      - {'@type': ValueCount, storedValue: negative, valueRowCount: 30}
      - {'@type': ValueCount, storedValue: '32', valueRowCount: 2}
      - {'@type': ValueCount, storedValue: '1', valueRowCount: 1}
      - {'@type': ValueCount, storedValue: '2', valueRowCount: 1}
      - {'@type': ValueCount, storedValue: '8', valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/laboratory#col-ssb-description
      '@type': Claim
      statement: Anti-SSB; normal range is negative or +-.
      about: tables/laboratory#col-ssb
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-ssb]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: anti-SSB
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/laboratory#col-centromea
    '@type': Column
    name: centromea
    belongsToTable: tables/laboratory
    sqlType: text
    position: 42
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: laboratory.centromea
    evidence: [references/database-schema#laboratory]
    altLabel: anti-centromere
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 13893
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '0'
      maxValue: negative
      frequentValue:
      - {'@type': ValueCount, storedValue: '0', valueRowCount: 11}
      - {'@type': ValueCount, storedValue: negative, valueRowCount: 4}
      frequentValuesComplete: true
    claim:
    - '@id': tables/laboratory#col-centromea-description
      '@type': Claim
      statement: Anti-centromere; normal range is negative or +-.
      about: tables/laboratory#col-centromea
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-centromea]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: anti-centromere
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/laboratory#col-dna
    '@type': Column
    name: dna
    belongsToTable: tables/laboratory
    sqlType: text
    position: 43
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: laboratory.dna
    evidence: [references/database-schema#laboratory]
    altLabel: anti-DNA
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 13839
      distinctCount: 66
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '0.56'
      maxValue: '9.88'
      description: 'Stored as text: number stored as text; in the first 69 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
    claim:
    - '@id': tables/laboratory#col-dna-description
      '@type': Claim
      statement: Anti-DNA; normal range is less than 8.
      about: tables/laboratory#col-dna
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-dna]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: anti-DNA
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/laboratory#col-dna-ii
    '@type': Column
    name: DNA-II
    belongsToTable: tables/laboratory
    sqlType: bigint
    position: 44
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: laboratory.DNA-II
    evidence: [references/database-schema#laboratory]
    altLabel: anti-DNA
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 13908
      nullCount: 13908
      distinctCount: 0
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
    claim:
    - '@id': tables/laboratory#col-dna-ii-description
      '@type': Claim
      statement: Anti-DNA; normal range is less than 8.
      about: tables/laboratory#col-dna-ii
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#laboratory-dna-ii]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: anti-DNA
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/laboratory#col-dna-ii-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. DNA-II is a laboratory test result value, a quantity that can be summed over rows of the same test.'
      about: tables/laboratory#col-dna-ii
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#laboratory, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [id, date]
foreignKey: [mappings/laboratory-id-to-patient]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 13908
claim:
- '@id': tables/laboratory#row-meaning
  '@type': Claim
  statement: Each row represents the laboratory test results for a specific patient on a specific date.
  about: tables/laboratory
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#laboratory, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/laboratory#table-description
  '@type': Claim
  statement: This table stores laboratory test results for patients, with each row containing measurements from a single blood or urine test panel taken on a given date. The table includes a wide range of biochemical, hematological, and immunological parameters, as well as some qualitative results. The primary key is the combination of patient ID and test date, and each row is linked to a patient in the Patient table.
  about: tables/laboratory
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#laboratory, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/laboratory#gap-5
  '@type': KnowledgeGap
  label: Units of laboratory measurements
  description: Which units do the laboratory measurement columns `laboratory.tp`, `laboratory.alb`, `laboratory.ua`, `laboratory.cre`, `laboratory.T-BIL`, `laboratory.wbc`, `laboratory.rbc`, `laboratory.hgb`, `laboratory.hct`, `laboratory.pt`, and `laboratory.fg` use?
  scope: scopes/snapshot-v1
  about: [tables/laboratory#col-tp, tables/laboratory#col-alb, tables/laboratory#col-ua, tables/laboratory#col-cre, tables/laboratory#col-t-bil, tables/laboratory#col-wbc, tables/laboratory#col-rbc, tables/laboratory#col-hgb, tables/laboratory#col-hct, tables/laboratory#col-pt, tables/laboratory#col-fg]
- '@id': tables/laboratory#gap-6
  '@type': KnowledgeGap
  label: Meaning of coded laboratory values
  description: What do the text values in `laboratory.U-PRO`, `laboratory.ra`, `laboratory.rnp`, `laboratory.sm`, `laboratory.sc170`, `laboratory.ssa`, `laboratory.ssb`, and `laboratory.centromea` represent (e.g., negative/positive scale, titer, or other codes)?
  scope: scopes/snapshot-v1
  about: [tables/laboratory#col-u-pro, tables/laboratory#col-ra, tables/laboratory#col-rnp, tables/laboratory#col-sm, tables/laboratory#col-sc170, tables/laboratory#col-ssa, tables/laboratory#col-ssb, tables/laboratory#col-centromea]
- '@id': tables/laboratory#gap-7
  '@type': KnowledgeGap
  label: Meaning of PIC, TAT, TAT2 values
  description: What do the values in `laboratory.pic`, `laboratory.tat`, and `laboratory.tat2` measure, and in which units?
  scope: scopes/snapshot-v1
  about: [tables/laboratory#col-pic, tables/laboratory#col-tat, tables/laboratory#col-tat2]
---

# Table `laboratory`

- **row meaning** (candidate, hypothesized, model-proposal): Each row represents the laboratory test results for a specific patient on a specific date.
- **table description** (candidate, hypothesized, model-proposal): This table stores laboratory test results for patients, with each row containing measurements from a single blood or urine test panel taken on a given date. The table includes a wide range of biochemical, hematological, and immunological parameters, as well as some qualitative results. The primary key is the combination of patient ID and test date, and each row is linked to a patient in the Patient table.

Each row is one [laboratory test result set](../concepts/laboratory-test-result-set.md) (candidate): A laboratory test result set is the collection of laboratory test values for a specific patient on a specific date.

Rows: 13908.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | bigint | PK, FK | 0 | 302 | 27654 | 5452747 |  | identification of the patient (accepted, documented, verbatim) <br> refers to concept [patient](../concepts/patient.md): patient whose laboratory tests were performed (candidate) |
| `date` | date | PK | 0 | 3723 | 1981-01-27 | 1999-03-04 |  | Date of the laboratory tests (YYMMDD) (accepted, documented, verbatim) |
| `got` | bigint |  | 2630 | 218 | 3 | 21480 | 10 most frequent of 218 values, 53% of the non-NULL rows: `16` (712), `18` (698), `15` (657), `17` (650), `19` (650), `20` (648), `14` (573), `21` (552), `22` (502), `23` (442) | AST glutamic oxaloacetic transaminase, an enzyme measured in blood; normal range is less than 60. (candidate, documented, model-extraction, data check not-possible) Quote: “AST glutamic oxaloacetic transaminase” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. GOT is an enzyme concentration in blood; summing concentrations across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `gpt` | bigint |  | 2634 | 302 | 1 | 4780 |  | ALT glutamic pyruvic transaminase, an enzyme measured in blood; normal range is less than 60. (candidate, documented, model-extraction, data check not-possible) Quote: “ALT glutamic pyruvic transaminase” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. GPT is an enzyme concentration in blood; summing concentrations across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `ldh` | bigint |  | 2603 | 917 | 25 | 67080 |  | Lactate dehydrogenase, an enzyme; normal range is less than 500. (candidate, documented, model-extraction, data check not-possible) Quote: “lactate dehydrogenase” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. LDH is an enzyme concentration in blood; summing concentrations across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `alp` | bigint |  | 2757 | 532 | 11 | 1308 |  | Alkaliphophatase (alkaline phosphatase), an enzyme; normal range is less than 300. (candidate, documented, model-extraction, data check not-possible) Quote: “alkaliphophatase” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. ALP is an enzyme concentration in blood; summing concentrations across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `tp` | real |  | 2790 | 62 | 0.0 | 9.9 | 10 most frequent of 62 values, 56% of the non-NULL rows: `7.1` (754), `7.0` (692), `7.2` (692), `7.3` (655), `6.9` (636), `6.8` (630), `7.4` (586), `7.5` (569), `6.7` (536), `7.6` (499) | Total protein; normal range is between 6.0 and 8.5. (candidate, documented, model-extraction, data check not-possible) Quote: “total protein” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. TP is a protein concentration in blood; summing concentrations across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `alb` | real |  | 2840 | 39 | 1.0 | 5.8 | 10 most frequent of 39 values, 75% of the non-NULL rows: `4.2` (1058), `4.3` (1047), `4.1` (976), `4.0` (926), `4.4` (912), `3.9` (846), `4.5` (835), `4.6` (663), `3.8` (572), `4.7` (544) | Albumin; normal range is between 3.5 and 5.5. (candidate, documented, model-extraction, data check not-possible) Quote: “albumin” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. ALB is a protein concentration in blood; summing concentrations across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `ua` | real |  | 2805 | 132 | 0.4 | 17.3 |  | Uric acid; normal range is greater than 8.0 for males and greater than 6.5 for females. (candidate, documented, model-extraction, data check not-possible) Quote: “uric acid” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. UA is a concentration of uric acid in blood; summing concentrations across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `un` | bigint |  | 2670 | 108 | 0 | 152 | 10 most frequent of 108 values, 76% of the non-NULL rows: `12` (1112), `13` (1112), `14` (1050), `11` (1001), `15` (941), `10` (831), `16` (814), `17` (682), `9` (583), `18` (507) | Urea nitrogen; normal range is less than 30. (candidate, documented, model-extraction, data check not-possible) Quote: “urea nitrogen” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. UN is a concentration of urea nitrogen in blood; summing concentrations across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `cre` | real |  | 2655 | 65 | 0.1 | 17.1 | 10 most frequent of 65 values, 95% of the non-NULL rows: `0.6` (2325), `0.7` (2253), `0.5` (1542), `0.8` (1515), `0.9` (1073), `1.0` (699), `0.4` (488), `1.1` (455), `1.2` (216), `1.3` (128) | Creatinine; normal range is less than 1.5. (candidate, documented, model-extraction, data check not-possible) Quote: “creatinine” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. CRE is a concentration of creatinine in blood; summing concentrations across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `T-BIL` | real |  | 4287 | 40 | 0.1 | 7.9 | 10 most frequent of 40 values, 97% of the non-NULL rows: `0.4` (2486), `0.5` (1901), `0.3` (1668), `0.6` (1226), `0.7` (742), `0.8` (491), `0.2` (308), `0.9` (255), `1.0` (179), `1.1` (97) | Total bilirubin; normal range is less than 2.0. (candidate, documented, model-extraction, data check not-possible) Quote: “total bilirubin” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. T-BIL is a concentration of bilirubin in blood; summing concentrations across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `T-CHO` | bigint |  | 3244 | 325 | 37 | 568 |  | Total cholesterol; normal range is less than 250. (candidate, documented, model-extraction, data check not-possible) Quote: “total cholesterol” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. T-CHO is a concentration of cholesterol in blood; summing concentrations across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `tg` | bigint |  | 7471 | 392 | 1 | 867 |  | Triglyceride; normal range is less than 200. (candidate, documented, model-extraction, data check not-possible) Quote: “triglyceride” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. TG is a concentration of triglycerides in blood; summing concentrations across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `cpk` | bigint |  | 8892 | 463 | 0 | 10835 |  | Creatinine phosphokinase; normal range is less than 250. (candidate, documented, model-extraction, data check not-possible) Quote: “creatinine phosphokinase” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. CPK is a laboratory concentration value measured per patient per date, so summing across rows is meaningful if the same unit applies. (candidate, hypothesized, model-proposal, data check not-possible) |
| `glu` | bigint |  | 12203 | 208 | 62 | 499 |  | Blood glucose; normal range is less than 180. (candidate, documented, model-extraction, data check not-possible) Quote: “blood glucose” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. GLU is a blood glucose concentration measured per patient per date, so summing across rows is meaningful if the same unit applies. (candidate, hypothesized, model-proposal, data check not-possible) |
| `wbc` | real |  | 1827 | 217 | 0.9 | 35.2 |  | White blood cell count; normal range is between 3.5 and 9.0. (candidate, documented, model-extraction, data check not-possible) Quote: “White blood cell” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. WBC is a white blood cell count measured per patient per date, so summing across rows is meaningful if the same unit applies. (candidate, hypothesized, model-proposal, data check not-possible) |
| `rbc` | real |  | 1827 | 56 | 0.4 | 6.6 | 10 most frequent of 56 values, 65% of the non-NULL rows: `4.4` (1016), `4.2` (891), `4.5` (871), `4.3` (840), `4.6` (833), `4.1` (801), `4.7` (695), `4.0` (688), `3.9` (634), `4.8` (629) | Red blood cell count; normal range is between 3.5 and 6.0. (candidate, documented, model-extraction, data check not-possible) Quote: “Red blood cell” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. RBC is a red blood cell count measured per patient per date, so summing across rows is meaningful if the same unit applies. (candidate, hypothesized, model-proposal, data check not-possible) |
| `hgb` | real |  | 1827 | 138 | 1.3 | 18.9 |  | Hemoglobin; normal range is between 10 and 17. (candidate, documented, model-extraction, data check not-possible) Quote: “Hemoglobin” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. HGB is a hemoglobin concentration measured per patient per date, so summing across rows is meaningful if the same unit applies. (candidate, hypothesized, model-proposal, data check not-possible) |
| `hct` | real |  | 1827 | 363 | 3.0 | 56.0 |  | Hematoclit (hematocrit); normal range is between 29 and 52. (candidate, documented, model-extraction, data check not-possible) Quote: “Hematoclit” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. HCT is a hematocrit percentage measured per patient per date, so summing across rows is meaningful if the same unit applies. (candidate, hypothesized, model-proposal, data check not-possible) |
| `plt` | bigint |  | 2621 | 657 | 5 | 5844 |  | Platelet count; normal range is between 100 and 400. (candidate, documented, model-extraction, data check not-possible) Quote: “platelet” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. PLT is a platelet count measured per patient per date, so summing across rows is meaningful if the same unit applies. (candidate, hypothesized, model-proposal, data check not-possible) |
| `pt` | real |  | 13287 | 104 | 10.1 | 27.0 |  | Prothrombin time; normal range is less than 14. (candidate, documented, model-extraction, data check not-possible) Quote: “prothrombin time” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. PT is a prothrombin time measured per patient per date, so summing across rows is meaningful if the same unit applies. (candidate, hypothesized, model-proposal, data check not-possible) |
| `aptt` | bigint |  | 13857 | 27 | 57 | 146 |  | Activated partial prothrombin time; normal range is less than 45. (candidate, documented, model-extraction, data check not-possible) Quote: “activated partial prothrombin time” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. APTT is an activated partial prothrombin time measured per patient per date, so summing across rows is meaningful if the same unit applies. (candidate, hypothesized, model-proposal, data check not-possible) |
| `fg` | real |  | 13453 | 279 | 23.8 | 106.5 |  | Fibrinogen; normal range is between 150 and 450. (candidate, documented, model-extraction, data check not-possible) Quote: “fibrinogen” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. FG is a fibrinogen concentration measured per patient per date, so summing across rows is meaningful if the same unit applies. (candidate, hypothesized, model-proposal, data check not-possible) |
| `pic` | bigint |  | 13832 | 63 | 114 | 700 |  | Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. PIC is a laboratory value measured per patient per date, so summing across rows is meaningful if the same unit applies. (candidate, hypothesized, model-proposal, data check not-possible) |
| `tat` | bigint |  | 13766 | 82 | 63 | 183 |  | Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. TAT is a laboratory value measured per patient per date, so summing across rows is meaningful if the same unit applies. (candidate, hypothesized, model-proposal, data check not-possible) |
| `tat2` | bigint |  | 13789 | 60 | 59 | 155 |  | Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. TAT2 is a laboratory test result value, a quantity that can be summed over rows of the same test. (candidate, hypothesized, model-proposal, data check not-possible) |
| `U-PRO` | text |  | 4241 | 16 | %% | TR | 10 most frequent of 16 values, 99% of the non-NULL rows: `-` (4579), `0` (2748), `TR` (866), `30` (398), `1` (319), `2` (313), `3` (148), `100` (138), `300` (57), `-15` (37) | Proteinuria; normal range is between 0 and 30. (candidate, documented, model-extraction, data check not-possible) Quote: “proteinuria” |
| `igg` | bigint |  | 11228 | 1516 | 3 | 6510 |  | Ig G (immunoglobulin G); normal range is between 900 and 2000. (candidate, hypothesized, model-proposal) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. IGG is a laboratory test result value, a quantity that can be summed over rows of the same test. (candidate, hypothesized, model-proposal, data check not-possible) |
| `iga` | bigint |  | 11228 | 682 | 1 | 1765 |  | Ig A (immunoglobulin A); normal range is between 80 and 500. (candidate, hypothesized, model-proposal) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. IGA is a laboratory test result value, a quantity that can be summed over rows of the same test. (candidate, hypothesized, model-proposal, data check not-possible) |
| `igm` | bigint |  | 11230 | 487 | 0 | 1573 |  | Ig M (immunoglobulin M); normal range is between 40 and 400. (candidate, hypothesized, model-proposal) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. IGM is a laboratory test result value, a quantity that can be summed over rows of the same test. (candidate, hypothesized, model-proposal, data check not-possible) |
| `crp` | text |  | 2453 | 211 | + | M | 10 most frequent of 211 values, 77% of the non-NULL rows: `-` (2991), `<0.3` (2355), `<0.2` (1224), `+` (693), `2+` (476), `<0.002` (277), `0.4` (231), `0.3` (226), `<0.1` (216), `3+` (184) | C-reactive protein; normal range is negative, +-, or less than 1.0. (candidate, documented, model-extraction, data check not-possible) Quote: “C-reactive protein” |
| `ra` | text |  | 11053 | 5 | + | 7- | all 5 values: `-` (1684), `+` (658), `2+` (323), `+-` (189), `7-` (1) | Rhuematoid Factor (rheumatoid factor); normal range is negative or +-. (candidate, documented, model-extraction, data check not-possible) Quote: “Rhuematoid Factor” |
| `rf` | text |  | 10571 | 903 | <10 (as text) | 999 (as text) | 3 most frequent of 903 values, 28% of the non-NULL rows: `<40` (606), `<20.5` (187), `<19.5` (163) | RAHA (rheumatoid arthritis hemagglutination assay); normal range is less than 20. (candidate, documented, model-extraction, data check not-possible) Quote: “RAHA” |
| `c3` | bigint |  | 8447 | 151 | 15 | 196 |  | Complement 3; normal range is greater than 35. (candidate, documented, model-extraction, data check not-possible) Quote: “complement 3” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. C3 is a laboratory test result value, a quantity that can be summed over rows of the same test. (candidate, hypothesized, model-proposal, data check not-possible) |
| `c4` | bigint |  | 8447 | 62 | 3 | 80 |  | Complement 4; normal range is greater than 10. (candidate, documented, model-extraction, data check not-possible) Quote: “complement 4” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. C4 is a laboratory test result value, a quantity that can be summed over rows of the same test. (candidate, hypothesized, model-proposal, data check not-possible) |
| `rnp` | text |  | 13765 | 8 | 0 | negative | all 8 values: `0` (72), `negative` (22), `4` (14), `1` (10), `16` (10), `64` (8), `256` (6), `15` (1) | Anti-ribonuclear protein; normal range is negative or +-. (candidate, documented, model-extraction, data check not-possible) Quote: “anti-ribonuclear protein” |
| `sm` | text |  | 13780 | 5 | 0 | negative | all 5 values: `0` (102), `negative` (20), `1` (4), `2` (1), `8` (1) | Anti-SM; normal range is negative or +-. (candidate, documented, model-extraction, data check not-possible) Quote: “anti-SM” |
| `sc170` | text |  | 13880 | 5 | 0 | negative | all 5 values: `0` (12), `negative` (12), `4` (2), `1` (1), `16` (1) | Anti-scl70; normal range is negative or +-. (candidate, documented, model-extraction, data check not-possible) Quote: “anti-scl70” |
| `ssa` | text |  | 13809 | 7 | 0 | negative | all 7 values: `0` (41), `negative` (27), `16` (11), `64` (8), `1` (5), `4` (5), `256` (2) | Anti-SSA; normal range is negative or +-. (candidate, documented, model-extraction, data check not-possible) Quote: “anti-SSA” |
| `ssb` | text |  | 13815 | 6 | 0 | negative | all 6 values: `0` (58), `negative` (30), `32` (2), `1` (1), `2` (1), `8` (1) | Anti-SSB; normal range is negative or +-. (candidate, documented, model-extraction, data check not-possible) Quote: “anti-SSB” |
| `centromea` | text |  | 13893 | 2 | 0 | negative | all 2 values: `0` (11), `negative` (4) | Anti-centromere; normal range is negative or +-. (candidate, documented, model-extraction, data check not-possible) Quote: “anti-centromere” |
| `dna` | text |  | 13839 | 66 | 0.56 (as text) | 9.88 (as text) |  | Anti-DNA; normal range is less than 8. (candidate, documented, model-extraction, data check not-possible) Quote: “anti-DNA” |
| `DNA-II` | bigint |  | 13908 | 0 |  |  |  | Anti-DNA; normal range is less than 8. (candidate, documented, model-extraction, data check not-possible) Quote: “anti-DNA” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. DNA-II is a laboratory test result value, a quantity that can be summed over rows of the same test. (candidate, hypothesized, model-proposal, data check not-possible) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `rf`: Stored as text in 4 forms (of 3337 non-NULL rows): like `<20.5` (1144 rows), like `<40` (791 rows), like `26.8` (754 rows), like `40` (646 rows). Min and Max compare these values as text, not by size. `dna`: Stored as text: number stored as text; in the first 69 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).

Documented alternative names: `got`: AST glutamic oxaloacetic transaminase; `gpt`: ALT glutamic pyruvic transaminase; `ldh`: lactate dehydrogenase; `alp`: alkaliphophatase; `tp`: total protein; `alb`: albumin; `ua`: uric acid; `un`: urea nitrogen; `cre`: creatinine; `T-BIL`: total bilirubin; `T-CHO`: total cholesterol; `tg`: triglyceride; `cpk`: creatinine phosphokinase; `glu`: blood glucose; `wbc`: White blood cell; `rbc`: Red blood cell; `hgb`: Hemoglobin; `hct`: Hematoclit; `plt`: platelet; `pt`: prothrombin time; `aptt`: activated partial prothrombin time; `fg`: fibrinogen; `U-PRO`: proteinuria; `crp`: C-reactive protein; `ra`: Rhuematoid Factor; `rf`: RAHA; `c3`: complement 3; `c4`: complement 4; `rnp`: anti-ribonuclear protein; `sm`: anti-SM; `sc170`: anti-scl70; `ssa`: anti-SSA; `ssb`: anti-SSB; `centromea`: anti-centromere; `dna`: anti-DNA; `DNA-II`: anti-DNA

Keys from the original SQLite schema of the database, not declared by this server; the server's data hold them at this snapshot (no duplicate, and no NULL in a primary key): primary key `id`, `date` (the server declares it as a unique key) ([original schema](../references/original-schema.md)).

## Relationships

- [laboratory.id → patient.id](../mappings/laboratory-id-to-patient.md) (accepted, declared): *patient* (inverse *laboratory tests*), the `patient` row is the patient whose laboratory tests were performed ([patient](../concepts/patient.md))

## Open questions

Raised by the builder model; the documentation does not answer them.

- Which units do the laboratory measurement columns `laboratory.tp`, `laboratory.alb`, `laboratory.ua`, `laboratory.cre`, `laboratory.T-BIL`, `laboratory.wbc`, `laboratory.rbc`, `laboratory.hgb`, `laboratory.hct`, `laboratory.pt`, and `laboratory.fg` use? Affects: laboratory.tp, laboratory.alb, laboratory.ua, laboratory.cre, laboratory.T-BIL, laboratory.wbc, laboratory.rbc, laboratory.hgb, laboratory.hct, laboratory.pt, laboratory.fg.
- What do the text values in `laboratory.U-PRO`, `laboratory.ra`, `laboratory.rnp`, `laboratory.sm`, `laboratory.sc170`, `laboratory.ssa`, `laboratory.ssb`, and `laboratory.centromea` represent (e.g., negative/positive scale, titer, or other codes)? Affects: laboratory.U-PRO, laboratory.ra, laboratory.rnp, laboratory.sm, laboratory.sc170, laboratory.ssa, laboratory.ssb, laboratory.centromea.
- What do the values in `laboratory.pic`, `laboratory.tat`, and `laboratory.tat2` measure, and in which units? Affects: laboratory.pic, laboratory.tat, laboratory.tat2.

## Values and rules

- Rule: [albumin normal range](../rules/albumin-normal-range.md)
- Rule: [ALP normal range](../rules/alp-normal-range.md)
- Rule: [anti-scl70 normal range](../rules/anti-scl70-normal-range.md)
- Rule: [APTT normal range](../rules/aptt-normal-range.md)
- Rule: [blood glucose normal range](../rules/blood-glucose-normal-range.md)
- Rule: [CPK normal range](../rules/cpk-normal-range.md)
- Rule: [creatinine normal range](../rules/creatinine-normal-range.md)
- Rule: [DNA-II normal range](../rules/dna-ii-normal-range.md)
- Rule: [HCT normal range](../rules/hct-normal-range.md)
- Rule: [IGM normal range](../rules/igm-normal-range.md)
- Rule: [LDH normal range](../rules/ldh-normal-range.md)
- Rule: [normal platelet range](../rules/normal-platelet-range.md)
- Rule: [normal range for anti-centromere](../rules/normal-range-for-anti-centromere.md)
- Rule: [Normal range for anti-DNA](../rules/normal-range-for-anti-dna.md)
- Rule: [Normal range for anti-SM](../rules/normal-range-for-anti-sm.md)
- Rule: [Normal range for complement 3](../rules/normal-range-for-complement-3.md)
- Rule: [Normal range for complement 4](../rules/normal-range-for-complement-4.md)
- Rule: [Normal range for fibrinogen](../rules/normal-range-for-fibrinogen.md)
- Rule: [Normal range for GOT](../rules/normal-range-for-got.md)
- Rule: [Normal range for GPT](../rules/normal-range-for-gpt.md)
- Rule: [Normal range for Hemoglobin](../rules/normal-range-for-hemoglobin.md)
- Rule: [Normal range for IGA](../rules/normal-range-for-iga.md)
- Rule: [Normal range for IGG](../rules/normal-range-for-igg.md)
- Rule: [Normal range for proteinuria](../rules/normal-range-for-proteinuria.md)
- Rule: [normal range for prothrombin time](../rules/normal-range-for-prothrombin-time.md)
- Rule: [Normal range for RA](../rules/normal-range-for-ra.md)
- Rule: [Normal range for RBC](../rules/normal-range-for-rbc.md)
- Rule: [Normal range for RF](../rules/normal-range-for-rf.md)
- Rule: [Normal range for total bilirubin](../rules/normal-range-for-total-bilirubin.md)
- Rule: [normal range for total cholesterol](../rules/normal-range-for-total-cholesterol.md)
- Rule: [normal range for total protein](../rules/normal-range-for-total-protein.md)
- Rule: [Normal range for triglyceride](../rules/normal-range-for-triglyceride.md)
- Rule: [normal range for urea nitrogen](../rules/normal-range-for-urea-nitrogen.md)
- Rule: [normal range for uric acid](../rules/normal-range-for-uric-acid.md)
- Rule: [Normal range for WBC](../rules/normal-range-for-wbc.md)
- Rule: [SSA normal range](../rules/ssa-normal-range.md)
- Rule: [SSB normal range](../rules/ssb-normal-range.md)
