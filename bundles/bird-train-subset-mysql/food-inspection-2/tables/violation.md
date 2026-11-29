---
type: table
title: violation
description: MySQL table violation with 4 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-mysql/food-inspection-2/
'@id': tables/violation
'@type': Table
isPartOf: ./
page: tables/violation.md
generated: {'@id': activities/build-bird-train-subset-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: mysql://food-inspection-2/violation
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/violation#col-inspection-id
    '@type': Column
    name: inspection_id
    belongsToTable: tables/violation
    sqlType: int
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: violation.inspection_id
    evidence: [references/database-schema#violation]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 525709
      nullCount: 0
      distinctCount: 114982
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 44247
      maxValue: 1992212
    claim:
    - '@id': tables/violation#col-inspection-id-description
      '@type': Claim
      statement: the unique id for the inspection
      about: tables/violation#col-inspection-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#violation-inspection-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/violation#col-point-id
    '@type': Column
    name: point_id
    belongsToTable: tables/violation
    sqlType: int
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: violation.point_id
    evidence: [references/database-schema#violation]
    primaryKeyPosition: 2
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 525709
      nullCount: 0
      distinctCount: 46
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 1
      maxValue: 70
    claim:
    - '@id': tables/violation#col-point-id-description
      '@type': Claim
      statement: the inspection point id
      about: tables/violation#col-point-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#violation-point-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/violation#col-fine
    '@type': Column
    name: fine
    belongsToTable: tables/violation
    sqlType: int
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: violation.fine
    evidence: [references/database-schema#violation]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 525709
      nullCount: 0
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 0
      maxValue: 500
      frequentValue:
      - {'@type': ValueCount, storedValue: 100, valueRowCount: 375998}
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 76873}
      - {'@type': ValueCount, storedValue: 250, valueRowCount: 45999}
      - {'@type': ValueCount, storedValue: 500, valueRowCount: 26839}
      frequentValuesComplete: true
    claim:
    - '@id': tables/violation#col-fine-description
      '@type': Claim
      statement: the fine of the violation
      about: tables/violation#col-fine
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#violation-fine]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/violation#col-fine-scale
      '@type': Claim
      statement: 'Scale: The fine of more serious food safety problems will be higher.'
      about: tables/violation#col-fine
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#violation-fine]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: The fine of more serious food safety problems will be higher.
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/violation#col-fine-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The fine is a monetary amount per violation, so summing fines over rows gives the total fines for the selected violations.'
      about: tables/violation#col-fine
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#violation, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/violation#col-inspector-comment
    '@type': Column
    name: inspector_comment
    belongsToTable: tables/violation
    sqlType: text
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: violation.inspector_comment
    evidence: [references/database-schema#violation]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 525709
      nullCount: 5843
      distinctCount: 414251
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: '  '
      maxValue: weak water pressure at deli and main kitchen hand sinks, instructed to provide under city pressure.
      frequentValue:
      - {'@type': ValueCount, storedValue: VIOLATION CORRECTED., valueRowCount: 10650}
      - {'@type': ValueCount, storedValue: CORRECTED., valueRowCount: 10355}
      - {'@type': ValueCount, storedValue: VIOLATION CORRECTED, valueRowCount: 7428}
      frequentValuesComplete: false
      foldedDistinctCount: 390567
      collationDistinctCount: 413486
      comparisonCollation: utf8mb4_0900_ai_ci
    claim:
    - '@id': tables/violation#col-inspector-comment-description
      '@type': Claim
      statement: the comment of the inspector
      about: tables/violation#col-inspector-comment
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#violation-inspector-comment]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [inspection_id, point_id]
foreignKey: [mappings/violation-inspection-id-to-inspection, mappings/violation-point-id-to-inspection-point]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 525709
claim:
- '@id': tables/violation#row-meaning
  '@type': Claim
  statement: A row records a single violation found during a specific inspection, identified by the inspection and the inspection point, with an associated fine and the inspector's comment.
  about: tables/violation
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#violation, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/violation#table-description
  '@type': Claim
  statement: The table links inspections to specific inspection points and records the fine imposed for each violation along with the inspector's comment. It appears to be a many-to-many relationship between inspections and inspection points, with each combination being unique. The fine values are limited to a few discrete amounts, suggesting a severity-based fine structure.
  about: tables/violation
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#violation, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/violation#conceptual-role
  '@type': Claim
  statement: An entity in its own right that links `inspection`, `inspection_point`. A row records a specific violation found during an inspection, with its own fine and comment, so it is a thing of its own rather than a mere relationship.
  about: tables/violation
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#violation, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `violation`

- **row meaning** (candidate, hypothesized, model-proposal): A row records a single violation found during a specific inspection, identified by the inspection and the inspection point, with an associated fine and the inspector's comment.
- **table description** (candidate, hypothesized, model-proposal): The table links inspections to specific inspection points and records the fine imposed for each violation along with the inspector's comment. It appears to be a many-to-many relationship between inspections and inspection points, with each combination being unique. The fine values are limited to a few discrete amounts, suggesting a severity-based fine structure.
- **conceptual role** (candidate, hypothesized, model-proposal): An entity in its own right that links `inspection`, `inspection_point`. A row records a specific violation found during an inspection, with its own fine and comment, so it is a thing of its own rather than a mere relationship.

Each row is one [violation](../concepts/violation.md) (candidate): A violation is a food safety infraction identified at an inspection point during a specific inspection, with an associated fine and inspector's comment.

Rows: 525709.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `inspection_id` | int | PK, FK | 0 | 114982 | 44247 | 1992212 |  | the unique id for the inspection (accepted, documented, verbatim) <br> refers to concept [inspection](../concepts/inspection.md): inspection in which the violation was found (candidate) |
| `point_id` | int | PK, FK | 0 | 46 | 1 | 70 |  | the inspection point id (accepted, documented, verbatim) <br> refers to concept [inspection point](../concepts/inspection-point.md): inspection point that was violated (candidate) |
| `fine` | int |  | 0 | 4 | 0 | 500 | all 4 values: `100` (375998), `0` (76873), `250` (45999), `500` (26839) | the fine of the violation (accepted, documented, verbatim) <br> Scale: The fine of more serious food safety problems will be higher. (candidate, documented, model-extraction, data check not-possible) Quote: “The fine of more serious food safety problems will be higher.” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The fine is a monetary amount per violation, so summing fines over rows gives the total fines for the selected violations. (candidate, hypothesized, model-proposal, data check not-possible) <br> documented codes: `100` = Minor; `250` = Serious; `500` = Critical ([codes with quotes](../values/violation-col-fine.md)) <br> measurement of concept [fine](../concepts/fine.md): fine amount for the violation (candidate) |
| `inspector_comment` | text |  | 5843 | 414251 |    | weak water pressure at deli and main kit… | 3 most frequent of 414251 values, 5% of the non-NULL rows: `VIOLATION CORRECTED.` (10650), `CORRECTED.` (10355), `VIOLATION CORRECTED` (7428) | the comment of the inspector (accepted, documented, verbatim) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Values that differ only in case or surrounding spaces: `inspector_comment` has 414251 distinct values, 390567 when case and surrounding spaces are ignored; MySQL compares `inspector_comment` under its collation utf8mb4_0900_ai_ci, in which `=`, `IN`, `GROUP BY` and `DISTINCT` treat its 414251 stored values as 413486 (case and accents ignored). Where the collation merges spellings, a filter or GROUP BY treats them as one value; everywhere else SQL compares the stored strings. That they mean the same is not documented.

## Relationships

- [violation.inspection_id → inspection.inspection_id](../mappings/violation-inspection-id-to-inspection.md) (accepted, declared): *inspection with violation* (inverse *violations*), the `inspection` row is the inspection in which the violation was found ([inspection](../concepts/inspection.md))
- [violation.point_id → inspection_point.point_id](../mappings/violation-point-id-to-inspection-point.md) (accepted, declared): *violated inspection point* (inverse *violations*), the `inspection_point` row is the inspection point that was violated ([inspection point](../concepts/inspection-point.md))

## Values and rules

- Values: [Codes of violation.fine](../values/violation-col-fine.md)
