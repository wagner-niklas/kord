---
type: table
title: comments
description: PostgreSQL table comments with 7 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/codebase-community/
'@id': tables/comments
'@type': Table
isPartOf: ./
page: tables/comments.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://codebase-community/comments
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/comments#col-id
    '@type': Column
    name: id
    belongsToTable: tables/comments
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: comments.id
    evidence: [references/database-schema#comments]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 174285
      nullCount: 0
      distinctCount: 174285
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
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
    name: postid
    belongsToTable: tables/comments
    sqlType: bigint
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: comments.postid
    evidence: [references/database-schema#comments]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 174285
      nullCount: 0
      distinctCount: 53416
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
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
    name: score
    belongsToTable: tables/comments
    sqlType: bigint
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: comments.score
    evidence: [references/database-schema#comments]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 174285
      nullCount: 0
      distinctCount: 36
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 90
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 134873}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 25002}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 8360}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 3195}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 1311}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 619}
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
    name: text
    belongsToTable: tables/comments
    sqlType: text
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: comments.text
    evidence: [references/database-schema#comments]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 174285
      nullCount: 0
      distinctCount: 173644
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '@¢aracal, then how to see the pages you told me in "Fox & Weisberg (2011), An R Companion to Applied Regression." ? I saw hccm)= but I didn''t understand how to calculate the p.value.'
      maxValue: '@Яaffael I am talking about non-parametric bootstrapping.  You take your sample (say of size 100), re-sample from it with replacement (100 times yielding a bootstrap sample of size 100), and then re-calculate your estimator of interest. You are treating the sample as a toy population, simulating drawing a sample from it, calculating an estimator.


        If you sampled from the toy population without replacement, you would exactly copy the toy population in the sample, getting the original estimate as the new estimate (ie variance=0).  To avoid this, so you sample with replacement.'
      foldedDistinctCount: 173566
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
    name: creationdate
    belongsToTable: tables/comments
    sqlType: timestamp with time zone
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:dateTime
    label: comments.creationdate
    evidence: [references/database-schema#comments]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 174285
      nullCount: 0
      distinctCount: 174100
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '2009-02-02 06:45:19+00:00'
      maxValue: '2014-09-13 18:04:27+00:00'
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
    name: userid
    belongsToTable: tables/comments
    sqlType: bigint
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: comments.userid
    evidence: [references/database-schema#comments]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 174285
      nullCount: 2835
      distinctCount: 13647
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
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
    name: userdisplayname
    belongsToTable: tables/comments
    sqlType: text
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: comments.userdisplayname
    evidence: [references/database-schema#comments]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 174285
      nullCount: 171454
      distinctCount: 926
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '0xA3'
      maxValue: Zhen Lin
      frequentValue:
      - {'@type': ValueCount, storedValue: user10525, valueRowCount: 600}
      - {'@type': ValueCount, storedValue: user28, valueRowCount: 331}
      - {'@type': ValueCount, storedValue: user25658, valueRowCount: 218}
      frequentValuesComplete: false
      foldedDistinctCount: 924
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
  primaryKey: [id]
foreignKey: [mappings/comments-userid-to-users]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 174285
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

Rows: 174285.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | bigint | PK | 0 | 174285 | 1 | 221292 |  | the comment Id (accepted, documented, verbatim) |
| `postid` | bigint | ref | 0 | 53416 | 1 | 115376 |  | the unique id of the post (accepted, documented, verbatim) <br> refers to concept [post](../concepts/post.md): post on which the comment was made (candidate); a post is named by `posts.title` |
| `score` | bigint |  | 0 | 36 | 0 | 90 | 10 most frequent of 36 values, 99% of the non-NULL rows: `0` (134873), `1` (25002), `2` (8360), `3` (3195), `4` (1311), `5` (619), `6` (325), `7` (211), `8` (125), `9` (61) | rating score (accepted, documented, verbatim) Note: Critic: The passage adds a value description claiming scores above 60 are positive and below 60 are negative, but the stored values only range from 0 to 90 and the passage does not support this interpretation. <br> Scale: The score more than 60 refers that the comment is a positive comment. The score less than 60 refers that the comment is a negative comment. (candidate, documented, model-extraction, data check not-possible) Quote: “The score more than 60 refers that the comment is a positive comment. The score less than 60 refers that the comment is a negative comment.” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The Score is a rating score with documented thresholds for positive and negative comments, so summing it over comments is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) <br> measurement of concept [score](../concepts/score.md): rating score of the comment (candidate) |
| `text` | text |  | 0 | 173644 | @¢aracal, then how to see the pages you… | @Яaffael I am talking about non-parametr… |  | the detailed content of the comment (accepted, documented, verbatim) |
| `creationdate` | timestamp with time zone |  | 0 | 174100 | 2009-02-02 06:45:19+00:00 | 2014-09-13 18:04:27+00:00 |  | the creation date of the comment (accepted, documented, verbatim) <br> time of concept [creation date](../concepts/creation-date.md): creation date of the comment (candidate) |
| `userid` | bigint | FK | 2835 | 13647 | 3 | 55746 |  | the id of the user who post the comment (accepted, documented, verbatim) <br> refers to concept [user](../concepts/user.md): user who posted the comment (candidate); a user is named by `users.displayname` |
| `userdisplayname` | text |  | 171454 | 926 | 0xA3 | Zhen Lin | 3 most frequent of 926 values, 40% of the non-NULL rows: `user10525` (600), `user28` (331), `user25658` (218) | user's display name (accepted, documented, verbatim) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Values that differ only in case or surrounding spaces: `text` has 173644 distinct values, 173566 when case and surrounding spaces are ignored; `userdisplayname` has 926 distinct values, 924 when case and surrounding spaces are ignored. SQL compares the stored strings, so a filter or GROUP BY treats them as different values; that they mean the same is not documented.

## Relationships

- [comments.postid → posts.id](../mappings/comments-postid-to-posts.md) (accepted, original-schema): *commented post* (inverse *comments*), the `posts` row is the post on which the comment was made ([post](../concepts/post.md))
- [comments.userid → users.id](../mappings/comments-userid-to-users.md) (accepted, declared): *comment author* (inverse *comments*), the `users` row is the user who posted the comment ([user](../concepts/user.md))

## Values and rules

- Rule: [negative comment](../rules/negative-comment.md)
- Rule: [positive comment](../rules/positive-comment.md)
