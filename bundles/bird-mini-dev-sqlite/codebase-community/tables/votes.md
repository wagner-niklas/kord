---
type: table
title: votes
description: SQLite table votes with 6 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-sqlite/codebase-community/
'@id': tables/votes
'@type': Table
isPartOf: ./
page: tables/votes.md
generated: {'@id': activities/build-bird-mini-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://codebase-community/votes
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/votes#col-id
    '@type': Column
    name: Id
    belongsToTable: tables/votes
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: votes.Id
    evidence: [references/database-schema#votes]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 38930
      nullCount: 0
      distinctCount: 38930
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 43538
    claim:
    - '@id': tables/votes#col-id-description
      '@type': Claim
      statement: the vote id
      about: tables/votes#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#votes-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/votes#col-postid
    '@type': Column
    name: PostId
    belongsToTable: tables/votes
    sqlType: INTEGER
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: votes.PostId
    evidence: [references/database-schema#votes]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 38930
      nullCount: 0
      distinctCount: 8584
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 16921
    claim:
    - '@id': tables/votes#col-postid-description
      '@type': Claim
      statement: the id of the post that is voted
      about: tables/votes#col-postid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#votes-postid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/votes#col-votetypeid
    '@type': Column
    name: VoteTypeId
    belongsToTable: tables/votes
    sqlType: INTEGER
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: votes.VoteTypeId
    evidence: [references/database-schema#votes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 38930
      nullCount: 0
      distinctCount: 10
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 16
      frequentValue:
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 33323}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 3365}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 1451}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 444}
      - {'@type': ValueCount, storedValue: 16, valueRowCount: 111}
      - {'@type': ValueCount, storedValue: 15, valueRowCount: 72}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 60}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 59}
      - {'@type': ValueCount, storedValue: 11, valueRowCount: 44}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/votes#col-votetypeid-description
      '@type': Claim
      statement: the id of the vote type
      about: tables/votes#col-votetypeid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#votes-votetypeid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/votes#col-creationdate
    '@type': Column
    name: CreationDate
    belongsToTable: tables/votes
    sqlType: DATE
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:date
    label: votes.CreationDate
    evidence: [references/database-schema#votes]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 38930
      nullCount: 0
      distinctCount: 287
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '2010-07-19'
      maxValue: '2011-05-01'
      description: Stored as text in the date format YYYY-MM-DD; in the first 1000 non-NULL values.
    claim:
    - '@id': tables/votes#col-creationdate-description
      '@type': Claim
      statement: the creation date of the vote
      about: tables/votes#col-creationdate
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#votes-creationdate]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/votes#col-userid
    '@type': Column
    name: UserId
    belongsToTable: tables/votes
    sqlType: INTEGER
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: votes.UserId
    evidence: [references/database-schema#votes]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 38930
      nullCount: 35505
      distinctCount: 509
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 5
      maxValue: 11954
    claim:
    - '@id': tables/votes#col-userid-description
      '@type': Claim
      statement: the id of the voter
      about: tables/votes#col-userid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#votes-userid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/votes#col-bountyamount
    '@type': Column
    name: BountyAmount
    belongsToTable: tables/votes
    sqlType: INTEGER
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: votes.BountyAmount
    evidence: [references/database-schema#votes]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 38930
      nullCount: 38829
      distinctCount: 6
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 200
      frequentValue:
      - {'@type': ValueCount, storedValue: 50, valueRowCount: 53}
      - {'@type': ValueCount, storedValue: 100, valueRowCount: 30}
      - {'@type': ValueCount, storedValue: 25, valueRowCount: 12}
      - {'@type': ValueCount, storedValue: 150, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 2}
      - {'@type': ValueCount, storedValue: 200, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/votes#col-bountyamount-description
      '@type': Claim
      statement: the amount of bounty
      about: tables/votes#col-bountyamount
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#votes-bountyamount]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/votes#col-bountyamount-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. BountyAmount is the amount of bounty attached to a vote, and summing these amounts over votes is meaningful as a total bounty amount.'
      about: tables/votes#col-bountyamount
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#votes, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [Id]
foreignKey: [mappings/votes-postid-to-posts, mappings/votes-userid-to-users]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 38930
claim:
- '@id': tables/votes#row-meaning
  '@type': Claim
  statement: A single row represents a vote cast on a post, optionally by a user, with a vote type and creation date, and possibly a bounty amount.
  about: tables/votes
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#votes, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/votes#table-description
  '@type': Claim
  statement: The votes table records votes on posts, including the post voted, the vote type, the creation date, the voter (if applicable), and any bounty amount. It links to posts and users via foreign keys.
  about: tables/votes
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#votes, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/votes#gap-3
  '@type': KnowledgeGap
  label: Meaning of VoteTypeId codes
  description: What does each integer value of `votes.VoteTypeId` mean?
  scope: scopes/snapshot-v1
  about: [tables/votes#col-votetypeid]
- '@id': tables/votes#gap-4
  '@type': KnowledgeGap
  label: Meaning of BountyAmount values
  description: What does each integer value of `votes.BountyAmount` mean, especially the value 0?
  scope: scopes/snapshot-v1
  about: [tables/votes#col-bountyamount]
---

# Table `votes`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents a vote cast on a post, optionally by a user, with a vote type and creation date, and possibly a bounty amount.
- **table description** (candidate, hypothesized, model-proposal): The votes table records votes on posts, including the post voted, the vote type, the creation date, the voter (if applicable), and any bounty amount. It links to posts and users via foreign keys.

Each row is one [vote](../concepts/vote.md) (candidate): A vote is a cast on a post by a user, with a vote type, creation date, and possibly a bounty amount.

Rows: 38930.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `Id` | INTEGER | PK | 0 | 38930 | 1 | 43538 |  | the vote id (accepted, documented, verbatim) |
| `PostId` | INTEGER | FK | 0 | 8584 | 1 | 16921 |  | the id of the post that is voted (accepted, documented, verbatim) <br> refers to concept [post](../concepts/post.md): post that received the vote (candidate); a post is named by `posts.Title` |
| `VoteTypeId` | INTEGER |  | 0 | 10 | 1 | 16 | all 10 values: `2` (33323), `5` (3365), `1` (1451), `3` (444), `16` (111), `15` (72), `8` (60), `9` (59), `11` (44), `10` (1) | the id of the vote type (accepted, documented, verbatim) |
| `CreationDate` | DATE |  | 0 | 287 | 2010-07-19 | 2011-05-01 |  | the creation date of the vote (accepted, documented, verbatim) <br> time of concept [creation date](../concepts/creation-date.md): creation date of the vote (candidate) |
| `UserId` | INTEGER | FK | 35505 | 509 | 5 | 11954 |  | the id of the voter (accepted, documented, verbatim) <br> refers to concept [user](../concepts/user.md): user who cast the vote (candidate); a user is named by `users.DisplayName` |
| `BountyAmount` | INTEGER |  | 38829 | 6 | 0 | 200 | all 6 values: `50` (53), `100` (30), `25` (12), `150` (3), `0` (2), `200` (1) | the amount of bounty (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. BountyAmount is the amount of bounty attached to a vote, and summing these amounts over votes is meaningful as a total bounty amount. (candidate, hypothesized, model-proposal, data check not-possible) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `CreationDate`: Stored as text in the date format YYYY-MM-DD; in the first 1000 non-NULL values.

## Relationships

- [votes.PostId → posts.Id](../mappings/votes-postid-to-posts.md) (accepted, declared): *voted post* (inverse *votes*), the `posts` row is the post that received the vote ([post](../concepts/post.md))
- [votes.UserId → users.Id](../mappings/votes-userid-to-users.md) (accepted, declared): *voter* (inverse *votes*), the `users` row is the user who cast the vote ([user](../concepts/user.md))

## Open questions

Raised by the builder model; the documentation does not answer them.

- What does each integer value of `votes.VoteTypeId` mean? Affects: votes.VoteTypeId.
- What does each integer value of `votes.BountyAmount` mean, especially the value 0? Affects: votes.BountyAmount.
