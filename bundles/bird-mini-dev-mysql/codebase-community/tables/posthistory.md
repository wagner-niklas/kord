---
type: table
title: postHistory
description: MySQL table postHistory with 9 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/codebase-community/
'@id': tables/posthistory
'@type': Table
isPartOf: ./
page: tables/posthistory.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: mysql://codebase-community/postHistory
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/posthistory#col-id
    '@type': Column
    name: Id
    belongsToTable: tables/posthistory
    sqlType: int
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
      populationSize: 303100
      nullCount: 0
      distinctCount: 303100
      sampled: false
      profileTemplate: kordp:column-profile-mysql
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
    sqlType: int
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: postHistory.PostHistoryTypeId
    evidence: [references/database-schema#posthistory]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 303100
      nullCount: 0
      distinctCount: 25
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 1
      maxValue: 38
      frequentValue:
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 91958}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 69396}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 42912}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 42908}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 16008}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 12727}
      - {'@type': ValueCount, storedValue: 25, valueRowCount: 10319}
      - {'@type': ValueCount, storedValue: 24, valueRowCount: 7012}
      - {'@type': ValueCount, storedValue: 16, valueRowCount: 2193}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 1797}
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
    sqlType: int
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
      populationSize: 303100
      nullCount: 0
      distinctCount: 91960
      sampled: false
      profileTemplate: kordp:column-profile-mysql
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
    sqlType: text
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: postHistory.RevisionGUID
    evidence: [references/database-schema#posthistory]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 303100
      nullCount: 0
      distinctCount: 193911
      sampled: false
      profileTemplate: kordp:column-profile-mysql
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
    sqlType: datetime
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
      populationSize: 303100
      nullCount: 0
      distinctCount: 189920
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: '2009-02-02 14:21:12'
      maxValue: '2014-09-14 02:54:13'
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
    sqlType: int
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
      populationSize: 303100
      nullCount: 21318
      distinctCount: 22103
      sampled: false
      profileTemplate: kordp:column-profile-mysql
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
    sqlType: text
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: postHistory.Text
    evidence: [references/database-schema#posthistory]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 303100
      nullCount: 0
      distinctCount: 254523
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: ''
      maxValue: "•\tSince this is time series data you would be well advised to include some form of \"time variable\" in the model. This could be accomplished by including seasonal dummies and/or seasonal autoregressive structure. You might also have one or more Level Shifts and/or one or more trends in the data. You might have changes in parameters or error variance over time that might need to be incorporated. Incorporating predictor variables would be important making sure that correct contemporaneous and lag effects were treated. Additionally you might want to detect anomalies/pulses so that your model parameters were robust to them via Intervention Detection. In general this is  referred to as a Box-Jenkins Model with Causal Variables (ARMAX or Transfer Functions).You might want to Google \"regression vs box-jenkins\" to find out more about the whys and wherefores of incorporating time series structure into your model. Be careful about some web content that incorrectly positions Box-Jenkins as being non-causative. The univariate (single series approach) is called ARIMA Modelling. This approach is only suggested when you don't want to include predictor variables. Lots of incorrect textbooks and web sites don't make this clear as they assert things like “Box-Jenkins ignores information that might be contained in a structural regression model” http://ftp.cba.uri.edu/classes/jarrett/Directed%20study%20powerpoint/chapter7.ppt . What is more correct is to say “Box-Jenkins without Causal Variables etc.”\\n"
      frequentValue:
      - {'@type': ValueCount, storedValue: '', valueRowCount: 24475}
      - {'@type': ValueCount, storedValue: <regression>, valueRowCount: 711}
      - {'@type': ValueCount, storedValue: <r>, valueRowCount: 538}
      frequentValuesComplete: false
      foldedDistinctCount: 250071
      collationDistinctCount: 250090
      comparisonCollation: utf8mb4_0900_ai_ci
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
    sqlType: text
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: postHistory.Comment
    evidence: [references/database-schema#posthistory]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 303100
      nullCount: 0
      distinctCount: 43346
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: ''
      maxValue: ~ is \sim in LaTeX
      frequentValue:
      - {'@type': ValueCount, storedValue: '', valueRowCount: 181157}
      - {'@type': ValueCount, storedValue: edited title, valueRowCount: 5540}
      - {'@type': ValueCount, storedValue: edited tags, valueRowCount: 5058}
      - {'@type': ValueCount, storedValue: edited body, valueRowCount: 2119}
      - {'@type': ValueCount, storedValue: added 1 characters in body, valueRowCount: 1271}
      - {'@type': ValueCount, storedValue: added 2 characters in body, valueRowCount: 1093}
      - {'@type': ValueCount, storedValue: edited tags; edited title, valueRowCount: 871}
      - {'@type': ValueCount, storedValue: deleted 1 characters in body, valueRowCount: 784}
      - {'@type': ValueCount, storedValue: added 4 characters in body, valueRowCount: 778}
      - {'@type': ValueCount, storedValue: edited body; edited title, valueRowCount: 707}
      frequentValuesComplete: false
      foldedDistinctCount: 42785
      collationDistinctCount: 42879
      comparisonCollation: utf8mb4_0900_ai_ci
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
    sqlType: text
    position: 9
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: postHistory.UserDisplayName
    evidence: [references/database-schema#posthistory]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 303100
      nullCount: 0
      distinctCount: 1161
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: ''
      maxValue: ʞɔıu
      frequentValue:
      - {'@type': ValueCount, storedValue: '', valueRowCount: 298263}
      - {'@type': ValueCount, storedValue: user10525, valueRowCount: 405}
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
      collationDistinctCount: 1156
      comparisonCollation: utf8mb4_0900_ai_ci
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
rowCount: 303100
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

Rows: 303100.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `Id` | int | PK | 0 | 303100 | 1 | 386848 |  | the post history id (accepted, documented, verbatim) |
| `PostHistoryTypeId` | int |  | 0 | 25 | 1 | 38 | 10 most frequent of 25 values, 98% of the non-NULL rows: `2` (91958), `5` (69396), `3` (42912), `1` (42908), `4` (16008), `6` (12727), `25` (10319), `24` (7012), `16` (2193), `10` (1797) | the id of the post history type (accepted, documented, verbatim) |
| `PostId` | int | FK | 0 | 91960 | 1 | 115378 |  | the unique id of the post (accepted, documented, verbatim) <br> refers to concept [post](../concepts/post.md): post whose history event is recorded (candidate); a post is named by `posts.Title` |
| `RevisionGUID` | text |  | 0 | 193911 | 00000000-0000-0000-0000-000000000000 | ffffd732-af8d-4bbf-b781-27eac5afeedd | 3 most frequent of 193911 values, under 1% of the non-NULL rows: `00000000-0000-0000-0000-000000000000` (169), `6887d756-76f7-4279-bd02-adccbc90ac17` (9), `49d80dfa-80ed-46f8-8352-0c96493db975` (8) | the revision globally unique id of the post (accepted, documented, verbatim) Note: Critic: The passage states the data format is integer, but the stored values are UUID strings and the declared schema type is TEXT, so the record contradicts its source. |
| `CreationDate` | datetime |  | 0 | 189920 | 2009-02-02 14:21:12 | 2014-09-14 02:54:13 |  | the creation date of the post (accepted, documented, verbatim) <br> time of concept [creation date](../concepts/creation-date.md): creation date of the post history event (candidate) |
| `UserId` | int | FK | 21318 | 22103 | -1 | 55746 |  | the user who post the post (accepted, documented, verbatim) <br> refers to concept [user](../concepts/user.md): user who performed the post history action (candidate); a user is named by `users.DisplayName` |
| `Text` | text |  | 0 | 254523 |  | • Since this is time series data you wou… | 3 most frequent of 254523 values, 8% of the non-NULL rows: (empty string) (24475), `<regression>` (711), `<r>` (538) | the detailed content of the post (accepted, documented, verbatim) |
| `Comment` | text |  | 0 | 43346 |  | ~ is \sim in LaTeX | 10 most frequent of 43346 values, 65% of the non-NULL rows: (empty string) (181157), `edited title` (5540), `edited tags` (5058), `edited body` (2119), `added 1 characters in body` (1271), `added 2 characters in body` (1093), `edited tags; edited title` (871), `deleted 1 characters in body` (784), `added 4 characters in body` (778), `edited body; edited title` (707) | comments of the post (accepted, documented, verbatim) |
| `UserDisplayName` | text |  | 0 | 1161 |  | ʞɔıu | 10 most frequent of 1161 values, 98% of the non-NULL rows: (empty string) (298263), `user10525` (405), `user28` (343), `user25658` (242), `user5644` (172), `user13253` (87), `user14281` (81), `DBR` (55), `user8968` (51), `user16603` (38) | user's display name (accepted, documented, verbatim) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

Values that differ only in case or surrounding spaces: `Text` has 254523 distinct values, 250071 when case and surrounding spaces are ignored; MySQL compares `Text` under its collation utf8mb4_0900_ai_ci, in which `=`, `IN`, `GROUP BY` and `DISTINCT` treat its 254523 stored values as 250090 (case and accents ignored); `Comment` has 43346 distinct values, 42785 when case and surrounding spaces are ignored; MySQL compares `Comment` under its collation utf8mb4_0900_ai_ci, in which `=`, `IN`, `GROUP BY` and `DISTINCT` treat its 43346 stored values as 42879 (case and accents ignored); `UserDisplayName` has 1161 distinct values, 1154 when case and surrounding spaces are ignored; MySQL compares `UserDisplayName` under its collation utf8mb4_0900_ai_ci, in which `=`, `IN`, `GROUP BY` and `DISTINCT` treat its 1161 stored values as 1156 (case and accents ignored). Where the collation merges spellings, a filter or GROUP BY treats them as one value; everywhere else SQL compares the stored strings. That they mean the same is not documented.

## Relationships

- [postHistory.PostId → posts.Id](../mappings/posthistory-postid-to-posts.md) (accepted, declared): *history subject* (inverse *history entries*), the `posts` row is the post whose history event is recorded ([post](../concepts/post.md))
- [postHistory.UserId → users.Id](../mappings/posthistory-userid-to-users.md) (accepted, declared): *history actor* (inverse *post history entries*), the `users` row is the user who performed the post history action ([user](../concepts/user.md))
