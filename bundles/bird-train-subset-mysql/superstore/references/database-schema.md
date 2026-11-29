---
type: reference
title: Declared MySQL schema
description: The CREATE TABLE statements of the database, read from its MySQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-mysql/superstore/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-train-subset-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#central-superstore
  '@type': Passage
  locator: SHOW CREATE TABLE#central_superstore
  text: "CREATE TABLE `central_superstore` (\n  `Row ID` int NOT NULL,\n  `Order ID` text,\n  `Order Date` date DEFAULT NULL,\n  `Ship Date` date DEFAULT NULL,\n  `Ship Mode` text,\n  `Customer ID` varchar(256) DEFAULT NULL,\n  `Region` varchar(256) DEFAULT NULL,\n  `Product ID` varchar(256) DEFAULT NULL,\n  `Sales` double DEFAULT NULL,\n  `Quantity` int DEFAULT NULL,\n  `Discount` double DEFAULT NULL,\n  `Profit` double DEFAULT NULL,\n  PRIMARY KEY (`Row ID`),\n  KEY `fk_central_superstore_0` (`Product ID`,`Region`),\n  KEY `fk_central_superstore_1` (`Customer ID`,`Region`),\n  CONSTRAINT `fk_central_superstore_0` FOREIGN KEY (`Product ID`, `Region`) REFERENCES `product` (`Product ID`, `Region`),\n  CONSTRAINT `fk_central_superstore_1` FOREIGN KEY (`Customer ID`, `Region`) REFERENCES `people` (`Customer ID`, `Region`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: a7c76ca3090f0d5f6d3c2d8337e61859b960d58d02df3bd98995ad1ba18cdd84
  passageSha256: 082973a21f2d8a79e6c7bc34bffa98aca7ce991fe7458bcd2aa8467f0d2b11ae
  label: 'Declared MySQL schema: central-superstore'
- '@id': references/database-schema#east-superstore
  '@type': Passage
  locator: SHOW CREATE TABLE#east_superstore
  text: "CREATE TABLE `east_superstore` (\n  `Row ID` int NOT NULL,\n  `Order ID` text,\n  `Order Date` date DEFAULT NULL,\n  `Ship Date` date DEFAULT NULL,\n  `Ship Mode` text,\n  `Customer ID` varchar(256) DEFAULT NULL,\n  `Region` varchar(256) DEFAULT NULL,\n  `Product ID` varchar(256) DEFAULT NULL,\n  `Sales` double DEFAULT NULL,\n  `Quantity` int DEFAULT NULL,\n  `Discount` double DEFAULT NULL,\n  `Profit` double DEFAULT NULL,\n  PRIMARY KEY (`Row ID`),\n  KEY `fk_east_superstore_0` (`Product ID`,`Region`),\n  KEY `fk_east_superstore_1` (`Customer ID`,`Region`),\n  CONSTRAINT `fk_east_superstore_0` FOREIGN KEY (`Product ID`, `Region`) REFERENCES `product` (`Product ID`, `Region`),\n  CONSTRAINT `fk_east_superstore_1` FOREIGN KEY (`Customer ID`, `Region`) REFERENCES `people` (`Customer ID`, `Region`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: a7c76ca3090f0d5f6d3c2d8337e61859b960d58d02df3bd98995ad1ba18cdd84
  passageSha256: 08797f722a36620be79807c37bec6af3a24a98c9cd819d48319fd334e8ec5608
  label: 'Declared MySQL schema: east-superstore'
- '@id': references/database-schema#people
  '@type': Passage
  locator: SHOW CREATE TABLE#people
  text: "CREATE TABLE `people` (\n  `Customer ID` varchar(256) NOT NULL,\n  `Customer Name` text,\n  `Segment` text,\n  `Country` text,\n  `City` text,\n  `State` text,\n  `Postal Code` int DEFAULT NULL,\n  `Region` varchar(256) NOT NULL,\n  PRIMARY KEY (`Customer ID`,`Region`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: a7c76ca3090f0d5f6d3c2d8337e61859b960d58d02df3bd98995ad1ba18cdd84
  passageSha256: b7c734ef3813fcba83d2624e37c74bcea33ae5a25e1a72e5b9be3c44e24e0ac9
  label: 'Declared MySQL schema: people'
- '@id': references/database-schema#product
  '@type': Passage
  locator: SHOW CREATE TABLE#product
  text: "CREATE TABLE `product` (\n  `Product ID` varchar(256) NOT NULL,\n  `Product Name` text,\n  `Category` text,\n  `Sub-Category` text,\n  `Region` varchar(256) NOT NULL,\n  PRIMARY KEY (`Product ID`,`Region`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: a7c76ca3090f0d5f6d3c2d8337e61859b960d58d02df3bd98995ad1ba18cdd84
  passageSha256: b51094eb4ea12c49f6718f15a1acc36258c81aed289e29e76f9c1025e3572391
  label: 'Declared MySQL schema: product'
- '@id': references/database-schema#south-superstore
  '@type': Passage
  locator: SHOW CREATE TABLE#south_superstore
  text: "CREATE TABLE `south_superstore` (\n  `Row ID` int NOT NULL,\n  `Order ID` text,\n  `Order Date` date DEFAULT NULL,\n  `Ship Date` date DEFAULT NULL,\n  `Ship Mode` text,\n  `Customer ID` varchar(256) DEFAULT NULL,\n  `Region` varchar(256) DEFAULT NULL,\n  `Product ID` varchar(256) DEFAULT NULL,\n  `Sales` double DEFAULT NULL,\n  `Quantity` int DEFAULT NULL,\n  `Discount` double DEFAULT NULL,\n  `Profit` double DEFAULT NULL,\n  PRIMARY KEY (`Row ID`),\n  KEY `fk_south_superstore_0` (`Product ID`,`Region`),\n  KEY `fk_south_superstore_1` (`Customer ID`,`Region`),\n  CONSTRAINT `fk_south_superstore_0` FOREIGN KEY (`Product ID`, `Region`) REFERENCES `product` (`Product ID`, `Region`),\n  CONSTRAINT `fk_south_superstore_1` FOREIGN KEY (`Customer ID`, `Region`) REFERENCES `people` (`Customer ID`, `Region`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: a7c76ca3090f0d5f6d3c2d8337e61859b960d58d02df3bd98995ad1ba18cdd84
  passageSha256: 7b4b9cde8e0336c1c39911eceed7059f1b7d6e5e4dd8155062295f086a4f1cde
  label: 'Declared MySQL schema: south-superstore'
- '@id': references/database-schema#west-superstore
  '@type': Passage
  locator: SHOW CREATE TABLE#west_superstore
  text: "CREATE TABLE `west_superstore` (\n  `Row ID` int NOT NULL,\n  `Order ID` text,\n  `Order Date` date DEFAULT NULL,\n  `Ship Date` date DEFAULT NULL,\n  `Ship Mode` text,\n  `Customer ID` varchar(256) DEFAULT NULL,\n  `Region` varchar(256) DEFAULT NULL,\n  `Product ID` varchar(256) DEFAULT NULL,\n  `Sales` double DEFAULT NULL,\n  `Quantity` int DEFAULT NULL,\n  `Discount` double DEFAULT NULL,\n  `Profit` double DEFAULT NULL,\n  PRIMARY KEY (`Row ID`),\n  KEY `fk_west_superstore_0` (`Product ID`,`Region`),\n  KEY `fk_west_superstore_1` (`Customer ID`,`Region`),\n  CONSTRAINT `fk_west_superstore_0` FOREIGN KEY (`Product ID`, `Region`) REFERENCES `product` (`Product ID`, `Region`),\n  CONSTRAINT `fk_west_superstore_1` FOREIGN KEY (`Customer ID`, `Region`) REFERENCES `people` (`Customer ID`, `Region`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: a7c76ca3090f0d5f6d3c2d8337e61859b960d58d02df3bd98995ad1ba18cdd84
  passageSha256: c37ffc477c0abaa8c73e577aa76c09e1056572944719ebb36274ddae3c2af340
  label: 'Declared MySQL schema: west-superstore'
---

# Declared MySQL schema

## central-superstore

Locator: `SHOW CREATE TABLE#central_superstore`

```text
CREATE TABLE `central_superstore` (
  `Row ID` int NOT NULL,
  `Order ID` text,
  `Order Date` date DEFAULT NULL,
  `Ship Date` date DEFAULT NULL,
  `Ship Mode` text,
  `Customer ID` varchar(256) DEFAULT NULL,
  `Region` varchar(256) DEFAULT NULL,
  `Product ID` varchar(256) DEFAULT NULL,
  `Sales` double DEFAULT NULL,
  `Quantity` int DEFAULT NULL,
  `Discount` double DEFAULT NULL,
  `Profit` double DEFAULT NULL,
  PRIMARY KEY (`Row ID`),
  KEY `fk_central_superstore_0` (`Product ID`,`Region`),
  KEY `fk_central_superstore_1` (`Customer ID`,`Region`),
  CONSTRAINT `fk_central_superstore_0` FOREIGN KEY (`Product ID`, `Region`) REFERENCES `product` (`Product ID`, `Region`),
  CONSTRAINT `fk_central_superstore_1` FOREIGN KEY (`Customer ID`, `Region`) REFERENCES `people` (`Customer ID`, `Region`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## east-superstore

Locator: `SHOW CREATE TABLE#east_superstore`

```text
CREATE TABLE `east_superstore` (
  `Row ID` int NOT NULL,
  `Order ID` text,
  `Order Date` date DEFAULT NULL,
  `Ship Date` date DEFAULT NULL,
  `Ship Mode` text,
  `Customer ID` varchar(256) DEFAULT NULL,
  `Region` varchar(256) DEFAULT NULL,
  `Product ID` varchar(256) DEFAULT NULL,
  `Sales` double DEFAULT NULL,
  `Quantity` int DEFAULT NULL,
  `Discount` double DEFAULT NULL,
  `Profit` double DEFAULT NULL,
  PRIMARY KEY (`Row ID`),
  KEY `fk_east_superstore_0` (`Product ID`,`Region`),
  KEY `fk_east_superstore_1` (`Customer ID`,`Region`),
  CONSTRAINT `fk_east_superstore_0` FOREIGN KEY (`Product ID`, `Region`) REFERENCES `product` (`Product ID`, `Region`),
  CONSTRAINT `fk_east_superstore_1` FOREIGN KEY (`Customer ID`, `Region`) REFERENCES `people` (`Customer ID`, `Region`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## people

Locator: `SHOW CREATE TABLE#people`

```text
CREATE TABLE `people` (
  `Customer ID` varchar(256) NOT NULL,
  `Customer Name` text,
  `Segment` text,
  `Country` text,
  `City` text,
  `State` text,
  `Postal Code` int DEFAULT NULL,
  `Region` varchar(256) NOT NULL,
  PRIMARY KEY (`Customer ID`,`Region`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## product

Locator: `SHOW CREATE TABLE#product`

```text
CREATE TABLE `product` (
  `Product ID` varchar(256) NOT NULL,
  `Product Name` text,
  `Category` text,
  `Sub-Category` text,
  `Region` varchar(256) NOT NULL,
  PRIMARY KEY (`Product ID`,`Region`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## south-superstore

Locator: `SHOW CREATE TABLE#south_superstore`

```text
CREATE TABLE `south_superstore` (
  `Row ID` int NOT NULL,
  `Order ID` text,
  `Order Date` date DEFAULT NULL,
  `Ship Date` date DEFAULT NULL,
  `Ship Mode` text,
  `Customer ID` varchar(256) DEFAULT NULL,
  `Region` varchar(256) DEFAULT NULL,
  `Product ID` varchar(256) DEFAULT NULL,
  `Sales` double DEFAULT NULL,
  `Quantity` int DEFAULT NULL,
  `Discount` double DEFAULT NULL,
  `Profit` double DEFAULT NULL,
  PRIMARY KEY (`Row ID`),
  KEY `fk_south_superstore_0` (`Product ID`,`Region`),
  KEY `fk_south_superstore_1` (`Customer ID`,`Region`),
  CONSTRAINT `fk_south_superstore_0` FOREIGN KEY (`Product ID`, `Region`) REFERENCES `product` (`Product ID`, `Region`),
  CONSTRAINT `fk_south_superstore_1` FOREIGN KEY (`Customer ID`, `Region`) REFERENCES `people` (`Customer ID`, `Region`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## west-superstore

Locator: `SHOW CREATE TABLE#west_superstore`

```text
CREATE TABLE `west_superstore` (
  `Row ID` int NOT NULL,
  `Order ID` text,
  `Order Date` date DEFAULT NULL,
  `Ship Date` date DEFAULT NULL,
  `Ship Mode` text,
  `Customer ID` varchar(256) DEFAULT NULL,
  `Region` varchar(256) DEFAULT NULL,
  `Product ID` varchar(256) DEFAULT NULL,
  `Sales` double DEFAULT NULL,
  `Quantity` int DEFAULT NULL,
  `Discount` double DEFAULT NULL,
  `Profit` double DEFAULT NULL,
  PRIMARY KEY (`Row ID`),
  KEY `fk_west_superstore_0` (`Product ID`,`Region`),
  KEY `fk_west_superstore_1` (`Customer ID`,`Region`),
  CONSTRAINT `fk_west_superstore_0` FOREIGN KEY (`Product ID`, `Region`) REFERENCES `product` (`Product ID`, `Region`),
  CONSTRAINT `fk_west_superstore_1` FOREIGN KEY (`Customer ID`, `Region`) REFERENCES `people` (`Customer ID`, `Region`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```
