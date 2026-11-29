---
type: reference
title: Declared MySQL schema
description: The CREATE TABLE statements of the database, read from its MySQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/student-club/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#attendance
  '@type': Passage
  locator: SHOW CREATE TABLE#attendance
  text: "CREATE TABLE `attendance` (\n  `link_to_event` varchar(256) NOT NULL,\n  `link_to_member` varchar(256) NOT NULL,\n  PRIMARY KEY (`link_to_event`,`link_to_member`),\n  KEY `link_to_member` (`link_to_member`),\n  CONSTRAINT `attendance_ibfk_1` FOREIGN KEY (`link_to_event`) REFERENCES `event` (`event_id`),\n  CONSTRAINT `attendance_ibfk_2` FOREIGN KEY (`link_to_member`) REFERENCES `member` (`member_id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 81eb25025f4d8113ec4fae9fa7948fed16c6ef379bf7bb49e82b3617054c6bc6
  passageSha256: 83f930ac6cac1d690bcdaaabb0d7987ea759529913e3145ae09c98c0ddb2d1bd
  label: 'Declared MySQL schema: attendance'
- '@id': references/database-schema#budget
  '@type': Passage
  locator: SHOW CREATE TABLE#budget
  text: "CREATE TABLE `budget` (\n  `budget_id` varchar(256) NOT NULL,\n  `category` text,\n  `spent` double DEFAULT NULL,\n  `remaining` double DEFAULT NULL,\n  `amount` int DEFAULT NULL,\n  `event_status` text,\n  `link_to_event` varchar(256) DEFAULT NULL,\n  PRIMARY KEY (`budget_id`),\n  KEY `link_to_event` (`link_to_event`),\n  CONSTRAINT `budget_ibfk_1` FOREIGN KEY (`link_to_event`) REFERENCES `event` (`event_id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 81eb25025f4d8113ec4fae9fa7948fed16c6ef379bf7bb49e82b3617054c6bc6
  passageSha256: 2aee6e874b8a23a9a0318866f4e86e8180f3475928f290c654ceddd9365d045e
  label: 'Declared MySQL schema: budget'
- '@id': references/database-schema#event
  '@type': Passage
  locator: SHOW CREATE TABLE#event
  text: "CREATE TABLE `event` (\n  `event_id` varchar(256) NOT NULL,\n  `event_name` text,\n  `event_date` text,\n  `type` text,\n  `notes` text,\n  `location` text,\n  `status` text,\n  PRIMARY KEY (`event_id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 81eb25025f4d8113ec4fae9fa7948fed16c6ef379bf7bb49e82b3617054c6bc6
  passageSha256: 39a6ea7832bad1acafaa1c3928f5e58f493d60993c5d175653f318c07659faca
  label: 'Declared MySQL schema: event'
- '@id': references/database-schema#expense
  '@type': Passage
  locator: SHOW CREATE TABLE#expense
  text: "CREATE TABLE `expense` (\n  `expense_id` varchar(256) NOT NULL,\n  `expense_description` text,\n  `expense_date` text,\n  `cost` double DEFAULT NULL,\n  `approved` text,\n  `link_to_member` varchar(256) DEFAULT NULL,\n  `link_to_budget` varchar(256) DEFAULT NULL,\n  PRIMARY KEY (`expense_id`),\n  KEY `link_to_budget` (`link_to_budget`),\n  KEY `link_to_member` (`link_to_member`),\n  CONSTRAINT `expense_ibfk_1` FOREIGN KEY (`link_to_budget`) REFERENCES `budget` (`budget_id`),\n  CONSTRAINT `expense_ibfk_2` FOREIGN KEY (`link_to_member`) REFERENCES `member` (`member_id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 81eb25025f4d8113ec4fae9fa7948fed16c6ef379bf7bb49e82b3617054c6bc6
  passageSha256: 8fb6de13d59b869c2d75d8594841b62d2318547f4702bfcad2dca5fea9c601aa
  label: 'Declared MySQL schema: expense'
- '@id': references/database-schema#income
  '@type': Passage
  locator: SHOW CREATE TABLE#income
  text: "CREATE TABLE `income` (\n  `income_id` varchar(256) NOT NULL,\n  `date_received` text,\n  `amount` int DEFAULT NULL,\n  `source` text,\n  `notes` text,\n  `link_to_member` varchar(256) DEFAULT NULL,\n  PRIMARY KEY (`income_id`),\n  KEY `link_to_member` (`link_to_member`),\n  CONSTRAINT `income_ibfk_1` FOREIGN KEY (`link_to_member`) REFERENCES `member` (`member_id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 81eb25025f4d8113ec4fae9fa7948fed16c6ef379bf7bb49e82b3617054c6bc6
  passageSha256: 434f3b718e6a45f0c3dacb46535c7d46114b9fbfd1339ffa96a17e7beb9d5e28
  label: 'Declared MySQL schema: income'
- '@id': references/database-schema#major
  '@type': Passage
  locator: SHOW CREATE TABLE#major
  text: "CREATE TABLE `major` (\n  `major_id` varchar(256) NOT NULL,\n  `major_name` text,\n  `department` text,\n  `college` text,\n  PRIMARY KEY (`major_id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 81eb25025f4d8113ec4fae9fa7948fed16c6ef379bf7bb49e82b3617054c6bc6
  passageSha256: 9cc1f26bb32946ffad139b25377054e30a0b4e3e9cd6974a1e7e37e8cc51d7ce
  label: 'Declared MySQL schema: major'
- '@id': references/database-schema#member
  '@type': Passage
  locator: SHOW CREATE TABLE#member
  text: "CREATE TABLE `member` (\n  `member_id` varchar(256) NOT NULL,\n  `first_name` text,\n  `last_name` text,\n  `email` text,\n  `position` text,\n  `t_shirt_size` text,\n  `phone` text,\n  `zip` int DEFAULT NULL,\n  `link_to_major` varchar(256) DEFAULT NULL,\n  PRIMARY KEY (`member_id`),\n  KEY `link_to_major` (`link_to_major`),\n  KEY `zip` (`zip`),\n  CONSTRAINT `member_ibfk_1` FOREIGN KEY (`link_to_major`) REFERENCES `major` (`major_id`),\n  CONSTRAINT `member_ibfk_2` FOREIGN KEY (`zip`) REFERENCES `zip_code` (`zip_code`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 81eb25025f4d8113ec4fae9fa7948fed16c6ef379bf7bb49e82b3617054c6bc6
  passageSha256: 387dedf5f6a1b3d5b4a0c4c73e94e376102aa3d6fac4e686292c3295ac3b11b1
  label: 'Declared MySQL schema: member'
- '@id': references/database-schema#zip-code
  '@type': Passage
  locator: SHOW CREATE TABLE#zip_code
  text: "CREATE TABLE `zip_code` (\n  `zip_code` int NOT NULL,\n  `type` text,\n  `city` text,\n  `county` text,\n  `state` text,\n  `short_state` text,\n  PRIMARY KEY (`zip_code`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 81eb25025f4d8113ec4fae9fa7948fed16c6ef379bf7bb49e82b3617054c6bc6
  passageSha256: e037c6729a4bc60e927526062097e8f8f138ab3130584fccd16df8f620e91932
  label: 'Declared MySQL schema: zip-code'
---

# Declared MySQL schema

## attendance

Locator: `SHOW CREATE TABLE#attendance`

```text
CREATE TABLE `attendance` (
  `link_to_event` varchar(256) NOT NULL,
  `link_to_member` varchar(256) NOT NULL,
  PRIMARY KEY (`link_to_event`,`link_to_member`),
  KEY `link_to_member` (`link_to_member`),
  CONSTRAINT `attendance_ibfk_1` FOREIGN KEY (`link_to_event`) REFERENCES `event` (`event_id`),
  CONSTRAINT `attendance_ibfk_2` FOREIGN KEY (`link_to_member`) REFERENCES `member` (`member_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## budget

Locator: `SHOW CREATE TABLE#budget`

```text
CREATE TABLE `budget` (
  `budget_id` varchar(256) NOT NULL,
  `category` text,
  `spent` double DEFAULT NULL,
  `remaining` double DEFAULT NULL,
  `amount` int DEFAULT NULL,
  `event_status` text,
  `link_to_event` varchar(256) DEFAULT NULL,
  PRIMARY KEY (`budget_id`),
  KEY `link_to_event` (`link_to_event`),
  CONSTRAINT `budget_ibfk_1` FOREIGN KEY (`link_to_event`) REFERENCES `event` (`event_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## event

Locator: `SHOW CREATE TABLE#event`

```text
CREATE TABLE `event` (
  `event_id` varchar(256) NOT NULL,
  `event_name` text,
  `event_date` text,
  `type` text,
  `notes` text,
  `location` text,
  `status` text,
  PRIMARY KEY (`event_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## expense

Locator: `SHOW CREATE TABLE#expense`

```text
CREATE TABLE `expense` (
  `expense_id` varchar(256) NOT NULL,
  `expense_description` text,
  `expense_date` text,
  `cost` double DEFAULT NULL,
  `approved` text,
  `link_to_member` varchar(256) DEFAULT NULL,
  `link_to_budget` varchar(256) DEFAULT NULL,
  PRIMARY KEY (`expense_id`),
  KEY `link_to_budget` (`link_to_budget`),
  KEY `link_to_member` (`link_to_member`),
  CONSTRAINT `expense_ibfk_1` FOREIGN KEY (`link_to_budget`) REFERENCES `budget` (`budget_id`),
  CONSTRAINT `expense_ibfk_2` FOREIGN KEY (`link_to_member`) REFERENCES `member` (`member_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## income

Locator: `SHOW CREATE TABLE#income`

```text
CREATE TABLE `income` (
  `income_id` varchar(256) NOT NULL,
  `date_received` text,
  `amount` int DEFAULT NULL,
  `source` text,
  `notes` text,
  `link_to_member` varchar(256) DEFAULT NULL,
  PRIMARY KEY (`income_id`),
  KEY `link_to_member` (`link_to_member`),
  CONSTRAINT `income_ibfk_1` FOREIGN KEY (`link_to_member`) REFERENCES `member` (`member_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## major

Locator: `SHOW CREATE TABLE#major`

```text
CREATE TABLE `major` (
  `major_id` varchar(256) NOT NULL,
  `major_name` text,
  `department` text,
  `college` text,
  PRIMARY KEY (`major_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## member

Locator: `SHOW CREATE TABLE#member`

```text
CREATE TABLE `member` (
  `member_id` varchar(256) NOT NULL,
  `first_name` text,
  `last_name` text,
  `email` text,
  `position` text,
  `t_shirt_size` text,
  `phone` text,
  `zip` int DEFAULT NULL,
  `link_to_major` varchar(256) DEFAULT NULL,
  PRIMARY KEY (`member_id`),
  KEY `link_to_major` (`link_to_major`),
  KEY `zip` (`zip`),
  CONSTRAINT `member_ibfk_1` FOREIGN KEY (`link_to_major`) REFERENCES `major` (`major_id`),
  CONSTRAINT `member_ibfk_2` FOREIGN KEY (`zip`) REFERENCES `zip_code` (`zip_code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## zip-code

Locator: `SHOW CREATE TABLE#zip_code`

```text
CREATE TABLE `zip_code` (
  `zip_code` int NOT NULL,
  `type` text,
  `city` text,
  `county` text,
  `state` text,
  `short_state` text,
  PRIMARY KEY (`zip_code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```
