---
type: reference
title: Declared MySQL schema
description: The CREATE TABLE statements of the database, read from its MySQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-mysql/university/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-train-subset-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#country
  '@type': Passage
  locator: SHOW CREATE TABLE#country
  text: "CREATE TABLE `country` (\n  `id` int NOT NULL,\n  `country_name` text,\n  PRIMARY KEY (`id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 233497cab6ce0d049d983b5ad54a395c41c50e89ccd985cc55c4a11ccb945055
  passageSha256: c3754377f7380f97c6c0a0db660c607c545ca70161a4be8165280f9a695266cc
  label: 'Declared MySQL schema: country'
- '@id': references/database-schema#ranking-criteria
  '@type': Passage
  locator: SHOW CREATE TABLE#ranking_criteria
  text: "CREATE TABLE `ranking_criteria` (\n  `id` int NOT NULL,\n  `ranking_system_id` int DEFAULT NULL,\n  `criteria_name` text,\n  PRIMARY KEY (`id`),\n  KEY `fk_ranking_criteria_0` (`ranking_system_id`),\n  CONSTRAINT `fk_ranking_criteria_0` FOREIGN KEY (`ranking_system_id`) REFERENCES `ranking_system` (`id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 233497cab6ce0d049d983b5ad54a395c41c50e89ccd985cc55c4a11ccb945055
  passageSha256: eaba3936ce1c85df66c7d84771662f0ebb93a43b981450aa760d7cae966ed075
  label: 'Declared MySQL schema: ranking-criteria'
- '@id': references/database-schema#ranking-system
  '@type': Passage
  locator: SHOW CREATE TABLE#ranking_system
  text: "CREATE TABLE `ranking_system` (\n  `id` int NOT NULL,\n  `system_name` text,\n  PRIMARY KEY (`id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 233497cab6ce0d049d983b5ad54a395c41c50e89ccd985cc55c4a11ccb945055
  passageSha256: 759f53d6d3eef0abaf9838de2483a6b08f271166aaa5780dc3c8a24042606266
  label: 'Declared MySQL schema: ranking-system'
- '@id': references/database-schema#university
  '@type': Passage
  locator: SHOW CREATE TABLE#university
  text: "CREATE TABLE `university` (\n  `id` int NOT NULL,\n  `country_id` int DEFAULT NULL,\n  `university_name` text,\n  PRIMARY KEY (`id`),\n  KEY `fk_university_0` (`country_id`),\n  CONSTRAINT `fk_university_0` FOREIGN KEY (`country_id`) REFERENCES `country` (`id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 233497cab6ce0d049d983b5ad54a395c41c50e89ccd985cc55c4a11ccb945055
  passageSha256: 3ad05f46f825e685151048f7480f67a59f581517f8aba9a9379c66e3a37f7e49
  label: 'Declared MySQL schema: university'
- '@id': references/database-schema#university-ranking-year
  '@type': Passage
  locator: SHOW CREATE TABLE#university_ranking_year
  text: "CREATE TABLE `university_ranking_year` (\n  `university_id` int DEFAULT NULL,\n  `ranking_criteria_id` int DEFAULT NULL,\n  `year` int DEFAULT NULL,\n  `score` int DEFAULT NULL,\n  KEY `fk_university_ranking_year_0` (`university_id`),\n  KEY `fk_university_ranking_year_1` (`ranking_criteria_id`),\n  CONSTRAINT `fk_university_ranking_year_0` FOREIGN KEY (`university_id`) REFERENCES `university` (`id`),\n  CONSTRAINT `fk_university_ranking_year_1` FOREIGN KEY (`ranking_criteria_id`) REFERENCES `ranking_criteria` (`id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 233497cab6ce0d049d983b5ad54a395c41c50e89ccd985cc55c4a11ccb945055
  passageSha256: f88800e676e2b92ae2f624dad393a93817d872314dae97240446c806f07636b6
  label: 'Declared MySQL schema: university-ranking-year'
- '@id': references/database-schema#university-year
  '@type': Passage
  locator: SHOW CREATE TABLE#university_year
  text: "CREATE TABLE `university_year` (\n  `university_id` int DEFAULT NULL,\n  `year` int DEFAULT NULL,\n  `num_students` int DEFAULT NULL,\n  `student_staff_ratio` double DEFAULT NULL,\n  `pct_international_students` int DEFAULT NULL,\n  `pct_female_students` int DEFAULT NULL,\n  KEY `fk_university_year_0` (`university_id`),\n  CONSTRAINT `fk_university_year_0` FOREIGN KEY (`university_id`) REFERENCES `university` (`id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 233497cab6ce0d049d983b5ad54a395c41c50e89ccd985cc55c4a11ccb945055
  passageSha256: 8d91a5c8661bf65eeaed65d299f648977c6ecdf06e56156bb109e861b3008962
  label: 'Declared MySQL schema: university-year'
---

# Declared MySQL schema

## country

Locator: `SHOW CREATE TABLE#country`

```text
CREATE TABLE `country` (
  `id` int NOT NULL,
  `country_name` text,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## ranking-criteria

Locator: `SHOW CREATE TABLE#ranking_criteria`

```text
CREATE TABLE `ranking_criteria` (
  `id` int NOT NULL,
  `ranking_system_id` int DEFAULT NULL,
  `criteria_name` text,
  PRIMARY KEY (`id`),
  KEY `fk_ranking_criteria_0` (`ranking_system_id`),
  CONSTRAINT `fk_ranking_criteria_0` FOREIGN KEY (`ranking_system_id`) REFERENCES `ranking_system` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## ranking-system

Locator: `SHOW CREATE TABLE#ranking_system`

```text
CREATE TABLE `ranking_system` (
  `id` int NOT NULL,
  `system_name` text,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## university

Locator: `SHOW CREATE TABLE#university`

```text
CREATE TABLE `university` (
  `id` int NOT NULL,
  `country_id` int DEFAULT NULL,
  `university_name` text,
  PRIMARY KEY (`id`),
  KEY `fk_university_0` (`country_id`),
  CONSTRAINT `fk_university_0` FOREIGN KEY (`country_id`) REFERENCES `country` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## university-ranking-year

Locator: `SHOW CREATE TABLE#university_ranking_year`

```text
CREATE TABLE `university_ranking_year` (
  `university_id` int DEFAULT NULL,
  `ranking_criteria_id` int DEFAULT NULL,
  `year` int DEFAULT NULL,
  `score` int DEFAULT NULL,
  KEY `fk_university_ranking_year_0` (`university_id`),
  KEY `fk_university_ranking_year_1` (`ranking_criteria_id`),
  CONSTRAINT `fk_university_ranking_year_0` FOREIGN KEY (`university_id`) REFERENCES `university` (`id`),
  CONSTRAINT `fk_university_ranking_year_1` FOREIGN KEY (`ranking_criteria_id`) REFERENCES `ranking_criteria` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## university-year

Locator: `SHOW CREATE TABLE#university_year`

```text
CREATE TABLE `university_year` (
  `university_id` int DEFAULT NULL,
  `year` int DEFAULT NULL,
  `num_students` int DEFAULT NULL,
  `student_staff_ratio` double DEFAULT NULL,
  `pct_international_students` int DEFAULT NULL,
  `pct_female_students` int DEFAULT NULL,
  KEY `fk_university_year_0` (`university_id`),
  CONSTRAINT `fk_university_year_0` FOREIGN KEY (`university_id`) REFERENCES `university` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```
