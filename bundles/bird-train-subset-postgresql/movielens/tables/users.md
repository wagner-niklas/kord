---
type: table
title: users
description: PostgreSQL table users with 4 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/movielens/
'@id': tables/users
'@type': Table
isPartOf: ./
page: tables/users.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://movielens/users
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/users#col-userid
    '@type': Column
    name: userid
    belongsToTable: tables/users
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: users.userid
    evidence: [references/database-schema#users]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 6039
      nullCount: 0
      distinctCount: 6039
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 6040
    claim:
    - '@id': tables/users#col-userid-description
      '@type': Claim
      statement: unique identifier number of users
      about: tables/users#col-userid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#users-userid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/users#col-age
    '@type': Column
    name: age
    belongsToTable: tables/users
    sqlType: text
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: users.age
    evidence: [references/database-schema#users]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 6039
      nullCount: 0
      distinctCount: 7
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '1'
      maxValue: '56'
      description: 'Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
      frequentValue:
      - {'@type': ValueCount, storedValue: '25', valueRowCount: 2095}
      - {'@type': ValueCount, storedValue: '35', valueRowCount: 1193}
      - {'@type': ValueCount, storedValue: '18', valueRowCount: 1103}
      - {'@type': ValueCount, storedValue: '45', valueRowCount: 550}
      - {'@type': ValueCount, storedValue: '50', valueRowCount: 496}
      - {'@type': ValueCount, storedValue: '56', valueRowCount: 380}
      - {'@type': ValueCount, storedValue: '1', valueRowCount: 222}
      frequentValuesComplete: true
    claim:
    - '@id': tables/users#col-age-description
      '@type': Claim
      statement: Age is a coded value representing an age range, such as '1' for 1-18 years old and '18' for 18-25 years old.
      about: tables/users#col-age
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#users-age]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: "1: 1-18 years old; \n18: 18-25 years old; \n25: 25-35 years old; \n35: 35-45 years old; \n45: 45-50 years old; \n50: 50-56 years old; \n56: over 56 years old"
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/users#col-u-gender
    '@type': Column
    name: u_gender
    belongsToTable: tables/users
    sqlType: text
    position: 3
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: users.u_gender
    evidence: [references/database-schema#users]
    altLabel: user gender
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 6039
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: F
      maxValue: M
      frequentValue:
      - {'@type': ValueCount, storedValue: M, valueRowCount: 4331}
      - {'@type': ValueCount, storedValue: F, valueRowCount: 1708}
      frequentValuesComplete: true
    claim:
    - '@id': tables/users#col-u-gender-description
      '@type': Claim
      statement: User gender is indicated by 'M' for Male and 'F' for Female.
      about: tables/users#col-u-gender
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#users-u-gender]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: 'M / F: Male / Female'
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/users#col-occupation
    '@type': Column
    name: occupation
    belongsToTable: tables/users
    sqlType: text
    position: 4
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: users.occupation
    evidence: [references/database-schema#users]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 6039
      nullCount: 0
      distinctCount: 5
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '1'
      maxValue: '5'
      description: 'Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
      frequentValue:
      - {'@type': ValueCount, storedValue: '2', valueRowCount: 1614}
      - {'@type': ValueCount, storedValue: '5', valueRowCount: 1453}
      - {'@type': ValueCount, storedValue: '1', valueRowCount: 1132}
      - {'@type': ValueCount, storedValue: '4', valueRowCount: 1051}
      - {'@type': ValueCount, storedValue: '3', valueRowCount: 789}
      frequentValuesComplete: true
  primaryKey: [userid]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 6039
claim:
- '@id': tables/users#row-meaning
  '@type': Claim
  statement: Each row represents a single user of the movie recommendation system, identified by a unique user ID and characterized by age, gender, and occupation.
  about: tables/users
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#users, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/users#table-description
  '@type': Claim
  statement: The users table stores demographic information about users of the movie recommendation system. It contains one row per user, with a unique user ID and attributes for age, gender, and occupation. The age and occupation values are stored as text but represent numeric codes that map to age ranges and occupation categories.
  about: tables/users
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#users, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/users#gap-5
  '@type': KnowledgeGap
  label: Meaning of occupation codes
  description: What occupations do the numeric codes in `users.occupation` represent?
  scope: scopes/snapshot-v1
  about: [tables/users#col-occupation]
---

# Table `users`

- **row meaning** (candidate, hypothesized, model-proposal): Each row represents a single user of the movie recommendation system, identified by a unique user ID and characterized by age, gender, and occupation.
- **table description** (candidate, hypothesized, model-proposal): The users table stores demographic information about users of the movie recommendation system. It contains one row per user, with a unique user ID and attributes for age, gender, and occupation. The age and occupation values are stored as text but represent numeric codes that map to age ranges and occupation categories.

Each row is one [user](../concepts/user.md) (candidate): A user of the movie recommendation system, identified by a unique user ID and characterized by age, gender, and occupation.

Rows: 6039.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `userid` | bigint | PK | 0 | 6039 | 1 | 6040 |  | unique identifier number of users (accepted, documented, verbatim) |
| `age` | text |  | 0 | 7 | 1 (as text) | 56 (as text) | all 7 values: `25` (2095), `35` (1193), `18` (1103), `45` (550), `50` (496), `56` (380), `1` (222) | Age is a coded value representing an age range, such as '1' for 1-18 years old and '18' for 18-25 years old. (candidate, documented, model-extraction, data check not-possible) Quote: “1: 1-18 years old;  18: 18-25 years old;  25: 25-35 years old;  35: 35-45 years old;  45: 45-50 years old;  50: 50-56 years old;  56: over 56 years old” <br> documented codes: `1` = 1-18 years old; `18` = 18-25 years old; `25` = 25-35 years old; `35` = 35-45 years old; `45` = 45-50 years old; `50` = 50-56 years old; `56` = over 56 years old ([codes with quotes](../values/users-col-age.md)) |
| `u_gender` | text |  | 0 | 2 | F | M | all 2 values: `M` (4331), `F` (1708) | User gender is indicated by 'M' for Male and 'F' for Female. (candidate, documented, model-extraction, data check not-possible) Quote: “M / F: Male / Female” <br> documented codes: `M` = Male; `F` = Female ([codes with quotes](../values/users-col-u-gender.md)) |
| `occupation` | text |  | 0 | 5 | 1 (as text) | 5 (as text) | all 5 values: `2` (1614), `5` (1453), `1` (1132), `4` (1051), `3` (789) |  |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `age`: Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`). `occupation`: Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).

Documented alternative names: `u_gender`: user gender

## Relationships

- [u2base.userid → users.userid](../mappings/u2base-userid-to-users.md) (accepted, declared): *user* (inverse *ratings*), the `users` row is the user who gave the rating ([user](../concepts/user.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`u2base`](../tables/u2base.md) to [`movies`](../tables/movies.md); `u2base` rows per `users` row that has any (`u2base.userid`: 165.0 on average).

## Open questions

Raised by the builder model; the documentation does not answer them.

- What occupations do the numeric codes in `users.occupation` represent? Affects: users.occupation.

## Values and rules

- Values: [Codes of users.age](../values/users-col-age.md)
- Values: [Codes of users.u_gender](../values/users-col-u-gender.md)
