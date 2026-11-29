---
type: table
title: foreign_data
description: MySQL table foreign_data with 8 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/card-games/
'@id': tables/foreign-data
'@type': Table
isPartOf: ./
page: tables/foreign-data.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: mysql://card-games/foreign_data
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/foreign-data#col-id
    '@type': Column
    name: id
    belongsToTable: tables/foreign-data
    sqlType: int
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: foreign_data.id
    evidence: [references/database-schema#foreign-data]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 229186
      nullCount: 0
      distinctCount: 229186
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 1
      maxValue: 229205
    claim:
    - '@id': tables/foreign-data#col-id-description
      '@type': Claim
      statement: unique id number identifying this row of data
      about: tables/foreign-data#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#foreign-data-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/foreign-data#col-flavortext
    '@type': Column
    name: flavorText
    belongsToTable: tables/foreign-data
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: foreign_data.flavorText
    evidence: [references/database-schema#foreign-data]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 229186
      nullCount: 0
      distinctCount: 111166
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: ''
      maxValue: ５柱の神々。１つの目的。
      frequentValue:
      - {'@type': ValueCount, storedValue: '', valueRowCount: 100767}
      - {'@type': ValueCount, storedValue: 全ての種には繋がりがあり、互いを無限の彼方から呼び合う。, valueRowCount: 13}
      - {'@type': ValueCount, storedValue: 文明の手による介入がなければ、自然は必ずその必要に応じて自らを変容させる。, valueRowCount: 13}
      frequentValuesComplete: false
      foldedDistinctCount: 111122
      collationDistinctCount: 111075
      comparisonCollation: utf8mb4_0900_ai_ci
    claim:
    - '@id': tables/foreign-data#col-flavortext-description
      '@type': Claim
      statement: The foreign flavor text of the card.
      about: tables/foreign-data#col-flavortext
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#foreign-data-flavortext]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/foreign-data#col-language
    '@type': Column
    name: language
    belongsToTable: tables/foreign-data
    sqlType: text
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: foreign_data.language
    evidence: [references/database-schema#foreign-data]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 229186
      nullCount: 0
      distinctCount: 16
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: Ancient Greek
      maxValue: Spanish
      frequentValue:
      - {'@type': ValueCount, storedValue: Japanese, valueRowCount: 31226}
      - {'@type': ValueCount, storedValue: French, valueRowCount: 29301}
      - {'@type': ValueCount, storedValue: German, valueRowCount: 28891}
      - {'@type': ValueCount, storedValue: Italian, valueRowCount: 28698}
      - {'@type': ValueCount, storedValue: Spanish, valueRowCount: 28639}
      - {'@type': ValueCount, storedValue: Portuguese (Brazil), valueRowCount: 25641}
      - {'@type': ValueCount, storedValue: Chinese Simplified, valueRowCount: 20106}
      - {'@type': ValueCount, storedValue: Russian, valueRowCount: 15878}
      - {'@type': ValueCount, storedValue: Chinese Traditional, valueRowCount: 11106}
      - {'@type': ValueCount, storedValue: Korean, valueRowCount: 9692}
      frequentValuesComplete: false
    claim:
    - '@id': tables/foreign-data#col-language-description
      '@type': Claim
      statement: The foreign language of card.
      about: tables/foreign-data#col-language
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#foreign-data-language]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/foreign-data#col-multiverseid
    '@type': Column
    name: multiverseid
    belongsToTable: tables/foreign-data
    sqlType: int
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: foreign_data.multiverseid
    evidence: [references/database-schema#foreign-data]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 229186
      nullCount: 38418
      distinctCount: 188464
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 73246
      maxValue: 507640
    claim:
    - '@id': tables/foreign-data#col-multiverseid-description
      '@type': Claim
      statement: The foreign multiverse identifier of the card.
      about: tables/foreign-data#col-multiverseid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#foreign-data-multiverseid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/foreign-data#col-name
    '@type': Column
    name: name
    belongsToTable: tables/foreign-data
    sqlType: text
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: foreign_data.name
    evidence: [references/database-schema#foreign-data]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 229186
      nullCount: 0
      distinctCount: 160581
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 100.000 Pfeile borgen
      maxValue: 힘찬 도약
      frequentValue:
      - {'@type': ValueCount, storedValue: Pacifismo, valueRowCount: 49}
      - {'@type': ValueCount, storedValue: Naturalizar, valueRowCount: 34}
      - {'@type': ValueCount, storedValue: Desencantar, valueRowCount: 30}
      frequentValuesComplete: false
      foldedDistinctCount: 159539
      collationDistinctCount: 158730
      comparisonCollation: utf8mb4_0900_ai_ci
    claim:
    - '@id': tables/foreign-data#col-name-description
      '@type': Claim
      statement: The foreign name of the card.
      about: tables/foreign-data#col-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#foreign-data-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/foreign-data#col-text
    '@type': Column
    name: text
    belongsToTable: tables/foreign-data
    sqlType: text
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: foreign_data.text
    evidence: [references/database-schema#foreign-data]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 229186
      nullCount: 0
      distinctCount: 161400
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: ''
      maxValue: 'Ｘは黒マナでしか支払えない。

        クリーチャー１体かプレイヤー１人を対象とする。魂の消耗はそれにＸ点のダメージを与える。 あなたはＸ点のライフを得る。'
      frequentValue:
      - {'@type': ValueCount, storedValue: '', valueRowCount: 36674}
      - {'@type': ValueCount, storedValue: 飛行, valueRowCount: 167}
      - {'@type': ValueCount, storedValue: Fliegend, valueRowCount: 150}
      frequentValuesComplete: false
      foldedDistinctCount: 161100
      collationDistinctCount: 161040
      comparisonCollation: utf8mb4_0900_ai_ci
    claim:
    - '@id': tables/foreign-data#col-text-description
      '@type': Claim
      statement: The foreign text ruling of the card.
      about: tables/foreign-data#col-text
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#foreign-data-text]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/foreign-data#col-type
    '@type': Column
    name: type
    belongsToTable: tables/foreign-data
    sqlType: text
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: foreign_data.type
    evidence: [references/database-schema#foreign-data]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 229186
      nullCount: 0
      distinctCount: 16575
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: ''
      maxValue: 플레인즈워커 — 테제렛
      frequentValue:
      - {'@type': ValueCount, storedValue: '', valueRowCount: 32407}
      - {'@type': ValueCount, storedValue: Spontanzauber, valueRowCount: 3460}
      - {'@type': ValueCount, storedValue: Hexerei, valueRowCount: 3263}
      frequentValuesComplete: false
      foldedDistinctCount: 16473
      collationDistinctCount: 16448
      comparisonCollation: utf8mb4_0900_ai_ci
    claim:
    - '@id': tables/foreign-data#col-type-description
      '@type': Claim
      statement: The foreign type of the card. Includes any supertypes and subtypes.
      about: tables/foreign-data#col-type
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#foreign-data-type]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/foreign-data#col-uuid
    '@type': Column
    name: uuid
    belongsToTable: tables/foreign-data
    sqlType: varchar(256)
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: foreign_data.uuid
    evidence: [references/database-schema#foreign-data]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 229186
      nullCount: 0
      distinctCount: 34056
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 0001e0d0-2dcd-5640-aadc-a84765cf5fc9
      maxValue: fffb659e-b3fa-5cd8-9423-fe5ac74248b5
    claim:
    - '@id': tables/foreign-data#col-uuid-description
      '@type': Claim
      statement: The UUID that links this foreign-language row to the corresponding card in the `cards` table, as indicated by the foreign key reference.
      about: tables/foreign-data#col-uuid
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#foreign-data, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [id]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 229186
claim:
- '@id': tables/foreign-data#row-meaning
  '@type': Claim
  statement: A single row represents the localized (foreign-language) version of a card, including its translated name, type, rules text, flavor text, and a multiverse identifier for that language printing.
  about: tables/foreign-data
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#foreign-data, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/foreign-data#table-description
  '@type': Claim
  statement: This table stores translations of card data into various languages, with each row corresponding to one language version of a card. The `uuid` column links each row to the corresponding card in the `cards` table, and multiple rows can share the same `uuid` for different languages. The table appears to contain one row per language per card printing, as suggested by the sample rows showing the same card in German, Spanish, French, Italian, and Japanese.
  about: tables/foreign-data
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#foreign-data, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `foreign_data`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents the localized (foreign-language) version of a card, including its translated name, type, rules text, flavor text, and a multiverse identifier for that language printing.
- **table description** (candidate, hypothesized, model-proposal): This table stores translations of card data into various languages, with each row corresponding to one language version of a card. The `uuid` column links each row to the corresponding card in the `cards` table, and multiple rows can share the same `uuid` for different languages. The table appears to contain one row per language per card printing, as suggested by the sample rows showing the same card in German, Spanish, French, Italian, and Japanese.

Each row is one [localized card version](../concepts/localized-card-version.md) (candidate): A localized card version is the translated name, type, rules text, flavor text, and multiverse identifier of a card in a specific language. Named by `name`.

Rows: 229186.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | int | PK | 0 | 229186 | 1 | 229205 |  | unique id number identifying this row of data (accepted, documented, verbatim) |
| `flavorText` | text |  | 0 | 111166 |  | ５柱の神々。１つの目的。 | 3 most frequent of 111166 values, 43% of the non-NULL rows: (empty string) (100767), `全ての種には繋がりがあり、互いを無限の彼方から呼び合う。` (13), `文明の手による介入がなければ、自然は必ずその必要に応じて自らを変容させる。` (13) | The foreign flavor text of the card. (accepted, documented, verbatim) <br> names concept [card flavor text](../concepts/card-flavor-text.md): The foreign flavor text of the card (candidate) |
| `language` | text |  | 0 | 16 | Ancient Greek | Spanish | 10 most frequent of 16 values, 99% of the non-NULL rows: `Japanese` (31226), `French` (29301), `German` (28891), `Italian` (28698), `Spanish` (28639), `Portuguese (Brazil)` (25641), `Chinese Simplified` (20106), `Russian` (15878), `Chinese Traditional` (11106), `Korean` (9692) | The foreign language of card. (accepted, documented, verbatim) |
| `multiverseid` | int |  | 38418 | 188464 | 73246 | 507640 |  | The foreign multiverse identifier of the card. (accepted, documented, verbatim) <br> names concept [multiverse identifier](../concepts/multiverse-identifier.md): The foreign multiverse identifier of the card (candidate) |
| `name` | text |  | 0 | 160581 | 100.000 Pfeile borgen | 힘찬 도약 | 3 most frequent of 160581 values, under 1% of the non-NULL rows: `Pacifismo` (49), `Naturalizar` (34), `Desencantar` (30) | The foreign name of the card. (accepted, documented, verbatim) <br> names concept [card name](../concepts/card-name.md): The foreign name of the card (candidate) <br> names concept [localized card version](../concepts/localized-card-version.md): name of the localized card version, derived from the column name and its distinct values, not stated by a document or the model (candidate) |
| `text` | text |  | 0 | 161400 |  | Ｘは黒マナでしか支払えない。 クリーチャー１体かプレイヤー１人を対象とする。魂の… | 3 most frequent of 161400 values, 16% of the non-NULL rows: (empty string) (36674), `飛行` (167), `Fliegend` (150) | The foreign text ruling of the card. (accepted, documented, verbatim) <br> names concept [card rules text](../concepts/card-rules-text.md): The foreign text ruling of the card (candidate) |
| `type` | text |  | 0 | 16575 |  | 플레인즈워커 — 테제렛 | 3 most frequent of 16575 values, 17% of the non-NULL rows: (empty string) (32407), `Spontanzauber` (3460), `Hexerei` (3263) | The foreign type of the card. Includes any supertypes and subtypes. (accepted, documented, verbatim) <br> names concept [card type](../concepts/card-type.md): The foreign type of the card (candidate) |
| `uuid` | varchar(256) | ref | 0 | 34056 | 0001e0d0-2dcd-5640-aadc-a84765cf5fc9 | fffb659e-b3fa-5cd8-9423-fe5ac74248b5 |  | The UUID that links this foreign-language row to the corresponding card in the `cards` table, as indicated by the foreign key reference. (candidate, hypothesized, model-proposal) <br> refers to concept [card](../concepts/card.md): Card that this foreign-language version belongs to (candidate); a card is named by `cards.name` |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

Values that differ only in case or surrounding spaces: `flavorText` has 111166 distinct values, 111122 when case and surrounding spaces are ignored; MySQL compares `flavorText` under its collation utf8mb4_0900_ai_ci, in which `=`, `IN`, `GROUP BY` and `DISTINCT` treat its 111166 stored values as 111075 (case and accents ignored); `name` has 160581 distinct values, 159539 when case and surrounding spaces are ignored; MySQL compares `name` under its collation utf8mb4_0900_ai_ci, in which `=`, `IN`, `GROUP BY` and `DISTINCT` treat its 160581 stored values as 158730 (case and accents ignored); `text` has 161400 distinct values, 161100 when case and surrounding spaces are ignored; MySQL compares `text` under its collation utf8mb4_0900_ai_ci, in which `=`, `IN`, `GROUP BY` and `DISTINCT` treat its 161400 stored values as 161040 (case and accents ignored); `type` has 16575 distinct values, 16473 when case and surrounding spaces are ignored; MySQL compares `type` under its collation utf8mb4_0900_ai_ci, in which `=`, `IN`, `GROUP BY` and `DISTINCT` treat its 16575 stored values as 16448 (case and accents ignored). Where the collation merges spellings, a filter or GROUP BY treats them as one value; everywhere else SQL compares the stored strings. That they mean the same is not documented.

## Relationships

- [foreign_data.uuid → cards.uuid](../mappings/foreign-data-uuid-to-cards.md) (accepted, original-schema): *card* (inverse *foreign_data entries*), the `cards` row is the Card that this foreign-language version belongs to ([card](../concepts/card.md))
