---
type: table
title: postHistory
description: SQLite table postHistory with 9 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-sqlite/codebase-community/
'@id': tables/posthistory
'@type': Table
isPartOf: ./
page: tables/posthistory.md
generated: {'@id': activities/build-bird-mini-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://codebase-community/postHistory
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/posthistory#col-id
    '@type': Column
    name: Id
    belongsToTable: tables/posthistory
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: postHistory.Id
    evidence: [references/database-schema#posthistory]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 303155
      nullCount: 0
      distinctCount: 303155
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 386848
    claim:
    - '@id': tables/posthistory#col-id-description
      '@type': Claim
      statement: the post history id
      about: tables/posthistory#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posthistory-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posthistory#col-posthistorytypeid
    '@type': Column
    name: PostHistoryTypeId
    belongsToTable: tables/posthistory
    sqlType: INTEGER
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: postHistory.PostHistoryTypeId
    evidence: [references/database-schema#posthistory]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 303155
      nullCount: 0
      distinctCount: 25
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 38
      frequentValue:
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 91974}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 69413}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 42921}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 42909}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 16008}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 12731}
      - {'@type': ValueCount, storedValue: 25, valueRowCount: 10320}
      - {'@type': ValueCount, storedValue: 24, valueRowCount: 7017}
      - {'@type': ValueCount, storedValue: 16, valueRowCount: 2193}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 1798}
      frequentValuesComplete: false
    claim:
    - '@id': tables/posthistory#col-posthistorytypeid-description
      '@type': Claim
      statement: the id of the post history type
      about: tables/posthistory#col-posthistorytypeid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posthistory-posthistorytypeid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posthistory#col-postid
    '@type': Column
    name: PostId
    belongsToTable: tables/posthistory
    sqlType: INTEGER
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: postHistory.PostId
    evidence: [references/database-schema#posthistory]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 303155
      nullCount: 0
      distinctCount: 91976
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 115378
    claim:
    - '@id': tables/posthistory#col-postid-description
      '@type': Claim
      statement: the unique id of the post
      about: tables/posthistory#col-postid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posthistory-postid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posthistory#col-revisionguid
    '@type': Column
    name: RevisionGUID
    belongsToTable: tables/posthistory
    sqlType: TEXT
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: postHistory.RevisionGUID
    evidence: [references/database-schema#posthistory]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 303155
      nullCount: 0
      distinctCount: 193951
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 00000000-0000-0000-0000-000000000000
      maxValue: ffffd732-af8d-4bbf-b781-27eac5afeedd
      frequentValue:
      - {'@type': ValueCount, storedValue: 00000000-0000-0000-0000-000000000000, valueRowCount: 169}
      - {'@type': ValueCount, storedValue: 6887d756-76f7-4279-bd02-adccbc90ac17, valueRowCount: 9}
      - {'@type': ValueCount, storedValue: 49d80dfa-80ed-46f8-8352-0c96493db975, valueRowCount: 8}
      frequentValuesComplete: false
    claim:
    - '@id': tables/posthistory#col-revisionguid-description
      '@type': Claim
      statement: the revision globally unique id of the post
      about: tables/posthistory#col-revisionguid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posthistory-revisionguid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The passage states the data format is integer, but the stored values are UUID strings and the declared schema type is TEXT, so the record contradicts its source.'}
  - '@id': tables/posthistory#col-creationdate
    '@type': Column
    name: CreationDate
    belongsToTable: tables/posthistory
    sqlType: DATETIME
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:dateTime
    label: postHistory.CreationDate
    evidence: [references/database-schema#posthistory]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 303155
      nullCount: 0
      distinctCount: 189959
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '2009-02-02 14:21:12.0'
      maxValue: '2014-09-14 02:54:13.0'
      description: Stored as text in the date format YYYY-MM-DD hh:mm[:ss]; in the first 1000 non-NULL values.
    claim:
    - '@id': tables/posthistory#col-creationdate-description
      '@type': Claim
      statement: the creation date of the post
      about: tables/posthistory#col-creationdate
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posthistory-creationdate]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posthistory#col-userid
    '@type': Column
    name: UserId
    belongsToTable: tables/posthistory
    sqlType: INTEGER
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: postHistory.UserId
    evidence: [references/database-schema#posthistory]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 303155
      nullCount: 21326
      distinctCount: 22107
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: -1
      maxValue: 55746
    claim:
    - '@id': tables/posthistory#col-userid-description
      '@type': Claim
      statement: the user who post the post
      about: tables/posthistory#col-userid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posthistory-userid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posthistory#col-text
    '@type': Column
    name: Text
    belongsToTable: tables/posthistory
    sqlType: TEXT
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: postHistory.Text
    evidence: [references/database-schema#posthistory]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 303155
      nullCount: 0
      distinctCount: 254564
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: ''
      maxValue: "•\tSince this is time series data you would be well advised to include some form of \"time variable\" in the model. This could be accomplished by including seasonal dummies and/or seasonal autoregressive structure. You might also have one or more Level Shifts and/or one or more trends in the data. You might have changes in parameters or error variance over time that might need to be incorporated. Incorporating predictor variables would be important making sure that correct contemporaneous and lag effects were treated. Additionally you might want to detect anomalies/pulses so that your model parameters were robust to them via Intervention Detection. In general this is  referred to as a Box-Jenkins Model with Causal Variables (ARMAX or Transfer Functions).You might want to Google \"regression vs box-jenkins\" to find out more about the whys and wherefores of incorporating time series structure into your model. Be careful about some web content that incorrectly positions Box-Jenkins as being non-causative. The univariate (single series approach) is called ARIMA Modelling. This approach is only suggested when you don't want to include predictor variables. Lots of incorrect textbooks and web sites don't make this clear as they assert things like “Box-Jenkins ignores information that might be contained in a structural regression model” http://ftp.cba.uri.edu/classes/jarrett/Directed%20study%20powerpoint/chapter7.ppt . What is more correct is to say “Box-Jenkins without Causal Variables etc.”\\\\n"
      frequentValue:
      - {'@type': ValueCount, storedValue: '', valueRowCount: 24482}
      - {'@type': ValueCount, storedValue: <regression>, valueRowCount: 711}
      - {'@type': ValueCount, storedValue: <r>, valueRowCount: 538}
      frequentValuesComplete: false
      foldedDistinctCount: 250112
    claim:
    - '@id': tables/posthistory#col-text-description
      '@type': Claim
      statement: the detailed content of the post
      about: tables/posthistory#col-text
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posthistory-text]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posthistory#col-comment
    '@type': Column
    name: Comment
    belongsToTable: tables/posthistory
    sqlType: TEXT
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: postHistory.Comment
    evidence: [references/database-schema#posthistory]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 303155
      nullCount: 0
      distinctCount: 43353
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: ''
      maxValue: ~ is \\sim in LaTeX
      frequentValue:
      - {'@type': ValueCount, storedValue: '', valueRowCount: 181184}
      - {'@type': ValueCount, storedValue: edited title, valueRowCount: 5540}
      - {'@type': ValueCount, storedValue: edited tags, valueRowCount: 5059}
      - {'@type': ValueCount, storedValue: edited body, valueRowCount: 2119}
      - {'@type': ValueCount, storedValue: added 1 characters in body, valueRowCount: 1271}
      - {'@type': ValueCount, storedValue: added 2 characters in body, valueRowCount: 1093}
      - {'@type': ValueCount, storedValue: edited tags; edited title, valueRowCount: 871}
      - {'@type': ValueCount, storedValue: deleted 1 characters in body, valueRowCount: 784}
      - {'@type': ValueCount, storedValue: added 4 characters in body, valueRowCount: 778}
      - {'@type': ValueCount, storedValue: edited body; edited title, valueRowCount: 707}
      frequentValuesComplete: false
      foldedDistinctCount: 42792
    claim:
    - '@id': tables/posthistory#col-comment-description
      '@type': Claim
      statement: comments of the post
      about: tables/posthistory#col-comment
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posthistory-comment]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posthistory#col-userdisplayname
    '@type': Column
    name: UserDisplayName
    belongsToTable: tables/posthistory
    sqlType: TEXT
    position: 9
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: postHistory.UserDisplayName
    evidence: [references/database-schema#posthistory]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 303155
      nullCount: 0
      distinctCount: 1161
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: ''
      maxValue: ʞɔıu
      frequentValue:
      - {'@type': ValueCount, storedValue: '', valueRowCount: 298316}
      - {'@type': ValueCount, storedValue: user10525, valueRowCount: 407}
      - {'@type': ValueCount, storedValue: user28, valueRowCount: 343}
      - {'@type': ValueCount, storedValue: user25658, valueRowCount: 242}
      - {'@type': ValueCount, storedValue: user5644, valueRowCount: 172}
      - {'@type': ValueCount, storedValue: user13253, valueRowCount: 87}
      - {'@type': ValueCount, storedValue: user14281, valueRowCount: 81}
      - {'@type': ValueCount, storedValue: DBR, valueRowCount: 55}
      - {'@type': ValueCount, storedValue: user8968, valueRowCount: 51}
      - {'@type': ValueCount, storedValue: user16603, valueRowCount: 38}
      frequentValuesComplete: false
      foldedDistinctCount: 1154
    claim:
    - '@id': tables/posthistory#col-userdisplayname-description
      '@type': Claim
      statement: user's display name
      about: tables/posthistory#col-userdisplayname
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posthistory-userdisplayname]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [Id]
foreignKey: [mappings/posthistory-postid-to-posts, mappings/posthistory-userid-to-users]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 303155
claim:
- '@id': tables/posthistory#row-meaning
  '@type': Claim
  statement: Each row records one event in the history of a post, such as its initial creation, an edit, or a tag change, identified by a post history type and associated with a revision.
  about: tables/posthistory
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#posthistory, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/posthistory#table-description
  '@type': Claim
  statement: The postHistory table stores a chronological log of changes and actions applied to posts in the community. Each entry references the affected post and optionally the user who performed the action, along with the text content and a comment describing the change. The PostHistoryTypeId distinguishes the kind of history event, and RevisionGUID groups related changes into a single revision.
  about: tables/posthistory
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#posthistory, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `postHistory`

- **row meaning** (candidate, hypothesized, model-proposal): Each row records one event in the history of a post, such as its initial creation, an edit, or a tag change, identified by a post history type and associated with a revision.
- **table description** (candidate, hypothesized, model-proposal): The postHistory table stores a chronological log of changes and actions applied to posts in the community. Each entry references the affected post and optionally the user who performed the action, along with the text content and a comment describing the change. The PostHistoryTypeId distinguishes the kind of history event, and RevisionGUID groups related changes into a single revision.

Each row is one [post history event](../concepts/post-history-event.md) (candidate): A post history event is a record of an action on a post, such as creation or edit, associated with a revision and a user.

Rows: 303155.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `Id` | INTEGER | PK | 0 | 303155 | 1 | 386848 |  | the post history id (accepted, documented, verbatim) |
| `PostHistoryTypeId` | INTEGER |  | 0 | 25 | 1 | 38 | 10 most frequent of 25 values, 98% of the non-NULL rows: `2` (91974), `5` (69413), `3` (42921), `1` (42909), `4` (16008), `6` (12731), `25` (10320), `24` (7017), `16` (2193), `10` (1798) | the id of the post history type (accepted, documented, verbatim) |
| `PostId` | INTEGER | FK | 0 | 91976 | 1 | 115378 |  | the unique id of the post (accepted, documented, verbatim) <br> refers to concept [post](../concepts/post.md): post whose history event is recorded (candidate); a post is named by `posts.Title` |
| `RevisionGUID` | TEXT |  | 0 | 193951 | 00000000-0000-0000-0000-000000000000 | ffffd732-af8d-4bbf-b781-27eac5afeedd | 3 most frequent of 193951 values, under 1% of the non-NULL rows: `00000000-0000-0000-0000-000000000000` (169), `6887d756-76f7-4279-bd02-adccbc90ac17` (9), `49d80dfa-80ed-46f8-8352-0c96493db975` (8) | the revision globally unique id of the post (accepted, documented, verbatim) Note: Critic: The passage states the data format is integer, but the stored values are UUID strings and the declared schema type is TEXT, so the record contradicts its source. |
| `CreationDate` | DATETIME |  | 0 | 189959 | 2009-02-02 14:21:12.0 | 2014-09-14 02:54:13.0 |  | the creation date of the post (accepted, documented, verbatim) <br> time of concept [creation date](../concepts/creation-date.md): creation date of the post history event (candidate) |
| `UserId` | INTEGER | FK | 21326 | 22107 | -1 | 55746 |  | the user who post the post (accepted, documented, verbatim) <br> refers to concept [user](../concepts/user.md): user who performed the post history action (candidate); a user is named by `users.DisplayName` |
| `Text` | TEXT |  | 0 | 254564 |  | • Since this is time series data you wou… | 3 most frequent of 254564 values, 8% of the non-NULL rows: (empty string) (24482), `<regression>` (711), `<r>` (538) | the detailed content of the post (accepted, documented, verbatim) |
| `Comment` | TEXT |  | 0 | 43353 |  | ~ is \\sim in LaTeX | 10 most frequent of 43353 values, 65% of the non-NULL rows: (empty string) (181184), `edited title` (5540), `edited tags` (5059), `edited body` (2119), `added 1 characters in body` (1271), `added 2 characters in body` (1093), `edited tags; edited title` (871), `deleted 1 characters in body` (784), `added 4 characters in body` (778), `edited body; edited title` (707) | comments of the post (accepted, documented, verbatim) |
| `UserDisplayName` | TEXT |  | 0 | 1161 |  | ʞɔıu | 10 most frequent of 1161 values, 98% of the non-NULL rows: (empty string) (298316), `user10525` (407), `user28` (343), `user25658` (242), `user5644` (172), `user13253` (87), `user14281` (81), `DBR` (55), `user8968` (51), `user16603` (38) | user's display name (accepted, documented, verbatim) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `CreationDate`: Stored as text in the date format YYYY-MM-DD hh:mm[:ss]; in the first 1000 non-NULL values.

Values that differ only in case or surrounding spaces: `Text` has 254564 distinct values, 250112 when case and surrounding spaces are ignored; `Comment` has 43353 distinct values, 42792 when case and surrounding spaces are ignored; `UserDisplayName` has 1161 distinct values, 1154 when case and surrounding spaces are ignored. SQL compares the stored strings, so a filter or GROUP BY treats them as different values; that they mean the same is not documented.

## Relationships

- [postHistory.PostId → posts.Id](../mappings/posthistory-postid-to-posts.md) (accepted, declared): *history subject* (inverse *history entries*), the `posts` row is the post whose history event is recorded ([post](../concepts/post.md))
- [postHistory.UserId → users.Id](../mappings/posthistory-userid-to-users.md) (accepted, declared): *history actor* (inverse *post history entries*), the `users` row is the user who performed the post history action ([user](../concepts/user.md))
