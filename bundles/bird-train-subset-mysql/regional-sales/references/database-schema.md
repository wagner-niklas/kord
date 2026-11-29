---
type: reference
title: Declared MySQL schema
description: The CREATE TABLE statements of the database, read from its MySQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-mysql/regional-sales/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-train-subset-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#customers
  '@type': Passage
  locator: SHOW CREATE TABLE#Customers
  text: "CREATE TABLE `Customers` (\n  `CustomerID` int NOT NULL,\n  `Customer Names` text,\n  PRIMARY KEY (`CustomerID`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: c76e6a4342d27bf2d9b98d65e5b7ad985590c22b4df6817ac6a834a58b2e1713
  passageSha256: 38e57f8345f3f90372e5e84ed88ae3ec807a3a2638fd056618ca7326405a8e94
  label: 'Declared MySQL schema: customers'
- '@id': references/database-schema#products
  '@type': Passage
  locator: SHOW CREATE TABLE#Products
  text: "CREATE TABLE `Products` (\n  `ProductID` int NOT NULL,\n  `Product Name` text,\n  PRIMARY KEY (`ProductID`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: c76e6a4342d27bf2d9b98d65e5b7ad985590c22b4df6817ac6a834a58b2e1713
  passageSha256: b6513b94d05481e7271a5fdc366fffc62a21efbe88ad24fa1f1fc2df65e6fed0
  label: 'Declared MySQL schema: products'
- '@id': references/database-schema#regions
  '@type': Passage
  locator: SHOW CREATE TABLE#Regions
  text: "CREATE TABLE `Regions` (\n  `StateCode` varchar(256) NOT NULL,\n  `State` text,\n  `Region` text,\n  PRIMARY KEY (`StateCode`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: c76e6a4342d27bf2d9b98d65e5b7ad985590c22b4df6817ac6a834a58b2e1713
  passageSha256: c2efda69e22355d894e209cf0bf5f7e4bcd2097fb2ba5e9054c6cdfc6ded4a0c
  label: 'Declared MySQL schema: regions'
- '@id': references/database-schema#sales-orders
  '@type': Passage
  locator: SHOW CREATE TABLE#Sales Orders
  text: "CREATE TABLE `Sales Orders` (\n  `OrderNumber` varchar(256) NOT NULL,\n  `Sales Channel` text,\n  `WarehouseCode` text,\n  `ProcuredDate` text,\n  `OrderDate` text,\n  `ShipDate` text,\n  `DeliveryDate` text,\n  `CurrencyCode` text,\n  `_SalesTeamID` int DEFAULT NULL,\n  `_CustomerID` int DEFAULT NULL,\n  `_StoreID` int DEFAULT NULL,\n  `_ProductID` int DEFAULT NULL,\n  `Order Quantity` int DEFAULT NULL,\n  `Discount Applied` double DEFAULT NULL,\n  `Unit Price` text,\n  `Unit Cost` text,\n  PRIMARY KEY (`OrderNumber`),\n  KEY `fk_Sales Orders_0` (`_ProductID`),\n  KEY `fk_Sales Orders_1` (`_StoreID`),\n  KEY `fk_Sales Orders_2` (`_CustomerID`),\n  KEY `fk_Sales Orders_3` (`_SalesTeamID`),\n  CONSTRAINT `fk_Sales Orders_0` FOREIGN KEY (`_ProductID`) REFERENCES `Products` (`ProductID`),\n  CONSTRAINT `fk_Sales Orders_1` FOREIGN KEY (`_StoreID`) REFERENCES `Store Locations` (`StoreID`),\n  CONSTRAINT `fk_Sales Orders_2` FOREIGN KEY (`_CustomerID`) REFERENCES `Customers` (`CustomerID`),\n  CONSTRAINT `fk_Sales Orders_3` FOREIGN KEY (`_SalesTeamID`) REFERENCES `Sales Team` (`SalesTeamID`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: c76e6a4342d27bf2d9b98d65e5b7ad985590c22b4df6817ac6a834a58b2e1713
  passageSha256: 02d31a88329f20d9d395a49c6240405971486923bf308ad966945dd52ef0f546
  label: 'Declared MySQL schema: sales-orders'
- '@id': references/database-schema#sales-team
  '@type': Passage
  locator: SHOW CREATE TABLE#Sales Team
  text: "CREATE TABLE `Sales Team` (\n  `SalesTeamID` int NOT NULL,\n  `Sales Team` text,\n  `Region` text,\n  PRIMARY KEY (`SalesTeamID`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: c76e6a4342d27bf2d9b98d65e5b7ad985590c22b4df6817ac6a834a58b2e1713
  passageSha256: ca21d35626d79ef82a7532e59f9d6e949b66a126d0bcbad7e70923bc99823bb7
  label: 'Declared MySQL schema: sales-team'
- '@id': references/database-schema#store-locations
  '@type': Passage
  locator: SHOW CREATE TABLE#Store Locations
  text: "CREATE TABLE `Store Locations` (\n  `StoreID` int NOT NULL,\n  `City Name` text,\n  `County` text,\n  `StateCode` varchar(256) DEFAULT NULL,\n  `State` text,\n  `Type` text,\n  `Latitude` double DEFAULT NULL,\n  `Longitude` double DEFAULT NULL,\n  `AreaCode` int DEFAULT NULL,\n  `Population` int DEFAULT NULL,\n  `Household Income` int DEFAULT NULL,\n  `Median Income` int DEFAULT NULL,\n  `Land Area` int DEFAULT NULL,\n  `Water Area` int DEFAULT NULL,\n  `Time Zone` text,\n  PRIMARY KEY (`StoreID`),\n  KEY `fk_Store Locations_0` (`StateCode`),\n  CONSTRAINT `fk_Store Locations_0` FOREIGN KEY (`StateCode`) REFERENCES `Regions` (`StateCode`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: c76e6a4342d27bf2d9b98d65e5b7ad985590c22b4df6817ac6a834a58b2e1713
  passageSha256: 624efd545fffa20e8f767394c66aee6e8f4b8a53cfb2debad321d863d3bd6590
  label: 'Declared MySQL schema: store-locations'
---

# Declared MySQL schema

## customers

Locator: `SHOW CREATE TABLE#Customers`

```text
CREATE TABLE `Customers` (
  `CustomerID` int NOT NULL,
  `Customer Names` text,
  PRIMARY KEY (`CustomerID`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## products

Locator: `SHOW CREATE TABLE#Products`

```text
CREATE TABLE `Products` (
  `ProductID` int NOT NULL,
  `Product Name` text,
  PRIMARY KEY (`ProductID`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## regions

Locator: `SHOW CREATE TABLE#Regions`

```text
CREATE TABLE `Regions` (
  `StateCode` varchar(256) NOT NULL,
  `State` text,
  `Region` text,
  PRIMARY KEY (`StateCode`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## sales-orders

Locator: `SHOW CREATE TABLE#Sales Orders`

```text
CREATE TABLE `Sales Orders` (
  `OrderNumber` varchar(256) NOT NULL,
  `Sales Channel` text,
  `WarehouseCode` text,
  `ProcuredDate` text,
  `OrderDate` text,
  `ShipDate` text,
  `DeliveryDate` text,
  `CurrencyCode` text,
  `_SalesTeamID` int DEFAULT NULL,
  `_CustomerID` int DEFAULT NULL,
  `_StoreID` int DEFAULT NULL,
  `_ProductID` int DEFAULT NULL,
  `Order Quantity` int DEFAULT NULL,
  `Discount Applied` double DEFAULT NULL,
  `Unit Price` text,
  `Unit Cost` text,
  PRIMARY KEY (`OrderNumber`),
  KEY `fk_Sales Orders_0` (`_ProductID`),
  KEY `fk_Sales Orders_1` (`_StoreID`),
  KEY `fk_Sales Orders_2` (`_CustomerID`),
  KEY `fk_Sales Orders_3` (`_SalesTeamID`),
  CONSTRAINT `fk_Sales Orders_0` FOREIGN KEY (`_ProductID`) REFERENCES `Products` (`ProductID`),
  CONSTRAINT `fk_Sales Orders_1` FOREIGN KEY (`_StoreID`) REFERENCES `Store Locations` (`StoreID`),
  CONSTRAINT `fk_Sales Orders_2` FOREIGN KEY (`_CustomerID`) REFERENCES `Customers` (`CustomerID`),
  CONSTRAINT `fk_Sales Orders_3` FOREIGN KEY (`_SalesTeamID`) REFERENCES `Sales Team` (`SalesTeamID`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## sales-team

Locator: `SHOW CREATE TABLE#Sales Team`

```text
CREATE TABLE `Sales Team` (
  `SalesTeamID` int NOT NULL,
  `Sales Team` text,
  `Region` text,
  PRIMARY KEY (`SalesTeamID`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## store-locations

Locator: `SHOW CREATE TABLE#Store Locations`

```text
CREATE TABLE `Store Locations` (
  `StoreID` int NOT NULL,
  `City Name` text,
  `County` text,
  `StateCode` varchar(256) DEFAULT NULL,
  `State` text,
  `Type` text,
  `Latitude` double DEFAULT NULL,
  `Longitude` double DEFAULT NULL,
  `AreaCode` int DEFAULT NULL,
  `Population` int DEFAULT NULL,
  `Household Income` int DEFAULT NULL,
  `Median Income` int DEFAULT NULL,
  `Land Area` int DEFAULT NULL,
  `Water Area` int DEFAULT NULL,
  `Time Zone` text,
  PRIMARY KEY (`StoreID`),
  KEY `fk_Store Locations_0` (`StateCode`),
  CONSTRAINT `fk_Store Locations_0` FOREIGN KEY (`StateCode`) REFERENCES `Regions` (`StateCode`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```
