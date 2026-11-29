---
type: reference
title: Declared MySQL schema
description: The CREATE TABLE statements of the database, read from its MySQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/codebase-community/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#badges
  '@type': Passage
  locator: SHOW CREATE TABLE#badges
  text: "CREATE TABLE `badges` (\n  `Id` int NOT NULL,\n  `UserId` int DEFAULT NULL,\n  `Name` text,\n  `Date` datetime DEFAULT NULL,\n  PRIMARY KEY (`Id`),\n  KEY `UserId` (`UserId`),\n  CONSTRAINT `badges_ibfk_1` FOREIGN KEY (`UserId`) REFERENCES `users` (`Id`) ON DELETE CASCADE ON UPDATE CASCADE\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 466fdfdfa4748dbc16d6f8128ec0f3be29d25a0e6f01acaa422ccda7f8d90c3b
  passageSha256: 7f5050412878b64458d7492a57ad3546e2eca30e234e50cb927bae0498853743
  label: 'Declared MySQL schema: badges'
- '@id': references/database-schema#comments
  '@type': Passage
  locator: SHOW CREATE TABLE#comments
  text: "CREATE TABLE `comments` (\n  `Id` int NOT NULL,\n  `PostId` int DEFAULT NULL,\n  `Score` int DEFAULT NULL,\n  `Text` text,\n  `CreationDate` datetime DEFAULT NULL,\n  `UserId` int DEFAULT NULL,\n  `UserDisplayName` text,\n  PRIMARY KEY (`Id`),\n  KEY `PostId` (`PostId`),\n  KEY `UserId` (`UserId`),\n  CONSTRAINT `comments_ibfk_1` FOREIGN KEY (`PostId`) REFERENCES `posts` (`Id`) ON DELETE CASCADE ON UPDATE CASCADE,\n  CONSTRAINT `comments_ibfk_2` FOREIGN KEY (`UserId`) REFERENCES `users` (`Id`) ON DELETE CASCADE ON UPDATE CASCADE\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 466fdfdfa4748dbc16d6f8128ec0f3be29d25a0e6f01acaa422ccda7f8d90c3b
  passageSha256: 442ac050164f4bb5dfa625433f488e446d19a8c575684fceabe0e88b1461f900
  label: 'Declared MySQL schema: comments'
- '@id': references/database-schema#posthistory
  '@type': Passage
  locator: SHOW CREATE TABLE#postHistory
  text: "CREATE TABLE `postHistory` (\n  `Id` int NOT NULL,\n  `PostHistoryTypeId` int DEFAULT NULL,\n  `PostId` int DEFAULT NULL,\n  `RevisionGUID` text,\n  `CreationDate` datetime DEFAULT NULL,\n  `UserId` int DEFAULT NULL,\n  `Text` text,\n  `Comment` text,\n  `UserDisplayName` text,\n  PRIMARY KEY (`Id`),\n  UNIQUE KEY `Id` (`Id`),\n  KEY `PostId` (`PostId`),\n  KEY `UserId` (`UserId`),\n  CONSTRAINT `posthistory_ibfk_1` FOREIGN KEY (`PostId`) REFERENCES `posts` (`Id`) ON DELETE CASCADE ON UPDATE CASCADE,\n  CONSTRAINT `posthistory_ibfk_2` FOREIGN KEY (`UserId`) REFERENCES `users` (`Id`) ON DELETE CASCADE ON UPDATE CASCADE\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 466fdfdfa4748dbc16d6f8128ec0f3be29d25a0e6f01acaa422ccda7f8d90c3b
  passageSha256: 3ebe3a7e1dd88b7d0cbec1bbd3c5b570f7af1273f3cd4b2034fc65680db42f59
  label: 'Declared MySQL schema: posthistory'
- '@id': references/database-schema#postlinks
  '@type': Passage
  locator: SHOW CREATE TABLE#postLinks
  text: "CREATE TABLE `postLinks` (\n  `Id` int NOT NULL,\n  `CreationDate` datetime DEFAULT NULL,\n  `PostId` int DEFAULT NULL,\n  `RelatedPostId` int DEFAULT NULL,\n  `LinkTypeId` int DEFAULT NULL,\n  PRIMARY KEY (`Id`),\n  KEY `PostId` (`PostId`),\n  KEY `RelatedPostId` (`RelatedPostId`),\n  CONSTRAINT `postlinks_ibfk_1` FOREIGN KEY (`PostId`) REFERENCES `posts` (`Id`) ON DELETE CASCADE ON UPDATE CASCADE,\n  CONSTRAINT `postlinks_ibfk_2` FOREIGN KEY (`RelatedPostId`) REFERENCES `posts` (`Id`) ON DELETE CASCADE ON UPDATE CASCADE\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 466fdfdfa4748dbc16d6f8128ec0f3be29d25a0e6f01acaa422ccda7f8d90c3b
  passageSha256: 7503a070c357a25ae962fcec88250f15bd9f79e211f5829b48d9ae512f211026
  label: 'Declared MySQL schema: postlinks'
- '@id': references/database-schema#posts
  '@type': Passage
  locator: SHOW CREATE TABLE#posts
  text: "CREATE TABLE `posts` (\n  `Id` int NOT NULL,\n  `PostTypeId` int DEFAULT NULL,\n  `AcceptedAnswerId` int DEFAULT NULL,\n  `CreaionDate` datetime DEFAULT NULL,\n  `Score` int DEFAULT NULL,\n  `ViewCount` int DEFAULT NULL,\n  `Body` text,\n  `OwnerUserId` int DEFAULT NULL,\n  `LasActivityDate` datetime DEFAULT NULL,\n  `Title` text,\n  `Tags` text,\n  `AnswerCount` int DEFAULT NULL,\n  `CommentCount` int DEFAULT NULL,\n  `FavoriteCount` int DEFAULT NULL,\n  `LastEditorUserId` int DEFAULT NULL,\n  `LastEditDate` datetime DEFAULT NULL,\n  `CommunityOwnedDate` datetime DEFAULT NULL,\n  `ParentId` int DEFAULT NULL,\n  `ClosedDate` datetime DEFAULT NULL,\n  `OwnerDisplayName` text,\n  `LastEditorDisplayName` text,\n  PRIMARY KEY (`Id`),\n  UNIQUE KEY `Id` (`Id`),\n  KEY `LastEditorUserId` (`LastEditorUserId`),\n  KEY `OwnerUserId` (`OwnerUserId`),\n  KEY `ParentId` (`ParentId`),\n  CONSTRAINT `posts_ibfk_1` FOREIGN KEY (`LastEditorUserId`) REFERENCES `users` (`Id`) ON DELETE CASCADE ON UPDATE CASCADE,\n  CONSTRAINT `posts_ibfk_2` FOREIGN KEY (`OwnerUserId`) REFERENCES `users` (`Id`) ON DELETE CASCADE ON UPDATE CASCADE,\n  CONSTRAINT `posts_ibfk_3` FOREIGN KEY (`ParentId`) REFERENCES `posts` (`Id`) ON DELETE CASCADE ON UPDATE CASCADE\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 466fdfdfa4748dbc16d6f8128ec0f3be29d25a0e6f01acaa422ccda7f8d90c3b
  passageSha256: d75a76b21d7ed4dbf6bad7b128ad13a4c0a1ff797dab704d9d1ea24335255974
  label: 'Declared MySQL schema: posts'
- '@id': references/database-schema#tags
  '@type': Passage
  locator: SHOW CREATE TABLE#tags
  text: "CREATE TABLE `tags` (\n  `Id` int NOT NULL,\n  `TagName` text,\n  `Count` int DEFAULT NULL,\n  `ExcerptPostId` int DEFAULT NULL,\n  `WikiPostId` int DEFAULT NULL,\n  PRIMARY KEY (`Id`),\n  KEY `ExcerptPostId` (`ExcerptPostId`),\n  CONSTRAINT `tags_ibfk_1` FOREIGN KEY (`ExcerptPostId`) REFERENCES `posts` (`Id`) ON DELETE CASCADE ON UPDATE CASCADE\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 466fdfdfa4748dbc16d6f8128ec0f3be29d25a0e6f01acaa422ccda7f8d90c3b
  passageSha256: 071530c68738e4c82046c1e81d5d7212341499c29ea66cdd031dce5dd1cc171f
  label: 'Declared MySQL schema: tags'
- '@id': references/database-schema#users
  '@type': Passage
  locator: SHOW CREATE TABLE#users
  text: "CREATE TABLE `users` (\n  `Id` int NOT NULL,\n  `Reputation` int DEFAULT NULL,\n  `CreationDate` datetime DEFAULT NULL,\n  `DisplayName` text,\n  `LastAccessDate` datetime DEFAULT NULL,\n  `WebsiteUrl` text,\n  `Location` text,\n  `AboutMe` text,\n  `Views` int DEFAULT NULL,\n  `UpVotes` int DEFAULT NULL,\n  `DownVotes` int DEFAULT NULL,\n  `AccountId` int DEFAULT NULL,\n  `Age` int DEFAULT NULL,\n  `ProfileImageUrl` text,\n  PRIMARY KEY (`Id`),\n  UNIQUE KEY `Id` (`Id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 466fdfdfa4748dbc16d6f8128ec0f3be29d25a0e6f01acaa422ccda7f8d90c3b
  passageSha256: 384a497a45f1ec3c3080d722917e8c859796d3aedb3e8f6515189ee3fb3d84dc
  label: 'Declared MySQL schema: users'
- '@id': references/database-schema#votes
  '@type': Passage
  locator: SHOW CREATE TABLE#votes
  text: "CREATE TABLE `votes` (\n  `Id` int NOT NULL,\n  `PostId` int DEFAULT NULL,\n  `VoteTypeId` int DEFAULT NULL,\n  `CreationDate` date DEFAULT NULL,\n  `UserId` int DEFAULT NULL,\n  `BountyAmount` int DEFAULT NULL,\n  PRIMARY KEY (`Id`),\n  KEY `PostId` (`PostId`),\n  KEY `UserId` (`UserId`),\n  CONSTRAINT `votes_ibfk_1` FOREIGN KEY (`PostId`) REFERENCES `posts` (`Id`) ON DELETE CASCADE ON UPDATE CASCADE,\n  CONSTRAINT `votes_ibfk_2` FOREIGN KEY (`UserId`) REFERENCES `users` (`Id`) ON DELETE CASCADE ON UPDATE CASCADE\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 466fdfdfa4748dbc16d6f8128ec0f3be29d25a0e6f01acaa422ccda7f8d90c3b
  passageSha256: a5f8a89e96edd14dce438aa2ce14eb96ddf20787b4f2ab14acda69ce2e8174ad
  label: 'Declared MySQL schema: votes'
---

# Declared MySQL schema

## badges

Locator: `SHOW CREATE TABLE#badges`

```text
CREATE TABLE `badges` (
  `Id` int NOT NULL,
  `UserId` int DEFAULT NULL,
  `Name` text,
  `Date` datetime DEFAULT NULL,
  PRIMARY KEY (`Id`),
  KEY `UserId` (`UserId`),
  CONSTRAINT `badges_ibfk_1` FOREIGN KEY (`UserId`) REFERENCES `users` (`Id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## comments

Locator: `SHOW CREATE TABLE#comments`

```text
CREATE TABLE `comments` (
  `Id` int NOT NULL,
  `PostId` int DEFAULT NULL,
  `Score` int DEFAULT NULL,
  `Text` text,
  `CreationDate` datetime DEFAULT NULL,
  `UserId` int DEFAULT NULL,
  `UserDisplayName` text,
  PRIMARY KEY (`Id`),
  KEY `PostId` (`PostId`),
  KEY `UserId` (`UserId`),
  CONSTRAINT `comments_ibfk_1` FOREIGN KEY (`PostId`) REFERENCES `posts` (`Id`) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT `comments_ibfk_2` FOREIGN KEY (`UserId`) REFERENCES `users` (`Id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## posthistory

Locator: `SHOW CREATE TABLE#postHistory`

```text
CREATE TABLE `postHistory` (
  `Id` int NOT NULL,
  `PostHistoryTypeId` int DEFAULT NULL,
  `PostId` int DEFAULT NULL,
  `RevisionGUID` text,
  `CreationDate` datetime DEFAULT NULL,
  `UserId` int DEFAULT NULL,
  `Text` text,
  `Comment` text,
  `UserDisplayName` text,
  PRIMARY KEY (`Id`),
  UNIQUE KEY `Id` (`Id`),
  KEY `PostId` (`PostId`),
  KEY `UserId` (`UserId`),
  CONSTRAINT `posthistory_ibfk_1` FOREIGN KEY (`PostId`) REFERENCES `posts` (`Id`) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT `posthistory_ibfk_2` FOREIGN KEY (`UserId`) REFERENCES `users` (`Id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## postlinks

Locator: `SHOW CREATE TABLE#postLinks`

```text
CREATE TABLE `postLinks` (
  `Id` int NOT NULL,
  `CreationDate` datetime DEFAULT NULL,
  `PostId` int DEFAULT NULL,
  `RelatedPostId` int DEFAULT NULL,
  `LinkTypeId` int DEFAULT NULL,
  PRIMARY KEY (`Id`),
  KEY `PostId` (`PostId`),
  KEY `RelatedPostId` (`RelatedPostId`),
  CONSTRAINT `postlinks_ibfk_1` FOREIGN KEY (`PostId`) REFERENCES `posts` (`Id`) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT `postlinks_ibfk_2` FOREIGN KEY (`RelatedPostId`) REFERENCES `posts` (`Id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## posts

Locator: `SHOW CREATE TABLE#posts`

```text
CREATE TABLE `posts` (
  `Id` int NOT NULL,
  `PostTypeId` int DEFAULT NULL,
  `AcceptedAnswerId` int DEFAULT NULL,
  `CreaionDate` datetime DEFAULT NULL,
  `Score` int DEFAULT NULL,
  `ViewCount` int DEFAULT NULL,
  `Body` text,
  `OwnerUserId` int DEFAULT NULL,
  `LasActivityDate` datetime DEFAULT NULL,
  `Title` text,
  `Tags` text,
  `AnswerCount` int DEFAULT NULL,
  `CommentCount` int DEFAULT NULL,
  `FavoriteCount` int DEFAULT NULL,
  `LastEditorUserId` int DEFAULT NULL,
  `LastEditDate` datetime DEFAULT NULL,
  `CommunityOwnedDate` datetime DEFAULT NULL,
  `ParentId` int DEFAULT NULL,
  `ClosedDate` datetime DEFAULT NULL,
  `OwnerDisplayName` text,
  `LastEditorDisplayName` text,
  PRIMARY KEY (`Id`),
  UNIQUE KEY `Id` (`Id`),
  KEY `LastEditorUserId` (`LastEditorUserId`),
  KEY `OwnerUserId` (`OwnerUserId`),
  KEY `ParentId` (`ParentId`),
  CONSTRAINT `posts_ibfk_1` FOREIGN KEY (`LastEditorUserId`) REFERENCES `users` (`Id`) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT `posts_ibfk_2` FOREIGN KEY (`OwnerUserId`) REFERENCES `users` (`Id`) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT `posts_ibfk_3` FOREIGN KEY (`ParentId`) REFERENCES `posts` (`Id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## tags

Locator: `SHOW CREATE TABLE#tags`

```text
CREATE TABLE `tags` (
  `Id` int NOT NULL,
  `TagName` text,
  `Count` int DEFAULT NULL,
  `ExcerptPostId` int DEFAULT NULL,
  `WikiPostId` int DEFAULT NULL,
  PRIMARY KEY (`Id`),
  KEY `ExcerptPostId` (`ExcerptPostId`),
  CONSTRAINT `tags_ibfk_1` FOREIGN KEY (`ExcerptPostId`) REFERENCES `posts` (`Id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## users

Locator: `SHOW CREATE TABLE#users`

```text
CREATE TABLE `users` (
  `Id` int NOT NULL,
  `Reputation` int DEFAULT NULL,
  `CreationDate` datetime DEFAULT NULL,
  `DisplayName` text,
  `LastAccessDate` datetime DEFAULT NULL,
  `WebsiteUrl` text,
  `Location` text,
  `AboutMe` text,
  `Views` int DEFAULT NULL,
  `UpVotes` int DEFAULT NULL,
  `DownVotes` int DEFAULT NULL,
  `AccountId` int DEFAULT NULL,
  `Age` int DEFAULT NULL,
  `ProfileImageUrl` text,
  PRIMARY KEY (`Id`),
  UNIQUE KEY `Id` (`Id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## votes

Locator: `SHOW CREATE TABLE#votes`

```text
CREATE TABLE `votes` (
  `Id` int NOT NULL,
  `PostId` int DEFAULT NULL,
  `VoteTypeId` int DEFAULT NULL,
  `CreationDate` date DEFAULT NULL,
  `UserId` int DEFAULT NULL,
  `BountyAmount` int DEFAULT NULL,
  PRIMARY KEY (`Id`),
  KEY `PostId` (`PostId`),
  KEY `UserId` (`UserId`),
  CONSTRAINT `votes_ibfk_1` FOREIGN KEY (`PostId`) REFERENCES `posts` (`Id`) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT `votes_ibfk_2` FOREIGN KEY (`UserId`) REFERENCES `users` (`Id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```
