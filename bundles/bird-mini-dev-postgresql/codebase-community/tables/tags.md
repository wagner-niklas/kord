---
type: table
title: tags
description: PostgreSQL table tags with 5 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/codebase-community/
'@id': tables/tags
'@type': Table
isPartOf: ./
page: tables/tags.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://codebase-community/tags
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/tags#col-id
    '@type': Column
    name: id
    belongsToTable: tables/tags
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: tags.id
    evidence: [references/database-schema#tags]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1032
      nullCount: 0
      distinctCount: 1032
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 1869
    claim:
    - '@id': tables/tags#col-id-description
      '@type': Claim
      statement: the tag id
      about: tables/tags#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#tags-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/tags#col-tagname
    '@type': Column
    name: tagname
    belongsToTable: tables/tags
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: tags.tagname
    evidence: [references/database-schema#tags]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1032
      nullCount: 0
      distinctCount: 1032
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2sls
      maxValue: z-test
    claim:
    - '@id': tables/tags#col-tagname-description
      '@type': Claim
      statement: the name of the tag
      about: tables/tags#col-tagname
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#tags-tagname]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/tags#col-count
    '@type': Column
    name: count
    belongsToTable: tables/tags
    sqlType: bigint
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: tags.count
    evidence: [references/database-schema#tags]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1032
      nullCount: 0
      distinctCount: 272
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 7244
    claim:
    - '@id': tables/tags#col-count-description
      '@type': Claim
      statement: the count of posts that contain this tag
      about: tables/tags#col-count
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#tags-count]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/tags#col-count-scale
      '@type': Claim
      statement: 'Scale: more counts --> this tag is more popular'
      about: tables/tags#col-count
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#tags-count]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: more counts --> this tag is more popular
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/tags#col-count-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Count is the number of posts containing the tag, so summing over tags gives the total number of tag-post associations.'
      about: tables/tags#col-count
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#tags, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/tags#col-excerptpostid
    '@type': Column
    name: excerptpostid
    belongsToTable: tables/tags
    sqlType: bigint
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: tags.excerptpostid
    evidence: [references/database-schema#tags]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1032
      nullCount: 436
      distinctCount: 596
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2331
      maxValue: 114058
    claim:
    - '@id': tables/tags#col-excerptpostid-description
      '@type': Claim
      statement: the excerpt post id of the tag
      about: tables/tags#col-excerptpostid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#tags-excerptpostid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/tags#col-wikipostid
    '@type': Column
    name: wikipostid
    belongsToTable: tables/tags
    sqlType: bigint
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: tags.wikipostid
    evidence: [references/database-schema#tags]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1032
      nullCount: 436
      distinctCount: 596
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2254
      maxValue: 114057
    claim:
    - '@id': tables/tags#col-wikipostid-description
      '@type': Claim
      statement: the wiki post id of the tag
      about: tables/tags#col-wikipostid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#tags-wikipostid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [id]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 1032
claim:
- '@id': tables/tags#row-meaning
  '@type': Claim
  statement: A row represents a single tag used in the community, with its name, usage count, and optional links to its excerpt and wiki posts.
  about: tables/tags
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#tags, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/tags#table-description
  '@type': Claim
  statement: 'The table lists all tags in the codebase community, each with a unique identifier, a name, and a count of posts using that tag. It also optionally references two posts: one for the tag''s excerpt and one for its wiki page, as indicated by the foreign key on ExcerptPostId to posts(Id).'
  about: tables/tags
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#tags, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `tags`

- **row meaning** (candidate, hypothesized, model-proposal): A row represents a single tag used in the community, with its name, usage count, and optional links to its excerpt and wiki posts.
- **table description** (candidate, hypothesized, model-proposal): The table lists all tags in the codebase community, each with a unique identifier, a name, and a count of posts using that tag. It also optionally references two posts: one for the tag's excerpt and one for its wiki page, as indicated by the foreign key on ExcerptPostId to posts(Id).

Each row is one [tag](../concepts/tag.md) (candidate): A tag is a label used in the community, with a name, usage count, and optional links to its excerpt and wiki posts. Named by `tagname`.

Rows: 1032.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | bigint | PK | 0 | 1032 | 1 | 1869 |  | the tag id (accepted, documented, verbatim) |
| `tagname` | text |  | 0 | 1032 | 2sls | z-test |  | the name of the tag (accepted, documented, verbatim) <br> names concept [tag](../concepts/tag.md): name of the tag, derived from the column name and its distinct values, not stated by a document or the model (candidate) |
| `count` | bigint |  | 0 | 272 | 1 | 7244 |  | the count of posts that contain this tag (accepted, documented, verbatim) <br> Scale: more counts --> this tag is more popular (candidate, documented, model-extraction, data check not-possible) Quote: “more counts --> this tag is more popular” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Count is the number of posts containing the tag, so summing over tags gives the total number of tag-post associations. (candidate, hypothesized, model-proposal, data check not-possible) |
| `excerptpostid` | bigint | ref | 436 | 596 | 2331 | 114058 |  | the excerpt post id of the tag (accepted, documented, verbatim) <br> refers to concept [post](../concepts/post.md): post that serves as the tag's excerpt (candidate); a post is named by `posts.title` |
| `wikipostid` | bigint | ref | 436 | 596 | 2254 | 114057 |  | the wiki post id of the tag (accepted, documented, verbatim) <br> refers to concept [post](../concepts/post.md): post that serves as the tag's wiki (candidate); a post is named by `posts.title` |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [tags.excerptpostid → posts.id](../mappings/tags-excerptpostid-to-posts.md) (accepted, original-schema): *excerpt post* (inverse *tag excerpt for*), the `posts` row is the post that serves as the tag's excerpt ([post](../concepts/post.md))
- [tags.wikipostid → posts.id](../mappings/tags-wikipostid-to-posts.md) (candidate, data-proposal): *wiki post* (inverse *tag wiki for*), the `posts` row is the post that serves as the tag's wiki ([post](../concepts/post.md))
