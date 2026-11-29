---
type: table
title: Examination
description: SQLite table Examination with 13 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-sqlite/thrombosis-prediction/
'@id': tables/examination
'@type': Table
isPartOf: ./
page: tables/examination.md
generated: {'@id': activities/build-bird-mini-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://thrombosis-prediction/Examination
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/examination#col-id
    '@type': Column
    name: ID
    belongsToTable: tables/examination
    sqlType: INTEGER
    position: 1
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Examination.ID
    evidence: [references/database-schema#examination]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 106
      nullCount: 36
      distinctCount: 69
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 14872
      maxValue: 5779550
    claim:
    - '@id': tables/examination#col-id-description
      '@type': Claim
      statement: identification of the patient
      about: tables/examination#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#examination-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/examination#col-examination-date
    '@type': Column
    name: Examination Date
    belongsToTable: tables/examination
    sqlType: DATE
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:date
    label: Examination.Examination Date
    evidence: [references/database-schema#examination]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 106
      nullCount: 4
      distinctCount: 94
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '1992-07-20'
      maxValue: '1998-04-02'
      description: Stored as text in the date format YYYY-MM-DD; in the first 102 non-NULL values.
    claim:
    - '@id': tables/examination#col-examination-date-description
      '@type': Claim
      statement: The date on which the examination was performed.
      about: tables/examination#col-examination-date
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#examination, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/examination#col-acl-igg
    '@type': Column
    name: aCL IgG
    belongsToTable: tables/examination
    sqlType: REAL
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: Examination.aCL IgG
    evidence: [references/database-schema#examination]
    altLabel: anti-Cardiolipin antibody (IgG)
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 106
      nullCount: 0
      distinctCount: 33
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '2150.3', '@type': 'xsd:decimal'}
      frequentValue:
      - {'@type': ValueCount, storedValue: {'@value': '0.0', '@type': 'xsd:decimal'}, valueRowCount: 40}
      - {'@type': ValueCount, storedValue: {'@value': '1.0', '@type': 'xsd:decimal'}, valueRowCount: 8}
      - {'@type': ValueCount, storedValue: {'@value': '0.8', '@type': 'xsd:decimal'}, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: {'@value': '0.6', '@type': 'xsd:decimal'}, valueRowCount: 4}
      - {'@type': ValueCount, storedValue: {'@value': '1.1', '@type': 'xsd:decimal'}, valueRowCount: 4}
      - {'@type': ValueCount, storedValue: {'@value': '0.4', '@type': 'xsd:decimal'}, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: {'@value': '0.7', '@type': 'xsd:decimal'}, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: {'@value': '0.9', '@type': 'xsd:decimal'}, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: {'@value': '1.3', '@type': 'xsd:decimal'}, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: {'@value': '1.9', '@type': 'xsd:decimal'}, valueRowCount: 3}
      frequentValuesComplete: false
    claim:
    - '@id': tables/examination#col-acl-igg-description
      '@type': Claim
      statement: anti-Cardiolipin antibody (IgG) concentration
      about: tables/examination#col-acl-igg
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#examination-acl-igg]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/examination#col-acl-igg-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. It is a concentration of an antibody in a blood sample, so summing concentrations across examinations is meaningful if the same unit applies.'
      about: tables/examination#col-acl-igg
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#examination, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/examination#col-acl-igm
    '@type': Column
    name: aCL IgM
    belongsToTable: tables/examination
    sqlType: REAL
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: Examination.aCL IgM
    evidence: [references/database-schema#examination]
    altLabel: anti-Cardiolipin antibody (IgM)
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 106
      nullCount: 0
      distinctCount: 49
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '200.0', '@type': 'xsd:decimal'}
      frequentValue:
      - {'@type': ValueCount, storedValue: {'@value': '0.0', '@type': 'xsd:decimal'}, valueRowCount: 11}
      - {'@type': ValueCount, storedValue: {'@value': '1.8', '@type': 'xsd:decimal'}, valueRowCount: 9}
      - {'@type': ValueCount, storedValue: {'@value': '1.7', '@type': 'xsd:decimal'}, valueRowCount: 8}
      - {'@type': ValueCount, storedValue: {'@value': '2.0', '@type': 'xsd:decimal'}, valueRowCount: 8}
      - {'@type': ValueCount, storedValue: {'@value': '1.9', '@type': 'xsd:decimal'}, valueRowCount: 4}
      - {'@type': ValueCount, storedValue: {'@value': '2.4', '@type': 'xsd:decimal'}, valueRowCount: 4}
      - {'@type': ValueCount, storedValue: {'@value': '1.5', '@type': 'xsd:decimal'}, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: {'@value': '2.1', '@type': 'xsd:decimal'}, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: {'@value': '2.2', '@type': 'xsd:decimal'}, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: {'@value': '2.5', '@type': 'xsd:decimal'}, valueRowCount: 3}
      frequentValuesComplete: false
    claim:
    - '@id': tables/examination#col-acl-igm-description
      '@type': Claim
      statement: anti-Cardiolipin antibody (IgM) concentration
      about: tables/examination#col-acl-igm
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#examination-acl-igm]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/examination#col-acl-igm-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. It is a concentration of an antibody in a blood sample, so summing concentrations across examinations is meaningful if the same unit applies.'
      about: tables/examination#col-acl-igm
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#examination, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/examination#col-ana
    '@type': Column
    name: ANA
    belongsToTable: tables/examination
    sqlType: INTEGER
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Examination.ANA
    evidence: [references/database-schema#examination]
    altLabel: anti-nucleus antibody
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 106
      nullCount: 19
      distinctCount: 7
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 4096
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 20}
      - {'@type': ValueCount, storedValue: 16, valueRowCount: 17}
      - {'@type': ValueCount, storedValue: 64, valueRowCount: 14}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 11}
      - {'@type': ValueCount, storedValue: 256, valueRowCount: 11}
      - {'@type': ValueCount, storedValue: 1024, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: 4096, valueRowCount: 7}
      frequentValuesComplete: true
    claim:
    - '@id': tables/examination#col-ana-description
      '@type': Claim
      statement: anti-nucleus antibody concentration
      about: tables/examination#col-ana
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#examination-ana]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/examination#col-ana-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. It is a concentration of an antibody in a blood sample, so summing concentrations across examinations is meaningful if the same unit applies.'
      about: tables/examination#col-ana
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#examination, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/examination#col-ana-pattern
    '@type': Column
    name: ANA Pattern
    belongsToTable: tables/examination
    sqlType: TEXT
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: Examination.ANA Pattern
    evidence: [references/database-schema#examination]
    altLabel: pattern observed in the sheet of ANA examination
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 106
      nullCount: 41
      distinctCount: 6
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: D,P,S
      maxValue: S,P
      frequentValue:
      - {'@type': ValueCount, storedValue: S, valueRowCount: 31}
      - {'@type': ValueCount, storedValue: P, valueRowCount: 19}
      - {'@type': ValueCount, storedValue: 'P,S', valueRowCount: 12}
      - {'@type': ValueCount, storedValue: 'D,P,S', valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 'S,D', valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 'S,P', valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/examination#col-ana-pattern-description
      '@type': Claim
      statement: The pattern observed in the ANA examination, as documented in the expanded name.
      about: tables/examination#col-ana-pattern
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#examination-ana-pattern]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: pattern observed in the sheet of ANA examination
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/examination#col-acl-iga
    '@type': Column
    name: aCL IgA
    belongsToTable: tables/examination
    sqlType: INTEGER
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Examination.aCL IgA
    evidence: [references/database-schema#examination]
    altLabel: anti-Cardiolipin antibody (IgA) concentration
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 106
      nullCount: 0
      distinctCount: 21
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 223
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 56}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 9}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 5}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 4}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 4}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 2}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 2}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 2}
      frequentValuesComplete: false
    claim:
    - '@id': tables/examination#col-acl-iga-description
      '@type': Claim
      statement: The concentration of anti-Cardiolipin antibody (IgA), as documented in the expanded name.
      about: tables/examination#col-acl-iga
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#examination-acl-iga]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: anti-Cardiolipin antibody (IgA) concentration
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/examination#col-acl-iga-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. It is a concentration of an antibody in a blood sample, so summing concentrations across examinations is meaningful if the same unit applies.'
      about: tables/examination#col-acl-iga
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#examination, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/examination#col-diagnosis
    '@type': Column
    name: Diagnosis
    belongsToTable: tables/examination
    sqlType: TEXT
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: Examination.Diagnosis
    evidence: [references/database-schema#examination]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 106
      nullCount: 24
      distinctCount: 44
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: ANA x5096
      maxValue: collagen disease
      frequentValue:
      - {'@type': ValueCount, storedValue: SLE, valueRowCount: 17}
      - {'@type': ValueCount, storedValue: SjS, valueRowCount: 12}
      - {'@type': ValueCount, storedValue: Behcet, valueRowCount: 4}
      - {'@type': ValueCount, storedValue: RA, valueRowCount: 4}
      - {'@type': ValueCount, storedValue: APS, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: MCTD, valueRowCount: 2}
      - {'@type': ValueCount, storedValue: PSS, valueRowCount: 2}
      - {'@type': ValueCount, storedValue: 'SLE, SjS', valueRowCount: 2}
      frequentValuesComplete: false
    claim:
    - '@id': tables/examination#col-diagnosis-description
      '@type': Claim
      statement: disease names
      about: tables/examination#col-diagnosis
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#examination-diagnosis]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/examination#col-kct
    '@type': Column
    name: KCT
    belongsToTable: tables/examination
    sqlType: TEXT
    position: 9
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: Examination.KCT
    evidence: [references/database-schema#examination]
    altLabel: measure of degree of coagulation
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 106
      nullCount: 85
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: +
      maxValue: '-'
      frequentValue:
      - {'@type': ValueCount, storedValue: '-', valueRowCount: 15}
      - {'@type': ValueCount, storedValue: +, valueRowCount: 6}
      frequentValuesComplete: true
    claim:
    - '@id': tables/examination#col-kct-description
      '@type': Claim
      statement: A measure of degree of coagulation, with values '+' (positive) and '-' (negative) as documented.
      about: tables/examination#col-kct
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#examination-kct]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: measure of degree of coagulation
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/examination#col-rvvt
    '@type': Column
    name: RVVT
    belongsToTable: tables/examination
    sqlType: TEXT
    position: 10
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: Examination.RVVT
    evidence: [references/database-schema#examination]
    altLabel: measure of degree of coagulation
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 106
      nullCount: 85
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: +
      maxValue: '-'
      frequentValue:
      - {'@type': ValueCount, storedValue: '-', valueRowCount: 14}
      - {'@type': ValueCount, storedValue: +, valueRowCount: 7}
      frequentValuesComplete: true
    claim:
    - '@id': tables/examination#col-rvvt-description
      '@type': Claim
      statement: A measure of degree of coagulation, with values '+' (positive) and '-' (negative) as documented.
      about: tables/examination#col-rvvt
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#examination-rvvt]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: measure of degree of coagulation
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/examination#col-lac
    '@type': Column
    name: LAC
    belongsToTable: tables/examination
    sqlType: TEXT
    position: 11
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: Examination.LAC
    evidence: [references/database-schema#examination]
    altLabel: measure of degree of coagulation
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 106
      nullCount: 81
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: +
      maxValue: '-'
      frequentValue:
      - {'@type': ValueCount, storedValue: '-', valueRowCount: 16}
      - {'@type': ValueCount, storedValue: +, valueRowCount: 9}
      frequentValuesComplete: true
    claim:
    - '@id': tables/examination#col-lac-description
      '@type': Claim
      statement: A measure of degree of coagulation, with values '+' (positive) and '-' (negative) as documented.
      about: tables/examination#col-lac
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#examination-lac]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: measure of degree of coagulation
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/examination#col-symptoms
    '@type': Column
    name: Symptoms
    belongsToTable: tables/examination
    sqlType: TEXT
    position: 12
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: Examination.Symptoms
    evidence: [references/database-schema#examination]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 106
      nullCount: 94
      distinctCount: 10
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: AMI
      maxValue: thrombophlebitis
      frequentValue:
      - {'@type': ValueCount, storedValue: Apo, valueRowCount: 2}
      - {'@type': ValueCount, storedValue: CNS lupus, valueRowCount: 2}
      - {'@type': ValueCount, storedValue: AMI, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: CNS susp, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 'CVA, epilepsy', valueRowCount: 1}
      - {'@type': ValueCount, storedValue: DVT, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: PH, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: brain infarction, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: thrombocytopenia, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: thrombophlebitis, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/examination#col-symptoms-description
      '@type': Claim
      statement: other symptoms observed
      about: tables/examination#col-symptoms
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#examination-symptoms]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/examination#col-thrombosis
    '@type': Column
    name: Thrombosis
    belongsToTable: tables/examination
    sqlType: INTEGER
    position: 13
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: Examination.Thrombosis
    evidence: [references/database-schema#examination]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 106
      nullCount: 0
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 3
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 94}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 8}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/examination#col-thrombosis-description
      '@type': Claim
      statement: degree of thrombosis
      about: tables/examination#col-thrombosis
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#examination-thrombosis]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
foreignKey: [mappings/examination-id-to-patient]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 106
claim:
- '@id': tables/examination#row-meaning
  '@type': Claim
  statement: A single row represents one examination of a patient, recording laboratory test results, diagnosis, symptoms, and thrombosis status on a specific date.
  about: tables/examination
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#examination, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/examination#table-description
  '@type': Claim
  statement: The Examination table stores clinical examination records for patients, including antibody concentrations, ANA test results, coagulation measures, diagnosis, symptoms, and thrombosis severity. Each row is linked to a patient via the ID foreign key, and multiple examinations can exist per patient.
  about: tables/examination
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#examination, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/examination#gap-1
  '@type': KnowledgeGap
  label: Units of antibody concentrations
  description: Which units do the antibody concentration columns `Examination.aCL IgG` and `Examination.aCL IgM` use?
  scope: scopes/snapshot-v1
  about: [tables/examination#col-acl-igg, tables/examination#col-acl-igm]
- '@id': tables/examination#gap-2
  '@type': KnowledgeGap
  label: Meaning of ANA values
  description: What do the integer values in `Examination.ANA` represent (e.g., titer steps, concentration, or a coded scale)?
  scope: scopes/snapshot-v1
  about: [tables/examination#col-ana]
- '@id': tables/examination#gap-3
  '@type': KnowledgeGap
  label: Meaning of ANA Pattern codes
  description: What do the text values in `Examination.ANA Pattern` (e.g., 'S', 'P', 'P,S') stand for?
  scope: scopes/snapshot-v1
  about: [tables/examination#col-ana-pattern]
- '@id': tables/examination#gap-4
  '@type': KnowledgeGap
  label: Meaning of Symptoms codes
  description: What do the text values in `Examination.Symptoms` (e.g., 'Apo', 'CNS lupus', 'AMI') mean?
  scope: scopes/snapshot-v1
  about: [tables/examination#col-symptoms]
---

# Table `Examination`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one examination of a patient, recording laboratory test results, diagnosis, symptoms, and thrombosis status on a specific date.
- **table description** (candidate, hypothesized, model-proposal): The Examination table stores clinical examination records for patients, including antibody concentrations, ANA test results, coagulation measures, diagnosis, symptoms, and thrombosis severity. Each row is linked to a patient via the ID foreign key, and multiple examinations can exist per patient.

Each row is one [examination](../concepts/examination.md) (candidate): An examination is a patient's clinical assessment on a specific date that records laboratory test results, diagnosis, symptoms, and thrombosis status.

Rows: 106.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `ID` | INTEGER | FK | 36 | 69 | 14872 | 5779550 |  | identification of the patient (accepted, documented, verbatim) <br> refers to concept [patient](../concepts/patient.md): patient who underwent the examination (candidate) |
| `Examination Date` | DATE |  | 4 | 94 | 1992-07-20 | 1998-04-02 |  | The date on which the examination was performed. (candidate, hypothesized, model-proposal) |
| `aCL IgG` | REAL |  | 0 | 33 | 0.0 | 2150.3 | 10 most frequent of 33 values, 73% of the non-NULL rows: `0.0` (40), `1.0` (8), `0.8` (7), `0.6` (4), `1.1` (4), `0.4` (3), `0.7` (3), `0.9` (3), `1.3` (3), `1.9` (3) | anti-Cardiolipin antibody (IgG) concentration (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. It is a concentration of an antibody in a blood sample, so summing concentrations across examinations is meaningful if the same unit applies. (candidate, hypothesized, model-proposal, data check not-possible) |
| `aCL IgM` | REAL |  | 0 | 49 | 0.0 | 200.0 | 10 most frequent of 49 values, 52% of the non-NULL rows: `0.0` (11), `1.8` (9), `1.7` (8), `2.0` (8), `1.9` (4), `2.4` (4), `1.5` (3), `2.1` (3), `2.2` (3), `2.5` (3) | anti-Cardiolipin antibody (IgM) concentration (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. It is a concentration of an antibody in a blood sample, so summing concentrations across examinations is meaningful if the same unit applies. (candidate, hypothesized, model-proposal, data check not-possible) |
| `ANA` | INTEGER |  | 19 | 7 | 0 | 4096 | all 7 values: `0` (20), `16` (17), `64` (14), `4` (11), `256` (11), `1024` (7), `4096` (7) | anti-nucleus antibody concentration (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. It is a concentration of an antibody in a blood sample, so summing concentrations across examinations is meaningful if the same unit applies. (candidate, hypothesized, model-proposal, data check not-possible) |
| `ANA Pattern` | TEXT |  | 41 | 6 | D,P,S | S,P | all 6 values: `S` (31), `P` (19), `P,S` (12), `D,P,S` (1), `S,D` (1), `S,P` (1) | The pattern observed in the ANA examination, as documented in the expanded name. (candidate, documented, model-extraction, data check not-possible) Quote: “pattern observed in the sheet of ANA examination” |
| `aCL IgA` | INTEGER |  | 0 | 21 | 0 | 223 | 10 most frequent of 21 values, 88% of the non-NULL rows: `0` (56), `2` (9), `3` (7), `9` (5), `7` (4), `8` (4), `6` (3), `4` (2), `5` (2), `10` (2) | The concentration of anti-Cardiolipin antibody (IgA), as documented in the expanded name. (candidate, documented, model-extraction, data check not-possible) Quote: “anti-Cardiolipin antibody (IgA) concentration” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. It is a concentration of an antibody in a blood sample, so summing concentrations across examinations is meaningful if the same unit applies. (candidate, hypothesized, model-proposal, data check not-possible) |
| `Diagnosis` | TEXT |  | 24 | 44 | ANA x5096 | collagen disease | 8 most frequent of 44 values, 56% of the non-NULL rows: `SLE` (17), `SjS` (12), `Behcet` (4), `RA` (4), `APS` (3), `MCTD` (2), `PSS` (2), `SLE, SjS` (2) | disease names (accepted, documented, verbatim) <br> names concept [diagnosis](../concepts/diagnosis.md): disease names recorded during the examination (candidate) |
| `KCT` | TEXT |  | 85 | 2 | + | - | all 2 values: `-` (15), `+` (6) | A measure of degree of coagulation, with values '+' (positive) and '-' (negative) as documented. (candidate, documented, model-extraction, data check not-possible) Quote: “measure of degree of coagulation” <br> documented codes: `+` = positive; `-` = negative ([codes with quotes](../values/examination-col-kct.md)) |
| `RVVT` | TEXT |  | 85 | 2 | + | - | all 2 values: `-` (14), `+` (7) | A measure of degree of coagulation, with values '+' (positive) and '-' (negative) as documented. (candidate, documented, model-extraction, data check not-possible) Quote: “measure of degree of coagulation” <br> documented codes: `+` = positive; `-` = negative ([codes with quotes](../values/examination-col-rvvt.md)) |
| `LAC` | TEXT |  | 81 | 2 | + | - | all 2 values: `-` (16), `+` (9) | A measure of degree of coagulation, with values '+' (positive) and '-' (negative) as documented. (candidate, documented, model-extraction, data check not-possible) Quote: “measure of degree of coagulation” <br> documented codes: `+` = positive; `-` = negative ([codes with quotes](../values/examination-col-lac.md)) |
| `Symptoms` | TEXT |  | 94 | 10 | AMI | thrombophlebitis | all 10 values: `Apo` (2), `CNS lupus` (2), `AMI` (1), `CNS susp` (1), `CVA, epilepsy` (1), `DVT` (1), `PH` (1), `brain infarction` (1), `thrombocytopenia` (1), `thrombophlebitis` (1) | other symptoms observed (accepted, documented, verbatim) |
| `Thrombosis` | INTEGER |  | 0 | 4 | 0 | 3 | all 4 values: `0` (94), `1` (8), `2` (3), `3` (1) | degree of thrombosis (accepted, documented, verbatim) <br> documented codes: `0` = negative (no thrombosis); `1` = positive (the most severe one); `2` = positive (severe); `3` = positive (mild) ([codes with quotes](../values/examination-col-thrombosis.md)) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `Examination Date`: Stored as text in the date format YYYY-MM-DD; in the first 102 non-NULL values.

Documented alternative names: `aCL IgG`: anti-Cardiolipin antibody (IgG); `aCL IgM`: anti-Cardiolipin antibody (IgM); `ANA`: anti-nucleus antibody; `ANA Pattern`: pattern observed in the sheet of ANA examination; `aCL IgA`: anti-Cardiolipin antibody (IgA) concentration; `KCT`: measure of degree of coagulation; `RVVT`: measure of degree of coagulation; `LAC`: measure of degree of coagulation

## Relationships

- [Examination.ID → Patient.ID](../mappings/examination-id-to-patient.md) (accepted, declared): *patient* (inverse *examinations*), the `Patient` row is the patient who underwent the examination ([patient](../concepts/patient.md))

## Open questions

Raised by the builder model; the documentation does not answer them.

- Which units do the antibody concentration columns `Examination.aCL IgG` and `Examination.aCL IgM` use? Affects: Examination.aCL IgG, Examination.aCL IgM.
- What do the integer values in `Examination.ANA` represent (e.g., titer steps, concentration, or a coded scale)? Affects: Examination.ANA.
- What do the text values in `Examination.ANA Pattern` (e.g., 'S', 'P', 'P,S') stand for? Affects: Examination.ANA Pattern.
- What do the text values in `Examination.Symptoms` (e.g., 'Apo', 'CNS lupus', 'AMI') mean? Affects: Examination.Symptoms.

## Values and rules

- Values: [Codes of Examination.KCT](../values/examination-col-kct.md)
- Values: [Codes of Examination.LAC](../values/examination-col-lac.md)
- Values: [Codes of Examination.RVVT](../values/examination-col-rvvt.md)
- Values: [Codes of Examination.Thrombosis](../values/examination-col-thrombosis.md)
