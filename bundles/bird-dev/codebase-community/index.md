---
okf_version: '0.3'
title: bird-dev codebase_community
description: Knowledge bundle for writing SQL against the SQLite database codebase_community (bird-dev), built automatically from its schema, data and documentation.
license: CC-BY-SA-4.0
---

# codebase_community

Automatically built bundle for `codebase_community` (bird-dev). SQL dialect: SQLite. Model proposals are published as candidates with their status; there was no independent human review. The same records are an RDF graph (`graph/context.ttl`, written once the bundle is validated) and, as a conceptual model in RDF/OWL terms, with a class per table and a property per relationship and column ([graph/conceptual-model.ttl](graph/conceptual-model.ttl)).

## Tables

| Table | Rows | One row is |
|---|---|---|
| [`badges`](tables/badges.md) | 79851 | A single row represents a badge awarded to a user, identified by a unique badge Id, with the user's Id, the badge name, and the date the badge was obtained. (candidate) |
| [`comments`](tables/comments.md) | 174285 | A single row represents one comment posted on a post in the community. (candidate) |
| [`postHistory`](tables/posthistory.md) | 303155 | A row records one event in the history of a post, such as its initial creation, an edit, or a tag change, along with the content and user involved at that time. (candidate) |
| [`postLinks`](tables/postlinks.md) | 11102 | A row represents a link from one post to another related post, identified by a unique link id and a link type. (candidate) |
| [`posts`](tables/posts.md) | 91966 | Each row represents a single post in the codebase community, which can be a question, an answer, or another type of post. (candidate) |
| [`tags`](tables/tags.md) | 1032 | Each row represents a tag used in the community, with its name, usage count, and optional links to its excerpt and wiki posts. (candidate) |
| [`users`](tables/users.md) | 40325 | Each row represents a registered user account on the codebase community platform. (candidate) |
| [`votes`](tables/votes.md) | 38930 | A single row represents a vote cast on a post, optionally by a user, with a vote type and creation date, and possibly a bounty amount. (candidate) |

## Mappings

Relationships between tables: which column refers to which.

- [badges.UserId → users.Id](mappings/badges-userid-to-users.md) (accepted, declared)
- [comments.PostId → posts.Id](mappings/comments-postid-to-posts.md) (accepted, declared)
- [comments.UserId → users.Id](mappings/comments-userid-to-users.md) (accepted, declared)
- [postHistory.PostId → posts.Id](mappings/posthistory-postid-to-posts.md) (accepted, declared)
- [postHistory.UserId → users.Id](mappings/posthistory-userid-to-users.md) (accepted, declared)
- [postLinks.PostId → posts.Id](mappings/postlinks-postid-to-posts.md) (accepted, declared)
- [postLinks.RelatedPostId → posts.Id](mappings/postlinks-relatedpostid-to-posts.md) (accepted, declared)
- [posts.LastEditorUserId → users.Id](mappings/posts-lasteditoruserid-to-users.md) (accepted, declared)
- [posts.OwnerUserId → users.Id](mappings/posts-owneruserid-to-users.md) (accepted, declared)
- [posts.ParentId → posts.Id](mappings/posts-parentid-to-posts.md) (accepted, declared)
- [tags.ExcerptPostId → posts.Id](mappings/tags-excerptpostid-to-posts.md) (accepted, declared)
- [tags.WikiPostId → posts.Id](mappings/tags-wikipostid-to-posts.md) (candidate, data-proposal)
- [votes.PostId → posts.Id](mappings/votes-postid-to-posts.md) (accepted, declared)
- [votes.UserId → users.Id](mappings/votes-userid-to-users.md) (accepted, declared)

## Concepts

- [badge](concepts/badge.md) (candidate): A badge is an award given to a user on a date.
- [comment](concepts/comment.md) (candidate): A comment is a text posted on a post by a user on a date.
- [post](concepts/post.md) (candidate): A single post in the codebase community, which can be a question, an answer, or another type of post, identified by a unique post id.
- [post history event](concepts/post-history-event.md) (candidate): A post history event is a record of an action on a post at a time.
- [post link](concepts/post-link.md) (candidate): A post link is a link from one post to another related post.
- [tag](concepts/tag.md) (candidate): A tag is a name used in the community with a usage count.
- [user](concepts/user.md) (candidate): A registered user account on the codebase community platform, identified by a unique user id.
- [vote](concepts/vote.md) (candidate): A vote is a vote cast on a post on a date.

## Rules

Documented calculations, categories and thresholds.

- [age range classification](rules/age-range-classification.md) (candidate): teenager: 13-18; adult: 19-65; elder: > 65
- [negative comment](rules/negative-comment.md) (candidate): The score less than 60 refers that the comment is a negative comment.
- [positive comment](rules/positive-comment.md) (candidate): The score more than 60 refers that the comment is a positive comment.

## References

- [Database description files](references/database-description.md): The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
- [Declared SQLite schema](references/database-schema.md): The CREATE statements of the database as stored in its SQLite catalog, one passage per table.
- [Database snapshot](references/database-snapshot.md): Read-only SQLite file codebase_community.sqlite as inspected by this build.

## Policies

A lookup policy is a measurable test of whether a column pair works as a lookup: each referring row finds exactly one row of the referenced table. A relationship page states for each policy whether its measured counts pass it. Passing means the counts fit; it does not show that the relationship is meant.

- [Pipeline optional lookup policy](policies/pipeline-optional-lookup-v1.md): passing means that a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
- [Pipeline required lookup policy](policies/pipeline-required-lookup-v1.md): passing means that every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.

