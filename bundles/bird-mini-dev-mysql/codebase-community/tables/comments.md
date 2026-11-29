---
type: table
title: comments
description: MySQL table comments with 7 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/codebase-community/
'@id': tables/comments
'@type': Table
isPartOf: ./
page: tables/comments.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: mysql://codebase-community/comments
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/comments#col-id
    '@type': Column
    name: Id
    belongsToTable: tables/comments
    sqlType: int
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: comments.Id
    evidence: [references/database-schema#comments]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 174218
      nullCount: 0
      distinctCount: 174218
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 1
      maxValue: 221292
    claim:
    - '@id': tables/comments#col-id-description
      '@type': Claim
      statement: the comment Id
      about: tables/comments#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#comments-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/comments#col-postid
    '@type': Column
    name: PostId
    belongsToTable: tables/comments
    sqlType: int
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: comments.PostId
    evidence: [references/database-schema#comments]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 174218
      nullCount: 0
      distinctCount: 53407
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 1
      maxValue: 115376
    claim:
    - '@id': tables/comments#col-postid-description
      '@type': Claim
      statement: the unique id of the post
      about: tables/comments#col-postid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#comments-postid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/comments#col-score
    '@type': Column
    name: Score
    belongsToTable: tables/comments
    sqlType: int
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: comments.Score
    evidence: [references/database-schema#comments]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 174218
      nullCount: 0
      distinctCount: 36
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 0
      maxValue: 90
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 134820}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 24994}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 8358}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 3193}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 1310}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 618}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 325}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 211}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 125}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 61}
      frequentValuesComplete: false
    claim:
    - '@id': tables/comments#col-score-description
      '@type': Claim
      statement: rating score
      about: tables/comments#col-score
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#comments-score]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The passage adds a value description claiming scores above 60 are positive and below 60 are negative, but the stored values only range from 0 to 90 and the passage does not support this interpretation.'}
    - '@id': tables/comments#col-score-scale
      '@type': Claim
      statement: 'Scale: The score more than 60 refers that the comment is a positive comment. The score less than 60 refers that the comment is a negative comment.'
      about: tables/comments#col-score
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#comments-score]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: The score more than 60 refers that the comment is a positive comment. The score less than 60 refers that the comment is a negative comment.
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/comments#col-score-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The Score is a rating score with documented thresholds for positive and negative comments, so summing it over comments is not meaningful.'
      about: tables/comments#col-score
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#comments, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/comments#col-text
    '@type': Column
    name: Text
    belongsToTable: tables/comments
    sqlType: text
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: comments.Text
    evidence: [references/database-schema#comments]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 174218
      nullCount: 0
      distinctCount: 173577
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: '! Thank U very much sir'
      maxValue: ✔. Note that the first function is from the blog you’ve linked, I just modified it a little bit, according to my own programming style...
      foldedDistinctCount: 173499
      collationDistinctCount: 173498
      comparisonCollation: utf8mb4_0900_ai_ci
    claim:
    - '@id': tables/comments#col-text-description
      '@type': Claim
      statement: the detailed content of the comment
      about: tables/comments#col-text
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#comments-text]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/comments#col-creationdate
    '@type': Column
    name: CreationDate
    belongsToTable: tables/comments
    sqlType: datetime
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:dateTime
    label: comments.CreationDate
    evidence: [references/database-schema#comments]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 174218
      nullCount: 0
      distinctCount: 174034
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: '2009-02-02 14:45:19'
      maxValue: '2014-09-14 02:04:27'
    claim:
    - '@id': tables/comments#col-creationdate-description
      '@type': Claim
      statement: the creation date of the comment
      about: tables/comments#col-creationdate
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#comments-creationdate]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/comments#col-userid
    '@type': Column
    name: UserId
    belongsToTable: tables/comments
    sqlType: int
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: comments.UserId
    evidence: [references/database-schema#comments]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 174218
      nullCount: 2831
      distinctCount: 13646
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 3
      maxValue: 55746
    claim:
    - '@id': tables/comments#col-userid-description
      '@type': Claim
      statement: the id of the user who post the comment
      about: tables/comments#col-userid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#comments-userid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/comments#col-userdisplayname
    '@type': Column
    name: UserDisplayName
    belongsToTable: tables/comments
    sqlType: text
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: comments.UserDisplayName
    evidence: [references/database-schema#comments]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 174218
      nullCount: 171391
      distinctCount: 926
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: '0xA3'
      maxValue: ʞɔıu
      frequentValue:
      - {'@type': ValueCount, storedValue: user10525, valueRowCount: 596}
      - {'@type': ValueCount, storedValue: user28, valueRowCount: 331}
      - {'@type': ValueCount, storedValue: user25658, valueRowCount: 218}
      frequentValuesComplete: false
      foldedDistinctCount: 924
      collationDistinctCount: 925
      comparisonCollation: utf8mb4_0900_ai_ci
    claim:
    - '@id': tables/comments#col-userdisplayname-description
      '@type': Claim
      statement: user's display name
      about: tables/comments#col-userdisplayname
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#comments-userdisplayname]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [Id]
foreignKey: [mappings/comments-postid-to-posts, mappings/comments-userid-to-users]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 174218
claim:
- '@id': tables/comments#row-meaning
  '@type': Claim
  statement: A single row represents one comment made on a post in the community.
  about: tables/comments
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#comments, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/comments#table-description
  '@type': Claim
  statement: The table stores comments that users post on posts. Each comment has a unique identifier, references the post it belongs to, contains the comment text, a creation date, and the user who posted it, along with an optional display name. The table appears to be part of a community Q&A or discussion platform, as evidenced by the sample comments and the presence of scores and user references.
  about: tables/comments
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#comments, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `comments`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one comment made on a post in the community.
- **table description** (candidate, hypothesized, model-proposal): The table stores comments that users post on posts. Each comment has a unique identifier, references the post it belongs to, contains the comment text, a creation date, and the user who posted it, along with an optional display name. The table appears to be part of a community Q&A or discussion platform, as evidenced by the sample comments and the presence of scores and user references.

Each row is one [comment](../concepts/comment.md) (candidate): A comment is a text posted on a post by a user on a creation date, with a score.

Rows: 174218.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `Id` | int | PK | 0 | 174218 | 1 | 221292 |  | the comment Id (accepted, documented, verbatim) |
| `PostId` | int | FK | 0 | 53407 | 1 | 115376 |  | the unique id of the post (accepted, documented, verbatim) <br> refers to concept [post](../concepts/post.md): post on which the comment was made (candidate); a post is named by `posts.Title` |
| `Score` | int |  | 0 | 36 | 0 | 90 | 10 most frequent of 36 values, 99% of the non-NULL rows: `0` (134820), `1` (24994), `2` (8358), `3` (3193), `4` (1310), `5` (618), `6` (325), `7` (211), `8` (125), `9` (61) | rating score (accepted, documented, verbatim) Note: Critic: The passage adds a value description claiming scores above 60 are positive and below 60 are negative, but the stored values only range from 0 to 90 and the passage does not support this interpretation. <br> Scale: The score more than 60 refers that the comment is a positive comment. The score less than 60 refers that the comment is a negative comment. (candidate, documented, model-extraction, data check not-possible) Quote: “The score more than 60 refers that the comment is a positive comment. The score less than 60 refers that the comment is a negative comment.” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The Score is a rating score with documented thresholds for positive and negative comments, so summing it over comments is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) <br> measurement of concept [score](../concepts/score.md): rating score of the comment (candidate) |
| `Text` | text |  | 0 | 173577 | ! Thank U very much sir | ✔. Note that the first function is from… |  | the detailed content of the comment (accepted, documented, verbatim) |
| `CreationDate` | datetime |  | 0 | 174034 | 2009-02-02 14:45:19 | 2014-09-14 02:04:27 |  | the creation date of the comment (accepted, documented, verbatim) <br> time of concept [creation date](../concepts/creation-date.md): creation date of the comment (candidate) |
| `UserId` | int | FK | 2831 | 13646 | 3 | 55746 |  | the id of the user who post the comment (accepted, documented, verbatim) <br> refers to concept [user](../concepts/user.md): user who posted the comment (candidate); a user is named by `users.DisplayName` |
| `UserDisplayName` | text |  | 171391 | 926 | 0xA3 | ʞɔıu | 3 most frequent of 926 values, 40% of the non-NULL rows: `user10525` (596), `user28` (331), `user25658` (218) | user's display name (accepted, documented, verbatim) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Values that differ only in case or surrounding spaces: `Text` has 173577 distinct values, 173499 when case and surrounding spaces are ignored; MySQL compares `Text` under its collation utf8mb4_0900_ai_ci, in which `=`, `IN`, `GROUP BY` and `DISTINCT` treat its 173577 stored values as 173498 (case and accents ignored); `UserDisplayName` has 926 distinct values, 924 when case and surrounding spaces are ignored; MySQL compares `UserDisplayName` under its collation utf8mb4_0900_ai_ci, in which `=`, `IN`, `GROUP BY` and `DISTINCT` treat its 926 stored values as 925 (case and accents ignored). Where the collation merges spellings, a filter or GROUP BY treats them as one value; everywhere else SQL compares the stored strings. That they mean the same is not documented.

## Relationships

- [comments.PostId → posts.Id](../mappings/comments-postid-to-posts.md) (accepted, declared): *commented post* (inverse *comments*), the `posts` row is the post on which the comment was made ([post](../concepts/post.md))
- [comments.UserId → users.Id](../mappings/comments-userid-to-users.md) (accepted, declared): *comment author* (inverse *comments*), the `users` row is the user who posted the comment ([user](../concepts/user.md))

## Values and rules

- Rule: [negative comment](../rules/negative-comment.md)
- Rule: [positive comment](../rules/positive-comment.md)
