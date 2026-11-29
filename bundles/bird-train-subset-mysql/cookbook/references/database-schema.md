---
type: reference
title: Declared MySQL schema
description: The CREATE TABLE statements of the database, read from its MySQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-mysql/cookbook/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-train-subset-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#ingredient
  '@type': Passage
  locator: SHOW CREATE TABLE#Ingredient
  text: "CREATE TABLE `Ingredient` (\n  `ingredient_id` int NOT NULL,\n  `category` text,\n  `name` text,\n  `plural` text,\n  PRIMARY KEY (`ingredient_id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 212659da01288ba4532b619af5f501baebc37799970a0fd2b1f1c92f508865c8
  passageSha256: 9d178ff16d5c221aee1f15e00ced302f9049cb8cbe4a33e5abeb8f8e31aa7c84
  label: 'Declared MySQL schema: ingredient'
- '@id': references/database-schema#nutrition
  '@type': Passage
  locator: SHOW CREATE TABLE#Nutrition
  text: "CREATE TABLE `Nutrition` (\n  `recipe_id` int NOT NULL,\n  `protein` double DEFAULT NULL,\n  `carbo` double DEFAULT NULL,\n  `alcohol` double DEFAULT NULL,\n  `total_fat` double DEFAULT NULL,\n  `sat_fat` double DEFAULT NULL,\n  `cholestrl` double DEFAULT NULL,\n  `sodium` double DEFAULT NULL,\n  `iron` double DEFAULT NULL,\n  `vitamin_c` double DEFAULT NULL,\n  `vitamin_a` double DEFAULT NULL,\n  `fiber` double DEFAULT NULL,\n  `pcnt_cal_carb` double DEFAULT NULL,\n  `pcnt_cal_fat` double DEFAULT NULL,\n  `pcnt_cal_prot` double DEFAULT NULL,\n  `calories` double DEFAULT NULL,\n  PRIMARY KEY (`recipe_id`),\n  CONSTRAINT `fk_Nutrition_0` FOREIGN KEY (`recipe_id`) REFERENCES `Recipe` (`recipe_id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 212659da01288ba4532b619af5f501baebc37799970a0fd2b1f1c92f508865c8
  passageSha256: fac3f44aec8bb448681622d66d4dc62d04428724f407516ec07a5cdd9ddc4a4e
  label: 'Declared MySQL schema: nutrition'
- '@id': references/database-schema#quantity
  '@type': Passage
  locator: SHOW CREATE TABLE#Quantity
  text: "CREATE TABLE `Quantity` (\n  `quantity_id` int NOT NULL,\n  `recipe_id` int DEFAULT NULL,\n  `ingredient_id` int DEFAULT NULL,\n  `max_qty` double DEFAULT NULL,\n  `min_qty` double DEFAULT NULL,\n  `unit` text,\n  `preparation` text,\n  `optional` text,\n  PRIMARY KEY (`quantity_id`),\n  KEY `fk_Quantity_1` (`ingredient_id`),\n  KEY `fk_Quantity_2` (`recipe_id`),\n  CONSTRAINT `fk_Quantity_0` FOREIGN KEY (`recipe_id`) REFERENCES `Nutrition` (`recipe_id`),\n  CONSTRAINT `fk_Quantity_1` FOREIGN KEY (`ingredient_id`) REFERENCES `Ingredient` (`ingredient_id`),\n  CONSTRAINT `fk_Quantity_2` FOREIGN KEY (`recipe_id`) REFERENCES `Recipe` (`recipe_id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 212659da01288ba4532b619af5f501baebc37799970a0fd2b1f1c92f508865c8
  passageSha256: 0b321a4a044ff5d2b98cc03e144b8973a07d01cbe6cdb894a63aa057b6a20895
  label: 'Declared MySQL schema: quantity'
- '@id': references/database-schema#recipe
  '@type': Passage
  locator: SHOW CREATE TABLE#Recipe
  text: "CREATE TABLE `Recipe` (\n  `recipe_id` int NOT NULL,\n  `title` text,\n  `subtitle` text,\n  `servings` int DEFAULT NULL,\n  `yield_unit` text,\n  `prep_min` int DEFAULT NULL,\n  `cook_min` int DEFAULT NULL,\n  `stnd_min` int DEFAULT NULL,\n  `source` text,\n  `intro` text,\n  `directions` text,\n  PRIMARY KEY (`recipe_id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 212659da01288ba4532b619af5f501baebc37799970a0fd2b1f1c92f508865c8
  passageSha256: 2a20a3f7de4111d2df1c5d68afd7f52bc68fe35b304a57964bd20baca68e0b02
  label: 'Declared MySQL schema: recipe'
---

# Declared MySQL schema

## ingredient

Locator: `SHOW CREATE TABLE#Ingredient`

```text
CREATE TABLE `Ingredient` (
  `ingredient_id` int NOT NULL,
  `category` text,
  `name` text,
  `plural` text,
  PRIMARY KEY (`ingredient_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## nutrition

Locator: `SHOW CREATE TABLE#Nutrition`

```text
CREATE TABLE `Nutrition` (
  `recipe_id` int NOT NULL,
  `protein` double DEFAULT NULL,
  `carbo` double DEFAULT NULL,
  `alcohol` double DEFAULT NULL,
  `total_fat` double DEFAULT NULL,
  `sat_fat` double DEFAULT NULL,
  `cholestrl` double DEFAULT NULL,
  `sodium` double DEFAULT NULL,
  `iron` double DEFAULT NULL,
  `vitamin_c` double DEFAULT NULL,
  `vitamin_a` double DEFAULT NULL,
  `fiber` double DEFAULT NULL,
  `pcnt_cal_carb` double DEFAULT NULL,
  `pcnt_cal_fat` double DEFAULT NULL,
  `pcnt_cal_prot` double DEFAULT NULL,
  `calories` double DEFAULT NULL,
  PRIMARY KEY (`recipe_id`),
  CONSTRAINT `fk_Nutrition_0` FOREIGN KEY (`recipe_id`) REFERENCES `Recipe` (`recipe_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## quantity

Locator: `SHOW CREATE TABLE#Quantity`

```text
CREATE TABLE `Quantity` (
  `quantity_id` int NOT NULL,
  `recipe_id` int DEFAULT NULL,
  `ingredient_id` int DEFAULT NULL,
  `max_qty` double DEFAULT NULL,
  `min_qty` double DEFAULT NULL,
  `unit` text,
  `preparation` text,
  `optional` text,
  PRIMARY KEY (`quantity_id`),
  KEY `fk_Quantity_1` (`ingredient_id`),
  KEY `fk_Quantity_2` (`recipe_id`),
  CONSTRAINT `fk_Quantity_0` FOREIGN KEY (`recipe_id`) REFERENCES `Nutrition` (`recipe_id`),
  CONSTRAINT `fk_Quantity_1` FOREIGN KEY (`ingredient_id`) REFERENCES `Ingredient` (`ingredient_id`),
  CONSTRAINT `fk_Quantity_2` FOREIGN KEY (`recipe_id`) REFERENCES `Recipe` (`recipe_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## recipe

Locator: `SHOW CREATE TABLE#Recipe`

```text
CREATE TABLE `Recipe` (
  `recipe_id` int NOT NULL,
  `title` text,
  `subtitle` text,
  `servings` int DEFAULT NULL,
  `yield_unit` text,
  `prep_min` int DEFAULT NULL,
  `cook_min` int DEFAULT NULL,
  `stnd_min` int DEFAULT NULL,
  `source` text,
  `intro` text,
  `directions` text,
  PRIMARY KEY (`recipe_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```
