---
okf_version: '0.3'
title: bird-mini-dev-postgresql codebase_community
description: Knowledge bundle for writing SQL against the PostgreSQL database codebase_community (bird-mini-dev-postgresql), built automatically from its schema, data and documentation.
license: CC-BY-SA-4.0
---

# codebase_community

Automatically built bundle for `codebase_community` (bird-mini-dev-postgresql). SQL dialect: PostgreSQL. Model proposals are published as candidates with their status; there was no independent human review. The same records are an RDF graph (`graph/context.ttl`, written once the bundle is validated) and, as a conceptual model in RDF/OWL terms, with a class per table and a property per relationship and column ([graph/conceptual-model.ttl](graph/conceptual-model.ttl)).

## Tables

| Table | Rows | One row is |
|---|---|---|
| [`badges`](tables/badges.md) | 79851 | A single row represents a badge awarded to a user, identified by a unique badge Id, with the user's Id, the badge name, and the date the badge was obtained. (candidate) |
| [`comments`](tables/comments.md) | 174285 | A single row represents one comment made on a post in the community. (candidate) |
| [`posthistory`](tables/posthistory.md) | 303155 | Each row records one event in the history of a post, such as its initial creation, an edit, or a tag change, identified by a post history type and associated with a revision. (candidate) |
| [`postlinks`](tables/postlinks.md) | 11102 | A row represents a link from one post (PostId) to another post (RelatedPostId) of a specific link type, created at a specific time. (candidate) |
| [`posts`](tables/posts.md) | 91966 | Each row represents a single post in the codebase community, which can be a question, an answer, or another post type. (candidate) |
| [`tags`](tables/tags.md) | 1032 | A row represents a single tag used in the community, with its name, usage count, and optional links to its excerpt and wiki posts. (candidate) |
| [`users`](tables/users.md) | 40325 | Each row represents a user account in the codebase community, including their profile, activity, and voting statistics. (candidate) |
| [`votes`](tables/votes.md) | 38930 | A single row represents a vote cast on a post, optionally by a user, with a vote type and creation date, and possibly a bounty amount. (candidate) |

## Mappings

Relationships between tables: which column refers to which.

- [badges.userid → users.id](mappings/badges-userid-to-users.md) (accepted, declared)
- [comments.postid → posts.id](mappings/comments-postid-to-posts.md) (accepted, original-schema)
- [comments.userid → users.id](mappings/comments-userid-to-users.md) (accepted, declared)
- [posthistory.postid → posts.id](mappings/posthistory-postid-to-posts.md) (accepted, original-schema)
- [posthistory.userid → users.id](mappings/posthistory-userid-to-users.md) (accepted, declared)
- [postlinks.postid → posts.id](mappings/postlinks-postid-to-posts.md) (accepted, original-schema)
- [postlinks.relatedpostid → posts.id](mappings/postlinks-relatedpostid-to-posts.md) (accepted, original-schema)
- [posts.lasteditoruserid → users.id](mappings/posts-lasteditoruserid-to-users.md) (accepted, declared)
- [posts.owneruserid → users.id](mappings/posts-owneruserid-to-users.md) (accepted, declared)
- [posts.parentid → posts.id](mappings/posts-parentid-to-posts.md) (accepted, original-schema)
- [tags.excerptpostid → posts.id](mappings/tags-excerptpostid-to-posts.md) (accepted, original-schema)
- [tags.wikipostid → posts.id](mappings/tags-wikipostid-to-posts.md) (candidate, data-proposal)
- [votes.postid → posts.id](mappings/votes-postid-to-posts.md) (accepted, declared)
- [votes.userid → users.id](mappings/votes-userid-to-users.md) (accepted, declared)

## Concepts

- [badge](concepts/badge.md) (candidate): A badge is an award given to a user on a date, identified by a unique Id.
- [comment](concepts/comment.md) (candidate): A comment is a text posted on a post by a user on a creation date, with a score.
- [creation date](concepts/creation-date.md) (candidate): The date and time when a record was created, recorded for comments, post history, users, and votes.
- [post](concepts/post.md) (candidate): A post in the codebase community, identified by posts.Id, referenced by comments, postHistory, postLinks, tags, and votes.
- [post history event](concepts/post-history-event.md) (candidate): A post history event is a record of an action on a post, such as creation or edit, associated with a revision and a user.
- [post link](concepts/post-link.md) (candidate): A post link is a typed link from one post to another post, created at a specific time.
- [score](concepts/score.md) (candidate): A numeric rating score recorded for comments and posts.
- [tag](concepts/tag.md) (candidate): A tag is a label used in the community, with a name, usage count, and optional links to its excerpt and wiki posts.
- [user](concepts/user.md) (candidate): A user account in the codebase community, identified by users.Id, referenced by badges, comments, postHistory, posts, and votes.
- [vote](concepts/vote.md) (candidate): A vote is a cast on a post by a user, with a vote type, creation date, and possibly a bounty amount.

## Rules

Documented calculations, categories and thresholds.

- [age range classification](rules/age-range-classification.md) (candidate): teenager: 13-18; adult: 19-65; elder: > 65
- [negative comment](rules/negative-comment.md) (candidate): The score less than 60 refers that the comment is a negative comment.
- [positive comment](rules/positive-comment.md) (candidate): The score more than 60 refers that the comment is a positive comment.

## References

- [Database description files](references/database-description.md): The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
- [Declared PostgreSQL schema](references/database-schema.md): The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
- [Database snapshot](references/database-snapshot.md): Read-only PostgreSQL database public as inspected by this build.
- [Original SQLite schema](references/original-schema.md): The CREATE TABLE statements of the database's original SQLite file codebase_community.sqlite, from which the PostgreSQL database was made, one passage per table; it declares foreign keys that the PostgreSQL catalog leaves out.

## Policies

A lookup policy is a measurable test of whether a column pair works as a lookup: each referring row finds exactly one row of the referenced table. A relationship page states for each policy whether its measured counts pass it. Passing means the counts fit; it does not show that the relationship is meant.

- [Pipeline optional lookup policy](policies/pipeline-optional-lookup-v1.md): passing means that a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
- [Pipeline required lookup policy](policies/pipeline-required-lookup-v1.md): passing means that every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.

