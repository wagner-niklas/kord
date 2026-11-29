---
type: reference
title: Original SQLite schema
description: The CREATE TABLE statements of the database's original SQLite file codebase_community.sqlite, from which the PostgreSQL database was made, one passage per table; it declares foreign keys that the PostgreSQL catalog leaves out.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/codebase-community/
'@id': references/original-schema
'@type': Reference
isPartOf: ./
page: references/original-schema.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: original-schema
lifecycle: accepted
passage:
- '@id': references/original-schema#badges
  '@type': Passage
  locator: sqlite_master#badges
  text: "CREATE TABLE badges\n(\n    Id     INTEGER          not null\n        primary key,\n    UserId INTEGER          null,\n    Name   TEXT null,\n    Date   DATETIME     null,\n        foreign key (UserId) references users (Id)\n            on update cascade on delete cascade\n)"
  textKind: verbatim-ddl
  sourceVersion: 92101be6d2a9f6adceea59d38f6d1c556087f9eea1432432a21268cb1348036d
  passageSha256: 0db7633278cc32ba215bfa9c2ea13d6480d2e13fd0802d3b3d9af29098e14bbb
  label: 'Original SQLite schema: badges'
- '@id': references/original-schema#comments
  '@type': Passage
  locator: sqlite_master#comments
  text: "CREATE TABLE comments\n(\n    Id              INTEGER          not null\n        primary key,\n    PostId          INTEGER          null,\n    Score           INTEGER          null,\n    Text            TEXT     null,\n    CreationDate    DATETIME     null,\n    UserId          INTEGER          null,\n    UserDisplayName TEXT null,\n        foreign key (PostId) references posts (Id)\n            on update cascade on delete cascade,\n        foreign key (UserId) references users (Id)\n            on update cascade on delete cascade\n)"
  textKind: verbatim-ddl
  sourceVersion: 92101be6d2a9f6adceea59d38f6d1c556087f9eea1432432a21268cb1348036d
  passageSha256: 8df1a9543f5fd5296445175ffa7d73e94ca7fe7c4f65f4938c0326eb11487d5e
  label: 'Original SQLite schema: comments'
- '@id': references/original-schema#posthistory
  '@type': Passage
  locator: sqlite_master#postHistory
  text: "CREATE TABLE postHistory\n(\n    Id                INTEGER          not null UNIQUE\n        primary key,\n    PostHistoryTypeId INTEGER          null,\n    PostId            INTEGER          null,\n    RevisionGUID      TEXT null,\n    CreationDate      DATETIME     null,\n    UserId            INTEGER          null,\n    Text              TEXT     null,\n    Comment           TEXT         null,\n    UserDisplayName   TEXT null,\n        foreign key (PostId) references posts (Id)\n            on update cascade on delete cascade,\n        foreign key (UserId) references users (Id)\n            on update cascade on delete cascade\n)"
  textKind: verbatim-ddl
  sourceVersion: 92101be6d2a9f6adceea59d38f6d1c556087f9eea1432432a21268cb1348036d
  passageSha256: b3d067f91c0ed5181b3c875b59ae3fb3c79282f23bcd309c57fef690e96ae6e6
  label: 'Original SQLite schema: posthistory'
- '@id': references/original-schema#postlinks
  '@type': Passage
  locator: sqlite_master#postLinks
  text: "CREATE TABLE postLinks\n(\n    Id            INTEGER      not null\n        primary key,\n    CreationDate  DATETIME null,\n    PostId        INTEGER      null,\n    RelatedPostId INTEGER      null,\n    LinkTypeId    INTEGER      null,\n        foreign key (PostId) references posts (Id)\n            on update cascade on delete cascade,\n        foreign key (RelatedPostId) references posts (Id)\n            on update cascade on delete cascade\n)"
  textKind: verbatim-ddl
  sourceVersion: 92101be6d2a9f6adceea59d38f6d1c556087f9eea1432432a21268cb1348036d
  passageSha256: fe61dbd78af105cb635dd7904a6aae826a3b2f1cda92405bafe0af6180d41ffd
  label: 'Original SQLite schema: postlinks'
- '@id': references/original-schema#posts
  '@type': Passage
  locator: sqlite_master#posts
  text: "CREATE TABLE posts\n(\n    Id                    INTEGER          not null UNIQUE\n        primary key,\n    PostTypeId            INTEGER          null,\n    AcceptedAnswerId      INTEGER          null,\n    CreaionDate           DATETIME     null,\n    Score                 INTEGER          null,\n    ViewCount             INTEGER          null,\n    Body                  TEXT     null,\n    OwnerUserId           INTEGER          null,\n    LasActivityDate       DATETIME     null,\n    Title                 TEXT null,\n    Tags                  TEXT null,\n    AnswerCount           INTEGER          null,\n    CommentCount          INTEGER          null,\n    FavoriteCount         INTEGER          null,\n    LastEditorUserId      INTEGER          null,\n    LastEditDate          DATETIME     null,\n    CommunityOwnedDate    DATETIME    null,\n    ParentId              INTEGER          null,\n    ClosedDate            DATETIME     null,\n    OwnerDisplayName      TEXT null,\n    LastEditorDisplayName TEXT null,\n        foreign key (LastEditorUserId) references users (Id)\n            on update cascade on delete cascade,\n        foreign key (OwnerUserId) references users (Id)\n            on update cascade on delete cascade,\n        foreign key (ParentId) references posts (Id)\n            on update cascade on delete cascade\n)"
  textKind: verbatim-ddl
  sourceVersion: 92101be6d2a9f6adceea59d38f6d1c556087f9eea1432432a21268cb1348036d
  passageSha256: 0c20f5454bae12dd2fb3643cd7d8e5d235682c282c4b970724d987e09fc268f0
  label: 'Original SQLite schema: posts'
- '@id': references/original-schema#tags
  '@type': Passage
  locator: sqlite_master#tags
  text: "CREATE TABLE tags\n(\n    Id            INTEGER          not null\n        primary key,\n    TagName       TEXT null,\n    Count         INTEGER          null,\n    ExcerptPostId INTEGER          null,\n    WikiPostId    INTEGER          null,\n    foreign key (ExcerptPostId) references posts (Id)\n        on update cascade on delete cascade\n)"
  textKind: verbatim-ddl
  sourceVersion: 92101be6d2a9f6adceea59d38f6d1c556087f9eea1432432a21268cb1348036d
  passageSha256: adf6cb9ddfbd74bd7d407030ba7f3513ab8bd82265afa81465eacae54896a59c
  label: 'Original SQLite schema: tags'
- '@id': references/original-schema#users
  '@type': Passage
  locator: sqlite_master#users
  text: "CREATE TABLE users\n(\n    Id              INTEGER          not null UNIQUE\n        primary key,\n    Reputation      INTEGER          null,\n    CreationDate    DATETIME     null,\n    DisplayName     TEXT null,\n    LastAccessDate  DATETIME     null,\n    WebsiteUrl      TEXT null,\n    Location        TEXT null,\n    AboutMe         TEXT     null,\n    Views           INTEGER          null,\n    UpVotes         INTEGER          null,\n    DownVotes       INTEGER          null,\n    AccountId       INTEGER          null,\n    Age             INTEGER          null,\n    ProfileImageUrl TEXT null\n)"
  textKind: verbatim-ddl
  sourceVersion: 92101be6d2a9f6adceea59d38f6d1c556087f9eea1432432a21268cb1348036d
  passageSha256: 1d282f82b0d658adc678a19d762f166e003f6c6dd1901619294bd2a3e3441d62
  label: 'Original SQLite schema: users'
- '@id': references/original-schema#votes
  '@type': Passage
  locator: sqlite_master#votes
  text: "CREATE TABLE votes\n(\n    Id           INTEGER  not null\n        primary key,\n    PostId       INTEGER  null,\n    VoteTypeId   INTEGER  null,\n    CreationDate DATE null,\n    UserId       INTEGER  null,\n    BountyAmount INTEGER  null,\n        foreign key (PostId) references posts (Id)\n            on update cascade on delete cascade,\n        foreign key (UserId) references users (Id)\n            on update cascade on delete cascade\n)"
  textKind: verbatim-ddl
  sourceVersion: 92101be6d2a9f6adceea59d38f6d1c556087f9eea1432432a21268cb1348036d
  passageSha256: 11a280a8a8fb5906f9922c10fb408a7bb38a7d549a5596db8479d9035398c7ac
  label: 'Original SQLite schema: votes'
---

# Original SQLite schema

## badges

Locator: `sqlite_master#badges`

```text
CREATE TABLE badges
(
    Id     INTEGER          not null
        primary key,
    UserId INTEGER          null,
    Name   TEXT null,
    Date   DATETIME     null,
        foreign key (UserId) references users (Id)
            on update cascade on delete cascade
)
```

## comments

Locator: `sqlite_master#comments`

```text
CREATE TABLE comments
(
    Id              INTEGER          not null
        primary key,
    PostId          INTEGER          null,
    Score           INTEGER          null,
    Text            TEXT     null,
    CreationDate    DATETIME     null,
    UserId          INTEGER          null,
    UserDisplayName TEXT null,
        foreign key (PostId) references posts (Id)
            on update cascade on delete cascade,
        foreign key (UserId) references users (Id)
            on update cascade on delete cascade
)
```

## posthistory

Locator: `sqlite_master#postHistory`

```text
CREATE TABLE postHistory
(
    Id                INTEGER          not null UNIQUE
        primary key,
    PostHistoryTypeId INTEGER          null,
    PostId            INTEGER          null,
    RevisionGUID      TEXT null,
    CreationDate      DATETIME     null,
    UserId            INTEGER          null,
    Text              TEXT     null,
    Comment           TEXT         null,
    UserDisplayName   TEXT null,
        foreign key (PostId) references posts (Id)
            on update cascade on delete cascade,
        foreign key (UserId) references users (Id)
            on update cascade on delete cascade
)
```

## postlinks

Locator: `sqlite_master#postLinks`

```text
CREATE TABLE postLinks
(
    Id            INTEGER      not null
        primary key,
    CreationDate  DATETIME null,
    PostId        INTEGER      null,
    RelatedPostId INTEGER      null,
    LinkTypeId    INTEGER      null,
        foreign key (PostId) references posts (Id)
            on update cascade on delete cascade,
        foreign key (RelatedPostId) references posts (Id)
            on update cascade on delete cascade
)
```

## posts

Locator: `sqlite_master#posts`

```text
CREATE TABLE posts
(
    Id                    INTEGER          not null UNIQUE
        primary key,
    PostTypeId            INTEGER          null,
    AcceptedAnswerId      INTEGER          null,
    CreaionDate           DATETIME     null,
    Score                 INTEGER          null,
    ViewCount             INTEGER          null,
    Body                  TEXT     null,
    OwnerUserId           INTEGER          null,
    LasActivityDate       DATETIME     null,
    Title                 TEXT null,
    Tags                  TEXT null,
    AnswerCount           INTEGER          null,
    CommentCount          INTEGER          null,
    FavoriteCount         INTEGER          null,
    LastEditorUserId      INTEGER          null,
    LastEditDate          DATETIME     null,
    CommunityOwnedDate    DATETIME    null,
    ParentId              INTEGER          null,
    ClosedDate            DATETIME     null,
    OwnerDisplayName      TEXT null,
    LastEditorDisplayName TEXT null,
        foreign key (LastEditorUserId) references users (Id)
            on update cascade on delete cascade,
        foreign key (OwnerUserId) references users (Id)
            on update cascade on delete cascade,
        foreign key (ParentId) references posts (Id)
            on update cascade on delete cascade
)
```

## tags

Locator: `sqlite_master#tags`

```text
CREATE TABLE tags
(
    Id            INTEGER          not null
        primary key,
    TagName       TEXT null,
    Count         INTEGER          null,
    ExcerptPostId INTEGER          null,
    WikiPostId    INTEGER          null,
    foreign key (ExcerptPostId) references posts (Id)
        on update cascade on delete cascade
)
```

## users

Locator: `sqlite_master#users`

```text
CREATE TABLE users
(
    Id              INTEGER          not null UNIQUE
        primary key,
    Reputation      INTEGER          null,
    CreationDate    DATETIME     null,
    DisplayName     TEXT null,
    LastAccessDate  DATETIME     null,
    WebsiteUrl      TEXT null,
    Location        TEXT null,
    AboutMe         TEXT     null,
    Views           INTEGER          null,
    UpVotes         INTEGER          null,
    DownVotes       INTEGER          null,
    AccountId       INTEGER          null,
    Age             INTEGER          null,
    ProfileImageUrl TEXT null
)
```

## votes

Locator: `sqlite_master#votes`

```text
CREATE TABLE votes
(
    Id           INTEGER  not null
        primary key,
    PostId       INTEGER  null,
    VoteTypeId   INTEGER  null,
    CreationDate DATE null,
    UserId       INTEGER  null,
    BountyAmount INTEGER  null,
        foreign key (PostId) references posts (Id)
            on update cascade on delete cascade,
        foreign key (UserId) references users (Id)
            on update cascade on delete cascade
)
```
