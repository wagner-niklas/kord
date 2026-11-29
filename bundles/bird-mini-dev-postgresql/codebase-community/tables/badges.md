---
type: table
title: badges
description: PostgreSQL table badges with 4 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/codebase-community/
'@id': tables/badges
'@type': Table
isPartOf: ./
page: tables/badges.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://codebase-community/badges
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/badges#col-id
    '@type': Column
    name: id
    belongsToTable: tables/badges
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: badges.id
    evidence: [references/database-schema#badges]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 79851
      nullCount: 0
      distinctCount: 79851
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 92240
    claim:
    - '@id': tables/badges#col-id-description
      '@type': Claim
      statement: the badge id
      about: tables/badges#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#badges-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/badges#col-userid
    '@type': Column
    name: userid
    belongsToTable: tables/badges
    sqlType: bigint
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: badges.userid
    evidence: [references/database-schema#badges]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 79851
      nullCount: 0
      distinctCount: 25078
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2
      maxValue: 55746
    claim:
    - '@id': tables/badges#col-userid-description
      '@type': Claim
      statement: the unique id of the user
      about: tables/badges#col-userid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#badges-userid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/badges#col-name
    '@type': Column
    name: name
    belongsToTable: tables/badges
    sqlType: text
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: badges.name
    evidence: [references/database-schema#badges]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 79851
      nullCount: 0
      distinctCount: 153
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Altruist
      maxValue: Yearling
      frequentValue:
      - {'@type': ValueCount, storedValue: Student, valueRowCount: 14847}
      - {'@type': ValueCount, storedValue: Supporter, valueRowCount: 8828}
      - {'@type': ValueCount, storedValue: Editor, valueRowCount: 8453}
      - {'@type': ValueCount, storedValue: Scholar, valueRowCount: 6523}
      - {'@type': ValueCount, storedValue: Teacher, valueRowCount: 4679}
      - {'@type': ValueCount, storedValue: Popular Question, valueRowCount: 4536}
      - {'@type': ValueCount, storedValue: Autobiographer, valueRowCount: 4480}
      - {'@type': ValueCount, storedValue: Tumbleweed, valueRowCount: 3268}
      - {'@type': ValueCount, storedValue: Nice Answer, valueRowCount: 2570}
      - {'@type': ValueCount, storedValue: Yearling, valueRowCount: 2293}
      frequentValuesComplete: false
    claim:
    - '@id': tables/badges#col-name-description
      '@type': Claim
      statement: the badge name the user obtained
      about: tables/badges#col-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#badges-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/badges#col-date
    '@type': Column
    name: date
    belongsToTable: tables/badges
    sqlType: timestamp with time zone
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:dateTime
    label: badges.date
    evidence: [references/database-schema#badges]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 79851
      nullCount: 0
      distinctCount: 65586
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '2010-07-19 11:39:07+00:00'
      maxValue: '2014-09-13 18:31:28+00:00'
    claim:
    - '@id': tables/badges#col-date-description
      '@type': Claim
      statement: the date that the user obtained the badge
      about: tables/badges#col-date
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#badges-date]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [id]
foreignKey: [mappings/badges-userid-to-users]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 79851
claim:
- '@id': tables/badges#row-meaning
  '@type': Claim
  statement: A single row represents a badge awarded to a user, identified by a unique badge Id, with the user's Id, the badge name, and the date the badge was obtained.
  about: tables/badges
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#badges, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/badges#table-description
  '@type': Claim
  statement: The table records badges that users have obtained, linking each badge to a user via a foreign key to the users table. Each row contains a unique badge identifier, the user who received it, the badge name, and the date of award. The table appears to store a history of badge awards for the community.
  about: tables/badges
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#badges, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `badges`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents a badge awarded to a user, identified by a unique badge Id, with the user's Id, the badge name, and the date the badge was obtained.
- **table description** (candidate, hypothesized, model-proposal): The table records badges that users have obtained, linking each badge to a user via a foreign key to the users table. Each row contains a unique badge identifier, the user who received it, the badge name, and the date of award. The table appears to store a history of badge awards for the community.

Each row is one [badge](../concepts/badge.md) (candidate): A badge is an award given to a user on a date, identified by a unique Id.

Rows: 79851.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | bigint | PK | 0 | 79851 | 1 | 92240 |  | the badge id (accepted, documented, verbatim) |
| `userid` | bigint | FK | 0 | 25078 | 2 | 55746 |  | the unique id of the user (accepted, documented, verbatim) <br> refers to concept [user](../concepts/user.md): user who received the badge (candidate); a user is named by `users.displayname` |
| `name` | text |  | 0 | 153 | Altruist | Yearling | 10 most frequent of 153 values, 75% of the non-NULL rows: `Student` (14847), `Supporter` (8828), `Editor` (8453), `Scholar` (6523), `Teacher` (4679), `Popular Question` (4536), `Autobiographer` (4480), `Tumbleweed` (3268), `Nice Answer` (2570), `Yearling` (2293) | the badge name the user obtained (accepted, documented, verbatim) |
| `date` | timestamp with time zone |  | 0 | 65586 | 2010-07-19 11:39:07+00:00 | 2014-09-13 18:31:28+00:00 |  | the date that the user obtained the badge (accepted, documented, verbatim) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [badges.userid → users.id](../mappings/badges-userid-to-users.md) (accepted, declared): *badge recipient* (inverse *badges*), the `users` row is the user who received the badge ([user](../concepts/user.md))
