---
type: reference
title: Database description files
description: The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/codebase-community/
'@id': references/database-description
'@type': Reference
isPartOf: ./
page: references/database-description.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: benchmark-database-description
lifecycle: accepted
passage:
- '@id': references/database-description#badges-id
  '@type': Passage
  locator: database_description/badges.csv#row=2
  text: 'column: Id

    description: the badge id

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: a1a7fc9783f11107c6b80adc54d0404a31d7bc162a1f5ae5e246e4852dc41a09
  passageSha256: dab324a0088b4e52f095765388843f184e52e7f0eca6582273adc2d5fa05098c
  label: 'Database description files: badges-id'
- '@id': references/database-description#badges-userid
  '@type': Passage
  locator: database_description/badges.csv#row=3
  text: 'column: UserId

    expanded name: User Id

    description: the unique id of the user

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: a1a7fc9783f11107c6b80adc54d0404a31d7bc162a1f5ae5e246e4852dc41a09
  passageSha256: 2f52bd96fe895fcc48f96bd755bd13aa1bef589331d2739c967e0e4a0027b4c0
  label: 'Database description files: badges-userid'
- '@id': references/database-description#badges-name
  '@type': Passage
  locator: database_description/badges.csv#row=4
  text: 'column: Name

    description: the badge name the user obtained

    data format: text'
  textKind: csv-row-fields
  sourceVersion: a1a7fc9783f11107c6b80adc54d0404a31d7bc162a1f5ae5e246e4852dc41a09
  passageSha256: c8a24bab0d477c0e10b143566bb3bef3f0430ac2630ce37156d0d9a86bff1d96
  label: 'Database description files: badges-name'
- '@id': references/database-description#badges-date
  '@type': Passage
  locator: database_description/badges.csv#row=5
  text: 'column: Date

    description: the date that the user obtained the badge

    data format: datetime'
  textKind: csv-row-fields
  sourceVersion: a1a7fc9783f11107c6b80adc54d0404a31d7bc162a1f5ae5e246e4852dc41a09
  passageSha256: 257eaba5d2a54d29236301c40c1cf6c4680adcc6b1567d1d47b2258093ec9615
  label: 'Database description files: badges-date'
- '@id': references/database-description#comments-id
  '@type': Passage
  locator: database_description/comments.csv#row=2
  text: 'column: Id

    description: the comment Id

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: bd8de09b3eab2b4a1f69d9298460b0f39d919504d5dfb34d00de302b77e520eb
  passageSha256: 5542b27c926320640d6b1231dc2f3ac782a7deb5c9a6be421349ed9f0655ec76
  label: 'Database description files: comments-id'
- '@id': references/database-description#comments-postid
  '@type': Passage
  locator: database_description/comments.csv#row=3
  text: 'column: PostId

    expanded name: Post Id

    description: the unique id of the post

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: bd8de09b3eab2b4a1f69d9298460b0f39d919504d5dfb34d00de302b77e520eb
  passageSha256: 1c11e310e159f729470e9ec2b86b4ba4b6f3a116348d2378ff5afd627d6f3bd1
  label: 'Database description files: comments-postid'
- '@id': references/database-description#comments-score
  '@type': Passage
  locator: database_description/comments.csv#row=4
  text: 'column: Score

    description: rating score

    data format: integer

    value description: commonsense evidence:

    The score is from 0 to 100. The score more than 60 refers that the comment is a positive comment. The score less than 60 refers that the comment is a negative comment.'
  textKind: csv-row-fields
  sourceVersion: bd8de09b3eab2b4a1f69d9298460b0f39d919504d5dfb34d00de302b77e520eb
  passageSha256: c51ccbf52f895668249463e43af2be34e1f490ac142888f6437e3703a1f6eea8
  label: 'Database description files: comments-score'
- '@id': references/database-description#comments-text
  '@type': Passage
  locator: database_description/comments.csv#row=5
  text: 'column: Text

    description: the detailed content of the comment

    data format: text'
  textKind: csv-row-fields
  sourceVersion: bd8de09b3eab2b4a1f69d9298460b0f39d919504d5dfb34d00de302b77e520eb
  passageSha256: edbf0087d036bdb049390f189057980ccecc9c2996e15e9b0ec123f4fb74865a
  label: 'Database description files: comments-text'
- '@id': references/database-description#comments-creationdate
  '@type': Passage
  locator: database_description/comments.csv#row=6
  text: 'column: CreationDate

    expanded name: Creation Date

    description: the creation date of the comment

    data format: datetime'
  textKind: csv-row-fields
  sourceVersion: bd8de09b3eab2b4a1f69d9298460b0f39d919504d5dfb34d00de302b77e520eb
  passageSha256: 553d7af6123d4b1d9f69f7b5657051880461fcd7c68baf94b3de30392e86ad60
  label: 'Database description files: comments-creationdate'
- '@id': references/database-description#comments-userid
  '@type': Passage
  locator: database_description/comments.csv#row=7
  text: 'column: UserId

    expanded name: User Id

    description: the id of the user who post the comment

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: bd8de09b3eab2b4a1f69d9298460b0f39d919504d5dfb34d00de302b77e520eb
  passageSha256: 953af49f915c108728f13728cc43580057437326345d7d3284cc7c1085c3c201
  label: 'Database description files: comments-userid'
- '@id': references/database-description#comments-userdisplayname
  '@type': Passage
  locator: database_description/comments.csv#row=8
  text: 'column: UserDisplayName

    expanded name: User Display Name

    description: user''s display name

    data format: text'
  textKind: csv-row-fields
  sourceVersion: bd8de09b3eab2b4a1f69d9298460b0f39d919504d5dfb34d00de302b77e520eb
  passageSha256: 4b353fe2f002cbc14e45f7f97fcf4243d0b9a69f210c82eb3297d36e73ac88f0
  label: 'Database description files: comments-userdisplayname'
- '@id': references/database-description#posthistory-id
  '@type': Passage
  locator: database_description/postHistory.csv#row=2
  text: 'column: Id

    description: the post history id

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 053779c106b3bc61da71744e918b321a2436180e5c57ad2a706e9c29fef11e94
  passageSha256: 5ec2c006299bef49a8628f06e56c66c111c5b58393f4676e80baaf17dd6fe17f
  label: 'Database description files: posthistory-id'
- '@id': references/database-description#posthistory-posthistorytypeid
  '@type': Passage
  locator: database_description/postHistory.csv#row=3
  text: 'column: PostHistoryTypeId

    expanded name: Post History Type Id

    description: the id of the post history type

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 053779c106b3bc61da71744e918b321a2436180e5c57ad2a706e9c29fef11e94
  passageSha256: ee97dbd912b7de4b62d4b34735c1a69a5544102648022935fb4b6206479cf26e
  label: 'Database description files: posthistory-posthistorytypeid'
- '@id': references/database-description#posthistory-postid
  '@type': Passage
  locator: database_description/postHistory.csv#row=4
  text: 'column: PostId

    expanded name: Post Id

    description: the unique id of the post

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 053779c106b3bc61da71744e918b321a2436180e5c57ad2a706e9c29fef11e94
  passageSha256: 1c11e310e159f729470e9ec2b86b4ba4b6f3a116348d2378ff5afd627d6f3bd1
  label: 'Database description files: posthistory-postid'
- '@id': references/database-description#posthistory-revisionguid
  '@type': Passage
  locator: database_description/postHistory.csv#row=5
  text: 'column: RevisionGUID

    expanded name: Revision GUID

    description: the revision globally unique id of the post

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 053779c106b3bc61da71744e918b321a2436180e5c57ad2a706e9c29fef11e94
  passageSha256: 07ea9d9ac1730824059f7d8c1533a9d6745780220c908f7e541350bd87d3894d
  label: 'Database description files: posthistory-revisionguid'
- '@id': references/database-description#posthistory-creationdate
  '@type': Passage
  locator: database_description/postHistory.csv#row=6
  text: 'column: CreationDate

    expanded name: Creation Date

    description: the creation date of the post

    data format: datetime'
  textKind: csv-row-fields
  sourceVersion: 053779c106b3bc61da71744e918b321a2436180e5c57ad2a706e9c29fef11e94
  passageSha256: 1660f80868cc93b3159fbf5fa4f56247926742575cfa3899f1ed419097cf363e
  label: 'Database description files: posthistory-creationdate'
- '@id': references/database-description#posthistory-userid
  '@type': Passage
  locator: database_description/postHistory.csv#row=7
  text: 'column: UserId

    expanded name: User Id

    description: the user who post the post

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 053779c106b3bc61da71744e918b321a2436180e5c57ad2a706e9c29fef11e94
  passageSha256: 5e376d8401d9af4d62a756b1bbde64437dfcd7e013219323e36f72e80c9f56a6
  label: 'Database description files: posthistory-userid'
- '@id': references/database-description#posthistory-text
  '@type': Passage
  locator: database_description/postHistory.csv#row=8
  text: 'column: Text

    description: the detailed content of the post

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 053779c106b3bc61da71744e918b321a2436180e5c57ad2a706e9c29fef11e94
  passageSha256: c07df090f26f7f34fb6775cd7d4442cc9e6a7e0c570550791d7c8bfa8ce63194
  label: 'Database description files: posthistory-text'
- '@id': references/database-description#posthistory-comment
  '@type': Passage
  locator: database_description/postHistory.csv#row=9
  text: 'column: Comment

    description: comments of the post

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 053779c106b3bc61da71744e918b321a2436180e5c57ad2a706e9c29fef11e94
  passageSha256: 9221eb2cf2545b274b08238456f024fb1f4ec00d17e1beae94a5549b984e98ec
  label: 'Database description files: posthistory-comment'
- '@id': references/database-description#posthistory-userdisplayname
  '@type': Passage
  locator: database_description/postHistory.csv#row=10
  text: 'column: UserDisplayName

    expanded name: User Display Name

    description: user''s display name

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 053779c106b3bc61da71744e918b321a2436180e5c57ad2a706e9c29fef11e94
  passageSha256: 4b353fe2f002cbc14e45f7f97fcf4243d0b9a69f210c82eb3297d36e73ac88f0
  label: 'Database description files: posthistory-userdisplayname'
- '@id': references/database-description#postlinks-id
  '@type': Passage
  locator: database_description/postLinks.csv#row=2
  text: 'column: Id

    description: the post link id

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 789fefbd5b9b8db2653f8079c78325d6e3fd23a2ceff69ed7ee8959674ff014c
  passageSha256: b1f34999fed6a9316ee0a38877059ffbc4e333839627b86bc9b466f508251630
  label: 'Database description files: postlinks-id'
- '@id': references/database-description#postlinks-creationdate
  '@type': Passage
  locator: database_description/postLinks.csv#row=3
  text: 'column: CreationDate

    expanded name: Creation Date

    description: the creation date of the post link

    data format: datetime'
  textKind: csv-row-fields
  sourceVersion: 789fefbd5b9b8db2653f8079c78325d6e3fd23a2ceff69ed7ee8959674ff014c
  passageSha256: 4a33ca79ed85498890ffd614b311d4b6da4c84c8e5f5b8977fe989ac34c5bad6
  label: 'Database description files: postlinks-creationdate'
- '@id': references/database-description#postlinks-postid
  '@type': Passage
  locator: database_description/postLinks.csv#row=4
  text: 'column: PostId

    expanded name: Post Id

    description: the post id

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 789fefbd5b9b8db2653f8079c78325d6e3fd23a2ceff69ed7ee8959674ff014c
  passageSha256: 4162a8ec02926c46b83ff5c64badf92bcd56cb8f8e99c422fbcb770747d4e038
  label: 'Database description files: postlinks-postid'
- '@id': references/database-description#postlinks-relatedpostid
  '@type': Passage
  locator: database_description/postLinks.csv#row=5
  text: 'column: RelatedPostId

    expanded name: Related Post Id

    description: the id of the related post

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 789fefbd5b9b8db2653f8079c78325d6e3fd23a2ceff69ed7ee8959674ff014c
  passageSha256: 0abb45cb01e196006ae5d3863d2a16a40e08fc40390476df65ff0958d1d23dc5
  label: 'Database description files: postlinks-relatedpostid'
- '@id': references/database-description#postlinks-linktypeid
  '@type': Passage
  locator: database_description/postLinks.csv#row=6
  text: 'column: LinkTypeId

    expanded name: Link Type Id

    description: the id of the link type

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 789fefbd5b9b8db2653f8079c78325d6e3fd23a2ceff69ed7ee8959674ff014c
  passageSha256: 2a99d26b94627db69494dae9b13799bb436cae8acf9640274c7ed5bbd3c0957c
  label: 'Database description files: postlinks-linktypeid'
- '@id': references/database-description#posts-id
  '@type': Passage
  locator: database_description/posts.csv#row=2
  text: 'column: Id

    description: the post id

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 33e6883bbadc4fe77b5f4f593f7f23d74c2bc2bc45c8f2086c328beeefeb28e2
  passageSha256: 241637202153fab2fdb783f5940b48c69f609b5159ca4b194bccad3bbc504167
  label: 'Database description files: posts-id'
- '@id': references/database-description#posts-posttypeid
  '@type': Passage
  locator: database_description/posts.csv#row=3
  text: 'column: PostTypeId

    expanded name: Post Type Id

    description: the id of the post type

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 33e6883bbadc4fe77b5f4f593f7f23d74c2bc2bc45c8f2086c328beeefeb28e2
  passageSha256: 7e2403938fd951cf02bdede9884b820acad7263b0f004a6a77d818d881c35ad8
  label: 'Database description files: posts-posttypeid'
- '@id': references/database-description#posts-acceptedanswerid
  '@type': Passage
  locator: database_description/posts.csv#row=4
  text: 'column: AcceptedAnswerId

    expanded name: Accepted Answer Id

    description: the accepted answer id of the post

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 33e6883bbadc4fe77b5f4f593f7f23d74c2bc2bc45c8f2086c328beeefeb28e2
  passageSha256: 4da8af3e02fef91b80a27b05b5feea0a10c515e96bae624d0c9578d47504dc34
  label: 'Database description files: posts-acceptedanswerid'
- '@id': references/database-description#posts-creaiondate
  '@type': Passage
  locator: database_description/posts.csv#row=5
  text: 'column: CreaionDate

    expanded name: Creation Date

    description: the creation date of the post

    data format: datetime'
  textKind: csv-row-fields
  sourceVersion: 33e6883bbadc4fe77b5f4f593f7f23d74c2bc2bc45c8f2086c328beeefeb28e2
  passageSha256: 017c20ba5b6a4d74126023733a68066dc508eb029e5bce196b3914177da7de0b
  label: 'Database description files: posts-creaiondate'
- '@id': references/database-description#posts-score
  '@type': Passage
  locator: database_description/posts.csv#row=6
  text: 'column: Score

    description: the score of the post

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 33e6883bbadc4fe77b5f4f593f7f23d74c2bc2bc45c8f2086c328beeefeb28e2
  passageSha256: e7ecfc4954e271afb65d5d90d2b32e6e27ffee5be6806465d9d4b07898a41620
  label: 'Database description files: posts-score'
- '@id': references/database-description#posts-viewcount
  '@type': Passage
  locator: database_description/posts.csv#row=7
  text: 'column: ViewCount

    expanded name: View Count

    description: the view count of the post

    data format: integer

    value description: commonsense evidence:

    Higher view count means the post has higher popularity'
  textKind: csv-row-fields
  sourceVersion: 33e6883bbadc4fe77b5f4f593f7f23d74c2bc2bc45c8f2086c328beeefeb28e2
  passageSha256: 2f651599105bbbddb5d12399f0df044a39737e8c98ec3ca382706ab5344607d4
  label: 'Database description files: posts-viewcount'
- '@id': references/database-description#posts-body
  '@type': Passage
  locator: database_description/posts.csv#row=8
  text: 'column: Body

    description: the body of the post

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 33e6883bbadc4fe77b5f4f593f7f23d74c2bc2bc45c8f2086c328beeefeb28e2
  passageSha256: 0660461013547d2cee26f49ad0095113f2e76e7141ef301cb316b9700897c299
  label: 'Database description files: posts-body'
- '@id': references/database-description#posts-owneruserid
  '@type': Passage
  locator: database_description/posts.csv#row=9
  text: 'column: OwnerUserId

    expanded name: Owner User Id

    description: the id of the owner user

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 33e6883bbadc4fe77b5f4f593f7f23d74c2bc2bc45c8f2086c328beeefeb28e2
  passageSha256: 2c2790f00d3de38958292c411d9b4997ad8bac25b9d8477863c86f8acbb24bb7
  label: 'Database description files: posts-owneruserid'
- '@id': references/database-description#posts-lasactivitydate
  '@type': Passage
  locator: database_description/posts.csv#row=10
  text: 'column: LasActivityDate

    expanded name: Last Activity Date

    description: the last activity date

    data format: datetime'
  textKind: csv-row-fields
  sourceVersion: 33e6883bbadc4fe77b5f4f593f7f23d74c2bc2bc45c8f2086c328beeefeb28e2
  passageSha256: d229ab4537c28407d0f15b0db4fd83aaabe542de12b1598c9e06994a4cecb71c
  label: 'Database description files: posts-lasactivitydate'
- '@id': references/database-description#posts-title
  '@type': Passage
  locator: database_description/posts.csv#row=11
  text: 'column: Title

    description: the title of the post

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 33e6883bbadc4fe77b5f4f593f7f23d74c2bc2bc45c8f2086c328beeefeb28e2
  passageSha256: 29c9a8d91e1c4053f7fcb8342c180eca07a301b31ce6c7eaf82e6e9b5bbc713e
  label: 'Database description files: posts-title'
- '@id': references/database-description#posts-tags
  '@type': Passage
  locator: database_description/posts.csv#row=12
  text: 'column: Tags

    description: the tag of the post

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 33e6883bbadc4fe77b5f4f593f7f23d74c2bc2bc45c8f2086c328beeefeb28e2
  passageSha256: 1138cff87af395318211566cf5ff9c058a5459b85d6062bbfca750ae0413323f
  label: 'Database description files: posts-tags'
- '@id': references/database-description#posts-answercount
  '@type': Passage
  locator: database_description/posts.csv#row=13
  text: 'column: AnswerCount

    expanded name: Answer Count

    description: the total number of answers of the post

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 33e6883bbadc4fe77b5f4f593f7f23d74c2bc2bc45c8f2086c328beeefeb28e2
  passageSha256: 98ea93cf14a8b9b486a1f55f964e2a9837944c7d6cd3922554c43e177f663648
  label: 'Database description files: posts-answercount'
- '@id': references/database-description#posts-commentcount
  '@type': Passage
  locator: database_description/posts.csv#row=14
  text: 'column: CommentCount

    expanded name: Comment Count

    description: the total number of comments of the post

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 33e6883bbadc4fe77b5f4f593f7f23d74c2bc2bc45c8f2086c328beeefeb28e2
  passageSha256: 02d8cf1162f042fdc70cf344c228706b6bdb009a8c6a788cb12a158fbfc06b4e
  label: 'Database description files: posts-commentcount'
- '@id': references/database-description#posts-favoritecount
  '@type': Passage
  locator: database_description/posts.csv#row=15
  text: 'column: FavoriteCount

    expanded name: Favorite Count

    description: the total number of favorites of the post

    data format: integer

    value description: commonsense evidence:

    more favorite count refers to more valuable posts.'
  textKind: csv-row-fields
  sourceVersion: 33e6883bbadc4fe77b5f4f593f7f23d74c2bc2bc45c8f2086c328beeefeb28e2
  passageSha256: d6497f6366c32ce80026b33ea9ce614b4810c731e02a7a778aa4a35ec49c4b73
  label: 'Database description files: posts-favoritecount'
- '@id': references/database-description#posts-lasteditoruserid
  '@type': Passage
  locator: database_description/posts.csv#row=16
  text: 'column: LastEditorUserId

    expanded name: Last Editor User Id

    description: the id of the last editor

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 33e6883bbadc4fe77b5f4f593f7f23d74c2bc2bc45c8f2086c328beeefeb28e2
  passageSha256: 7e3561cbd0f02aa3c21e8fbc2277f855601b2a57961f9fce9f3a9859a5961727
  label: 'Database description files: posts-lasteditoruserid'
- '@id': references/database-description#posts-lasteditdate
  '@type': Passage
  locator: database_description/posts.csv#row=17
  text: 'column: LastEditDate

    expanded name: Last Edit Date

    description: the last edit date

    data format: datetime'
  textKind: csv-row-fields
  sourceVersion: 33e6883bbadc4fe77b5f4f593f7f23d74c2bc2bc45c8f2086c328beeefeb28e2
  passageSha256: 75d89f768bdfb5b4df4645689892180d5953c74489f418f99e6d86d665b73102
  label: 'Database description files: posts-lasteditdate'
- '@id': references/database-description#posts-communityowneddate
  '@type': Passage
  locator: database_description/posts.csv#row=18
  text: 'column: CommunityOwnedDate

    expanded name: Community Owned Date

    description: the community owned date

    data format: datetime'
  textKind: csv-row-fields
  sourceVersion: 33e6883bbadc4fe77b5f4f593f7f23d74c2bc2bc45c8f2086c328beeefeb28e2
  passageSha256: 39659fd2f988bb623190ebeb768d0ef92eca12981bb4a6433c5ab3acfbe80902
  label: 'Database description files: posts-communityowneddate'
- '@id': references/database-description#posts-parentid
  '@type': Passage
  locator: database_description/posts.csv#row=19
  text: 'column: ParentId

    expanded name: ParentId

    description: the id of the parent post

    data format: integer

    value description: commonsense evidence:

    If the parent id is null, the post is the root post. Otherwise, the post is the child post of other post.'
  textKind: csv-row-fields
  sourceVersion: 33e6883bbadc4fe77b5f4f593f7f23d74c2bc2bc45c8f2086c328beeefeb28e2
  passageSha256: 69dd21c0feb1bdaa4514ea7d327e952c2a9d399a42d2b6801dc7da322bd4d712
  label: 'Database description files: posts-parentid'
- '@id': references/database-description#posts-closeddate
  '@type': Passage
  locator: database_description/posts.csv#row=20
  text: 'column: ClosedDate

    expanded name: Closed Date

    description: the closed date of the post

    data format: data_format

    value description: commonsense evidence:

    if ClosedDate is null or empty, it means this post is not well-finished

    if CloseDate is not null or empty, it means this post has well-finished.'
  textKind: csv-row-fields
  sourceVersion: 33e6883bbadc4fe77b5f4f593f7f23d74c2bc2bc45c8f2086c328beeefeb28e2
  passageSha256: 4f4fc65a01fe2fba2c2697dea99eb4c87e10d28aed328fe622281eac77a03296
  label: 'Database description files: posts-closeddate'
- '@id': references/database-description#posts-ownerdisplayname
  '@type': Passage
  locator: database_description/posts.csv#row=21
  text: 'column: OwnerDisplayName

    expanded name: Owner Display Name

    description: the display name of the post owner

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 33e6883bbadc4fe77b5f4f593f7f23d74c2bc2bc45c8f2086c328beeefeb28e2
  passageSha256: 80dd2b14b7dcd34366bc4f8727840ead84ce9e00f50813c788140eb78825a5ab
  label: 'Database description files: posts-ownerdisplayname'
- '@id': references/database-description#posts-lasteditordisplayname
  '@type': Passage
  locator: database_description/posts.csv#row=22
  text: 'column: LastEditorDisplayName

    expanded name: Last Editor Display Name

    description: the display name of the last editor

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 33e6883bbadc4fe77b5f4f593f7f23d74c2bc2bc45c8f2086c328beeefeb28e2
  passageSha256: 230721454ad1bb4881cd154d05350b9f7c25d5fe870396d797f3a0bff6f349b1
  label: 'Database description files: posts-lasteditordisplayname'
- '@id': references/database-description#tags-id
  '@type': Passage
  locator: database_description/tags.csv#row=2
  text: 'column: Id

    description: the tag id

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 27bc5022eeb20e18dc588a1f3cb63ac2c23720670f003fdd776ae9a5aad0a0d7
  passageSha256: 961049da55ca4798a1e82a61d6874042e53304cb046388670db38ca6118af501
  label: 'Database description files: tags-id'
- '@id': references/database-description#tags-tagname
  '@type': Passage
  locator: database_description/tags.csv#row=3
  text: 'column: TagName

    expanded name: Tag Name

    description: the name of the tag

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 27bc5022eeb20e18dc588a1f3cb63ac2c23720670f003fdd776ae9a5aad0a0d7
  passageSha256: d4f772186e15fbbad3d59c3633c9ecd537bec2ce581b143f471d4d306cd85125
  label: 'Database description files: tags-tagname'
- '@id': references/database-description#tags-count
  '@type': Passage
  locator: database_description/tags.csv#row=4
  text: 'column: Count

    description: the count of posts that contain this tag

    data format: integer

    value description: more counts --> this tag is more popular'
  textKind: csv-row-fields
  sourceVersion: 27bc5022eeb20e18dc588a1f3cb63ac2c23720670f003fdd776ae9a5aad0a0d7
  passageSha256: 53d97e3da730aa3cdc683149b7ab75b67e6cb012f251cf38b353990b0ca7b1ee
  label: 'Database description files: tags-count'
- '@id': references/database-description#tags-excerptpostid
  '@type': Passage
  locator: database_description/tags.csv#row=5
  text: 'column: ExcerptPostId

    expanded name: Excerpt Post Id

    description: the excerpt post id of the tag

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 27bc5022eeb20e18dc588a1f3cb63ac2c23720670f003fdd776ae9a5aad0a0d7
  passageSha256: 429831eb0e98ff1a2c13587ccad6486a921d59f43d4a98c2b977db1b5ada996f
  label: 'Database description files: tags-excerptpostid'
- '@id': references/database-description#tags-wikipostid
  '@type': Passage
  locator: database_description/tags.csv#row=6
  text: 'column: WikiPostId

    expanded name: Wiki Post Id

    description: the wiki post id of the tag

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 27bc5022eeb20e18dc588a1f3cb63ac2c23720670f003fdd776ae9a5aad0a0d7
  passageSha256: 310957fecb8d17b6575dcae7638af82c2ac2577c1b21341ecae68cbc60e012fb
  label: 'Database description files: tags-wikipostid'
- '@id': references/database-description#users-id
  '@type': Passage
  locator: database_description/users.csv#row=2
  text: 'column: Id

    description: the user id

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 69d3297922932d9b39eb56e673606ba56fb3474a650fe417ea32d4d627160014
  passageSha256: 1729c7443fbd5007711921669c7c28eee7a6dd5a365de1e86327f4dfb690a17a
  label: 'Database description files: users-id'
- '@id': references/database-description#users-reputation
  '@type': Passage
  locator: database_description/users.csv#row=3
  text: 'column: Reputation

    description: the user''s reputation

    data format: integer

    value description: commonsense evidence:

    The user with higher reputation has more influence.'
  textKind: csv-row-fields
  sourceVersion: 69d3297922932d9b39eb56e673606ba56fb3474a650fe417ea32d4d627160014
  passageSha256: 9c17ee1eca2d2735f6f9103ddd89493ef60d82f91284256bdb966911c7714771
  label: 'Database description files: users-reputation'
- '@id': references/database-description#users-creationdate
  '@type': Passage
  locator: database_description/users.csv#row=4
  text: 'column: CreationDate

    expanded name: Creation Date

    description: the creation date of the user account

    data format: datetime'
  textKind: csv-row-fields
  sourceVersion: 69d3297922932d9b39eb56e673606ba56fb3474a650fe417ea32d4d627160014
  passageSha256: 49577c109a1b582f5c77aa1d617ed54f2ec89bc992ac8aec34ae04d178e3cd8e
  label: 'Database description files: users-creationdate'
- '@id': references/database-description#users-displayname
  '@type': Passage
  locator: database_description/users.csv#row=5
  text: 'column: DisplayName

    expanded name: Display Name

    description: the user''s display name

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 69d3297922932d9b39eb56e673606ba56fb3474a650fe417ea32d4d627160014
  passageSha256: 68b28795fbfbf890b52d1034b78ecb03dba1a94051dad6b238344dec85fae60b
  label: 'Database description files: users-displayname'
- '@id': references/database-description#users-lastaccessdate
  '@type': Passage
  locator: database_description/users.csv#row=6
  text: 'column: LastAccessDate

    expanded name: Last Access Date

    description: the last access date of the user account

    data format: datetime'
  textKind: csv-row-fields
  sourceVersion: 69d3297922932d9b39eb56e673606ba56fb3474a650fe417ea32d4d627160014
  passageSha256: d5896cf4c966e5b8cb7c2d44314b87b0611d0f4148dd1aee7331bd23fd26716e
  label: 'Database description files: users-lastaccessdate'
- '@id': references/database-description#users-websiteurl
  '@type': Passage
  locator: database_description/users.csv#row=7
  text: 'column: WebsiteUrl

    expanded name: Website Url

    description: the website url of the user account

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 69d3297922932d9b39eb56e673606ba56fb3474a650fe417ea32d4d627160014
  passageSha256: 5cd655b616359846fed9ec30f2d10b0b697bf473880191e962f86306bf40513b
  label: 'Database description files: users-websiteurl'
- '@id': references/database-description#users-location
  '@type': Passage
  locator: database_description/users.csv#row=8
  text: 'column: Location

    description: user''s location

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 69d3297922932d9b39eb56e673606ba56fb3474a650fe417ea32d4d627160014
  passageSha256: 0282c08856b0a4fef5094246fbe5afe4fbe9145bf314441350378bead32f0177
  label: 'Database description files: users-location'
- '@id': references/database-description#users-aboutme
  '@type': Passage
  locator: database_description/users.csv#row=9
  text: 'column: AboutMe

    expanded name: About Me

    description: the self introduction of the user

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 69d3297922932d9b39eb56e673606ba56fb3474a650fe417ea32d4d627160014
  passageSha256: 53001efbf69ae5ead1e7a14ed1c9038539f3682c0435b03416ffaeeca745683a
  label: 'Database description files: users-aboutme'
- '@id': references/database-description#users-views
  '@type': Passage
  locator: database_description/users.csv#row=10
  text: 'column: Views

    description: the number of views

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 69d3297922932d9b39eb56e673606ba56fb3474a650fe417ea32d4d627160014
  passageSha256: 4fa789b36bef6310efb7bb0ff84601daae2fdbee75c7e4f3fcda96cf4518a273
  label: 'Database description files: users-views'
- '@id': references/database-description#users-upvotes
  '@type': Passage
  locator: database_description/users.csv#row=11
  text: 'column: UpVotes

    description: the number of upvotes

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 69d3297922932d9b39eb56e673606ba56fb3474a650fe417ea32d4d627160014
  passageSha256: f215634349df74168ed39d222fe5dd3cc84c6e6704b5d342dbb367603a198622
  label: 'Database description files: users-upvotes'
- '@id': references/database-description#users-downvotes
  '@type': Passage
  locator: database_description/users.csv#row=12
  text: 'column: DownVotes

    description: the number of downvotes

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 69d3297922932d9b39eb56e673606ba56fb3474a650fe417ea32d4d627160014
  passageSha256: 681502257fcc59c890545870d6cc6be1f5741ec833cfd8df3afe8811c63ce083
  label: 'Database description files: users-downvotes'
- '@id': references/database-description#users-accountid
  '@type': Passage
  locator: database_description/users.csv#row=13
  text: 'column: AccountId

    expanded name: Account Id

    description: the unique id of the account

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 69d3297922932d9b39eb56e673606ba56fb3474a650fe417ea32d4d627160014
  passageSha256: 18f6b9a57b168adfa638fc8211652d604c4113e74b2e21d50eeedc7e4c276337
  label: 'Database description files: users-accountid'
- '@id': references/database-description#users-age
  '@type': Passage
  locator: database_description/users.csv#row=14
  text: 'column: Age

    description: user''s age

    data format: integer

    value description: • teenager: 13-18

    • adult: 19-65

    • elder: > 65'
  textKind: csv-row-fields
  sourceVersion: 69d3297922932d9b39eb56e673606ba56fb3474a650fe417ea32d4d627160014
  passageSha256: 09edce6b539547a895c17c72e1bbc10fa6b861ac3311dea28eb535844104cc9d
  label: 'Database description files: users-age'
- '@id': references/database-description#users-profileimageurl
  '@type': Passage
  locator: database_description/users.csv#row=15
  text: 'column: ProfileImageUrl

    expanded name: Profile Image Url

    description: the profile image url

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 69d3297922932d9b39eb56e673606ba56fb3474a650fe417ea32d4d627160014
  passageSha256: 037b9602d81043997ecaa06a237892514b37e9ed2d1906b9c23ea293ef369f58
  label: 'Database description files: users-profileimageurl'
- '@id': references/database-description#votes-id
  '@type': Passage
  locator: database_description/votes.csv#row=2
  text: 'column: Id

    description: the vote id

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 9c3856469bc9fd563d86f7062bfb9d632c6e98ae42fd7c52117e0be15e9e7ccf
  passageSha256: 3580e3fdcc9087482802df4c5ab49a8d9c8548f0eeefd990de81991fd59b5782
  label: 'Database description files: votes-id'
- '@id': references/database-description#votes-postid
  '@type': Passage
  locator: database_description/votes.csv#row=3
  text: 'column: PostId

    expanded name: Post Id

    description: the id of the post that is voted

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 9c3856469bc9fd563d86f7062bfb9d632c6e98ae42fd7c52117e0be15e9e7ccf
  passageSha256: 6a98ba01452810bc97c9db8e22c577ee5a4c1e4ee7035bac44c8ab6f41c0d866
  label: 'Database description files: votes-postid'
- '@id': references/database-description#votes-votetypeid
  '@type': Passage
  locator: database_description/votes.csv#row=4
  text: 'column: VoteTypeId

    expanded name: Vote Type Id

    description: the id of the vote type

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 9c3856469bc9fd563d86f7062bfb9d632c6e98ae42fd7c52117e0be15e9e7ccf
  passageSha256: 569c02c4a3a3b9d0d55a2212f815cf5ac3bdb63a4afdfeabdbba9ed4f69157f6
  label: 'Database description files: votes-votetypeid'
- '@id': references/database-description#votes-creationdate
  '@type': Passage
  locator: database_description/votes.csv#row=5
  text: 'column: CreationDate

    expanded name: Creation Date

    description: the creation date of the vote

    data format: datetime'
  textKind: csv-row-fields
  sourceVersion: 9c3856469bc9fd563d86f7062bfb9d632c6e98ae42fd7c52117e0be15e9e7ccf
  passageSha256: f97b00d4654ab0803b22cbf43fa4768aed174b5fd8dcf445ba9b09d21ab0ffc1
  label: 'Database description files: votes-creationdate'
- '@id': references/database-description#votes-userid
  '@type': Passage
  locator: database_description/votes.csv#row=6
  text: 'column: UserId

    expanded name: User Id

    description: the id of the voter

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 9c3856469bc9fd563d86f7062bfb9d632c6e98ae42fd7c52117e0be15e9e7ccf
  passageSha256: 1008f4216994b52526d3d3cab6908eb57de25b6b18954228e11c0656c5447e6d
  label: 'Database description files: votes-userid'
- '@id': references/database-description#votes-bountyamount
  '@type': Passage
  locator: database_description/votes.csv#row=7
  text: 'column: BountyAmount

    expanded name: Bounty Amount

    description: the amount of bounty

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 9c3856469bc9fd563d86f7062bfb9d632c6e98ae42fd7c52117e0be15e9e7ccf
  passageSha256: 6a52d5f7e3aa71e42cd91e82d30b9f7322d54390f8b58cc302b347b8612a99be
  label: 'Database description files: votes-bountyamount'
prov:wasDerivedFrom:
  '@id': https://drive.google.com/file/d/13VLWIwpw5E3d5DUkMvzw7hvHE67a4XkG/view
  label: BIRD Mini-Dev complete package minidev_0703.zip (2025-07-03)
  sourceFileSha256: aeb211c0e39010bbdae3838bb5e8bd27dc446ed77495b1709f85ccc9bf67f2be
  resource: minidev/MINIDEV/dev_databases/codebase_community/database_description
snapshot: references/database-snapshot
scopeNote: Description files taken unchanged from BIRD Mini-Dev complete package minidev_0703.zip (2025-07-03) (minidev/MINIDEV/dev_databases/codebase_community/database_description, archive SHA-256 aeb211c0e39010bbdae3838bb5e8bd27dc446ed77495b1709f85ccc9bf67f2be) and used with BIRD Mini-Dev 2026 SQLite snapshot (Mini-Dev 1024) (snapshot SHA-256 92101be6d2a9f6adceea59d38f6d1c556087f9eea1432432a21268cb1348036d).
---

# Database description files

## Provenance

Description files taken unchanged from BIRD Mini-Dev complete package minidev_0703.zip (2025-07-03) (minidev/MINIDEV/dev_databases/codebase_community/database_description, archive SHA-256 aeb211c0e39010bbdae3838bb5e8bd27dc446ed77495b1709f85ccc9bf67f2be) and used with BIRD Mini-Dev 2026 SQLite snapshot (Mini-Dev 1024) (snapshot SHA-256 92101be6d2a9f6adceea59d38f6d1c556087f9eea1432432a21268cb1348036d). Source: <https://drive.google.com/file/d/13VLWIwpw5E3d5DUkMvzw7hvHE67a4XkG/view>.

| File | SHA-256 |
|---|---|
| `badges.csv` | `a1a7fc9783f11107c6b80adc54d0404a31d7bc162a1f5ae5e246e4852dc41a09` |
| `comments.csv` | `bd8de09b3eab2b4a1f69d9298460b0f39d919504d5dfb34d00de302b77e520eb` |
| `postHistory.csv` | `053779c106b3bc61da71744e918b321a2436180e5c57ad2a706e9c29fef11e94` |
| `postLinks.csv` | `789fefbd5b9b8db2653f8079c78325d6e3fd23a2ceff69ed7ee8959674ff014c` |
| `posts.csv` | `33e6883bbadc4fe77b5f4f593f7f23d74c2bc2bc45c8f2086c328beeefeb28e2` |
| `tags.csv` | `27bc5022eeb20e18dc588a1f3cb63ac2c23720670f003fdd776ae9a5aad0a0d7` |
| `users.csv` | `69d3297922932d9b39eb56e673606ba56fb3474a650fe417ea32d4d627160014` |
| `votes.csv` | `9c3856469bc9fd563d86f7062bfb9d632c6e98ae42fd7c52117e0be15e9e7ccf` |

## badges-id

Locator: `database_description/badges.csv#row=2`

```text
column: Id
description: the badge id
data format: integer
```

## badges-userid

Locator: `database_description/badges.csv#row=3`

```text
column: UserId
expanded name: User Id
description: the unique id of the user
data format: integer
```

## badges-name

Locator: `database_description/badges.csv#row=4`

```text
column: Name
description: the badge name the user obtained
data format: text
```

## badges-date

Locator: `database_description/badges.csv#row=5`

```text
column: Date
description: the date that the user obtained the badge
data format: datetime
```

## comments-id

Locator: `database_description/comments.csv#row=2`

```text
column: Id
description: the comment Id
data format: integer
```

## comments-postid

Locator: `database_description/comments.csv#row=3`

```text
column: PostId
expanded name: Post Id
description: the unique id of the post
data format: integer
```

## comments-score

Locator: `database_description/comments.csv#row=4`

```text
column: Score
description: rating score
data format: integer
value description: commonsense evidence:
The score is from 0 to 100. The score more than 60 refers that the comment is a positive comment. The score less than 60 refers that the comment is a negative comment.
```

## comments-text

Locator: `database_description/comments.csv#row=5`

```text
column: Text
description: the detailed content of the comment
data format: text
```

## comments-creationdate

Locator: `database_description/comments.csv#row=6`

```text
column: CreationDate
expanded name: Creation Date
description: the creation date of the comment
data format: datetime
```

## comments-userid

Locator: `database_description/comments.csv#row=7`

```text
column: UserId
expanded name: User Id
description: the id of the user who post the comment
data format: integer
```

## comments-userdisplayname

Locator: `database_description/comments.csv#row=8`

```text
column: UserDisplayName
expanded name: User Display Name
description: user's display name
data format: text
```

## posthistory-id

Locator: `database_description/postHistory.csv#row=2`

```text
column: Id
description: the post history id
data format: integer
```

## posthistory-posthistorytypeid

Locator: `database_description/postHistory.csv#row=3`

```text
column: PostHistoryTypeId
expanded name: Post History Type Id
description: the id of the post history type
data format: integer
```

## posthistory-postid

Locator: `database_description/postHistory.csv#row=4`

```text
column: PostId
expanded name: Post Id
description: the unique id of the post
data format: integer
```

## posthistory-revisionguid

Locator: `database_description/postHistory.csv#row=5`

```text
column: RevisionGUID
expanded name: Revision GUID
description: the revision globally unique id of the post
data format: integer
```

## posthistory-creationdate

Locator: `database_description/postHistory.csv#row=6`

```text
column: CreationDate
expanded name: Creation Date
description: the creation date of the post
data format: datetime
```

## posthistory-userid

Locator: `database_description/postHistory.csv#row=7`

```text
column: UserId
expanded name: User Id
description: the user who post the post
data format: integer
```

## posthistory-text

Locator: `database_description/postHistory.csv#row=8`

```text
column: Text
description: the detailed content of the post
data format: text
```

## posthistory-comment

Locator: `database_description/postHistory.csv#row=9`

```text
column: Comment
description: comments of the post
data format: text
```

## posthistory-userdisplayname

Locator: `database_description/postHistory.csv#row=10`

```text
column: UserDisplayName
expanded name: User Display Name
description: user's display name
data format: text
```

## postlinks-id

Locator: `database_description/postLinks.csv#row=2`

```text
column: Id
description: the post link id
data format: integer
```

## postlinks-creationdate

Locator: `database_description/postLinks.csv#row=3`

```text
column: CreationDate
expanded name: Creation Date
description: the creation date of the post link
data format: datetime
```

## postlinks-postid

Locator: `database_description/postLinks.csv#row=4`

```text
column: PostId
expanded name: Post Id
description: the post id
data format: integer
```

## postlinks-relatedpostid

Locator: `database_description/postLinks.csv#row=5`

```text
column: RelatedPostId
expanded name: Related Post Id
description: the id of the related post
data format: integer
```

## postlinks-linktypeid

Locator: `database_description/postLinks.csv#row=6`

```text
column: LinkTypeId
expanded name: Link Type Id
description: the id of the link type
data format: integer
```

## posts-id

Locator: `database_description/posts.csv#row=2`

```text
column: Id
description: the post id
data format: integer
```

## posts-posttypeid

Locator: `database_description/posts.csv#row=3`

```text
column: PostTypeId
expanded name: Post Type Id
description: the id of the post type
data format: integer
```

## posts-acceptedanswerid

Locator: `database_description/posts.csv#row=4`

```text
column: AcceptedAnswerId
expanded name: Accepted Answer Id
description: the accepted answer id of the post
data format: integer
```

## posts-creaiondate

Locator: `database_description/posts.csv#row=5`

```text
column: CreaionDate
expanded name: Creation Date
description: the creation date of the post
data format: datetime
```

## posts-score

Locator: `database_description/posts.csv#row=6`

```text
column: Score
description: the score of the post
data format: integer
```

## posts-viewcount

Locator: `database_description/posts.csv#row=7`

```text
column: ViewCount
expanded name: View Count
description: the view count of the post
data format: integer
value description: commonsense evidence:
Higher view count means the post has higher popularity
```

## posts-body

Locator: `database_description/posts.csv#row=8`

```text
column: Body
description: the body of the post
data format: text
```

## posts-owneruserid

Locator: `database_description/posts.csv#row=9`

```text
column: OwnerUserId
expanded name: Owner User Id
description: the id of the owner user
data format: integer
```

## posts-lasactivitydate

Locator: `database_description/posts.csv#row=10`

```text
column: LasActivityDate
expanded name: Last Activity Date
description: the last activity date
data format: datetime
```

## posts-title

Locator: `database_description/posts.csv#row=11`

```text
column: Title
description: the title of the post
data format: text
```

## posts-tags

Locator: `database_description/posts.csv#row=12`

```text
column: Tags
description: the tag of the post
data format: text
```

## posts-answercount

Locator: `database_description/posts.csv#row=13`

```text
column: AnswerCount
expanded name: Answer Count
description: the total number of answers of the post
data format: integer
```

## posts-commentcount

Locator: `database_description/posts.csv#row=14`

```text
column: CommentCount
expanded name: Comment Count
description: the total number of comments of the post
data format: integer
```

## posts-favoritecount

Locator: `database_description/posts.csv#row=15`

```text
column: FavoriteCount
expanded name: Favorite Count
description: the total number of favorites of the post
data format: integer
value description: commonsense evidence:
more favorite count refers to more valuable posts.
```

## posts-lasteditoruserid

Locator: `database_description/posts.csv#row=16`

```text
column: LastEditorUserId
expanded name: Last Editor User Id
description: the id of the last editor
data format: integer
```

## posts-lasteditdate

Locator: `database_description/posts.csv#row=17`

```text
column: LastEditDate
expanded name: Last Edit Date
description: the last edit date
data format: datetime
```

## posts-communityowneddate

Locator: `database_description/posts.csv#row=18`

```text
column: CommunityOwnedDate
expanded name: Community Owned Date
description: the community owned date
data format: datetime
```

## posts-parentid

Locator: `database_description/posts.csv#row=19`

```text
column: ParentId
expanded name: ParentId
description: the id of the parent post
data format: integer
value description: commonsense evidence:
If the parent id is null, the post is the root post. Otherwise, the post is the child post of other post.
```

## posts-closeddate

Locator: `database_description/posts.csv#row=20`

```text
column: ClosedDate
expanded name: Closed Date
description: the closed date of the post
data format: data_format
value description: commonsense evidence:
if ClosedDate is null or empty, it means this post is not well-finished
if CloseDate is not null or empty, it means this post has well-finished.
```

## posts-ownerdisplayname

Locator: `database_description/posts.csv#row=21`

```text
column: OwnerDisplayName
expanded name: Owner Display Name
description: the display name of the post owner
data format: text
```

## posts-lasteditordisplayname

Locator: `database_description/posts.csv#row=22`

```text
column: LastEditorDisplayName
expanded name: Last Editor Display Name
description: the display name of the last editor
data format: text
```

## tags-id

Locator: `database_description/tags.csv#row=2`

```text
column: Id
description: the tag id
data format: integer
```

## tags-tagname

Locator: `database_description/tags.csv#row=3`

```text
column: TagName
expanded name: Tag Name
description: the name of the tag
data format: text
```

## tags-count

Locator: `database_description/tags.csv#row=4`

```text
column: Count
description: the count of posts that contain this tag
data format: integer
value description: more counts --> this tag is more popular
```

## tags-excerptpostid

Locator: `database_description/tags.csv#row=5`

```text
column: ExcerptPostId
expanded name: Excerpt Post Id
description: the excerpt post id of the tag
data format: integer
```

## tags-wikipostid

Locator: `database_description/tags.csv#row=6`

```text
column: WikiPostId
expanded name: Wiki Post Id
description: the wiki post id of the tag
data format: integer
```

## users-id

Locator: `database_description/users.csv#row=2`

```text
column: Id
description: the user id
data format: integer
```

## users-reputation

Locator: `database_description/users.csv#row=3`

```text
column: Reputation
description: the user's reputation
data format: integer
value description: commonsense evidence:
The user with higher reputation has more influence.
```

## users-creationdate

Locator: `database_description/users.csv#row=4`

```text
column: CreationDate
expanded name: Creation Date
description: the creation date of the user account
data format: datetime
```

## users-displayname

Locator: `database_description/users.csv#row=5`

```text
column: DisplayName
expanded name: Display Name
description: the user's display name
data format: text
```

## users-lastaccessdate

Locator: `database_description/users.csv#row=6`

```text
column: LastAccessDate
expanded name: Last Access Date
description: the last access date of the user account
data format: datetime
```

## users-websiteurl

Locator: `database_description/users.csv#row=7`

```text
column: WebsiteUrl
expanded name: Website Url
description: the website url of the user account
data format: text
```

## users-location

Locator: `database_description/users.csv#row=8`

```text
column: Location
description: user's location
data format: text
```

## users-aboutme

Locator: `database_description/users.csv#row=9`

```text
column: AboutMe
expanded name: About Me
description: the self introduction of the user
data format: text
```

## users-views

Locator: `database_description/users.csv#row=10`

```text
column: Views
description: the number of views
data format: integer
```

## users-upvotes

Locator: `database_description/users.csv#row=11`

```text
column: UpVotes
description: the number of upvotes
data format: integer
```

## users-downvotes

Locator: `database_description/users.csv#row=12`

```text
column: DownVotes
description: the number of downvotes
data format: integer
```

## users-accountid

Locator: `database_description/users.csv#row=13`

```text
column: AccountId
expanded name: Account Id
description: the unique id of the account
data format: integer
```

## users-age

Locator: `database_description/users.csv#row=14`

```text
column: Age
description: user's age
data format: integer
value description: • teenager: 13-18
• adult: 19-65
• elder: > 65
```

## users-profileimageurl

Locator: `database_description/users.csv#row=15`

```text
column: ProfileImageUrl
expanded name: Profile Image Url
description: the profile image url
data format: text
```

## votes-id

Locator: `database_description/votes.csv#row=2`

```text
column: Id
description: the vote id
data format: integer
```

## votes-postid

Locator: `database_description/votes.csv#row=3`

```text
column: PostId
expanded name: Post Id
description: the id of the post that is voted
data format: integer
```

## votes-votetypeid

Locator: `database_description/votes.csv#row=4`

```text
column: VoteTypeId
expanded name: Vote Type Id
description: the id of the vote type
data format: integer
```

## votes-creationdate

Locator: `database_description/votes.csv#row=5`

```text
column: CreationDate
expanded name: Creation Date
description: the creation date of the vote
data format: datetime
```

## votes-userid

Locator: `database_description/votes.csv#row=6`

```text
column: UserId
expanded name: User Id
description: the id of the voter
data format: integer
```

## votes-bountyamount

Locator: `database_description/votes.csv#row=7`

```text
column: BountyAmount
expanded name: Bounty Amount
description: the amount of bounty
data format: integer
```
