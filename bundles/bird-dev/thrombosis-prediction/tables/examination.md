---
type: table
title: Examination
description: SQLite table Examination with 13 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/thrombosis-prediction/
'@id': tables/examination
'@type': Table
isPartOf: ./
page: tables/examination.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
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
      populationSize: 806
      nullCount: 36
      distinctCount: 763
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 14872
      maxValue: 9334040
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
      populationSize: 806
      nullCount: 10
      distinctCount: 475
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '1989-04-18'
      maxValue: '1998-04-17'
      description: Stored as text in the date format YYYY-MM-DD; in the first 796 non-NULL values.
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
      populationSize: 806
      nullCount: 0
      distinctCount: 115
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '2150.3', '@type': 'xsd:decimal'}
      frequentValue:
      - {'@type': ValueCount, storedValue: {'@value': '0.0', '@type': 'xsd:decimal'}, valueRowCount: 291}
      - {'@type': ValueCount, storedValue: {'@value': '0.8', '@type': 'xsd:decimal'}, valueRowCount: 50}
      - {'@type': ValueCount, storedValue: {'@value': '1.0', '@type': 'xsd:decimal'}, valueRowCount: 45}
      - {'@type': ValueCount, storedValue: {'@value': '0.9', '@type': 'xsd:decimal'}, valueRowCount: 37}
      - {'@type': ValueCount, storedValue: {'@value': '0.7', '@type': 'xsd:decimal'}, valueRowCount: 31}
      - {'@type': ValueCount, storedValue: {'@value': '1.1', '@type': 'xsd:decimal'}, valueRowCount: 31}
      - {'@type': ValueCount, storedValue: {'@value': '1.2', '@type': 'xsd:decimal'}, valueRowCount: 28}
      - {'@type': ValueCount, storedValue: {'@value': '1.4', '@type': 'xsd:decimal'}, valueRowCount: 21}
      - {'@type': ValueCount, storedValue: {'@value': '1.5', '@type': 'xsd:decimal'}, valueRowCount: 21}
      - {'@type': ValueCount, storedValue: {'@value': '1.3', '@type': 'xsd:decimal'}, valueRowCount: 20}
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
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The column stores a concentration of an antibody, a quantity that can be summed across examinations if the same unit applies.'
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
      populationSize: 806
      nullCount: 0
      distinctCount: 140
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '187122.0', '@type': 'xsd:decimal'}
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
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The column stores a concentration of an antibody, a quantity that can be summed across examinations if the same unit applies.'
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
      populationSize: 806
      nullCount: 38
      distinctCount: 8
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 4096
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 206}
      - {'@type': ValueCount, storedValue: 16, valueRowCount: 155}
      - {'@type': ValueCount, storedValue: 64, valueRowCount: 112}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 108}
      - {'@type': ValueCount, storedValue: 256, valueRowCount: 82}
      - {'@type': ValueCount, storedValue: 1024, valueRowCount: 58}
      - {'@type': ValueCount, storedValue: 4096, valueRowCount: 46}
      - {'@type': ValueCount, storedValue: 4094, valueRowCount: 1}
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
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The column stores a concentration of an antibody, a quantity that can be summed across examinations if the same unit applies.'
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
      populationSize: 806
      nullCount: 261
      distinctCount: 15
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: D
      maxValue: p
      frequentValue:
      - {'@type': ValueCount, storedValue: S, valueRowCount: 252}
      - {'@type': ValueCount, storedValue: P, valueRowCount: 178}
      - {'@type': ValueCount, storedValue: 'P,S', valueRowCount: 89}
      - {'@type': ValueCount, storedValue: 'S,P', valueRowCount: 11}
      - {'@type': ValueCount, storedValue: 'D,P', valueRowCount: 2}
      - {'@type': ValueCount, storedValue: 'D,P,S', valueRowCount: 2}
      - {'@type': ValueCount, storedValue: 'S,D', valueRowCount: 2}
      - {'@type': ValueCount, storedValue: p, valueRowCount: 2}
      frequentValuesComplete: false
      foldedDistinctCount: 14
    claim:
    - '@id': tables/examination#col-ana-pattern-description
      '@type': Claim
      statement: The pattern observed in the ANA examination, as documented.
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
      populationSize: 806
      nullCount: 0
      distinctCount: 52
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 48547
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 409}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 64}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 61}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 37}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 33}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 30}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 23}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 22}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 18}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 14}
      frequentValuesComplete: false
    claim:
    - '@id': tables/examination#col-acl-iga-description
      '@type': Claim
      statement: The concentration of anti-Cardiolipin antibody (IgA).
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
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The column stores a concentration of an antibody, a quantity that can be summed across examinations if the same unit applies.'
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
      populationSize: 806
      nullCount: 331
      distinctCount: 181
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: AGA
      maxValue: vasculitis
      frequentValue:
      - {'@type': ValueCount, storedValue: SLE, valueRowCount: 95}
      - {'@type': ValueCount, storedValue: SjS, valueRowCount: 41}
      - {'@type': ValueCount, storedValue: RA, valueRowCount: 29}
      - {'@type': ValueCount, storedValue: 'SLE, SjS', valueRowCount: 18}
      - {'@type': ValueCount, storedValue: MCTD, valueRowCount: 15}
      - {'@type': ValueCount, storedValue: APS, valueRowCount: 10}
      - {'@type': ValueCount, storedValue: PSS, valueRowCount: 10}
      - {'@type': ValueCount, storedValue: Behcet, valueRowCount: 9}
      - {'@type': ValueCount, storedValue: RA susp, valueRowCount: 8}
      - {'@type': ValueCount, storedValue: 'RA, SjS', valueRowCount: 8}
      frequentValuesComplete: false
      foldedDistinctCount: 178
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
      populationSize: 806
      nullCount: 660
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: +
      maxValue: '-'
      frequentValue:
      - {'@type': ValueCount, storedValue: '-', valueRowCount: 105}
      - {'@type': ValueCount, storedValue: +, valueRowCount: 41}
      frequentValuesComplete: true
    claim:
    - '@id': tables/examination#col-kct-description
      '@type': Claim
      statement: A measure of degree of coagulation, with values '+' (positive) and '-' (negative).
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
      populationSize: 806
      nullCount: 660
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: +
      maxValue: '-'
      frequentValue:
      - {'@type': ValueCount, storedValue: '-', valueRowCount: 99}
      - {'@type': ValueCount, storedValue: +, valueRowCount: 47}
      frequentValuesComplete: true
    claim:
    - '@id': tables/examination#col-rvvt-description
      '@type': Claim
      statement: A measure of degree of coagulation, with values '+' (positive) and '-' (negative).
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
      populationSize: 806
      nullCount: 584
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: +
      maxValue: '-'
      frequentValue:
      - {'@type': ValueCount, storedValue: '-', valueRowCount: 147}
      - {'@type': ValueCount, storedValue: +, valueRowCount: 75}
      frequentValuesComplete: true
    claim:
    - '@id': tables/examination#col-lac-description
      '@type': Claim
      statement: A measure of degree of coagulation, with values '+' (positive) and '-' (negative).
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
      populationSize: 806
      nullCount: 726
      distinctCount: 39
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: AMI
      maxValue: "ûÕûîÆåÉSÉÈû¼îîÉ\x14ÅÌ"
      frequentValue:
      - {'@type': ValueCount, storedValue: CNS lupus, valueRowCount: 14}
      - {'@type': ValueCount, storedValue: brain infarction, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: AMI, valueRowCount: 4}
      - {'@type': ValueCount, storedValue: PH, valueRowCount: 4}
      - {'@type': ValueCount, storedValue: thrombocytopenia, valueRowCount: 4}
      - {'@type': ValueCount, storedValue: thrombophlebitis, valueRowCount: 4}
      - {'@type': ValueCount, storedValue: Apo, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: DVT, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: AP, valueRowCount: 2}
      - {'@type': ValueCount, storedValue: Abortion, valueRowCount: 2}
      frequentValuesComplete: false
      foldedDistinctCount: 38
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
      populationSize: 806
      nullCount: 0
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 3
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 726}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 57}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 18}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 5}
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
rowCount: 806
claim:
- '@id': tables/examination#row-meaning
  '@type': Claim
  statement: A single row represents one examination of a patient, recording laboratory test results and clinical observations at a specific date.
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
  statement: The table stores examination records for patients, each linked to a patient via the ID foreign key. It contains dates, antibody concentrations, ANA test results, diagnoses, coagulation measures, symptoms, and a thrombosis severity indicator. Many fields are optional, and some values are coded as text or integers.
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
  label: Units of laboratory measurements
  description: Which units do the laboratory measurement columns `Examination.aCL IgG`, `Examination.aCL IgM`, `Laboratory.TP`, `Laboratory.ALB`, `Laboratory.UA`, `Laboratory.CRE`, `Laboratory.T-BIL`, `Laboratory.WBC`, `Laboratory.RBC`, `Laboratory.HGB`, `Laboratory.HCT`, `Laboratory.PT`, and `Laboratory.FG` use?
  scope: scopes/snapshot-v1
  about: [tables/examination#col-acl-igg, tables/examination#col-acl-igm, tables/laboratory#col-tp, tables/laboratory#col-alb, tables/laboratory#col-ua, tables/laboratory#col-cre, tables/laboratory#col-t-bil, tables/laboratory#col-wbc, tables/laboratory#col-rbc, tables/laboratory#col-hgb, tables/laboratory#col-hct, tables/laboratory#col-pt, tables/laboratory#col-fg]
- '@id': tables/examination#gap-2
  '@type': KnowledgeGap
  label: Meaning of coded or scaled values
  description: What do the coded or scaled values in `Examination.ANA`, `Examination.ANA Pattern`, `Laboratory.U-PRO`, `Laboratory.RA`, `Laboratory.RNP`, `Laboratory.SM`, `Laboratory.SC170`, `Laboratory.SSA`, `Laboratory.SSB`, and `Laboratory.CENTROMEA` mean?
  scope: scopes/snapshot-v1
  about: [tables/examination#col-ana, tables/examination#col-ana-pattern, tables/laboratory#col-u-pro, tables/laboratory#col-ra, tables/laboratory#col-rnp, tables/laboratory#col-sm, tables/laboratory#col-sc170, tables/laboratory#col-ssa, tables/laboratory#col-ssb, tables/laboratory#col-centromea]
---

# Table `Examination`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one examination of a patient, recording laboratory test results and clinical observations at a specific date.
- **table description** (candidate, hypothesized, model-proposal): The table stores examination records for patients, each linked to a patient via the ID foreign key. It contains dates, antibody concentrations, ANA test results, diagnoses, coagulation measures, symptoms, and a thrombosis severity indicator. Many fields are optional, and some values are coded as text or integers.

Each row is one [examination](../concepts/examination.md) (candidate): An examination is a patient's set of laboratory test results and clinical observations recorded on a specific date.

Rows: 806.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `ID` | INTEGER | FK | 36 | 763 | 14872 | 9334040 |  | identification of the patient (accepted, documented, verbatim) <br> refers to concept [patient](../concepts/patient.md): patient who underwent the examination (candidate) |
| `Examination Date` | DATE |  | 10 | 475 | 1989-04-18 | 1998-04-17 |  | The date on which the examination was performed. (candidate, hypothesized, model-proposal) |
| `aCL IgG` | REAL |  | 0 | 115 | 0.0 | 2150.3 | 10 most frequent of 115 values, 71% of the non-NULL rows: `0.0` (291), `0.8` (50), `1.0` (45), `0.9` (37), `0.7` (31), `1.1` (31), `1.2` (28), `1.4` (21), `1.5` (21), `1.3` (20) | anti-Cardiolipin antibody (IgG) concentration (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The column stores a concentration of an antibody, a quantity that can be summed across examinations if the same unit applies. (candidate, hypothesized, model-proposal, data check not-possible) |
| `aCL IgM` | REAL |  | 0 | 140 | 0.0 | 187122.0 |  | anti-Cardiolipin antibody (IgM) concentration (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The column stores a concentration of an antibody, a quantity that can be summed across examinations if the same unit applies. (candidate, hypothesized, model-proposal, data check not-possible) |
| `ANA` | INTEGER |  | 38 | 8 | 0 | 4096 | all 8 values: `0` (206), `16` (155), `64` (112), `4` (108), `256` (82), `1024` (58), `4096` (46), `4094` (1) | anti-nucleus antibody concentration (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The column stores a concentration of an antibody, a quantity that can be summed across examinations if the same unit applies. (candidate, hypothesized, model-proposal, data check not-possible) |
| `ANA Pattern` | TEXT |  | 261 | 15 | D | p | 8 most frequent of 15 values, 98% of the non-NULL rows: `S` (252), `P` (178), `P,S` (89), `S,P` (11), `D,P` (2), `D,P,S` (2), `S,D` (2), `p` (2) | The pattern observed in the ANA examination, as documented. (candidate, documented, model-extraction, data check not-possible) Quote: “pattern observed in the sheet of ANA examination” |
| `aCL IgA` | INTEGER |  | 0 | 52 | 0 | 48547 | 10 most frequent of 52 values, 88% of the non-NULL rows: `0` (409), `3` (64), `2` (61), `5` (37), `7` (33), `4` (30), `6` (23), `9` (22), `8` (18), `10` (14) | The concentration of anti-Cardiolipin antibody (IgA). (candidate, documented, model-extraction, data check not-possible) Quote: “anti-Cardiolipin antibody (IgA) concentration” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The column stores a concentration of an antibody, a quantity that can be summed across examinations if the same unit applies. (candidate, hypothesized, model-proposal, data check not-possible) |
| `Diagnosis` | TEXT |  | 331 | 181 | AGA | vasculitis | 10 most frequent of 181 values, 51% of the non-NULL rows: `SLE` (95), `SjS` (41), `RA` (29), `SLE, SjS` (18), `MCTD` (15), `APS` (10), `PSS` (10), `Behcet` (9), `RA susp` (8), `RA, SjS` (8) | disease names (accepted, documented, verbatim) <br> names concept [diagnosis](../concepts/diagnosis.md): disease names recorded at the examination (candidate) |
| `KCT` | TEXT |  | 660 | 2 | + | - | all 2 values: `-` (105), `+` (41) | A measure of degree of coagulation, with values '+' (positive) and '-' (negative). (candidate, documented, model-extraction, data check not-possible) Quote: “measure of degree of coagulation” <br> documented codes: `+` = positive; `-` = negative ([codes with quotes](../values/examination-col-kct.md)) |
| `RVVT` | TEXT |  | 660 | 2 | + | - | all 2 values: `-` (99), `+` (47) | A measure of degree of coagulation, with values '+' (positive) and '-' (negative). (candidate, documented, model-extraction, data check not-possible) Quote: “measure of degree of coagulation” <br> documented codes: `+` = positive; `-` = negative ([codes with quotes](../values/examination-col-rvvt.md)) |
| `LAC` | TEXT |  | 584 | 2 | + | - | all 2 values: `-` (147), `+` (75) | A measure of degree of coagulation, with values '+' (positive) and '-' (negative). (candidate, documented, model-extraction, data check not-possible) Quote: “measure of degree of coagulation” <br> documented codes: `+` = positive; `-` = negative ([codes with quotes](../values/examination-col-lac.md)) |
| `Symptoms` | TEXT |  | 726 | 39 | AMI | ûÕûîÆåÉSÉÈû¼îîÉÅÌ | 10 most frequent of 39 values, 58% of the non-NULL rows: `CNS lupus` (14), `brain infarction` (7), `AMI` (4), `PH` (4), `thrombocytopenia` (4), `thrombophlebitis` (4), `Apo` (3), `DVT` (3), `AP` (2), `Abortion` (2) | other symptoms observed (accepted, documented, verbatim) |
| `Thrombosis` | INTEGER |  | 0 | 4 | 0 | 3 | all 4 values: `0` (726), `1` (57), `2` (18), `3` (5) | degree of thrombosis (accepted, documented, verbatim) <br> documented codes: `0` = negative (no thrombosis); `1` = positive (the most serious); `2` = positive (severe); `3` = positive (mild) ([codes with quotes](../values/examination-col-thrombosis.md)) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `Examination Date`: Stored as text in the date format YYYY-MM-DD; in the first 796 non-NULL values.

Documented alternative names: `aCL IgG`: anti-Cardiolipin antibody (IgG); `aCL IgM`: anti-Cardiolipin antibody (IgM); `ANA`: anti-nucleus antibody; `ANA Pattern`: pattern observed in the sheet of ANA examination; `aCL IgA`: anti-Cardiolipin antibody (IgA) concentration; `KCT`: measure of degree of coagulation; `RVVT`: measure of degree of coagulation; `LAC`: measure of degree of coagulation

Values that differ only in case or surrounding spaces: `ANA Pattern` has 15 distinct values, 14 when case and surrounding spaces are ignored; `Diagnosis` has 181 distinct values, 178 when case and surrounding spaces are ignored; `Symptoms` has 39 distinct values, 38 when case and surrounding spaces are ignored. SQL compares the stored strings, so a filter or GROUP BY treats them as different values; that they mean the same is not documented.

## Relationships

- [Examination.ID → Patient.ID](../mappings/examination-id-to-patient.md) (accepted, declared): *patient* (inverse *examinations*), the `Patient` row is the patient who underwent the examination ([patient](../concepts/patient.md))

## Open questions

Raised by the builder model; the documentation does not answer them.

- Which units do the laboratory measurement columns `Examination.aCL IgG`, `Examination.aCL IgM`, `Laboratory.TP`, `Laboratory.ALB`, `Laboratory.UA`, `Laboratory.CRE`, `Laboratory.T-BIL`, `Laboratory.WBC`, `Laboratory.RBC`, `Laboratory.HGB`, `Laboratory.HCT`, `Laboratory.PT`, and `Laboratory.FG` use? Affects: Examination.aCL IgG, Examination.aCL IgM, Laboratory.TP, Laboratory.ALB, Laboratory.UA, Laboratory.CRE, Laboratory.T-BIL, Laboratory.WBC, Laboratory.RBC, Laboratory.HGB, Laboratory.HCT, Laboratory.PT, Laboratory.FG.
- What do the coded or scaled values in `Examination.ANA`, `Examination.ANA Pattern`, `Laboratory.U-PRO`, `Laboratory.RA`, `Laboratory.RNP`, `Laboratory.SM`, `Laboratory.SC170`, `Laboratory.SSA`, `Laboratory.SSB`, and `Laboratory.CENTROMEA` mean? Affects: Examination.ANA, Examination.ANA Pattern, Laboratory.U-PRO, Laboratory.RA, Laboratory.RNP, Laboratory.SM, Laboratory.SC170, Laboratory.SSA, Laboratory.SSB, Laboratory.CENTROMEA.

## Values and rules

- Values: [Codes of Examination.KCT](../values/examination-col-kct.md)
- Values: [Codes of Examination.LAC](../values/examination-col-lac.md)
- Values: [Codes of Examination.RVVT](../values/examination-col-rvvt.md)
- Values: [Codes of Examination.Thrombosis](../values/examination-col-thrombosis.md)
