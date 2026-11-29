---
type: reference
title: Declared MySQL schema
description: The CREATE TABLE statements of the database, read from its MySQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-mysql/food-inspection-2/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-train-subset-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#employee
  '@type': Passage
  locator: SHOW CREATE TABLE#employee
  text: "CREATE TABLE `employee` (\n  `employee_id` int NOT NULL,\n  `first_name` text,\n  `last_name` text,\n  `address` text,\n  `city` text,\n  `state` text,\n  `zip` int DEFAULT NULL,\n  `phone` text,\n  `title` text,\n  `salary` int DEFAULT NULL,\n  `supervisor` int DEFAULT NULL,\n  PRIMARY KEY (`employee_id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 2c8500704cad7d135b80f3bfd8a7345a3ebe3564362ef1d987500ad00b302679
  passageSha256: 28caf8dc5f6396861d2599c89daa5cc79b468494740438fdf442221cbf104e02
  label: 'Declared MySQL schema: employee'
- '@id': references/database-schema#establishment
  '@type': Passage
  locator: SHOW CREATE TABLE#establishment
  text: "CREATE TABLE `establishment` (\n  `license_no` int NOT NULL,\n  `dba_name` text,\n  `aka_name` text,\n  `facility_type` text,\n  `risk_level` int DEFAULT NULL,\n  `address` text,\n  `city` text,\n  `state` text,\n  `zip` int DEFAULT NULL,\n  `latitude` double DEFAULT NULL,\n  `longitude` double DEFAULT NULL,\n  `ward` int DEFAULT NULL,\n  PRIMARY KEY (`license_no`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 2c8500704cad7d135b80f3bfd8a7345a3ebe3564362ef1d987500ad00b302679
  passageSha256: 287d317e7130045a36c7c096fde35e9a2cbe34799f10348f9b7d0245c25c2062
  label: 'Declared MySQL schema: establishment'
- '@id': references/database-schema#inspection
  '@type': Passage
  locator: SHOW CREATE TABLE#inspection
  text: "CREATE TABLE `inspection` (\n  `inspection_id` int NOT NULL,\n  `inspection_date` date DEFAULT NULL,\n  `inspection_type` text,\n  `results` text,\n  `employee_id` int DEFAULT NULL,\n  `license_no` int DEFAULT NULL,\n  `followup_to` int DEFAULT NULL,\n  PRIMARY KEY (`inspection_id`),\n  KEY `fk_inspection_0` (`followup_to`),\n  CONSTRAINT `fk_inspection_0` FOREIGN KEY (`followup_to`) REFERENCES `inspection` (`inspection_id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 2c8500704cad7d135b80f3bfd8a7345a3ebe3564362ef1d987500ad00b302679
  passageSha256: bde970c856ee4339b80e7be12f856566c8405eb4533d06df87d109ddf44b5fe6
  label: 'Declared MySQL schema: inspection'
- '@id': references/database-schema#inspection-point
  '@type': Passage
  locator: SHOW CREATE TABLE#inspection_point
  text: "CREATE TABLE `inspection_point` (\n  `point_id` int NOT NULL,\n  `Description` text,\n  `category` text,\n  `code` text,\n  `fine` int DEFAULT NULL,\n  `point_level` text,\n  PRIMARY KEY (`point_id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 2c8500704cad7d135b80f3bfd8a7345a3ebe3564362ef1d987500ad00b302679
  passageSha256: f5e78c0f56e6f88d943b1122f777a401d6de0d4c324d540955ae21d3fc815a5a
  label: 'Declared MySQL schema: inspection-point'
- '@id': references/database-schema#violation
  '@type': Passage
  locator: SHOW CREATE TABLE#violation
  text: "CREATE TABLE `violation` (\n  `inspection_id` int NOT NULL,\n  `point_id` int NOT NULL,\n  `fine` int DEFAULT NULL,\n  `inspector_comment` text,\n  PRIMARY KEY (`inspection_id`,`point_id`),\n  KEY `fk_violation_0` (`point_id`),\n  CONSTRAINT `fk_violation_0` FOREIGN KEY (`point_id`) REFERENCES `inspection_point` (`point_id`),\n  CONSTRAINT `fk_violation_1` FOREIGN KEY (`inspection_id`) REFERENCES `inspection` (`inspection_id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 2c8500704cad7d135b80f3bfd8a7345a3ebe3564362ef1d987500ad00b302679
  passageSha256: ec2110d48d95b3f03098d40d875e42619cf53d821d3dd032110f287f8de7a0ea
  label: 'Declared MySQL schema: violation'
---

# Declared MySQL schema

## employee

Locator: `SHOW CREATE TABLE#employee`

```text
CREATE TABLE `employee` (
  `employee_id` int NOT NULL,
  `first_name` text,
  `last_name` text,
  `address` text,
  `city` text,
  `state` text,
  `zip` int DEFAULT NULL,
  `phone` text,
  `title` text,
  `salary` int DEFAULT NULL,
  `supervisor` int DEFAULT NULL,
  PRIMARY KEY (`employee_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## establishment

Locator: `SHOW CREATE TABLE#establishment`

```text
CREATE TABLE `establishment` (
  `license_no` int NOT NULL,
  `dba_name` text,
  `aka_name` text,
  `facility_type` text,
  `risk_level` int DEFAULT NULL,
  `address` text,
  `city` text,
  `state` text,
  `zip` int DEFAULT NULL,
  `latitude` double DEFAULT NULL,
  `longitude` double DEFAULT NULL,
  `ward` int DEFAULT NULL,
  PRIMARY KEY (`license_no`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## inspection

Locator: `SHOW CREATE TABLE#inspection`

```text
CREATE TABLE `inspection` (
  `inspection_id` int NOT NULL,
  `inspection_date` date DEFAULT NULL,
  `inspection_type` text,
  `results` text,
  `employee_id` int DEFAULT NULL,
  `license_no` int DEFAULT NULL,
  `followup_to` int DEFAULT NULL,
  PRIMARY KEY (`inspection_id`),
  KEY `fk_inspection_0` (`followup_to`),
  CONSTRAINT `fk_inspection_0` FOREIGN KEY (`followup_to`) REFERENCES `inspection` (`inspection_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## inspection-point

Locator: `SHOW CREATE TABLE#inspection_point`

```text
CREATE TABLE `inspection_point` (
  `point_id` int NOT NULL,
  `Description` text,
  `category` text,
  `code` text,
  `fine` int DEFAULT NULL,
  `point_level` text,
  PRIMARY KEY (`point_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## violation

Locator: `SHOW CREATE TABLE#violation`

```text
CREATE TABLE `violation` (
  `inspection_id` int NOT NULL,
  `point_id` int NOT NULL,
  `fine` int DEFAULT NULL,
  `inspector_comment` text,
  PRIMARY KEY (`inspection_id`,`point_id`),
  KEY `fk_violation_0` (`point_id`),
  CONSTRAINT `fk_violation_0` FOREIGN KEY (`point_id`) REFERENCES `inspection_point` (`point_id`),
  CONSTRAINT `fk_violation_1` FOREIGN KEY (`inspection_id`) REFERENCES `inspection` (`inspection_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```
