---
type: table
title: users
description: MySQL table users with 14 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/codebase-community/
'@id': tables/users
'@type': Table
isPartOf: ./
page: tables/users.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: mysql://codebase-community/users
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/users#col-id
    '@type': Column
    name: Id
    belongsToTable: tables/users
    sqlType: int
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: users.Id
    evidence: [references/database-schema#users]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 40325
      nullCount: 0
      distinctCount: 40325
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: -1
      maxValue: 55747
    claim:
    - '@id': tables/users#col-id-description
      '@type': Claim
      statement: the user id
      about: tables/users#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#users-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/users#col-reputation
    '@type': Column
    name: Reputation
    belongsToTable: tables/users
    sqlType: int
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: users.Reputation
    evidence: [references/database-schema#users]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 40325
      nullCount: 0
      distinctCount: 965
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 1
      maxValue: 87393
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 15090}
      - {'@type': ValueCount, storedValue: 101, valueRowCount: 7509}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 2703}
      - {'@type': ValueCount, storedValue: 11, valueRowCount: 2186}
      - {'@type': ValueCount, storedValue: 16, valueRowCount: 1020}
      - {'@type': ValueCount, storedValue: 21, valueRowCount: 789}
      - {'@type': ValueCount, storedValue: 13, valueRowCount: 409}
      - {'@type': ValueCount, storedValue: 26, valueRowCount: 403}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 401}
      - {'@type': ValueCount, storedValue: 111, valueRowCount: 379}
      frequentValuesComplete: false
    claim:
    - '@id': tables/users#col-reputation-description
      '@type': Claim
      statement: the user's reputation
      about: tables/users#col-reputation
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#users-reputation]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/users#col-reputation-scale
      '@type': Claim
      statement: 'Scale: The user with higher reputation has more influence.'
      about: tables/users#col-reputation
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#users-reputation]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: The user with higher reputation has more influence.
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/users#col-reputation-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Reputation is a score that can be summed across users to get a total influence measure.'
      about: tables/users#col-reputation
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#users, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/users#col-creationdate
    '@type': Column
    name: CreationDate
    belongsToTable: tables/users
    sqlType: datetime
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:dateTime
    label: users.CreationDate
    evidence: [references/database-schema#users]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 40325
      nullCount: 0
      distinctCount: 40315
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: '2010-07-19 06:55:26'
      maxValue: '2014-09-14 01:01:44'
    claim:
    - '@id': tables/users#col-creationdate-description
      '@type': Claim
      statement: the creation date of the user account
      about: tables/users#col-creationdate
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#users-creationdate]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/users#col-displayname
    '@type': Column
    name: DisplayName
    belongsToTable: tables/users
    sqlType: text
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: users.DisplayName
    evidence: [references/database-schema#users]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 40325
      nullCount: 0
      distinctCount: 35644
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: '   Raid-Mahbouba'
      maxValue: Ｊ. Ｍ.
      frequentValue:
      - {'@type': ValueCount, storedValue: Chris, valueRowCount: 80}
      - {'@type': ValueCount, storedValue: John, valueRowCount: 64}
      - {'@type': ValueCount, storedValue: Alex, valueRowCount: 63}
      frequentValuesComplete: false
      foldedDistinctCount: 34875
      collationDistinctCount: 34866
      comparisonCollation: utf8mb4_0900_ai_ci
    claim:
    - '@id': tables/users#col-displayname-description
      '@type': Claim
      statement: the user's display name
      about: tables/users#col-displayname
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#users-displayname]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/users#col-lastaccessdate
    '@type': Column
    name: LastAccessDate
    belongsToTable: tables/users
    sqlType: datetime
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:dateTime
    label: users.LastAccessDate
    evidence: [references/database-schema#users]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 40325
      nullCount: 0
      distinctCount: 40287
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: '2010-07-19 06:55:26'
      maxValue: '2014-09-14 03:05:57'
    claim:
    - '@id': tables/users#col-lastaccessdate-description
      '@type': Claim
      statement: the last access date of the user account
      about: tables/users#col-lastaccessdate
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#users-lastaccessdate]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/users#col-websiteurl
    '@type': Column
    name: WebsiteUrl
    belongsToTable: tables/users
    sqlType: text
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: users.WebsiteUrl
    evidence: [references/database-schema#users]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 40325
      nullCount: 32204
      distinctCount: 7787
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: Http://Twitter.com/Firoozye
      maxValue: https://www.youtube.com/playlist?list=PLkes6AxGmNZ7AuvPXe9WfwKNIzNPVEg-D
      foldedDistinctCount: 7780
      collationDistinctCount: 7780
      comparisonCollation: utf8mb4_0900_ai_ci
    claim:
    - '@id': tables/users#col-websiteurl-description
      '@type': Claim
      statement: the website url of the user account
      about: tables/users#col-websiteurl
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#users-websiteurl]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/users#col-location
    '@type': Column
    name: Location
    belongsToTable: tables/users
    sqlType: text
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: users.Location
    evidence: [references/database-schema#users]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 40325
      nullCount: 28634
      distinctCount: 2464
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: ' '
      maxValue: 北京
      frequentValue:
      - {'@type': ValueCount, storedValue: United States, valueRowCount: 352}
      - {'@type': ValueCount, storedValue: 'London, United Kingdom', valueRowCount: 281}
      - {'@type': ValueCount, storedValue: Germany, valueRowCount: 221}
      frequentValuesComplete: false
      foldedDistinctCount: 2420
      collationDistinctCount: 2398
      comparisonCollation: utf8mb4_0900_ai_ci
    claim:
    - '@id': tables/users#col-location-description
      '@type': Claim
      statement: user's location
      about: tables/users#col-location
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#users-location]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/users#col-aboutme
    '@type': Column
    name: AboutMe
    belongsToTable: tables/users
    sqlType: text
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: users.AboutMe
    evidence: [references/database-schema#users]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 40325
      nullCount: 30946
      distinctCount: 9140
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: '







        '
      maxValue: xyzzy
      foldedDistinctCount: 9094
      collationDistinctCount: 9092
      comparisonCollation: utf8mb4_0900_ai_ci
    claim:
    - '@id': tables/users#col-aboutme-description
      '@type': Claim
      statement: the self introduction of the user
      about: tables/users#col-aboutme
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#users-aboutme]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/users#col-views
    '@type': Column
    name: Views
    belongsToTable: tables/users
    sqlType: int
    position: 9
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: users.Views
    evidence: [references/database-schema#users]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 40325
      nullCount: 0
      distinctCount: 362
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 0
      maxValue: 20932
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 20198}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 6487}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 3439}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 2069}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 1404}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 925}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 756}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 593}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 486}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 388}
      frequentValuesComplete: false
    claim:
    - '@id': tables/users#col-views-description
      '@type': Claim
      statement: the number of views
      about: tables/users#col-views
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#users-views]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/users#col-views-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Views is a count of profile views that can be summed across users.'
      about: tables/users#col-views
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#users, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/users#col-upvotes
    '@type': Column
    name: UpVotes
    belongsToTable: tables/users
    sqlType: int
    position: 10
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: users.UpVotes
    evidence: [references/database-schema#users]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 40325
      nullCount: 0
      distinctCount: 332
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 0
      maxValue: 11442
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 31529}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 2573}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 1558}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 830}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 572}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 343}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 334}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 258}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 191}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 153}
      frequentValuesComplete: false
    claim:
    - '@id': tables/users#col-upvotes-description
      '@type': Claim
      statement: the number of upvotes
      about: tables/users#col-upvotes
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#users-upvotes]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/users#col-upvotes-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. UpVotes is a count of upvotes that can be summed across users.'
      about: tables/users#col-upvotes
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#users, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/users#col-downvotes
    '@type': Column
    name: DownVotes
    belongsToTable: tables/users
    sqlType: int
    position: 11
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: users.DownVotes
    evidence: [references/database-schema#users]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 40325
      nullCount: 0
      distinctCount: 76
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 0
      maxValue: 1920
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 39578}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 304}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 118}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 61}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 38}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 36}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 22}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 17}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 15}
      - {'@type': ValueCount, storedValue: 11, valueRowCount: 11}
      frequentValuesComplete: false
    claim:
    - '@id': tables/users#col-downvotes-description
      '@type': Claim
      statement: the number of downvotes
      about: tables/users#col-downvotes
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#users-downvotes]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/users#col-downvotes-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. DownVotes is a count of downvotes that can be summed across users.'
      about: tables/users#col-downvotes
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#users, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/users#col-accountid
    '@type': Column
    name: AccountId
    belongsToTable: tables/users
    sqlType: int
    position: 12
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: users.AccountId
    evidence: [references/database-schema#users]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 40325
      nullCount: 0
      distinctCount: 40325
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: -1
      maxValue: 5027354
    claim:
    - '@id': tables/users#col-accountid-description
      '@type': Claim
      statement: the unique id of the account
      about: tables/users#col-accountid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#users-accountid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/users#col-age
    '@type': Column
    name: Age
    belongsToTable: tables/users
    sqlType: int
    position: 13
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: users.Age
    evidence: [references/database-schema#users]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 40325
      nullCount: 32007
      distinctCount: 70
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 13
      maxValue: 94
      frequentValue:
      - {'@type': ValueCount, storedValue: 28, valueRowCount: 557}
      - {'@type': ValueCount, storedValue: 27, valueRowCount: 552}
      - {'@type': ValueCount, storedValue: 29, valueRowCount: 546}
      - {'@type': ValueCount, storedValue: 25, valueRowCount: 536}
      - {'@type': ValueCount, storedValue: 26, valueRowCount: 523}
      - {'@type': ValueCount, storedValue: 31, valueRowCount: 450}
      - {'@type': ValueCount, storedValue: 24, valueRowCount: 448}
      - {'@type': ValueCount, storedValue: 32, valueRowCount: 438}
      - {'@type': ValueCount, storedValue: 30, valueRowCount: 425}
      - {'@type': ValueCount, storedValue: 33, valueRowCount: 371}
      frequentValuesComplete: false
    claim:
    - '@id': tables/users#col-age-description
      '@type': Claim
      statement: user's age
      about: tables/users#col-age
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#users-age]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/users#col-age-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Age is a quantity in years, but summing ages across users is not meaningful because it would combine different people''s ages.'
      about: tables/users#col-age
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#users, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/users#col-profileimageurl
    '@type': Column
    name: ProfileImageUrl
    belongsToTable: tables/users
    sqlType: text
    position: 14
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: users.ProfileImageUrl
    evidence: [references/database-schema#users]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 40325
      nullCount: 23846
      distinctCount: 13115
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: http://graph.facebook.com/100000000133708/picture?type=large
      maxValue: https://www.gravatar.com/avatar/ffff9a6eda96897189a5b7bc2f15689f?s=128&d=identicon&r=PG
      frequentValue:
      - {'@type': ValueCount, storedValue: 'https://www.gravatar.com/avatar/?s=128&d=identicon&r=PG&f=1', valueRowCount: 3348}
      frequentValuesComplete: false
    claim:
    - '@id': tables/users#col-profileimageurl-description
      '@type': Claim
      statement: the profile image url
      about: tables/users#col-profileimageurl
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#users-profileimageurl]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [Id]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 40325
claim:
- '@id': tables/users#row-meaning
  '@type': Claim
  statement: Each row represents a user account in the codebase community, including their profile, activity, and voting statistics.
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
  statement: The table stores information about users of the codebase community platform. It includes account creation and last access dates, display name, location, self-introduction, website and profile image URLs, reputation, view counts, and up/down vote counts. The data appears to be a snapshot of user profiles from a Stack Exchange-like site, with one row per user.
  about: tables/users
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#users, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/users#gap-6
  '@type': KnowledgeGap
  label: Which date is the business date in users
  description: Which of `users.CreationDate` and `users.LastAccessDate` is the relevant date for a typical query about a user's activity?
  scope: scopes/snapshot-v1
  about: [tables/users#col-creationdate, tables/users#col-lastaccessdate]
---

# Table `users`

- **row meaning** (candidate, hypothesized, model-proposal): Each row represents a user account in the codebase community, including their profile, activity, and voting statistics.
- **table description** (candidate, hypothesized, model-proposal): The table stores information about users of the codebase community platform. It includes account creation and last access dates, display name, location, self-introduction, website and profile image URLs, reputation, view counts, and up/down vote counts. The data appears to be a snapshot of user profiles from a Stack Exchange-like site, with one row per user.

Each row is one [user](../concepts/user.md) (candidate): A user account in the codebase community, identified by users.Id, referenced by badges, comments, postHistory, posts, and votes. Named by `DisplayName`.

Rows: 40325.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `Id` | int | PK | 0 | 40325 | -1 | 55747 |  | the user id (accepted, documented, verbatim) |
| `Reputation` | int |  | 0 | 965 | 1 | 87393 | 10 most frequent of 965 values, 76% of the non-NULL rows: `1` (15090), `101` (7509), `6` (2703), `11` (2186), `16` (1020), `21` (789), `13` (409), `26` (403), `8` (401), `111` (379) | the user's reputation (accepted, documented, verbatim) <br> Scale: The user with higher reputation has more influence. (candidate, documented, model-extraction, data check not-possible) Quote: “The user with higher reputation has more influence.” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Reputation is a score that can be summed across users to get a total influence measure. (candidate, hypothesized, model-proposal, data check not-possible) |
| `CreationDate` | datetime |  | 0 | 40315 | 2010-07-19 06:55:26 | 2014-09-14 01:01:44 |  | the creation date of the user account (accepted, documented, verbatim) <br> time of concept [creation date](../concepts/creation-date.md): creation date of the user account (candidate) |
| `DisplayName` | text |  | 0 | 35644 |    Raid-Mahbouba | Ｊ. Ｍ. | 3 most frequent of 35644 values, under 1% of the non-NULL rows: `Chris` (80), `John` (64), `Alex` (63) | the user's display name (accepted, documented, verbatim) <br> names concept [user](../concepts/user.md): display name of the user (candidate) |
| `LastAccessDate` | datetime |  | 0 | 40287 | 2010-07-19 06:55:26 | 2014-09-14 03:05:57 |  | the last access date of the user account (accepted, documented, verbatim) |
| `WebsiteUrl` | text |  | 32204 | 7787 | Http://Twitter.com/Firoozye | https://www.youtube.com/playlist?list=PL… |  | the website url of the user account (accepted, documented, verbatim) |
| `Location` | text |  | 28634 | 2464 |   | 北京 | 3 most frequent of 2464 values, 7% of the non-NULL rows: `United States` (352), `London, United Kingdom` (281), `Germany` (221) | user's location (accepted, documented, verbatim) |
| `AboutMe` | text |  | 30946 | 9140 |  | xyzzy |  | the self introduction of the user (accepted, documented, verbatim) |
| `Views` | int |  | 0 | 362 | 0 | 20932 | 10 most frequent of 362 values, 91% of the non-NULL rows: `0` (20198), `1` (6487), `2` (3439), `3` (2069), `4` (1404), `5` (925), `6` (756), `7` (593), `8` (486), `9` (388) | the number of views (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Views is a count of profile views that can be summed across users. (candidate, hypothesized, model-proposal, data check not-possible) |
| `UpVotes` | int |  | 0 | 332 | 0 | 11442 | 10 most frequent of 332 values, 95% of the non-NULL rows: `0` (31529), `1` (2573), `2` (1558), `3` (830), `4` (572), `5` (343), `6` (334), `7` (258), `8` (191), `9` (153) | the number of upvotes (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. UpVotes is a count of upvotes that can be summed across users. (candidate, hypothesized, model-proposal, data check not-possible) |
| `DownVotes` | int |  | 0 | 76 | 0 | 1920 | 10 most frequent of 76 values, 99% of the non-NULL rows: `0` (39578), `1` (304), `2` (118), `3` (61), `4` (38), `5` (36), `6` (22), `7` (17), `8` (15), `11` (11) | the number of downvotes (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. DownVotes is a count of downvotes that can be summed across users. (candidate, hypothesized, model-proposal, data check not-possible) |
| `AccountId` | int |  | 0 | 40325 | -1 | 5027354 |  | the unique id of the account (accepted, documented, verbatim) |
| `Age` | int |  | 32007 | 70 | 13 | 94 | 10 most frequent of 70 values, 58% of the non-NULL rows: `28` (557), `27` (552), `29` (546), `25` (536), `26` (523), `31` (450), `24` (448), `32` (438), `30` (425), `33` (371) | user's age (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Age is a quantity in years, but summing ages across users is not meaningful because it would combine different people's ages. (candidate, hypothesized, model-proposal, data check not-possible) |
| `ProfileImageUrl` | text |  | 23846 | 13115 | http://graph.facebook.com/10000000013370… | https://www.gravatar.com/avatar/ffff9a6e… | the most frequent of 13115 values, 20% of the non-NULL rows: `https://www.gravatar.com/avatar/?s=128&d=identicon&r=PG&f=1` (3348) | the profile image url (accepted, documented, verbatim) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Values that differ only in case or surrounding spaces: `DisplayName` has 35644 distinct values, 34875 when case and surrounding spaces are ignored; MySQL compares `DisplayName` under its collation utf8mb4_0900_ai_ci, in which `=`, `IN`, `GROUP BY` and `DISTINCT` treat its 35644 stored values as 34866 (case and accents ignored); `WebsiteUrl` has 7787 distinct values, 7780 when case and surrounding spaces are ignored; MySQL compares `WebsiteUrl` under its collation utf8mb4_0900_ai_ci, in which `=`, `IN`, `GROUP BY` and `DISTINCT` treat its 7787 stored values as 7780 (case and accents ignored); `Location` has 2464 distinct values, 2420 when case and surrounding spaces are ignored; MySQL compares `Location` under its collation utf8mb4_0900_ai_ci, in which `=`, `IN`, `GROUP BY` and `DISTINCT` treat its 2464 stored values as 2398 (case and accents ignored); `AboutMe` has 9140 distinct values, 9094 when case and surrounding spaces are ignored; MySQL compares `AboutMe` under its collation utf8mb4_0900_ai_ci, in which `=`, `IN`, `GROUP BY` and `DISTINCT` treat its 9140 stored values as 9092 (case and accents ignored). Where the collation merges spellings, a filter or GROUP BY treats them as one value; everywhere else SQL compares the stored strings. That they mean the same is not documented.

## Relationships

- [badges.UserId → users.Id](../mappings/badges-userid-to-users.md) (accepted, declared): *badge recipient* (inverse *badges*), the `users` row is the user who received the badge ([user](../concepts/user.md))
- [comments.UserId → users.Id](../mappings/comments-userid-to-users.md) (accepted, declared): *comment author* (inverse *comments*), the `users` row is the user who posted the comment ([user](../concepts/user.md))
- [postHistory.UserId → users.Id](../mappings/posthistory-userid-to-users.md) (accepted, declared): *history actor* (inverse *post history entries*), the `users` row is the user who performed the post history action ([user](../concepts/user.md))
- [posts.LastEditorUserId → users.Id](../mappings/posts-lasteditoruserid-to-users.md) (accepted, declared): *last editor* (inverse *last edited posts*), the `users` row is the user who last edited the post ([user](../concepts/user.md))
- [posts.OwnerUserId → users.Id](../mappings/posts-owneruserid-to-users.md) (accepted, declared): *post owner* (inverse *owned posts*), the `users` row is the user who owns the post ([user](../concepts/user.md))
- [votes.UserId → users.Id](../mappings/votes-userid-to-users.md) (accepted, declared): *voter* (inverse *votes*), the `users` row is the user who cast the vote ([user](../concepts/user.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`comments`](../tables/comments.md) to [`posts`](../tables/posts.md); `comments` rows per `users` row that has any (`comments.UserId`: 12.6 on average).
- through [`postHistory`](../tables/posthistory.md) to [`posts`](../tables/posts.md); `postHistory` rows per `users` row that has any (`postHistory.UserId`: 12.7 on average).
- through [`votes`](../tables/votes.md) to [`posts`](../tables/posts.md); `votes` rows per `users` row that has any (`votes.UserId`: 6.7 on average).

## Open questions

Raised by the builder model; the documentation does not answer them.

- Which of `users.CreationDate` and `users.LastAccessDate` is the relevant date for a typical query about a user's activity? Affects: users.CreationDate, users.LastAccessDate.

## Values and rules

- Rule: [age range classification](../rules/age-range-classification.md)
