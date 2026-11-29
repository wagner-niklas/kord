---
type: table
title: university_ranking_year
description: PostgreSQL table university_ranking_year with 4 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/university/
'@id': tables/university-ranking-year
'@type': Table
isPartOf: ./
page: tables/university-ranking-year.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://university/university_ranking_year
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/university-ranking-year#col-university-id
    '@type': Column
    name: university_id
    belongsToTable: tables/university-ranking-year
    sqlType: bigint
    position: 1
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: university_ranking_year.university_id
    evidence: [references/database-schema#university-ranking-year]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 29612
      nullCount: 0
      distinctCount: 1065
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 1107
    claim:
    - '@id': tables/university-ranking-year#col-university-id-description
      '@type': Claim
      statement: the id of the university
      about: tables/university-ranking-year#col-university-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#university-ranking-year-university-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/university-ranking-year#col-ranking-criteria-id
    '@type': Column
    name: ranking_criteria_id
    belongsToTable: tables/university-ranking-year
    sqlType: bigint
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: university_ranking_year.ranking_criteria_id
    evidence: [references/database-schema#university-ranking-year]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 29612
      nullCount: 0
      distinctCount: 21
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 21
    claim:
    - '@id': tables/university-ranking-year#col-ranking-criteria-id-description
      '@type': Claim
      statement: the id of the ranking criteria
      about: tables/university-ranking-year#col-ranking-criteria-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#university-ranking-year-ranking-criteria-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/university-ranking-year#col-year
    '@type': Column
    name: year
    belongsToTable: tables/university-ranking-year
    sqlType: bigint
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: university_ranking_year.year
    evidence: [references/database-schema#university-ranking-year]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 29612
      nullCount: 0
      distinctCount: 12
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2005
      maxValue: 2016
      frequentValue:
      - {'@type': ValueCount, storedValue: 2015, valueRowCount: 9712}
      - {'@type': ValueCount, storedValue: 2014, valueRowCount: 9678}
      - {'@type': ValueCount, storedValue: 2012, valueRowCount: 2473}
      - {'@type': ValueCount, storedValue: 2013, valueRowCount: 2472}
      - {'@type': ValueCount, storedValue: 2011, valueRowCount: 1607}
      - {'@type': ValueCount, storedValue: 2016, valueRowCount: 660}
      - {'@type': ValueCount, storedValue: 2007, valueRowCount: 511}
      - {'@type': ValueCount, storedValue: 2008, valueRowCount: 504}
      - {'@type': ValueCount, storedValue: 2010, valueRowCount: 504}
      - {'@type': ValueCount, storedValue: 2005, valueRowCount: 497}
      frequentValuesComplete: false
    claim:
    - '@id': tables/university-ranking-year#col-year-description
      '@type': Claim
      statement: ranking year
      about: tables/university-ranking-year#col-year
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#university-ranking-year-year]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/university-ranking-year#col-score
    '@type': Column
    name: score
    belongsToTable: tables/university-ranking-year
    sqlType: bigint
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: university_ranking_year.score
    evidence: [references/database-schema#university-ranking-year]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 29612
      nullCount: 130
      distinctCount: 997
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 1000
    claim:
    - '@id': tables/university-ranking-year#col-score-description
      '@type': Claim
      statement: ranking score
      about: tables/university-ranking-year#col-score
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#university-ranking-year-score]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/university-ranking-year#col-score-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The score is a rating or ranking score whose values are not additive across rows; summing scores of different universities or criteria is not meaningful.'
      about: tables/university-ranking-year#col-score
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#university-ranking-year, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
foreignKey: [mappings/university-ranking-year-ranking-criteria-id-to-ranking-criteria, mappings/university-ranking-year-university-id-to-university]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 29612
claim:
- '@id': tables/university-ranking-year#row-meaning
  '@type': Claim
  statement: Each row records the score a university received for a particular ranking criterion in a given year.
  about: tables/university-ranking-year
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#university-ranking-year, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/university-ranking-year#table-description
  '@type': Claim
  statement: This table stores yearly ranking scores for universities across various ranking criteria. Each row links a university to a ranking criterion and a year, with a numeric score. The table appears to be a fact table in a star schema, referencing the university and ranking_criteria tables.
  about: tables/university-ranking-year
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#university-ranking-year, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/university-ranking-year#gap-2
  '@type': KnowledgeGap
  label: Meaning of year in university_ranking_year
  description: What does the `year` column in `university_ranking_year` represent? Is it the calendar year in which the ranking was published, the year the ranking data was collected, or some other period?
  scope: scopes/snapshot-v1
  about: [tables/university-ranking-year#col-year]
---

# Table `university_ranking_year`

- **row meaning** (candidate, hypothesized, model-proposal): Each row records the score a university received for a particular ranking criterion in a given year.
- **table description** (candidate, hypothesized, model-proposal): This table stores yearly ranking scores for universities across various ranking criteria. Each row links a university to a ranking criterion and a year, with a numeric score. The table appears to be a fact table in a star schema, referencing the university and ranking_criteria tables.

Each row is one [university ranking score](../concepts/university-ranking-score.md) (candidate): A university ranking score is the score a university received for a particular ranking criterion in a given year.

Rows: 29612.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `university_id` | bigint | FK | 0 | 1065 | 1 | 1107 |  | the id of the university (accepted, documented, verbatim) <br> refers to concept [university](../concepts/university.md): university that received a ranking score in a given year (candidate); a university is named by `university.university_name` |
| `ranking_criteria_id` | bigint | FK | 0 | 21 | 1 | 21 |  | the id of the ranking criteria (accepted, documented, verbatim) <br> refers to concept [ranking criterion](../concepts/ranking-criterion.md): ranking criterion for which the university received a score in a given year (candidate); a ranking criterion is named by `ranking_criteria.criteria_name` |
| `year` | bigint |  | 0 | 12 | 2005 | 2016 | 10 most frequent of 12 values, 96% of the non-NULL rows: `2015` (9712), `2014` (9678), `2012` (2473), `2013` (2472), `2011` (1607), `2016` (660), `2007` (511), `2008` (504), `2010` (504), `2005` (497) | ranking year (accepted, documented, verbatim) |
| `score` | bigint |  | 130 | 997 | 0 | 1000 |  | ranking score (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The score is a rating or ranking score whose values are not additive across rows; summing scores of different universities or criteria is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [university_ranking_year.ranking_criteria_id → ranking_criteria.id](../mappings/university-ranking-year-ranking-criteria-id-to-ranking-criteria.md) (accepted, declared): *ranking criterion* (inverse *university ranking scores*), the `ranking_criteria` row is the ranking criterion for which the university received a score in a given year ([ranking criterion](../concepts/ranking-criterion.md))
- [university_ranking_year.university_id → university.id](../mappings/university-ranking-year-university-id-to-university.md) (accepted, declared): *university* (inverse *ranking scores*), the `university` row is the university that received a ranking score in a given year ([university](../concepts/university.md))

## Open questions

Raised by the builder model; the documentation does not answer them.

- What does the `year` column in `university_ranking_year` represent? Is it the calendar year in which the ranking was published, the year the ranking data was collected, or some other period? Affects: university_ranking_year.year.
