---
type: reference
title: Declared MySQL schema
description: The CREATE TABLE statements of the database, read from its MySQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/debit-card-specializing/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#customers
  '@type': Passage
  locator: SHOW CREATE TABLE#customers
  text: "CREATE TABLE `customers` (\n  `CustomerID` int NOT NULL,\n  `Segment` text,\n  `Currency` text,\n  PRIMARY KEY (`CustomerID`),\n  UNIQUE KEY `CustomerID` (`CustomerID`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 78eb80c16737a067ea75c8246cc23a33c6c9f7f604e99b5c12cd9beb419c9d8f
  passageSha256: 9e1969cd6b18784ca73c2a525e1addea194e6abfb37d2b105a476022893e6cbc
  label: 'Declared MySQL schema: customers'
- '@id': references/database-schema#gasstations
  '@type': Passage
  locator: SHOW CREATE TABLE#gasstations
  text: "CREATE TABLE `gasstations` (\n  `GasStationID` int NOT NULL,\n  `ChainID` int DEFAULT NULL,\n  `Country` text,\n  `Segment` text,\n  PRIMARY KEY (`GasStationID`),\n  UNIQUE KEY `GasStationID` (`GasStationID`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 78eb80c16737a067ea75c8246cc23a33c6c9f7f604e99b5c12cd9beb419c9d8f
  passageSha256: 7fd0810b955c73b37b7adcc04263d0a8197b5a9b1c94ed137ea5332224af8984
  label: 'Declared MySQL schema: gasstations'
- '@id': references/database-schema#products
  '@type': Passage
  locator: SHOW CREATE TABLE#products
  text: "CREATE TABLE `products` (\n  `ProductID` int NOT NULL,\n  `Description` text,\n  PRIMARY KEY (`ProductID`),\n  UNIQUE KEY `ProductID` (`ProductID`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 78eb80c16737a067ea75c8246cc23a33c6c9f7f604e99b5c12cd9beb419c9d8f
  passageSha256: 0bc5b4b394b433502752805eece2e645419c237867f6440a7f0519ede5f68f17
  label: 'Declared MySQL schema: products'
- '@id': references/database-schema#transactions-1k
  '@type': Passage
  locator: SHOW CREATE TABLE#transactions_1k
  text: "CREATE TABLE `transactions_1k` (\n  `TransactionID` int NOT NULL AUTO_INCREMENT,\n  `Date` date DEFAULT NULL,\n  `Time` text,\n  `CustomerID` int DEFAULT NULL,\n  `CardID` int DEFAULT NULL,\n  `GasStationID` int DEFAULT NULL,\n  `ProductID` int DEFAULT NULL,\n  `Amount` int DEFAULT NULL,\n  `Price` double DEFAULT NULL,\n  PRIMARY KEY (`TransactionID`)\n) ENGINE=InnoDB AUTO_INCREMENT=1001 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 78eb80c16737a067ea75c8246cc23a33c6c9f7f604e99b5c12cd9beb419c9d8f
  passageSha256: 8784d2c244707e2d25a5f79eeaacfbc80b4685dd17c1fb99787e67e1d3485b57
  label: 'Declared MySQL schema: transactions-1k'
- '@id': references/database-schema#yearmonth
  '@type': Passage
  locator: SHOW CREATE TABLE#yearmonth
  text: "CREATE TABLE `yearmonth` (\n  `CustomerID` int NOT NULL,\n  `Date` varchar(255) NOT NULL,\n  `Consumption` double DEFAULT NULL,\n  PRIMARY KEY (`Date`,`CustomerID`),\n  KEY `CustomerID` (`CustomerID`),\n  CONSTRAINT `yearmonth_ibfk_1` FOREIGN KEY (`CustomerID`) REFERENCES `customers` (`CustomerID`) ON DELETE CASCADE ON UPDATE CASCADE\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 78eb80c16737a067ea75c8246cc23a33c6c9f7f604e99b5c12cd9beb419c9d8f
  passageSha256: 5f0a7488cecae11768a2f2841785dee490140218115b6a656402de035f91966f
  label: 'Declared MySQL schema: yearmonth'
---

# Declared MySQL schema

## customers

Locator: `SHOW CREATE TABLE#customers`

```text
CREATE TABLE `customers` (
  `CustomerID` int NOT NULL,
  `Segment` text,
  `Currency` text,
  PRIMARY KEY (`CustomerID`),
  UNIQUE KEY `CustomerID` (`CustomerID`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## gasstations

Locator: `SHOW CREATE TABLE#gasstations`

```text
CREATE TABLE `gasstations` (
  `GasStationID` int NOT NULL,
  `ChainID` int DEFAULT NULL,
  `Country` text,
  `Segment` text,
  PRIMARY KEY (`GasStationID`),
  UNIQUE KEY `GasStationID` (`GasStationID`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## products

Locator: `SHOW CREATE TABLE#products`

```text
CREATE TABLE `products` (
  `ProductID` int NOT NULL,
  `Description` text,
  PRIMARY KEY (`ProductID`),
  UNIQUE KEY `ProductID` (`ProductID`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## transactions-1k

Locator: `SHOW CREATE TABLE#transactions_1k`

```text
CREATE TABLE `transactions_1k` (
  `TransactionID` int NOT NULL AUTO_INCREMENT,
  `Date` date DEFAULT NULL,
  `Time` text,
  `CustomerID` int DEFAULT NULL,
  `CardID` int DEFAULT NULL,
  `GasStationID` int DEFAULT NULL,
  `ProductID` int DEFAULT NULL,
  `Amount` int DEFAULT NULL,
  `Price` double DEFAULT NULL,
  PRIMARY KEY (`TransactionID`)
) ENGINE=InnoDB AUTO_INCREMENT=1001 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## yearmonth

Locator: `SHOW CREATE TABLE#yearmonth`

```text
CREATE TABLE `yearmonth` (
  `CustomerID` int NOT NULL,
  `Date` varchar(255) NOT NULL,
  `Consumption` double DEFAULT NULL,
  PRIMARY KEY (`Date`,`CustomerID`),
  KEY `CustomerID` (`CustomerID`),
  CONSTRAINT `yearmonth_ibfk_1` FOREIGN KEY (`CustomerID`) REFERENCES `customers` (`CustomerID`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```
