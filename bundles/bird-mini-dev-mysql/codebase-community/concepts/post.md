---
type: concept
title: post
description: A post in the codebase community, identified by posts.Id, referenced by comments, postHistory, postLinks, tags, and votes.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/codebase-community/
'@id': concepts/post
'@type': Concept
isPartOf: ./
page: concepts/post.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/posts]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/posts#col-title
  scopeTable: tables/posts
  role: label
  description: title of the post
  label: posts.Title
- '@type': Mapping
  mapsColumn: tables/comments#col-postid
  scopeTable: tables/comments
  role: reference
  description: post on which the comment was made
  label: comments.PostId
- '@type': Mapping
  mapsColumn: tables/posthistory#col-postid
  scopeTable: tables/posthistory
  role: reference
  description: post whose history event is recorded
  label: postHistory.PostId
- '@type': Mapping
  mapsColumn: tables/postlinks#col-postid
  scopeTable: tables/postlinks
  role: reference
  description: post from which the link originates
  label: postLinks.PostId
- '@type': Mapping
  mapsColumn: tables/postlinks#col-relatedpostid
  scopeTable: tables/postlinks
  role: reference
  description: post to which the link points
  label: postLinks.RelatedPostId
- '@type': Mapping
  mapsColumn: tables/tags#col-excerptpostid
  scopeTable: tables/tags
  role: reference
  description: post that serves as the tag's excerpt
  label: tags.ExcerptPostId
- '@type': Mapping
  mapsColumn: tables/tags#col-wikipostid
  scopeTable: tables/tags
  role: reference
  description: post that serves as the tag's wiki
  label: tags.WikiPostId
- '@type': Mapping
  mapsColumn: tables/votes#col-postid
  scopeTable: tables/votes
  role: reference
  description: post that received the vote
  label: votes.PostId
claim:
- '@id': concepts/post#definition
  '@type': Claim
  statement: A post in the codebase community, identified by posts.Id, referenced by comments, postHistory, postLinks, tags, and votes.
  about: concepts/post
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#posts-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the post id
  assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The definition states that posts are referenced by tags, but the declared schema for tags only has a foreign key from ExcerptPostId to posts(Id); WikiPostId has no foreign key, so the claim that posts are referenced by tags is only partially supported. Also, the quote ''the post id'' only supports the Id column, not the full definition.'}
---

# post

A post in the codebase community, identified by posts.Id, referenced by comments, postHistory, postLinks, tags, and votes.

Note: Critic: The definition states that posts are referenced by tags, but the declared schema for tags only has a foreign key from ExcerptPostId to posts(Id); WikiPostId has no foreign key, so the claim that posts are referenced by tags is only partially supported. Also, the quote 'the post id' only supports the Id column, not the full definition.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#posts-id`](../references/database-description.md#posts-id): “the post id”

Instances: rows of [`posts`](../tables/posts.md), named by `Title`; its other columns are on the table page.

## Columns

- [`posts.Title`](../tables/posts.md) (label): title of the post. Reached from `comments` via `PostId` ([mappings/comments-postid-to-posts](../mappings/comments-postid-to-posts.md), accepted); `postHistory` via `PostId` ([mappings/posthistory-postid-to-posts](../mappings/posthistory-postid-to-posts.md), accepted); `postLinks` via `PostId` ([mappings/postlinks-postid-to-posts](../mappings/postlinks-postid-to-posts.md), accepted); `postLinks` via `RelatedPostId` ([mappings/postlinks-relatedpostid-to-posts](../mappings/postlinks-relatedpostid-to-posts.md), accepted); `tags` via `ExcerptPostId` ([mappings/tags-excerptpostid-to-posts](../mappings/tags-excerptpostid-to-posts.md), accepted); `tags` via `WikiPostId` ([mappings/tags-wikipostid-to-posts](../mappings/tags-wikipostid-to-posts.md), candidate); `votes` via `PostId` ([mappings/votes-postid-to-posts](../mappings/votes-postid-to-posts.md), accepted).
- [`comments.PostId`](../tables/comments.md) (reference): post on which the comment was made. Refers to `posts` through [mappings/comments-postid-to-posts](../mappings/comments-postid-to-posts.md) (accepted).
- [`postHistory.PostId`](../tables/posthistory.md) (reference): post whose history event is recorded. Refers to `posts` through [mappings/posthistory-postid-to-posts](../mappings/posthistory-postid-to-posts.md) (accepted).
- [`postLinks.PostId`](../tables/postlinks.md) (reference): post from which the link originates. Refers to `posts` through [mappings/postlinks-postid-to-posts](../mappings/postlinks-postid-to-posts.md) (accepted).
- [`postLinks.RelatedPostId`](../tables/postlinks.md) (reference): post to which the link points. Refers to `posts` through [mappings/postlinks-relatedpostid-to-posts](../mappings/postlinks-relatedpostid-to-posts.md) (accepted).
- [`tags.ExcerptPostId`](../tables/tags.md) (reference): post that serves as the tag's excerpt. Refers to `posts` through [mappings/tags-excerptpostid-to-posts](../mappings/tags-excerptpostid-to-posts.md) (accepted).
- [`tags.WikiPostId`](../tables/tags.md) (reference): post that serves as the tag's wiki. Refers to `posts` through [mappings/tags-wikipostid-to-posts](../mappings/tags-wikipostid-to-posts.md) (candidate).
- [`votes.PostId`](../tables/votes.md) (reference): post that received the vote. Refers to `posts` through [mappings/votes-postid-to-posts](../mappings/votes-postid-to-posts.md) (accepted).

## Relationships of its table

- [comments.PostId → posts.Id](../mappings/comments-postid-to-posts.md) (accepted)
- [postHistory.PostId → posts.Id](../mappings/posthistory-postid-to-posts.md) (accepted)
- [postLinks.PostId → posts.Id](../mappings/postlinks-postid-to-posts.md) (accepted)
- [postLinks.RelatedPostId → posts.Id](../mappings/postlinks-relatedpostid-to-posts.md) (accepted)
- [posts.LastEditorUserId → users.Id](../mappings/posts-lasteditoruserid-to-users.md) (accepted)
- [posts.OwnerUserId → users.Id](../mappings/posts-owneruserid-to-users.md) (accepted)
- [posts.ParentId → posts.Id](../mappings/posts-parentid-to-posts.md) (accepted)
- [tags.ExcerptPostId → posts.Id](../mappings/tags-excerptpostid-to-posts.md) (accepted)
- [tags.WikiPostId → posts.Id](../mappings/tags-wikipostid-to-posts.md) (candidate)
- [votes.PostId → posts.Id](../mappings/votes-postid-to-posts.md) (accepted)

## Open questions about its table

- What does each integer value of `posts.PostTypeId` mean? ([table page](../tables/posts.md))
- Which of `posts.CreaionDate`, `posts.LasActivityDate`, `posts.LastEditDate`, `posts.CommunityOwnedDate`, and `posts.ClosedDate` is the relevant date for a typical query about a post's lifecycle? ([table page](../tables/posts.md))
