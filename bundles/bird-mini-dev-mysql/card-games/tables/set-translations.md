---
type: table
title: set_translations
description: MySQL table set_translations with 4 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/card-games/
'@id': tables/set-translations
'@type': Table
isPartOf: ./
page: tables/set-translations.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: mysql://card-games/set_translations
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/set-translations#col-id
    '@type': Column
    name: id
    belongsToTable: tables/set-translations
    sqlType: int
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: set_translations.id
    evidence: [references/database-schema#set-translations]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1210
      nullCount: 0
      distinctCount: 1210
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 1
      maxValue: 1210
    claim:
    - '@id': tables/set-translations#col-id-description
      '@type': Claim
      statement: unique id identifying this set
      about: tables/set-translations#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#set-translations-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/set-translations#col-language
    '@type': Column
    name: language
    belongsToTable: tables/set-translations
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: set_translations.language
    evidence: [references/database-schema#set-translations]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1210
      nullCount: 0
      distinctCount: 10
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: Chinese Simplified
      maxValue: Spanish
      frequentValue:
      - {'@type': ValueCount, storedValue: Chinese Simplified, valueRowCount: 121}
      - {'@type': ValueCount, storedValue: Chinese Traditional, valueRowCount: 121}
      - {'@type': ValueCount, storedValue: French, valueRowCount: 121}
      - {'@type': ValueCount, storedValue: German, valueRowCount: 121}
      - {'@type': ValueCount, storedValue: Italian, valueRowCount: 121}
      - {'@type': ValueCount, storedValue: Japanese, valueRowCount: 121}
      - {'@type': ValueCount, storedValue: Korean, valueRowCount: 121}
      - {'@type': ValueCount, storedValue: Portuguese (Brazil), valueRowCount: 121}
      - {'@type': ValueCount, storedValue: Russian, valueRowCount: 121}
      - {'@type': ValueCount, storedValue: Spanish, valueRowCount: 121}
      frequentValuesComplete: true
    claim:
    - '@id': tables/set-translations#col-language-description
      '@type': Claim
      statement: language of this card
      about: tables/set-translations#col-language
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#set-translations-language]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/set-translations#col-setcode
    '@type': Column
    name: setCode
    belongsToTable: tables/set-translations
    sqlType: text
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: set_translations.setCode
    evidence: [references/database-schema#set-translations]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1210
      nullCount: 0
      distinctCount: 121
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 10E
      maxValue: WTH
    claim:
    - '@id': tables/set-translations#col-setcode-description
      '@type': Claim
      statement: the set code for this set
      about: tables/set-translations#col-setcode
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#set-translations-setcode]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/set-translations#col-translation
    '@type': Column
    name: translation
    belongsToTable: tables/set-translations
    sqlType: text
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: set_translations.translation
    evidence: [references/database-schema#set-translations]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1210
      nullCount: 231
      distinctCount: 504
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 2010 Hauptset
      maxValue: 합일
      frequentValue:
      - {'@type': ValueCount, storedValue: Ajani vs. Nicol Bolas, valueRowCount: 10}
      - {'@type': ValueCount, storedValue: Archenemy, valueRowCount: 10}
      - {'@type': ValueCount, storedValue: Battle Royale, valueRowCount: 10}
      frequentValuesComplete: false
      collationDistinctCount: 502
      comparisonCollation: utf8mb4_0900_ai_ci
    claim:
    - '@id': tables/set-translations#col-translation-description
      '@type': Claim
      statement: translation of this card
      about: tables/set-translations#col-translation
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#set-translations-translation]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [id]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 1210
claim:
- '@id': tables/set-translations#row-meaning
  '@type': Claim
  statement: A row represents the translation of a card set's name into a specific language.
  about: tables/set-translations
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#set-translations, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/set-translations#table-description
  '@type': Claim
  statement: This table stores localized names for card sets, linking each set code to a translation in one of several languages. It appears to be a lookup table for displaying set names in different locales.
  about: tables/set-translations
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#set-translations, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `set_translations`

- **row meaning** (candidate, hypothesized, model-proposal): A row represents the translation of a card set's name into a specific language.
- **table description** (candidate, hypothesized, model-proposal): This table stores localized names for card sets, linking each set code to a translation in one of several languages. It appears to be a lookup table for displaying set names in different locales.

Each row is one [set name translation](../concepts/set-name-translation.md) (candidate): A set name translation is the translated name of a card set into a specific language.

Rows: 1210.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | int | PK | 0 | 1210 | 1 | 1210 |  | unique id identifying this set (accepted, documented, verbatim) |
| `language` | text |  | 0 | 10 | Chinese Simplified | Spanish | all 10 values: `Chinese Simplified` (121), `Chinese Traditional` (121), `French` (121), `German` (121), `Italian` (121), `Japanese` (121), `Korean` (121), `Portuguese (Brazil)` (121), `Russian` (121), `Spanish` (121) | language of this card (accepted, documented, verbatim) |
| `setCode` | text | ref | 0 | 121 | 10E | WTH |  | the set code for this set (accepted, documented, verbatim) <br> refers to concept [set](../concepts/set.md): Set to which this translation applies (candidate); a set is named by `sets.name` |
| `translation` | text |  | 231 | 504 | 2010 Hauptset | 합일 | 3 most frequent of 504 values, 3% of the non-NULL rows: `Ajani vs. Nicol Bolas` (10), `Archenemy` (10), `Battle Royale` (10) | translation of this card (accepted, documented, verbatim) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

Values that differ only in case or surrounding spaces: MySQL compares `translation` under its collation utf8mb4_0900_ai_ci, in which `=`, `IN`, `GROUP BY` and `DISTINCT` treat its 504 stored values as 502 (case and accents ignored). Where the collation merges spellings, a filter or GROUP BY treats them as one value; everywhere else SQL compares the stored strings. That they mean the same is not documented.

## Relationships

- [set_translations.setCode → sets.code](../mappings/set-translations-setcode-to-sets.md) (accepted, original-schema): *set* (inverse *translations*), the `sets` row is the Set to which this translation applies ([set](../concepts/set.md))
