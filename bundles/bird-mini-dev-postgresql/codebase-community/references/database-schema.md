---
type: reference
title: Declared PostgreSQL schema
description: The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/codebase-community/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#badges
  '@type': Passage
  locator: information_schema.columns#badges
  text: "CREATE TABLE \"badges\" (\n    \"id\" bigint NOT NULL,\n    \"userid\" bigint,\n    \"name\" text,\n    \"date\" timestamp with time zone,\n    PRIMARY KEY (\"id\"),\n    FOREIGN KEY (\"userid\") REFERENCES \"users\" (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: d16b447507efd3c42a65c17bcaaa37a123215d9e21438cf764c06ea37c3e8528
  passageSha256: e32d28a26bd0e6df186507f463caa5aaf200c8c944c9142974db1ea83c36fdba
  label: 'Declared PostgreSQL schema: badges'
- '@id': references/database-schema#comments
  '@type': Passage
  locator: information_schema.columns#comments
  text: "CREATE TABLE \"comments\" (\n    \"id\" bigint NOT NULL,\n    \"postid\" bigint,\n    \"score\" bigint,\n    \"text\" text,\n    \"creationdate\" timestamp with time zone,\n    \"userid\" bigint,\n    \"userdisplayname\" text,\n    PRIMARY KEY (\"id\"),\n    FOREIGN KEY (\"userid\") REFERENCES \"users\" (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: d16b447507efd3c42a65c17bcaaa37a123215d9e21438cf764c06ea37c3e8528
  passageSha256: 7b21d0831f7c4a4829738f49523ef447ba3e5a70db48c8083929fa0b556213d9
  label: 'Declared PostgreSQL schema: comments'
- '@id': references/database-schema#posthistory
  '@type': Passage
  locator: information_schema.columns#posthistory
  text: "CREATE TABLE \"posthistory\" (\n    \"id\" bigint NOT NULL,\n    \"posthistorytypeid\" bigint,\n    \"postid\" bigint,\n    \"revisionguid\" text,\n    \"creationdate\" timestamp with time zone,\n    \"userid\" bigint,\n    \"text\" text,\n    \"comment\" text,\n    \"userdisplayname\" text,\n    PRIMARY KEY (\"id\"),\n    FOREIGN KEY (\"userid\") REFERENCES \"users\" (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: d16b447507efd3c42a65c17bcaaa37a123215d9e21438cf764c06ea37c3e8528
  passageSha256: 4a3f4c51804574c9d9b20c130860aaa285fef593ce1ea8e57f74c1889f657554
  label: 'Declared PostgreSQL schema: posthistory'
- '@id': references/database-schema#postlinks
  '@type': Passage
  locator: information_schema.columns#postlinks
  text: "CREATE TABLE \"postlinks\" (\n    \"id\" bigint NOT NULL,\n    \"creationdate\" timestamp with time zone,\n    \"postid\" bigint,\n    \"relatedpostid\" bigint,\n    \"linktypeid\" bigint,\n    PRIMARY KEY (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: d16b447507efd3c42a65c17bcaaa37a123215d9e21438cf764c06ea37c3e8528
  passageSha256: b692edf19494534fd54a67f54bdc77911401114b7eb894bcc146777c533469a6
  label: 'Declared PostgreSQL schema: postlinks'
- '@id': references/database-schema#posts
  '@type': Passage
  locator: information_schema.columns#posts
  text: "CREATE TABLE \"posts\" (\n    \"id\" bigint NOT NULL,\n    \"posttypeid\" bigint,\n    \"acceptedanswerid\" bigint,\n    \"creaiondate\" timestamp with time zone,\n    \"score\" bigint,\n    \"viewcount\" bigint,\n    \"body\" text,\n    \"owneruserid\" bigint,\n    \"lasactivitydate\" timestamp with time zone,\n    \"title\" text,\n    \"tags\" text,\n    \"answercount\" bigint,\n    \"commentcount\" bigint,\n    \"favoritecount\" bigint,\n    \"lasteditoruserid\" bigint,\n    \"lasteditdate\" timestamp with time zone,\n    \"communityowneddate\" timestamp with time zone,\n    \"parentid\" bigint,\n    \"closeddate\" timestamp with time zone,\n    \"ownerdisplayname\" text,\n    \"lasteditordisplayname\" text,\n    PRIMARY KEY (\"id\"),\n    FOREIGN KEY (\"lasteditoruserid\") REFERENCES \"users\" (\"id\"),\n    FOREIGN KEY (\"owneruserid\") REFERENCES \"users\" (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: d16b447507efd3c42a65c17bcaaa37a123215d9e21438cf764c06ea37c3e8528
  passageSha256: b262333b7f4f54bed15c75a3e7a3d3e8bce09a976399940648bbc1d1d148d940
  label: 'Declared PostgreSQL schema: posts'
- '@id': references/database-schema#tags
  '@type': Passage
  locator: information_schema.columns#tags
  text: "CREATE TABLE \"tags\" (\n    \"id\" bigint NOT NULL,\n    \"tagname\" text,\n    \"count\" bigint,\n    \"excerptpostid\" bigint,\n    \"wikipostid\" bigint,\n    PRIMARY KEY (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: d16b447507efd3c42a65c17bcaaa37a123215d9e21438cf764c06ea37c3e8528
  passageSha256: 6fd885f06792048dceee95103e5c800320340fcaebd712d00cadaba8d6d4ad99
  label: 'Declared PostgreSQL schema: tags'
- '@id': references/database-schema#users
  '@type': Passage
  locator: information_schema.columns#users
  text: "CREATE TABLE \"users\" (\n    \"id\" bigint NOT NULL,\n    \"reputation\" bigint,\n    \"creationdate\" timestamp with time zone,\n    \"displayname\" text,\n    \"lastaccessdate\" timestamp with time zone,\n    \"websiteurl\" text,\n    \"location\" text,\n    \"aboutme\" text,\n    \"views\" bigint,\n    \"upvotes\" bigint,\n    \"downvotes\" bigint,\n    \"accountid\" bigint,\n    \"age\" bigint,\n    \"profileimageurl\" text,\n    PRIMARY KEY (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: d16b447507efd3c42a65c17bcaaa37a123215d9e21438cf764c06ea37c3e8528
  passageSha256: aa5393e412417dc89f7b31aee4b84bdc832187760b8ce83a1843b3b369abe72b
  label: 'Declared PostgreSQL schema: users'
- '@id': references/database-schema#votes
  '@type': Passage
  locator: information_schema.columns#votes
  text: "CREATE TABLE \"votes\" (\n    \"id\" bigint NOT NULL,\n    \"postid\" bigint,\n    \"votetypeid\" bigint,\n    \"creationdate\" date,\n    \"userid\" bigint,\n    \"bountyamount\" bigint,\n    PRIMARY KEY (\"id\"),\n    FOREIGN KEY (\"postid\") REFERENCES \"posts\" (\"id\"),\n    FOREIGN KEY (\"userid\") REFERENCES \"users\" (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: d16b447507efd3c42a65c17bcaaa37a123215d9e21438cf764c06ea37c3e8528
  passageSha256: 19f0c6604a288dc2c9e74c3bf4cab5e0c467f55f28a770607a7f49beb0d9d1c3
  label: 'Declared PostgreSQL schema: votes'
---

# Declared PostgreSQL schema

## badges

Locator: `information_schema.columns#badges`

```text
CREATE TABLE "badges" (
    "id" bigint NOT NULL,
    "userid" bigint,
    "name" text,
    "date" timestamp with time zone,
    PRIMARY KEY ("id"),
    FOREIGN KEY ("userid") REFERENCES "users" ("id")
)
```

## comments

Locator: `information_schema.columns#comments`

```text
CREATE TABLE "comments" (
    "id" bigint NOT NULL,
    "postid" bigint,
    "score" bigint,
    "text" text,
    "creationdate" timestamp with time zone,
    "userid" bigint,
    "userdisplayname" text,
    PRIMARY KEY ("id"),
    FOREIGN KEY ("userid") REFERENCES "users" ("id")
)
```

## posthistory

Locator: `information_schema.columns#posthistory`

```text
CREATE TABLE "posthistory" (
    "id" bigint NOT NULL,
    "posthistorytypeid" bigint,
    "postid" bigint,
    "revisionguid" text,
    "creationdate" timestamp with time zone,
    "userid" bigint,
    "text" text,
    "comment" text,
    "userdisplayname" text,
    PRIMARY KEY ("id"),
    FOREIGN KEY ("userid") REFERENCES "users" ("id")
)
```

## postlinks

Locator: `information_schema.columns#postlinks`

```text
CREATE TABLE "postlinks" (
    "id" bigint NOT NULL,
    "creationdate" timestamp with time zone,
    "postid" bigint,
    "relatedpostid" bigint,
    "linktypeid" bigint,
    PRIMARY KEY ("id")
)
```

## posts

Locator: `information_schema.columns#posts`

```text
CREATE TABLE "posts" (
    "id" bigint NOT NULL,
    "posttypeid" bigint,
    "acceptedanswerid" bigint,
    "creaiondate" timestamp with time zone,
    "score" bigint,
    "viewcount" bigint,
    "body" text,
    "owneruserid" bigint,
    "lasactivitydate" timestamp with time zone,
    "title" text,
    "tags" text,
    "answercount" bigint,
    "commentcount" bigint,
    "favoritecount" bigint,
    "lasteditoruserid" bigint,
    "lasteditdate" timestamp with time zone,
    "communityowneddate" timestamp with time zone,
    "parentid" bigint,
    "closeddate" timestamp with time zone,
    "ownerdisplayname" text,
    "lasteditordisplayname" text,
    PRIMARY KEY ("id"),
    FOREIGN KEY ("lasteditoruserid") REFERENCES "users" ("id"),
    FOREIGN KEY ("owneruserid") REFERENCES "users" ("id")
)
```

## tags

Locator: `information_schema.columns#tags`

```text
CREATE TABLE "tags" (
    "id" bigint NOT NULL,
    "tagname" text,
    "count" bigint,
    "excerptpostid" bigint,
    "wikipostid" bigint,
    PRIMARY KEY ("id")
)
```

## users

Locator: `information_schema.columns#users`

```text
CREATE TABLE "users" (
    "id" bigint NOT NULL,
    "reputation" bigint,
    "creationdate" timestamp with time zone,
    "displayname" text,
    "lastaccessdate" timestamp with time zone,
    "websiteurl" text,
    "location" text,
    "aboutme" text,
    "views" bigint,
    "upvotes" bigint,
    "downvotes" bigint,
    "accountid" bigint,
    "age" bigint,
    "profileimageurl" text,
    PRIMARY KEY ("id")
)
```

## votes

Locator: `information_schema.columns#votes`

```text
CREATE TABLE "votes" (
    "id" bigint NOT NULL,
    "postid" bigint,
    "votetypeid" bigint,
    "creationdate" date,
    "userid" bigint,
    "bountyamount" bigint,
    PRIMARY KEY ("id"),
    FOREIGN KEY ("postid") REFERENCES "posts" ("id"),
    FOREIGN KEY ("userid") REFERENCES "users" ("id")
)
```
