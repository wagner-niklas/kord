---
type: reference
title: Declared MySQL schema
description: The CREATE TABLE statements of the database, read from its MySQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/superhero/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#alignment
  '@type': Passage
  locator: SHOW CREATE TABLE#alignment
  text: "CREATE TABLE `alignment` (\n  `id` int NOT NULL,\n  `alignment` text,\n  PRIMARY KEY (`id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: ce9296bb603842124ecc0345cba2c2a976746e0b4d088c7180fdcb60fd267f01
  passageSha256: d48d7b6d79ebb4eb57d9cfe4629c76217c32c2fe32c2f9644b5c8791c8f9a1fd
  label: 'Declared MySQL schema: alignment'
- '@id': references/database-schema#attribute
  '@type': Passage
  locator: SHOW CREATE TABLE#attribute
  text: "CREATE TABLE `attribute` (\n  `id` int NOT NULL,\n  `attribute_name` text,\n  PRIMARY KEY (`id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: ce9296bb603842124ecc0345cba2c2a976746e0b4d088c7180fdcb60fd267f01
  passageSha256: 80179e9e0a339546d546cd87710374d1713c48f860c0bb527b73af3c981e77a0
  label: 'Declared MySQL schema: attribute'
- '@id': references/database-schema#colour
  '@type': Passage
  locator: SHOW CREATE TABLE#colour
  text: "CREATE TABLE `colour` (\n  `id` int NOT NULL,\n  `colour` text,\n  PRIMARY KEY (`id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: ce9296bb603842124ecc0345cba2c2a976746e0b4d088c7180fdcb60fd267f01
  passageSha256: 865700e25f7ccf0c73d502cd46cac434ea9c88aa2194127a2cb3b686c5f80935
  label: 'Declared MySQL schema: colour'
- '@id': references/database-schema#gender
  '@type': Passage
  locator: SHOW CREATE TABLE#gender
  text: "CREATE TABLE `gender` (\n  `id` int NOT NULL,\n  `gender` text,\n  PRIMARY KEY (`id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: ce9296bb603842124ecc0345cba2c2a976746e0b4d088c7180fdcb60fd267f01
  passageSha256: f4a71f8bb333967b93d052ee3fa112d51ac57a30fcbf5aeb41308ac45195e773
  label: 'Declared MySQL schema: gender'
- '@id': references/database-schema#hero-attribute
  '@type': Passage
  locator: SHOW CREATE TABLE#hero_attribute
  text: "CREATE TABLE `hero_attribute` (\n  `hero_id` int DEFAULT NULL,\n  `attribute_id` int DEFAULT NULL,\n  `attribute_value` int DEFAULT NULL,\n  KEY `attribute_id` (`attribute_id`),\n  KEY `hero_id` (`hero_id`),\n  CONSTRAINT `hero_attribute_ibfk_1` FOREIGN KEY (`attribute_id`) REFERENCES `attribute` (`id`),\n  CONSTRAINT `hero_attribute_ibfk_2` FOREIGN KEY (`hero_id`) REFERENCES `superhero` (`id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: ce9296bb603842124ecc0345cba2c2a976746e0b4d088c7180fdcb60fd267f01
  passageSha256: d0da479921e30f29f4e5af4c4f82bddd8cd16763f7fe55bf91ce2634ed7fe388
  label: 'Declared MySQL schema: hero-attribute'
- '@id': references/database-schema#hero-power
  '@type': Passage
  locator: SHOW CREATE TABLE#hero_power
  text: "CREATE TABLE `hero_power` (\n  `hero_id` int DEFAULT NULL,\n  `power_id` int DEFAULT NULL,\n  KEY `hero_id` (`hero_id`),\n  KEY `power_id` (`power_id`),\n  CONSTRAINT `hero_power_ibfk_1` FOREIGN KEY (`hero_id`) REFERENCES `superhero` (`id`),\n  CONSTRAINT `hero_power_ibfk_2` FOREIGN KEY (`power_id`) REFERENCES `superpower` (`id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: ce9296bb603842124ecc0345cba2c2a976746e0b4d088c7180fdcb60fd267f01
  passageSha256: a5397aa3b862cb5c6b21c8ec7b28f34b1effd993909a69768afa4cd9b44eeabf
  label: 'Declared MySQL schema: hero-power'
- '@id': references/database-schema#publisher
  '@type': Passage
  locator: SHOW CREATE TABLE#publisher
  text: "CREATE TABLE `publisher` (\n  `id` int NOT NULL,\n  `publisher_name` text,\n  PRIMARY KEY (`id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: ce9296bb603842124ecc0345cba2c2a976746e0b4d088c7180fdcb60fd267f01
  passageSha256: d9870b6e7c83ccbc8b7036a24de25af304b8ce889c2f35c0985ea1a76aff74f9
  label: 'Declared MySQL schema: publisher'
- '@id': references/database-schema#race
  '@type': Passage
  locator: SHOW CREATE TABLE#race
  text: "CREATE TABLE `race` (\n  `id` int NOT NULL,\n  `race` text,\n  PRIMARY KEY (`id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: ce9296bb603842124ecc0345cba2c2a976746e0b4d088c7180fdcb60fd267f01
  passageSha256: c05f544c3099f4feaeae03ac125773b27aee955952a46f216aa79ef4d28a143a
  label: 'Declared MySQL schema: race'
- '@id': references/database-schema#superhero
  '@type': Passage
  locator: SHOW CREATE TABLE#superhero
  text: "CREATE TABLE `superhero` (\n  `id` int NOT NULL,\n  `superhero_name` text,\n  `full_name` text,\n  `gender_id` int DEFAULT NULL,\n  `eye_colour_id` int DEFAULT NULL,\n  `hair_colour_id` int DEFAULT NULL,\n  `skin_colour_id` int DEFAULT NULL,\n  `race_id` int DEFAULT NULL,\n  `publisher_id` int DEFAULT NULL,\n  `alignment_id` int DEFAULT NULL,\n  `height_cm` int DEFAULT NULL,\n  `weight_kg` int DEFAULT NULL,\n  PRIMARY KEY (`id`),\n  KEY `alignment_id` (`alignment_id`),\n  KEY `eye_colour_id` (`eye_colour_id`),\n  KEY `gender_id` (`gender_id`),\n  KEY `hair_colour_id` (`hair_colour_id`),\n  KEY `publisher_id` (`publisher_id`),\n  KEY `race_id` (`race_id`),\n  KEY `skin_colour_id` (`skin_colour_id`),\n  CONSTRAINT `superhero_ibfk_1` FOREIGN KEY (`alignment_id`) REFERENCES `alignment` (`id`),\n  CONSTRAINT `superhero_ibfk_2` FOREIGN KEY (`eye_colour_id`) REFERENCES `colour` (`id`),\n  CONSTRAINT `superhero_ibfk_3` FOREIGN KEY (`gender_id`) REFERENCES `gender` (`id`),\n  CONSTRAINT `superhero_ibfk_4` FOREIGN KEY (`hair_colour_id`) REFERENCES `colour` (`id`),\n  CONSTRAINT `superhero_ibfk_5` FOREIGN KEY (`publisher_id`) REFERENCES `publisher` (`id`),\n  CONSTRAINT `superhero_ibfk_6` FOREIGN KEY (`race_id`) REFERENCES `race` (`id`),\n  CONSTRAINT `superhero_ibfk_7` FOREIGN KEY (`skin_colour_id`) REFERENCES `colour` (`id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: ce9296bb603842124ecc0345cba2c2a976746e0b4d088c7180fdcb60fd267f01
  passageSha256: 6399681d1ad512a721a820fce0701ad9e1611dd3ef0cb748be800d5ff0d70b81
  label: 'Declared MySQL schema: superhero'
- '@id': references/database-schema#superpower
  '@type': Passage
  locator: SHOW CREATE TABLE#superpower
  text: "CREATE TABLE `superpower` (\n  `id` int NOT NULL,\n  `power_name` text,\n  PRIMARY KEY (`id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: ce9296bb603842124ecc0345cba2c2a976746e0b4d088c7180fdcb60fd267f01
  passageSha256: 70735121834e5d06dab9e13eb464acbe2278187801abaf44ce131c84f08d8f0b
  label: 'Declared MySQL schema: superpower'
---

# Declared MySQL schema

## alignment

Locator: `SHOW CREATE TABLE#alignment`

```text
CREATE TABLE `alignment` (
  `id` int NOT NULL,
  `alignment` text,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## attribute

Locator: `SHOW CREATE TABLE#attribute`

```text
CREATE TABLE `attribute` (
  `id` int NOT NULL,
  `attribute_name` text,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## colour

Locator: `SHOW CREATE TABLE#colour`

```text
CREATE TABLE `colour` (
  `id` int NOT NULL,
  `colour` text,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## gender

Locator: `SHOW CREATE TABLE#gender`

```text
CREATE TABLE `gender` (
  `id` int NOT NULL,
  `gender` text,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## hero-attribute

Locator: `SHOW CREATE TABLE#hero_attribute`

```text
CREATE TABLE `hero_attribute` (
  `hero_id` int DEFAULT NULL,
  `attribute_id` int DEFAULT NULL,
  `attribute_value` int DEFAULT NULL,
  KEY `attribute_id` (`attribute_id`),
  KEY `hero_id` (`hero_id`),
  CONSTRAINT `hero_attribute_ibfk_1` FOREIGN KEY (`attribute_id`) REFERENCES `attribute` (`id`),
  CONSTRAINT `hero_attribute_ibfk_2` FOREIGN KEY (`hero_id`) REFERENCES `superhero` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## hero-power

Locator: `SHOW CREATE TABLE#hero_power`

```text
CREATE TABLE `hero_power` (
  `hero_id` int DEFAULT NULL,
  `power_id` int DEFAULT NULL,
  KEY `hero_id` (`hero_id`),
  KEY `power_id` (`power_id`),
  CONSTRAINT `hero_power_ibfk_1` FOREIGN KEY (`hero_id`) REFERENCES `superhero` (`id`),
  CONSTRAINT `hero_power_ibfk_2` FOREIGN KEY (`power_id`) REFERENCES `superpower` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## publisher

Locator: `SHOW CREATE TABLE#publisher`

```text
CREATE TABLE `publisher` (
  `id` int NOT NULL,
  `publisher_name` text,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## race

Locator: `SHOW CREATE TABLE#race`

```text
CREATE TABLE `race` (
  `id` int NOT NULL,
  `race` text,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## superhero

Locator: `SHOW CREATE TABLE#superhero`

```text
CREATE TABLE `superhero` (
  `id` int NOT NULL,
  `superhero_name` text,
  `full_name` text,
  `gender_id` int DEFAULT NULL,
  `eye_colour_id` int DEFAULT NULL,
  `hair_colour_id` int DEFAULT NULL,
  `skin_colour_id` int DEFAULT NULL,
  `race_id` int DEFAULT NULL,
  `publisher_id` int DEFAULT NULL,
  `alignment_id` int DEFAULT NULL,
  `height_cm` int DEFAULT NULL,
  `weight_kg` int DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `alignment_id` (`alignment_id`),
  KEY `eye_colour_id` (`eye_colour_id`),
  KEY `gender_id` (`gender_id`),
  KEY `hair_colour_id` (`hair_colour_id`),
  KEY `publisher_id` (`publisher_id`),
  KEY `race_id` (`race_id`),
  KEY `skin_colour_id` (`skin_colour_id`),
  CONSTRAINT `superhero_ibfk_1` FOREIGN KEY (`alignment_id`) REFERENCES `alignment` (`id`),
  CONSTRAINT `superhero_ibfk_2` FOREIGN KEY (`eye_colour_id`) REFERENCES `colour` (`id`),
  CONSTRAINT `superhero_ibfk_3` FOREIGN KEY (`gender_id`) REFERENCES `gender` (`id`),
  CONSTRAINT `superhero_ibfk_4` FOREIGN KEY (`hair_colour_id`) REFERENCES `colour` (`id`),
  CONSTRAINT `superhero_ibfk_5` FOREIGN KEY (`publisher_id`) REFERENCES `publisher` (`id`),
  CONSTRAINT `superhero_ibfk_6` FOREIGN KEY (`race_id`) REFERENCES `race` (`id`),
  CONSTRAINT `superhero_ibfk_7` FOREIGN KEY (`skin_colour_id`) REFERENCES `colour` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## superpower

Locator: `SHOW CREATE TABLE#superpower`

```text
CREATE TABLE `superpower` (
  `id` int NOT NULL,
  `power_name` text,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```
