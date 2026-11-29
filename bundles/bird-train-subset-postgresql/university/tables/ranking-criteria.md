---
type: table
title: ranking_criteria
description: PostgreSQL table ranking_criteria with 3 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/university/
'@id': tables/ranking-criteria
'@type': Table
isPartOf: ./
page: tables/ranking-criteria.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://university/ranking_criteria
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/ranking-criteria#col-id
    '@type': Column
    name: id
    belongsToTable: tables/ranking-criteria
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: ranking_criteria.id
    evidence: [references/database-schema#ranking-criteria]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 21
      nullCount: 0
      distinctCount: 21
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 21
    claim:
    - '@id': tables/ranking-criteria#col-id-description
      '@type': Claim
      statement: unique id number identifying ranking criteria
      about: tables/ranking-criteria#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#ranking-criteria-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/ranking-criteria#col-ranking-system-id
    '@type': Column
    name: ranking_system_id
    belongsToTable: tables/ranking-criteria
    sqlType: bigint
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: ranking_criteria.ranking_system_id
    evidence: [references/database-schema#ranking-criteria]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 21
      nullCount: 0
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 3
      frequentValue:
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 8}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 6}
      frequentValuesComplete: true
    claim:
    - '@id': tables/ranking-criteria#col-ranking-system-id-description
      '@type': Claim
      statement: id number identifying ranking system
      about: tables/ranking-criteria#col-ranking-system-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#ranking-criteria-ranking-system-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/ranking-criteria#col-criteria-name
    '@type': Column
    name: criteria_name
    belongsToTable: tables/ranking-criteria
    sqlType: text
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: ranking_criteria.criteria_name
    evidence: [references/database-schema#ranking-criteria]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 21
      nullCount: 0
      distinctCount: 21
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Alumni
      maxValue: Total Times
    claim:
    - '@id': tables/ranking-criteria#col-criteria-name-description
      '@type': Claim
      statement: name of the criteria
      about: tables/ranking-criteria#col-criteria-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#ranking-criteria-criteria-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [id]
foreignKey: [mappings/ranking-criteria-ranking-system-id-to-ranking-system]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 21
claim:
- '@id': tables/ranking-criteria#row-meaning
  '@type': Claim
  statement: A single row represents one criterion used by a particular ranking system to evaluate universities.
  about: tables/ranking-criteria
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#ranking-criteria, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/ranking-criteria#table-description
  '@type': Claim
  statement: This table lists the criteria (e.g., Teaching, Research, Citations) that are associated with each university ranking system. Each criterion belongs to one ranking system via the foreign key ranking_system_id. The table provides a catalog of the various metrics used in different ranking methodologies.
  about: tables/ranking-criteria
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#ranking-criteria, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `ranking_criteria`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one criterion used by a particular ranking system to evaluate universities.
- **table description** (candidate, hypothesized, model-proposal): This table lists the criteria (e.g., Teaching, Research, Citations) that are associated with each university ranking system. Each criterion belongs to one ranking system via the foreign key ranking_system_id. The table provides a catalog of the various metrics used in different ranking methodologies.

Each row is one [ranking criterion](../concepts/ranking-criterion.md) (candidate): A ranking criterion is identified by a unique id, belongs to a ranking system, and has a criteria name; it is used to evaluate universities in a given year. Named by `criteria_name`.

Rows: 21.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | bigint | PK | 0 | 21 | 1 | 21 |  | unique id number identifying ranking criteria (accepted, documented, verbatim) |
| `ranking_system_id` | bigint | FK | 0 | 3 | 1 | 3 | all 3 values: `3` (8), `2` (7), `1` (6) | id number identifying ranking system (accepted, documented, verbatim) <br> refers to concept [ranking system](../concepts/ranking-system.md): ranking system that the criterion belongs to (candidate); a ranking system is named by `ranking_system.system_name` |
| `criteria_name` | text |  | 0 | 21 | Alumni | Total Times |  | name of the criteria (accepted, documented, verbatim) <br> names concept [ranking criterion](../concepts/ranking-criterion.md): name of the ranking criterion (candidate) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [ranking_criteria.ranking_system_id → ranking_system.id](../mappings/ranking-criteria-ranking-system-id-to-ranking-system.md) (accepted, declared): *ranking system* (inverse *ranking criteria*), the `ranking_system` row is the ranking system that the criterion belongs to ([ranking system](../concepts/ranking-system.md))
- [university_ranking_year.ranking_criteria_id → ranking_criteria.id](../mappings/university-ranking-year-ranking-criteria-id-to-ranking-criteria.md) (accepted, declared): *ranking criterion* (inverse *university ranking scores*), the `ranking_criteria` row is the ranking criterion for which the university received a score in a given year ([ranking criterion](../concepts/ranking-criterion.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`university_ranking_year`](../tables/university-ranking-year.md) to [`university`](../tables/university.md); `university_ranking_year` rows per `ranking_criteria` row that has any (`university_ranking_year.ranking_criteria_id`: 1410.1 on average).
