---
type: reference
title: Declared MySQL schema
description: The CREATE TABLE statements of the database, read from its MySQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-mysql/cs-semester/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-train-subset-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#ra
  '@type': Passage
  locator: SHOW CREATE TABLE#RA
  text: "CREATE TABLE `RA` (\n  `student_id` int NOT NULL,\n  `capability` int DEFAULT NULL,\n  `prof_id` int NOT NULL,\n  `salary` text,\n  PRIMARY KEY (`student_id`,`prof_id`),\n  CONSTRAINT `fk_RA_0` FOREIGN KEY (`student_id`) REFERENCES `student` (`student_id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 6cbe1cc035cc3ee406a3e0dfd15283d33de4a8983cd5eb313284d2b0b0a235b9
  passageSha256: 07b41cdf72d68a8323185202ed5d833e70b4402eccc6850a629edcd6fb2ebcc1
  label: 'Declared MySQL schema: ra'
- '@id': references/database-schema#course
  '@type': Passage
  locator: SHOW CREATE TABLE#course
  text: "CREATE TABLE `course` (\n  `course_id` int NOT NULL,\n  `name` text,\n  `credit` int DEFAULT NULL,\n  `diff` int DEFAULT NULL,\n  PRIMARY KEY (`course_id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 6cbe1cc035cc3ee406a3e0dfd15283d33de4a8983cd5eb313284d2b0b0a235b9
  passageSha256: b1ffd6f0688be8ff690178469f8b2147f20c5da06489413428e17cd1ac2caee6
  label: 'Declared MySQL schema: course'
- '@id': references/database-schema#prof
  '@type': Passage
  locator: SHOW CREATE TABLE#prof
  text: "CREATE TABLE `prof` (\n  `prof_id` int NOT NULL,\n  `gender` text,\n  `first_name` text,\n  `last_name` text,\n  `email` text,\n  `popularity` int DEFAULT NULL,\n  `teachingability` int DEFAULT NULL,\n  `graduate_from` text,\n  PRIMARY KEY (`prof_id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 6cbe1cc035cc3ee406a3e0dfd15283d33de4a8983cd5eb313284d2b0b0a235b9
  passageSha256: be51e6249813e37f82133b77157e45cf619c65355f7038f1d38cdc9493ed5e51
  label: 'Declared MySQL schema: prof'
- '@id': references/database-schema#registration
  '@type': Passage
  locator: SHOW CREATE TABLE#registration
  text: "CREATE TABLE `registration` (\n  `course_id` int NOT NULL,\n  `student_id` int NOT NULL,\n  `grade` text,\n  `sat` int DEFAULT NULL,\n  PRIMARY KEY (`course_id`,`student_id`),\n  KEY `fk_registration_0` (`student_id`),\n  CONSTRAINT `fk_registration_0` FOREIGN KEY (`student_id`) REFERENCES `student` (`student_id`),\n  CONSTRAINT `fk_registration_1` FOREIGN KEY (`course_id`) REFERENCES `course` (`course_id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 6cbe1cc035cc3ee406a3e0dfd15283d33de4a8983cd5eb313284d2b0b0a235b9
  passageSha256: 6c1b1f00a670cc608df3c3cba727f7132fb9954a2f314bb636c2cd0f289c3c22
  label: 'Declared MySQL schema: registration'
- '@id': references/database-schema#student
  '@type': Passage
  locator: SHOW CREATE TABLE#student
  text: "CREATE TABLE `student` (\n  `student_id` int NOT NULL,\n  `f_name` text,\n  `l_name` text,\n  `phone_number` text,\n  `email` text,\n  `intelligence` int DEFAULT NULL,\n  `gpa` double DEFAULT NULL,\n  `type` text,\n  PRIMARY KEY (`student_id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 6cbe1cc035cc3ee406a3e0dfd15283d33de4a8983cd5eb313284d2b0b0a235b9
  passageSha256: ee1e15d0ea8e028008038d5f16a3483e64d404f4860250dd9764e40721e7d2d9
  label: 'Declared MySQL schema: student'
---

# Declared MySQL schema

## ra

Locator: `SHOW CREATE TABLE#RA`

```text
CREATE TABLE `RA` (
  `student_id` int NOT NULL,
  `capability` int DEFAULT NULL,
  `prof_id` int NOT NULL,
  `salary` text,
  PRIMARY KEY (`student_id`,`prof_id`),
  CONSTRAINT `fk_RA_0` FOREIGN KEY (`student_id`) REFERENCES `student` (`student_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## course

Locator: `SHOW CREATE TABLE#course`

```text
CREATE TABLE `course` (
  `course_id` int NOT NULL,
  `name` text,
  `credit` int DEFAULT NULL,
  `diff` int DEFAULT NULL,
  PRIMARY KEY (`course_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## prof

Locator: `SHOW CREATE TABLE#prof`

```text
CREATE TABLE `prof` (
  `prof_id` int NOT NULL,
  `gender` text,
  `first_name` text,
  `last_name` text,
  `email` text,
  `popularity` int DEFAULT NULL,
  `teachingability` int DEFAULT NULL,
  `graduate_from` text,
  PRIMARY KEY (`prof_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## registration

Locator: `SHOW CREATE TABLE#registration`

```text
CREATE TABLE `registration` (
  `course_id` int NOT NULL,
  `student_id` int NOT NULL,
  `grade` text,
  `sat` int DEFAULT NULL,
  PRIMARY KEY (`course_id`,`student_id`),
  KEY `fk_registration_0` (`student_id`),
  CONSTRAINT `fk_registration_0` FOREIGN KEY (`student_id`) REFERENCES `student` (`student_id`),
  CONSTRAINT `fk_registration_1` FOREIGN KEY (`course_id`) REFERENCES `course` (`course_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## student

Locator: `SHOW CREATE TABLE#student`

```text
CREATE TABLE `student` (
  `student_id` int NOT NULL,
  `f_name` text,
  `l_name` text,
  `phone_number` text,
  `email` text,
  `intelligence` int DEFAULT NULL,
  `gpa` double DEFAULT NULL,
  `type` text,
  PRIMARY KEY (`student_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```
