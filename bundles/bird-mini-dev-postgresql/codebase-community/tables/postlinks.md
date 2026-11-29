---
type: table
title: postlinks
description: PostgreSQL table postlinks with 5 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/codebase-community/
'@id': tables/postlinks
'@type': Table
isPartOf: ./
page: tables/postlinks.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://codebase-community/postlinks
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/postlinks#col-id
    '@type': Column
    name: id
    belongsToTable: tables/postlinks
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: postlinks.id
    evidence: [references/database-schema#postlinks]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 11102
      nullCount: 0
      distinctCount: 11102
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 108
      maxValue: 3356789
    claim:
    - '@id': tables/postlinks#col-id-description
      '@type': Claim
      statement: the post link id
      about: tables/postlinks#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#postlinks-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/postlinks#col-creationdate
    '@type': Column
    name: creationdate
    belongsToTable: tables/postlinks
    sqlType: timestamp with time zone
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:dateTime
    label: postlinks.creationdate
    evidence: [references/database-schema#postlinks]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 11102
      nullCount: 0
      distinctCount: 9450
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '2010-07-21 06:47:33+00:00'
      maxValue: '2014-09-13 12:54:31+00:00'
    claim:
    - '@id': tables/postlinks#col-creationdate-description
      '@type': Claim
      statement: the creation date of the post link
      about: tables/postlinks#col-creationdate
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#postlinks-creationdate]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/postlinks#col-postid
    '@type': Column
    name: postid
    belongsToTable: tables/postlinks
    sqlType: bigint
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: postlinks.postid
    evidence: [references/database-schema#postlinks]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 11102
      nullCount: 0
      distinctCount: 7604
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 4
      maxValue: 115360
    claim:
    - '@id': tables/postlinks#col-postid-description
      '@type': Claim
      statement: the post id
      about: tables/postlinks#col-postid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#postlinks-postid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/postlinks#col-relatedpostid
    '@type': Column
    name: relatedpostid
    belongsToTable: tables/postlinks
    sqlType: bigint
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: postlinks.relatedpostid
    evidence: [references/database-schema#postlinks]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 11102
      nullCount: 0
      distinctCount: 5177
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 115163
    claim:
    - '@id': tables/postlinks#col-relatedpostid-description
      '@type': Claim
      statement: the id of the related post
      about: tables/postlinks#col-relatedpostid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#postlinks-relatedpostid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/postlinks#col-linktypeid
    '@type': Column
    name: linktypeid
    belongsToTable: tables/postlinks
    sqlType: bigint
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: postlinks.linktypeid
    evidence: [references/database-schema#postlinks]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 11102
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 3
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 10186}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 916}
      frequentValuesComplete: true
    claim:
    - '@id': tables/postlinks#col-linktypeid-description
      '@type': Claim
      statement: the id of the link type
      about: tables/postlinks#col-linktypeid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#postlinks-linktypeid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [id]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 11102
claim:
- '@id': tables/postlinks#row-meaning
  '@type': Claim
  statement: A row represents a link from one post (PostId) to another post (RelatedPostId) of a specific link type, created at a specific time.
  about: tables/postlinks
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#postlinks, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/postlinks#table-description
  '@type': Claim
  statement: The table records relationships between posts, where each row links a source post to a related post. The link type is indicated by LinkTypeId, and the creation date records when the link was established. Both PostId and RelatedPostId reference posts in the posts table.
  about: tables/postlinks
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#postlinks, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/postlinks#gap-1
  '@type': KnowledgeGap
  label: Meaning of LinkTypeId codes
  description: What does each integer value of `postlinks.linktypeid` mean?
  scope: scopes/snapshot-v1
  about: [tables/postlinks#col-linktypeid]
---

# Table `postlinks`

- **row meaning** (candidate, hypothesized, model-proposal): A row represents a link from one post (PostId) to another post (RelatedPostId) of a specific link type, created at a specific time.
- **table description** (candidate, hypothesized, model-proposal): The table records relationships between posts, where each row links a source post to a related post. The link type is indicated by LinkTypeId, and the creation date records when the link was established. Both PostId and RelatedPostId reference posts in the posts table.

Each row is one [post link](../concepts/post-link.md) (candidate): A post link is a typed link from one post to another post, created at a specific time.

Rows: 11102.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | bigint | PK | 0 | 11102 | 108 | 3356789 |  | the post link id (accepted, documented, verbatim) |
| `creationdate` | timestamp with time zone |  | 0 | 9450 | 2010-07-21 06:47:33+00:00 | 2014-09-13 12:54:31+00:00 |  | the creation date of the post link (accepted, documented, verbatim) |
| `postid` | bigint | ref | 0 | 7604 | 4 | 115360 |  | the post id (accepted, documented, verbatim) <br> refers to concept [post](../concepts/post.md): post from which the link originates (candidate); a post is named by `posts.title` |
| `relatedpostid` | bigint | ref | 0 | 5177 | 1 | 115163 |  | the id of the related post (accepted, documented, verbatim) <br> refers to concept [post](../concepts/post.md): post to which the link points (candidate); a post is named by `posts.title` |
| `linktypeid` | bigint |  | 0 | 2 | 1 | 3 | all 2 values: `1` (10186), `3` (916) | the id of the link type (accepted, documented, verbatim) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [postlinks.postid → posts.id](../mappings/postlinks-postid-to-posts.md) (accepted, original-schema): *source post* (inverse *outgoing links*), the `posts` row is the post from which the link originates ([post](../concepts/post.md))
- [postlinks.relatedpostid → posts.id](../mappings/postlinks-relatedpostid-to-posts.md) (accepted, original-schema): *related post* (inverse *incoming links*), the `posts` row is the post to which the link points ([post](../concepts/post.md))

## Open questions

Raised by the builder model; the documentation does not answer them.

- What does each integer value of `postlinks.linktypeid` mean? Affects: postlinks.linktypeid.
