---
type: table
title: region_sales
description: PostgreSQL table region_sales with 3 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/video-games/
'@id': tables/region-sales
'@type': Table
isPartOf: ./
page: tables/region-sales.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://video-games/region_sales
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/region-sales#col-region-id
    '@type': Column
    name: region_id
    belongsToTable: tables/region-sales
    sqlType: bigint
    position: 1
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: region_sales.region_id
    evidence: [references/database-schema#region-sales]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 65320
      nullCount: 0
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 4
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 16330}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 16330}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 16330}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 16330}
      frequentValuesComplete: true
    claim:
    - '@id': tables/region-sales#col-region-id-description
      '@type': Claim
      statement: the id of the region
      about: tables/region-sales#col-region-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#region-sales-region-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/region-sales#col-game-platform-id
    '@type': Column
    name: game_platform_id
    belongsToTable: tables/region-sales
    sqlType: bigint
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: region_sales.game_platform_id
    evidence: [references/database-schema#region-sales]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 65320
      nullCount: 0
      distinctCount: 16326
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 16326
    claim:
    - '@id': tables/region-sales#col-game-platform-id-description
      '@type': Claim
      statement: the id of the game platform
      about: tables/region-sales#col-game-platform-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#region-sales-game-platform-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/region-sales#col-num-sales
    '@type': Column
    name: num_sales
    belongsToTable: tables/region-sales
    sqlType: real
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: region_sales.num_sales
    evidence: [references/database-schema#region-sales]
    altLabel: number sales
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 65320
      nullCount: 0
      distinctCount: 494
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '41.49', '@type': 'xsd:decimal'}
      frequentValue:
      - {'@type': ValueCount, storedValue: {'@value': '0.0', '@type': 'xsd:decimal'}, valueRowCount: 26672}
      - {'@type': ValueCount, storedValue: {'@value': '0.01', '@type': 'xsd:decimal'}, valueRowCount: 6072}
      - {'@type': ValueCount, storedValue: {'@value': '0.02', '@type': 'xsd:decimal'}, valueRowCount: 4070}
      - {'@type': ValueCount, storedValue: {'@value': '0.03', '@type': 'xsd:decimal'}, valueRowCount: 2890}
      - {'@type': ValueCount, storedValue: {'@value': '0.04', '@type': 'xsd:decimal'}, valueRowCount: 2305}
      - {'@type': ValueCount, storedValue: {'@value': '0.05', '@type': 'xsd:decimal'}, valueRowCount: 1860}
      - {'@type': ValueCount, storedValue: {'@value': '0.06', '@type': 'xsd:decimal'}, valueRowCount: 1568}
      - {'@type': ValueCount, storedValue: {'@value': '0.07', '@type': 'xsd:decimal'}, valueRowCount: 1408}
      - {'@type': ValueCount, storedValue: {'@value': '0.08', '@type': 'xsd:decimal'}, valueRowCount: 1198}
      - {'@type': ValueCount, storedValue: {'@value': '0.09', '@type': 'xsd:decimal'}, valueRowCount: 1008}
      frequentValuesComplete: false
    claim:
    - '@id': tables/region-sales#col-num-sales-description
      '@type': Claim
      statement: the number of sales in this region
      about: tables/region-sales#col-num-sales
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#region-sales-num-sales]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/region-sales#col-num-sales-scale
      '@type': Claim
      statement: 'Scale: The game platform with higher num_sales is more popular in the region.'
      about: tables/region-sales#col-num-sales
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#region-sales-num-sales]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: The game platform with higher num_sales is more popular in the region.
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/region-sales#col-num-sales-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The column records the number of sales for a game platform in a region, so summing over rows of the same region and game platform is meaningful.'
      about: tables/region-sales#col-num-sales
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#region-sales, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
foreignKey: [mappings/region-sales-game-platform-id-to-game-platform, mappings/region-sales-region-id-to-region]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 65320
claim:
- '@id': tables/region-sales#row-meaning
  '@type': Claim
  statement: A row records the number of sales for a specific game platform in a specific region.
  about: tables/region-sales
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#region-sales, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/region-sales#table-description
  '@type': Claim
  statement: This table links regions and game platforms, storing the number of sales for each combination. It appears to contain one row per region and game platform pair, with the sales figure in the num_sales column.
  about: tables/region-sales
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#region-sales, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/region-sales#gap-1
  '@type': KnowledgeGap
  label: Unit of region_sales.num_sales
  description: Which unit does `region_sales.num_sales` use?
  scope: scopes/snapshot-v1
  about: [tables/region-sales#col-num-sales]
---

# Table `region_sales`

- **row meaning** (candidate, hypothesized, model-proposal): A row records the number of sales for a specific game platform in a specific region.
- **table description** (candidate, hypothesized, model-proposal): This table links regions and game platforms, storing the number of sales for each combination. It appears to contain one row per region and game platform pair, with the sales figure in the num_sales column.

Each row is one [regional game platform sales](../concepts/regional-game-platform-sales.md) (candidate): A regional game platform sales is the number of sales recorded for a specific game platform in a specific region.

Rows: 65320.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `region_id` | bigint | FK | 0 | 4 | 1 | 4 | all 4 values: `1` (16330), `2` (16330), `3` (16330), `4` (16330) | the id of the region (accepted, documented, verbatim) <br> refers to concept [region](../concepts/region.md): region in which sales are recorded (candidate); a region is named by `region.region_name` |
| `game_platform_id` | bigint | FK | 0 | 16326 | 1 | 16326 |  | the id of the game platform (accepted, documented, verbatim) <br> refers to concept [game platform release](../concepts/game-platform-release.md): game platform release for which sales are recorded (candidate) |
| `num_sales` | real |  | 0 | 494 | 0.0 | 41.49 | 10 most frequent of 494 values, 75% of the non-NULL rows: `0.0` (26672), `0.01` (6072), `0.02` (4070), `0.03` (2890), `0.04` (2305), `0.05` (1860), `0.06` (1568), `0.07` (1408), `0.08` (1198), `0.09` (1008) | the number of sales in this region (accepted, documented, verbatim) <br> Scale: The game platform with higher num_sales is more popular in the region. (candidate, documented, model-extraction, data check not-possible) Quote: “The game platform with higher num_sales is more popular in the region.” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The column records the number of sales for a game platform in a region, so summing over rows of the same region and game platform is meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Documented alternative names: `num_sales`: number sales

## Relationships

- [region_sales.game_platform_id → game_platform.id](../mappings/region-sales-game-platform-id-to-game-platform.md) (accepted, declared): *game platform release* (inverse *region sales*), the `game_platform` row is the game platform release for which sales are recorded ([game platform release](../concepts/game-platform-release.md))
- [region_sales.region_id → region.id](../mappings/region-sales-region-id-to-region.md) (accepted, declared): *region* (inverse *region sales*), the `region` row is the region in which sales are recorded ([region](../concepts/region.md))

## Open questions

Raised by the builder model; the documentation does not answer them.

- Which unit does `region_sales.num_sales` use? Affects: region_sales.num_sales.

## Values and rules

- Rule: [number of games sold in the region](../rules/number-of-games-sold-in-the-region.md)
