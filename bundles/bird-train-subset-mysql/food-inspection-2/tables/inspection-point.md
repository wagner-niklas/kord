---
type: table
title: inspection_point
description: MySQL table inspection_point with 6 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-mysql/food-inspection-2/
'@id': tables/inspection-point
'@type': Table
isPartOf: ./
page: tables/inspection-point.md
generated: {'@id': activities/build-bird-train-subset-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: mysql://food-inspection-2/inspection_point
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/inspection-point#col-point-id
    '@type': Column
    name: point_id
    belongsToTable: tables/inspection-point
    sqlType: int
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: inspection_point.point_id
    evidence: [references/database-schema#inspection-point]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 46
      nullCount: 0
      distinctCount: 46
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 1
      maxValue: 70
    claim:
    - '@id': tables/inspection-point#col-point-id-description
      '@type': Claim
      statement: the unique id for the inspection point
      about: tables/inspection-point#col-point-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#inspection-point-point-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/inspection-point#col-description
    '@type': Column
    name: Description
    belongsToTable: tables/inspection-point
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: inspection_point.Description
    evidence: [references/database-schema#inspection-point]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 46
      nullCount: 0
      distinctCount: 46
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: '* Certified Food Manager on site when potentially hazardous foods are prepared and served'
      maxValue: 'Water source: safe, hot & cold under city pressure'
    claim:
    - '@id': tables/inspection-point#col-description-description
      '@type': Claim
      statement: the specific description of the inspection results
      about: tables/inspection-point#col-description
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#inspection-point-description]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/inspection-point#col-category
    '@type': Column
    name: category
    belongsToTable: tables/inspection-point
    sqlType: text
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: inspection_point.category
    evidence: [references/database-schema#inspection-point]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 46
      nullCount: 0
      distinctCount: 14
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: Compliance
      maxValue: Wash and Waste Water Disposal
      frequentValue:
      - {'@type': ValueCount, storedValue: Food Protection, valueRowCount: 13}
      - {'@type': ValueCount, storedValue: Food Maintenance, valueRowCount: 12}
      - {'@type': ValueCount, storedValue: Food Equipment and Utensil, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: Insect and Rodent Control, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: Compliance, valueRowCount: 2}
      - {'@type': ValueCount, storedValue: Food Equipment and Utensil Sanitation, valueRowCount: 2}
      - {'@type': ValueCount, storedValue: Toilet / Hand Washing Facilities For Customers, valueRowCount: 2}
      - {'@type': ValueCount, storedValue: Toilet and Hand Washing Facilities for Staff, valueRowCount: 2}
      - {'@type': ValueCount, storedValue: Wash and Waste Water Disposal, valueRowCount: 2}
      frequentValuesComplete: false
    claim:
    - '@id': tables/inspection-point#col-category-description
      '@type': Claim
      statement: the inspection category
      about: tables/inspection-point#col-category
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#inspection-point-category]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/inspection-point#col-code
    '@type': Column
    name: code
    belongsToTable: tables/inspection-point
    sqlType: text
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: inspection_point.code
    evidence: [references/database-schema#inspection-point]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 46
      nullCount: 0
      distinctCount: 17
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 7-32-010 Through 090
      maxValue: Garbage 7-38-022
      frequentValue:
      - {'@type': ValueCount, storedValue: '7-38-030, 015, 010 (A), 005 (A)', valueRowCount: 12}
      - {'@type': ValueCount, storedValue: 7-38-005 (A), valueRowCount: 9}
      - {'@type': ValueCount, storedValue: 7-38-030, valueRowCount: 5}
      - {'@type': ValueCount, storedValue: 7-38-031, valueRowCount: 5}
      - {'@type': ValueCount, storedValue: 7-38-005 (B) (B-2), valueRowCount: 2}
      - {'@type': ValueCount, storedValue: 7-38-010 (A) (B), valueRowCount: 2}
      frequentValuesComplete: false
      foldedDistinctCount: 16
    claim:
    - '@id': tables/inspection-point#col-code-description
      '@type': Claim
      statement: the sanitary operating requirement code
      about: tables/inspection-point#col-code
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#inspection-point-code]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/inspection-point#col-fine
    '@type': Column
    name: fine
    belongsToTable: tables/inspection-point
    sqlType: int
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: inspection_point.fine
    evidence: [references/database-schema#inspection-point]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 46
      nullCount: 0
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 100
      maxValue: 500
      frequentValue:
      - {'@type': ValueCount, storedValue: 100, valueRowCount: 17}
      - {'@type': ValueCount, storedValue: 250, valueRowCount: 15}
      - {'@type': ValueCount, storedValue: 500, valueRowCount: 14}
      frequentValuesComplete: true
    claim:
    - '@id': tables/inspection-point#col-fine-description
      '@type': Claim
      statement: the fines for food safety problems
      about: tables/inspection-point#col-fine
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#inspection-point-fine]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/inspection-point#col-fine-scale
      '@type': Claim
      statement: 'Scale: The fine of more serious food safety problems will be higher.'
      about: tables/inspection-point#col-fine
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#inspection-point-fine]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: The fine of more serious food safety problems will be higher.
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/inspection-point#col-fine-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The fine is a monetary amount assigned to each inspection point, so summing fines over rows is meaningful when the rows represent the same kind of food safety problem.'
      about: tables/inspection-point#col-fine
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#inspection-point, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/inspection-point#col-point-level
    '@type': Column
    name: point_level
    belongsToTable: tables/inspection-point
    sqlType: text
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: inspection_point.point_level
    evidence: [references/database-schema#inspection-point]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 46
      nullCount: 0
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: Critical
      maxValue: 'Serious '
      frequentValue:
      - {'@type': ValueCount, storedValue: 'Minor   ', valueRowCount: 17}
      - {'@type': ValueCount, storedValue: 'Serious ', valueRowCount: 15}
      - {'@type': ValueCount, storedValue: Critical, valueRowCount: 14}
      frequentValuesComplete: true
    claim:
    - '@id': tables/inspection-point#col-point-level-description
      '@type': Claim
      statement: The severity level of the inspection point, with values Critical, Serious, or Minor.
      about: tables/inspection-point#col-point-level
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#inspection-point-point-level]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: Critical / Serious/ Minor
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [point_id]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 46
claim:
- '@id': tables/inspection-point#row-meaning
  '@type': Claim
  statement: A single row represents one specific inspection point, which is a particular food safety requirement or condition that is checked during an inspection, along with its category, code, fine, and severity level.
  about: tables/inspection-point
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#inspection-point, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/inspection-point#table-description
  '@type': Claim
  statement: The table lists individual inspection points used in food safety inspections. Each point has a unique identifier, a description of the inspection result or requirement, a category, a sanitary operating requirement code, a fine amount, and a severity level (Critical, Serious, or Minor). The table appears to serve as a reference catalog of possible inspection findings.
  about: tables/inspection-point
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#inspection-point, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/inspection-point#gap-1
  '@type': KnowledgeGap
  label: Meaning of inspection_point.code
  description: What does each value of `inspection_point.code` stand for?
  scope: scopes/snapshot-v1
  about: [tables/inspection-point#col-code]
---

# Table `inspection_point`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one specific inspection point, which is a particular food safety requirement or condition that is checked during an inspection, along with its category, code, fine, and severity level.
- **table description** (candidate, hypothesized, model-proposal): The table lists individual inspection points used in food safety inspections. Each point has a unique identifier, a description of the inspection result or requirement, a category, a sanitary operating requirement code, a fine amount, and a severity level (Critical, Serious, or Minor). The table appears to serve as a reference catalog of possible inspection findings.

Each row is one [inspection point](../concepts/inspection-point.md) (candidate): A specific food safety requirement or condition that is checked during an inspection, identified by a unique point ID and having a category, code, fine, and severity level.

Rows: 46.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `point_id` | int | PK | 0 | 46 | 1 | 70 |  | the unique id for the inspection point (accepted, documented, verbatim) |
| `Description` | text |  | 0 | 46 | * Certified Food Manager on site when po… | Water source: safe, hot & cold under cit… |  | the specific description of the inspection results (accepted, documented, verbatim) |
| `category` | text |  | 0 | 14 | Compliance | Wash and Waste Water Disposal | 9 most frequent of 14 values, 89% of the non-NULL rows: `Food Protection` (13), `Food Maintenance` (12), `Food Equipment and Utensil` (3), `Insect and Rodent Control` (3), `Compliance` (2), `Food Equipment and Utensil Sanitation` (2), `Toilet / Hand Washing Facilities For Customers` (2), `Toilet and Hand Washing Facilities for Staff` (2), `Wash and Waste Water Disposal` (2) | the inspection category (accepted, documented, verbatim) |
| `code` | text |  | 0 | 17 | 7-32-010 Through 090 | Garbage 7-38-022 | 6 most frequent of 17 values, 76% of the non-NULL rows: `7-38-030, 015, 010 (A), 005 (A)` (12), `7-38-005 (A)` (9), `7-38-030` (5), `7-38-031` (5), `7-38-005 (B) (B-2)` (2), `7-38-010 (A) (B)` (2) | the sanitary operating requirement code (accepted, documented, verbatim) |
| `fine` | int |  | 0 | 3 | 100 | 500 | all 3 values: `100` (17), `250` (15), `500` (14) | the fines for food safety problems (accepted, documented, verbatim) <br> Scale: The fine of more serious food safety problems will be higher. (candidate, documented, model-extraction, data check not-possible) Quote: “The fine of more serious food safety problems will be higher.” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The fine is a monetary amount assigned to each inspection point, so summing fines over rows is meaningful when the rows represent the same kind of food safety problem. (candidate, hypothesized, model-proposal, data check not-possible) <br> documented codes: `100` = Minor; `250` = Serious; `500` = Critical ([codes with quotes](../values/inspection-point-col-fine.md)) <br> measurement of concept [fine](../concepts/fine.md): fine amount for the inspection point (candidate) |
| `point_level` | text |  | 0 | 3 | Critical | Serious  | all 3 values: `Minor   ` (17), `Serious ` (15), `Critical` (14) | The severity level of the inspection point, with values Critical, Serious, or Minor. (candidate, documented, model-extraction, data check not-possible) Quote: “Critical / Serious/ Minor” <br> documented codes: `Critical`; `Serious `; `Minor   ` ([codes with quotes](../values/inspection-point-col-point-level.md)) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Values that differ only in case or surrounding spaces: `code` has 17 distinct values, 16 when case and surrounding spaces are ignored. Where the collation merges spellings, a filter or GROUP BY treats them as one value; everywhere else SQL compares the stored strings. That they mean the same is not documented.

## Relationships

- [violation.point_id → inspection_point.point_id](../mappings/violation-point-id-to-inspection-point.md) (accepted, declared): *violated inspection point* (inverse *violations*), the `inspection_point` row is the inspection point that was violated ([inspection point](../concepts/inspection-point.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`violation`](../tables/violation.md) to [`inspection`](../tables/inspection.md); `violation` rows per `inspection_point` row that has any (`violation.point_id`: 11428.5 on average).

## Open questions

Raised by the builder model; the documentation does not answer them.

- What does each value of `inspection_point.code` stand for? Affects: inspection_point.code.

## Values and rules

- Values: [Codes of inspection_point.fine](../values/inspection-point-col-fine.md)
- Values: [Codes of inspection_point.point_level](../values/inspection-point-col-point-level.md)
