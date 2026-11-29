---
type: table
title: posts
description: PostgreSQL table posts with 21 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/codebase-community/
'@id': tables/posts
'@type': Table
isPartOf: ./
page: tables/posts.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://codebase-community/posts
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/posts#col-id
    '@type': Column
    name: id
    belongsToTable: tables/posts
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: posts.id
    evidence: [references/database-schema#posts]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 0
      distinctCount: 91966
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 115378
    claim:
    - '@id': tables/posts#col-id-description
      '@type': Claim
      statement: the post id
      about: tables/posts#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posts#col-posttypeid
    '@type': Column
    name: posttypeid
    belongsToTable: tables/posts
    sqlType: bigint
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: posts.posttypeid
    evidence: [references/database-schema#posts]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 0
      distinctCount: 7
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 7
      frequentValue:
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 47755}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 42912}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 640}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 639}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 9}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 6}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 5}
      frequentValuesComplete: true
    claim:
    - '@id': tables/posts#col-posttypeid-description
      '@type': Claim
      statement: the id of the post type
      about: tables/posts#col-posttypeid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-posttypeid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posts#col-acceptedanswerid
    '@type': Column
    name: acceptedanswerid
    belongsToTable: tables/posts
    sqlType: bigint
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: posts.acceptedanswerid
    evidence: [references/database-schema#posts]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 77269
      distinctCount: 14697
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 5
      maxValue: 115345
    claim:
    - '@id': tables/posts#col-acceptedanswerid-description
      '@type': Claim
      statement: the accepted answer id of the post
      about: tables/posts#col-acceptedanswerid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-acceptedanswerid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posts#col-creaiondate
    '@type': Column
    name: creaiondate
    belongsToTable: tables/posts
    sqlType: timestamp with time zone
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:dateTime
    label: posts.creaiondate
    evidence: [references/database-schema#posts]
    semanticRole: time
    altLabel: Creation Date
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 0
      distinctCount: 91255
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '2009-02-02 06:21:12+00:00'
      maxValue: '2014-09-13 18:09:23+00:00'
    claim:
    - '@id': tables/posts#col-creaiondate-description
      '@type': Claim
      statement: the creation date of the post
      about: tables/posts#col-creaiondate
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-creaiondate]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posts#col-score
    '@type': Column
    name: score
    belongsToTable: tables/posts
    sqlType: bigint
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: posts.score
    evidence: [references/database-schema#posts]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 0
      distinctCount: 130
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: -19
      maxValue: 192
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 23215}
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 20194}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 15477}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 10067}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 6320}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 4208}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 2893}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 1975}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 1331}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 973}
      frequentValuesComplete: false
    claim:
    - '@id': tables/posts#col-score-description
      '@type': Claim
      statement: the score of the post
      about: tables/posts#col-score
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-score]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/posts#col-score-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Score is a per-post numeric score that can be summed across posts to get a total score.'
      about: tables/posts#col-score
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#posts, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/posts#col-viewcount
    '@type': Column
    name: viewcount
    belongsToTable: tables/posts
    sqlType: bigint
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: posts.viewcount
    evidence: [references/database-schema#posts]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 49054
      distinctCount: 3714
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 175495
    claim:
    - '@id': tables/posts#col-viewcount-description
      '@type': Claim
      statement: the view count of the post
      about: tables/posts#col-viewcount
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-viewcount]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/posts#col-viewcount-scale
      '@type': Claim
      statement: 'Scale: Higher view count means the post has higher popularity'
      about: tables/posts#col-viewcount
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-viewcount]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: Higher view count means the post has higher popularity
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/posts#col-viewcount-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. ViewCount is a count of views per post, so summing over posts gives the total number of views.'
      about: tables/posts#col-viewcount
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#posts, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/posts#col-body
    '@type': Column
    name: body
    belongsToTable: tables/posts
    sqlType: text
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: posts.body
    evidence: [references/database-schema#posts]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 220
      distinctCount: 91732
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 'A bar plot or bar chart, is a graph of the frequency of categorical data. It is differentiated from a histogram because in a bar plot, the data are inherently categorical. '
      maxValue: Xorshift is a class of simple, extremely fast random number generators (RNGs) with periods 2k - 1 for k = 32, 64, 96, 128, 160, 192.
    claim:
    - '@id': tables/posts#col-body-description
      '@type': Claim
      statement: the body of the post
      about: tables/posts#col-body
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-body]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posts#col-owneruserid
    '@type': Column
    name: owneruserid
    belongsToTable: tables/posts
    sqlType: bigint
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: posts.owneruserid
    evidence: [references/database-schema#posts]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 1392
      distinctCount: 21979
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: -1
      maxValue: 55746
    claim:
    - '@id': tables/posts#col-owneruserid-description
      '@type': Claim
      statement: the id of the owner user
      about: tables/posts#col-owneruserid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-owneruserid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posts#col-lasactivitydate
    '@type': Column
    name: lasactivitydate
    belongsToTable: tables/posts
    sqlType: timestamp with time zone
    position: 9
    required: false
    declaredNotNull: false
    datatype: xsd:dateTime
    label: posts.lasactivitydate
    evidence: [references/database-schema#posts]
    semanticRole: time
    altLabel: Last Activity Date
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 0
      distinctCount: 72647
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '2009-02-02 06:24:31+00:00'
      maxValue: '2014-09-13 18:54:13+00:00'
    claim:
    - '@id': tables/posts#col-lasactivitydate-description
      '@type': Claim
      statement: the last activity date
      about: tables/posts#col-lasactivitydate
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-lasactivitydate]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posts#col-title
    '@type': Column
    name: title
    belongsToTable: tables/posts
    sqlType: text
    position: 10
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: posts.title
    evidence: [references/database-schema#posts]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 49054
      distinctCount: 42877
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '$2^{5-2}$ Design : Alias Structure'
      maxValue: Сonfidence interval of histogram probability density function estimator
      foldedDistinctCount: 42869
    claim:
    - '@id': tables/posts#col-title-description
      '@type': Claim
      statement: the title of the post
      about: tables/posts#col-title
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-title]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posts#col-tags
    '@type': Column
    name: tags
    belongsToTable: tables/posts
    sqlType: text
    position: 11
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: posts.tags
    evidence: [references/database-schema#posts]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 49054
      distinctCount: 28528
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: <absolute-risk>
      maxValue: <z-test>
      frequentValue:
      - {'@type': ValueCount, storedValue: <regression>, valueRowCount: 422}
      - {'@type': ValueCount, storedValue: <r>, valueRowCount: 301}
      - {'@type': ValueCount, storedValue: <probability>, valueRowCount: 251}
      frequentValuesComplete: false
    claim:
    - '@id': tables/posts#col-tags-description
      '@type': Claim
      statement: the tag of the post
      about: tables/posts#col-tags
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-tags]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posts#col-answercount
    '@type': Column
    name: answercount
    belongsToTable: tables/posts
    sqlType: bigint
    position: 12
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: posts.answercount
    evidence: [references/database-schema#posts]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 49054
      distinctCount: 31
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 136
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 17869}
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 13911}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 7280}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 2351}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 818}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 295}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 148}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 76}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 63}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 18}
      frequentValuesComplete: false
    claim:
    - '@id': tables/posts#col-answercount-description
      '@type': Claim
      statement: the total number of answers of the post
      about: tables/posts#col-answercount
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-answercount]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/posts#col-answercount-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. AnswerCount is a count of answers per post, so summing over posts gives the total number of answers.'
      about: tables/posts#col-answercount
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#posts, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/posts#col-commentcount
    '@type': Column
    name: commentcount
    belongsToTable: tables/posts
    sqlType: bigint
    position: 13
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: posts.commentcount
    evidence: [references/database-schema#posts]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 0
      distinctCount: 39
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 45
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 38553}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 15091}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 12741}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 7965}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 5645}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 3699}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 2636}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 1723}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 1210}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 844}
      frequentValuesComplete: false
    claim:
    - '@id': tables/posts#col-commentcount-description
      '@type': Claim
      statement: the total number of comments of the post
      about: tables/posts#col-commentcount
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-commentcount]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/posts#col-commentcount-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. CommentCount is a count of comments per post, so summing over posts gives the total number of comments.'
      about: tables/posts#col-commentcount
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#posts, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/posts#col-favoritecount
    '@type': Column
    name: favoritecount
    belongsToTable: tables/posts
    sqlType: bigint
    position: 14
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: posts.favoritecount
    evidence: [references/database-schema#posts]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 78723
      distinctCount: 77
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 233
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 6909}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 2489}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 995}
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 885}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 571}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 338}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 215}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 169}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 108}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 84}
      frequentValuesComplete: false
    claim:
    - '@id': tables/posts#col-favoritecount-description
      '@type': Claim
      statement: the total number of favorites of the post
      about: tables/posts#col-favoritecount
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-favoritecount]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/posts#col-favoritecount-scale
      '@type': Claim
      statement: 'Scale: more favorite count refers to more valuable posts.'
      about: tables/posts#col-favoritecount
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-favoritecount]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: more favorite count refers to more valuable posts.
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/posts#col-favoritecount-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. FavoriteCount is a count of favorites per post, so summing over posts gives the total number of favorites.'
      about: tables/posts#col-favoritecount
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#posts, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/posts#col-lasteditoruserid
    '@type': Column
    name: lasteditoruserid
    belongsToTable: tables/posts
    sqlType: bigint
    position: 15
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: posts.lasteditoruserid
    evidence: [references/database-schema#posts]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 47361
      distinctCount: 6578
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: -1
      maxValue: 55733
    claim:
    - '@id': tables/posts#col-lasteditoruserid-description
      '@type': Claim
      statement: the id of the last editor
      about: tables/posts#col-lasteditoruserid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-lasteditoruserid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posts#col-lasteditdate
    '@type': Column
    name: lasteditdate
    belongsToTable: tables/posts
    sqlType: timestamp with time zone
    position: 16
    required: false
    declaredNotNull: false
    datatype: xsd:dateTime
    label: posts.lasteditdate
    evidence: [references/database-schema#posts]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 46934
      distinctCount: 44925
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '2010-07-19 11:21:15+00:00'
      maxValue: '2014-09-13 18:54:13+00:00'
    claim:
    - '@id': tables/posts#col-lasteditdate-description
      '@type': Claim
      statement: the last edit date
      about: tables/posts#col-lasteditdate
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-lasteditdate]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posts#col-communityowneddate
    '@type': Column
    name: communityowneddate
    belongsToTable: tables/posts
    sqlType: timestamp with time zone
    position: 17
    required: false
    declaredNotNull: false
    datatype: xsd:dateTime
    label: posts.communityowneddate
    evidence: [references/database-schema#posts]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 89499
      distinctCount: 1938
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '2010-07-19 11:13:28+00:00'
      maxValue: '2014-09-11 06:06:19+00:00'
    claim:
    - '@id': tables/posts#col-communityowneddate-description
      '@type': Claim
      statement: the community owned date
      about: tables/posts#col-communityowneddate
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-communityowneddate]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posts#col-parentid
    '@type': Column
    name: parentid
    belongsToTable: tables/posts
    sqlType: bigint
    position: 18
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: posts.parentid
    evidence: [references/database-schema#posts]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 44211
      distinctCount: 29006
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 115375
    claim:
    - '@id': tables/posts#col-parentid-description
      '@type': Claim
      statement: the id of the parent post
      about: tables/posts#col-parentid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-parentid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/posts#col-parentid-missing-values
      '@type': Claim
      statement: 'Missing values (null): the post is the root post. Stored: 44211 SQL NULL, 0 empty strings.'
      about: tables/posts#col-parentid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-parentid]
      lifecycle: accepted
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: passed
      quote: If the parent id is null, the post is the root post.
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posts#col-closeddate
    '@type': Column
    name: closeddate
    belongsToTable: tables/posts
    sqlType: timestamp with time zone
    position: 19
    required: false
    declaredNotNull: false
    datatype: xsd:dateTime
    label: posts.closeddate
    evidence: [references/database-schema#posts]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 90356
      distinctCount: 1610
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '2010-07-19 12:19:46+00:00'
      maxValue: '2014-09-13 11:29:33+00:00'
    claim:
    - '@id': tables/posts#col-closeddate-description
      '@type': Claim
      statement: the closed date of the post
      about: tables/posts#col-closeddate
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-closeddate]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The passage''s value description says ''if ClosedDate is null or empty, it means this post is not well-finished; if CloseDate is not null or empty, it means this post has well-finished'', but the record''s text only states ''the closed date of the post'' and omits the documented interpretation. The record does not faithfully reproduce the passage''s value description.'}
    - '@id': tables/posts#col-closeddate-missing-values
      '@type': Claim
      statement: 'Missing values (null or empty string): this post is not well-finished. Stored: 90356 SQL NULL, 0 empty strings.'
      about: tables/posts#col-closeddate
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-closeddate]
      lifecycle: accepted
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: passed
      quote: if ClosedDate is null or empty, it means this post is not well-finished
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posts#col-ownerdisplayname
    '@type': Column
    name: ownerdisplayname
    belongsToTable: tables/posts
    sqlType: text
    position: 20
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: posts.ownerdisplayname
    evidence: [references/database-schema#posts]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 89457
      distinctCount: 1613
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1800 INFORMATION
      maxValue: zyx
      frequentValue:
      - {'@type': ValueCount, storedValue: user28, valueRowCount: 178}
      - {'@type': ValueCount, storedValue: user25658, valueRowCount: 82}
      - {'@type': ValueCount, storedValue: user5644, valueRowCount: 52}
      frequentValuesComplete: false
      foldedDistinctCount: 1603
    claim:
    - '@id': tables/posts#col-ownerdisplayname-description
      '@type': Claim
      statement: the display name of the post owner
      about: tables/posts#col-ownerdisplayname
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-ownerdisplayname]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posts#col-lasteditordisplayname
    '@type': Column
    name: lasteditordisplayname
    belongsToTable: tables/posts
    sqlType: text
    position: 21
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: posts.lasteditordisplayname
    evidence: [references/database-schema#posts]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 91501
      distinctCount: 59
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: asd123
      maxValue: Vincent
      frequentValue:
      - {'@type': ValueCount, storedValue: user10525, valueRowCount: 166}
      - {'@type': ValueCount, storedValue: user28, valueRowCount: 70}
      - {'@type': ValueCount, storedValue: user5644, valueRowCount: 63}
      - {'@type': ValueCount, storedValue: user25658, valueRowCount: 54}
      - {'@type': ValueCount, storedValue: user7997, valueRowCount: 13}
      - {'@type': ValueCount, storedValue: user13253, valueRowCount: 12}
      - {'@type': ValueCount, storedValue: user35349, valueRowCount: 11}
      - {'@type': ValueCount, storedValue: user9410, valueRowCount: 9}
      - {'@type': ValueCount, storedValue: user14281, valueRowCount: 6}
      - {'@type': ValueCount, storedValue: user14071, valueRowCount: 4}
      frequentValuesComplete: false
    claim:
    - '@id': tables/posts#col-lasteditordisplayname-description
      '@type': Claim
      statement: the display name of the last editor
      about: tables/posts#col-lasteditordisplayname
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-lasteditordisplayname]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [id]
foreignKey: [mappings/posts-lasteditoruserid-to-users, mappings/posts-owneruserid-to-users]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 91966
claim:
- '@id': tables/posts#row-meaning
  '@type': Claim
  statement: Each row represents a single post in the codebase community, which can be a question, an answer, or another post type.
  about: tables/posts
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#posts, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/posts#table-description
  '@type': Claim
  statement: The posts table stores all posts made in the community, including questions and answers. Each post has an identifier, a type, content, authorship, timestamps, and various counts such as score, views, answers, comments, and favorites. Posts can be linked to parent posts (for answers) and to users as owners or editors.
  about: tables/posts
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#posts, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/posts#gap-2
  '@type': KnowledgeGap
  label: Meaning of PostTypeId codes
  description: What does each integer value of `posts.posttypeid` mean?
  scope: scopes/snapshot-v1
  about: [tables/posts#col-posttypeid]
- '@id': tables/posts#gap-5
  '@type': KnowledgeGap
  label: Which date is the business date in posts
  description: Which of `posts.creaiondate`, `posts.lasactivitydate`, `posts.lasteditdate`, `posts.communityowneddate`, and `posts.closeddate` is the relevant date for a typical query about a post's lifecycle?
  scope: scopes/snapshot-v1
  about: [tables/posts#col-creaiondate, tables/posts#col-lasactivitydate, tables/posts#col-lasteditdate, tables/posts#col-communityowneddate, tables/posts#col-closeddate]
---

# Table `posts`

- **row meaning** (candidate, hypothesized, model-proposal): Each row represents a single post in the codebase community, which can be a question, an answer, or another post type.
- **table description** (candidate, hypothesized, model-proposal): The posts table stores all posts made in the community, including questions and answers. Each post has an identifier, a type, content, authorship, timestamps, and various counts such as score, views, answers, comments, and favorites. Posts can be linked to parent posts (for answers) and to users as owners or editors.

Each row is one [post](../concepts/post.md) (candidate): A post in the codebase community, identified by posts.Id, referenced by comments, postHistory, postLinks, tags, and votes. Named by `title`.

Rows: 91966.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | bigint | PK | 0 | 91966 | 1 | 115378 |  | the post id (accepted, documented, verbatim) |
| `posttypeid` | bigint |  | 0 | 7 | 1 | 7 | all 7 values: `2` (47755), `1` (42912), `5` (640), `4` (639), `6` (9), `3` (6), `7` (5) | the id of the post type (accepted, documented, verbatim) |
| `acceptedanswerid` | bigint |  | 77269 | 14697 | 5 | 115345 |  | the accepted answer id of the post (accepted, documented, verbatim) |
| `creaiondate` | timestamp with time zone |  | 0 | 91255 | 2009-02-02 06:21:12+00:00 | 2014-09-13 18:09:23+00:00 |  | the creation date of the post (accepted, documented, verbatim) |
| `score` | bigint |  | 0 | 130 | -19 | 192 | 10 most frequent of 130 values, 94% of the non-NULL rows: `1` (23215), `0` (20194), `2` (15477), `3` (10067), `4` (6320), `5` (4208), `6` (2893), `7` (1975), `8` (1331), `9` (973) | the score of the post (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Score is a per-post numeric score that can be summed across posts to get a total score. (candidate, hypothesized, model-proposal, data check not-possible) <br> measurement of concept [score](../concepts/score.md): score of the post (candidate) |
| `viewcount` | bigint |  | 49054 | 3714 | 1 | 175495 |  | the view count of the post (accepted, documented, verbatim) <br> Scale: Higher view count means the post has higher popularity (candidate, documented, model-extraction, data check not-possible) Quote: “Higher view count means the post has higher popularity” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. ViewCount is a count of views per post, so summing over posts gives the total number of views. (candidate, hypothesized, model-proposal, data check not-possible) |
| `body` | text |  | 220 | 91732 | A bar plot or bar chart, is a graph of t… | Xorshift is a class of simple, extremely… |  | the body of the post (accepted, documented, verbatim) |
| `owneruserid` | bigint | FK | 1392 | 21979 | -1 | 55746 |  | the id of the owner user (accepted, documented, verbatim) <br> refers to concept [user](../concepts/user.md): user who owns the post (candidate); a user is named by `users.displayname` |
| `lasactivitydate` | timestamp with time zone |  | 0 | 72647 | 2009-02-02 06:24:31+00:00 | 2014-09-13 18:54:13+00:00 |  | the last activity date (accepted, documented, verbatim) |
| `title` | text |  | 49054 | 42877 | $2^{5-2}$ Design : Alias Structure | Сonfidence interval of histogram probabi… |  | the title of the post (accepted, documented, verbatim) <br> names concept [post](../concepts/post.md): title of the post (candidate) |
| `tags` | text |  | 49054 | 28528 | <absolute-risk> | <z-test> | 3 most frequent of 28528 values, 2% of the non-NULL rows: `<regression>` (422), `<r>` (301), `<probability>` (251) | the tag of the post (accepted, documented, verbatim) |
| `answercount` | bigint |  | 49054 | 31 | 0 | 136 | 10 most frequent of 31 values, 99% of the non-NULL rows: `1` (17869), `0` (13911), `2` (7280), `3` (2351), `4` (818), `5` (295), `6` (148), `7` (76), `8` (63), `10` (18) | the total number of answers of the post (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. AnswerCount is a count of answers per post, so summing over posts gives the total number of answers. (candidate, hypothesized, model-proposal, data check not-possible) |
| `commentcount` | bigint |  | 0 | 39 | 0 | 45 | 10 most frequent of 39 values, 97% of the non-NULL rows: `0` (38553), `1` (15091), `2` (12741), `3` (7965), `4` (5645), `5` (3699), `6` (2636), `7` (1723), `8` (1210), `9` (844) | the total number of comments of the post (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. CommentCount is a count of comments per post, so summing over posts gives the total number of comments. (candidate, hypothesized, model-proposal, data check not-possible) |
| `favoritecount` | bigint |  | 78723 | 77 | 0 | 233 | 10 most frequent of 77 values, 96% of the non-NULL rows: `1` (6909), `2` (2489), `3` (995), `0` (885), `4` (571), `5` (338), `6` (215), `7` (169), `8` (108), `9` (84) | the total number of favorites of the post (accepted, documented, verbatim) <br> Scale: more favorite count refers to more valuable posts. (candidate, documented, model-extraction, data check not-possible) Quote: “more favorite count refers to more valuable posts.” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. FavoriteCount is a count of favorites per post, so summing over posts gives the total number of favorites. (candidate, hypothesized, model-proposal, data check not-possible) |
| `lasteditoruserid` | bigint | FK | 47361 | 6578 | -1 | 55733 |  | the id of the last editor (accepted, documented, verbatim) <br> refers to concept [user](../concepts/user.md): user who last edited the post (candidate); a user is named by `users.displayname` |
| `lasteditdate` | timestamp with time zone |  | 46934 | 44925 | 2010-07-19 11:21:15+00:00 | 2014-09-13 18:54:13+00:00 |  | the last edit date (accepted, documented, verbatim) |
| `communityowneddate` | timestamp with time zone |  | 89499 | 1938 | 2010-07-19 11:13:28+00:00 | 2014-09-11 06:06:19+00:00 |  | the community owned date (accepted, documented, verbatim) |
| `parentid` | bigint | ref | 44211 | 29006 | 1 | 115375 |  | the id of the parent post (accepted, documented, verbatim) <br> missing-values: Missing values (null): the post is the root post. Stored: 44211 SQL NULL, 0 empty strings. (accepted, documented, model-extraction, data check passed) Quote: “If the parent id is null, the post is the root post.” |
| `closeddate` | timestamp with time zone |  | 90356 | 1610 | 2010-07-19 12:19:46+00:00 | 2014-09-13 11:29:33+00:00 |  | the closed date of the post (accepted, documented, verbatim) Note: Critic: The passage's value description says 'if ClosedDate is null or empty, it means this post is not well-finished; if CloseDate is not null or empty, it means this post has well-finished', but the record's text only states 'the closed date of the post' and omits the documented interpretation. The record does not faithfully reproduce the passage's value description. <br> missing-values: Missing values (null or empty string): this post is not well-finished. Stored: 90356 SQL NULL, 0 empty strings. (accepted, documented, model-extraction, data check passed) Quote: “if ClosedDate is null or empty, it means this post is not well-finished” |
| `ownerdisplayname` | text |  | 89457 | 1613 | 1800 INFORMATION | zyx | 3 most frequent of 1613 values, 12% of the non-NULL rows: `user28` (178), `user25658` (82), `user5644` (52) | the display name of the post owner (accepted, documented, verbatim) |
| `lasteditordisplayname` | text |  | 91501 | 59 | asd123 | Vincent | 10 most frequent of 59 values, 87% of the non-NULL rows: `user10525` (166), `user28` (70), `user5644` (63), `user25658` (54), `user7997` (13), `user13253` (12), `user35349` (11), `user9410` (9), `user14281` (6), `user14071` (4) | the display name of the last editor (accepted, documented, verbatim) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Documented alternative names: `creaiondate`: Creation Date; `lasactivitydate`: Last Activity Date

Values that differ only in case or surrounding spaces: `title` has 42877 distinct values, 42869 when case and surrounding spaces are ignored; `ownerdisplayname` has 1613 distinct values, 1603 when case and surrounding spaces are ignored. SQL compares the stored strings, so a filter or GROUP BY treats them as different values; that they mean the same is not documented.

## Relationships

- [comments.postid → posts.id](../mappings/comments-postid-to-posts.md) (accepted, original-schema): *commented post* (inverse *comments*), the `posts` row is the post on which the comment was made ([post](../concepts/post.md))
- [posthistory.postid → posts.id](../mappings/posthistory-postid-to-posts.md) (accepted, original-schema): *history subject* (inverse *history entries*), the `posts` row is the post whose history event is recorded ([post](../concepts/post.md))
- [postlinks.postid → posts.id](../mappings/postlinks-postid-to-posts.md) (accepted, original-schema): *source post* (inverse *outgoing links*), the `posts` row is the post from which the link originates ([post](../concepts/post.md))
- [postlinks.relatedpostid → posts.id](../mappings/postlinks-relatedpostid-to-posts.md) (accepted, original-schema): *related post* (inverse *incoming links*), the `posts` row is the post to which the link points ([post](../concepts/post.md))
- [posts.lasteditoruserid → users.id](../mappings/posts-lasteditoruserid-to-users.md) (accepted, declared): *last editor* (inverse *last edited posts*), the `users` row is the user who last edited the post ([user](../concepts/user.md))
- [posts.owneruserid → users.id](../mappings/posts-owneruserid-to-users.md) (accepted, declared): *post owner* (inverse *owned posts*), the `users` row is the user who owns the post ([user](../concepts/user.md))
- [posts.parentid → posts.id](../mappings/posts-parentid-to-posts.md) (accepted, original-schema)
- [tags.excerptpostid → posts.id](../mappings/tags-excerptpostid-to-posts.md) (accepted, original-schema): *excerpt post* (inverse *tag excerpt for*), the `posts` row is the post that serves as the tag's excerpt ([post](../concepts/post.md))
- [tags.wikipostid → posts.id](../mappings/tags-wikipostid-to-posts.md) (candidate, data-proposal): *wiki post* (inverse *tag wiki for*), the `posts` row is the post that serves as the tag's wiki ([post](../concepts/post.md))
- [votes.postid → posts.id](../mappings/votes-postid-to-posts.md) (accepted, declared): *voted post* (inverse *votes*), the `posts` row is the post that received the vote ([post](../concepts/post.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`comments`](../tables/comments.md) to [`users`](../tables/users.md); `comments` rows per `posts` row that has any (`comments.postid`: 3.3 on average).
- through [`posthistory`](../tables/posthistory.md) to [`users`](../tables/users.md); `posthistory` rows per `posts` row that has any (`posthistory.postid`: 3.3 on average).
- through [`votes`](../tables/votes.md) to [`users`](../tables/users.md); `votes` rows per `posts` row that has any (`votes.postid`: 4.5 on average).

## Open questions

Raised by the builder model; the documentation does not answer them.

- What does each integer value of `posts.posttypeid` mean? Affects: posts.posttypeid.
- Which of `posts.creaiondate`, `posts.lasactivitydate`, `posts.lasteditdate`, `posts.communityowneddate`, and `posts.closeddate` is the relevant date for a typical query about a post's lifecycle? Affects: posts.creaiondate, posts.lasactivitydate, posts.lasteditdate, posts.communityowneddate, posts.closeddate.
