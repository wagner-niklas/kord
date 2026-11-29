---
type: table
title: set_translations
description: SQLite table set_translations with 4 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/card-games/
'@id': tables/set-translations
'@type': Table
isPartOf: ./
page: tables/set-translations.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://card-games/set_translations
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/set-translations#col-id
    '@type': Column
    name: id
    belongsToTable: tables/set-translations
    sqlType: INTEGER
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
      profileTemplate: kordp:column-profile-sqlite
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
    sqlType: TEXT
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
      profileTemplate: kordp:column-profile-sqlite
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
      statement: language of this card set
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
    sqlType: TEXT
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: set_translations.setCode
    evidence: [references/database-schema#set-translations]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1210
      nullCount: 0
      distinctCount: 121
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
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
    sqlType: TEXT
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
      profileTemplate: kordp:column-profile-sqlite
      minValue: 2010 Hauptset
      maxValue: 합일
      frequentValue:
      - {'@type': ValueCount, storedValue: Ajani vs. Nicol Bolas, valueRowCount: 10}
      - {'@type': ValueCount, storedValue: Archenemy, valueRowCount: 10}
      - {'@type': ValueCount, storedValue: Battle Royale, valueRowCount: 10}
      frequentValuesComplete: false
    claim:
    - '@id': tables/set-translations#col-translation-description
      '@type': Claim
      statement: translation of this card set
      about: tables/set-translations#col-translation
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#set-translations-translation]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [id]
foreignKey: [mappings/set-translations-setcode-to-sets]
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
  statement: This table stores localized names for card sets, linking each set code to a translation in one of several languages. It appears to contain one row per language per set, with some translations missing.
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
- **table description** (candidate, hypothesized, model-proposal): This table stores localized names for card sets, linking each set code to a translation in one of several languages. It appears to contain one row per language per set, with some translations missing.

Each row is one [set name translation](../concepts/set-name-translation.md) (candidate): A set name translation is the translation of a card set's name into a specific language.

Rows: 1210.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | INTEGER | PK | 0 | 1210 | 1 | 1210 |  | unique id identifying this set (accepted, documented, verbatim) |
| `language` | TEXT |  | 0 | 10 | Chinese Simplified | Spanish | all 10 values: `Chinese Simplified` (121), `Chinese Traditional` (121), `French` (121), `German` (121), `Italian` (121), `Japanese` (121), `Korean` (121), `Portuguese (Brazil)` (121), `Russian` (121), `Spanish` (121) | language of this card set (accepted, documented, verbatim) |
| `setCode` | TEXT | FK | 0 | 121 | 10E | WTH |  | the set code for this set (accepted, documented, verbatim) <br> refers to concept [card set](../concepts/card-set.md): The set whose name is translated (candidate); a card set is named by `sets.name` |
| `translation` | TEXT |  | 231 | 504 | 2010 Hauptset | 합일 | 3 most frequent of 504 values, 3% of the non-NULL rows: `Ajani vs. Nicol Bolas` (10), `Archenemy` (10), `Battle Royale` (10) | translation of this card set (accepted, documented, verbatim) <br> names concept [set name](../concepts/set-name.md): The set's name in the translated language (candidate) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [set_translations.setCode → sets.code](../mappings/set-translations-setcode-to-sets.md) (accepted, declared): *set* (inverse *translations*), the `sets` row is the The set whose name is translated ([card set](../concepts/card-set.md))
