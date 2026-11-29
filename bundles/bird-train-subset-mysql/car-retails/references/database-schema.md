---
type: reference
title: Declared MySQL schema
description: The CREATE TABLE statements of the database, read from its MySQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-mysql/car-retails/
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
  locator: SHOW CREATE TABLE#customers
  text: "CREATE TABLE `customers` (\n  `customerNumber` int NOT NULL,\n  `customerName` text NOT NULL,\n  `contactLastName` text NOT NULL,\n  `contactFirstName` text NOT NULL,\n  `phone` text NOT NULL,\n  `addressLine1` text NOT NULL,\n  `addressLine2` text,\n  `city` text NOT NULL,\n  `state` text,\n  `postalCode` text,\n  `country` text NOT NULL,\n  `salesRepEmployeeNumber` int DEFAULT NULL,\n  `creditLimit` double DEFAULT NULL,\n  PRIMARY KEY (`customerNumber`),\n  KEY `fk_customers_0` (`salesRepEmployeeNumber`),\n  CONSTRAINT `fk_customers_0` FOREIGN KEY (`salesRepEmployeeNumber`) REFERENCES `employees` (`employeeNumber`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 41a59dd9d4e1a0af6f44727a9466af72fda242acb618f82b5a239a6b8402ee84
  passageSha256: 7fcb491e6f9f33e96839cc84af5e1721d91f77ed921fb1102825b4086f2ce5f2
  label: 'Declared MySQL schema: customers'
- '@id': references/database-schema#employees
  '@type': Passage
  locator: SHOW CREATE TABLE#employees
  text: "CREATE TABLE `employees` (\n  `employeeNumber` int NOT NULL,\n  `lastName` text NOT NULL,\n  `firstName` text NOT NULL,\n  `extension` text NOT NULL,\n  `email` text NOT NULL,\n  `officeCode` varchar(256) NOT NULL,\n  `reportsTo` int DEFAULT NULL,\n  `jobTitle` text NOT NULL,\n  PRIMARY KEY (`employeeNumber`),\n  KEY `fk_employees_0` (`reportsTo`),\n  KEY `fk_employees_1` (`officeCode`),\n  CONSTRAINT `fk_employees_0` FOREIGN KEY (`reportsTo`) REFERENCES `employees` (`employeeNumber`),\n  CONSTRAINT `fk_employees_1` FOREIGN KEY (`officeCode`) REFERENCES `offices` (`officeCode`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 41a59dd9d4e1a0af6f44727a9466af72fda242acb618f82b5a239a6b8402ee84
  passageSha256: b61a734c64ada6533fc9ac27ff667af426153d2d179b30a8f53d16bde1b6bc30
  label: 'Declared MySQL schema: employees'
- '@id': references/database-schema#offices
  '@type': Passage
  locator: SHOW CREATE TABLE#offices
  text: "CREATE TABLE `offices` (\n  `officeCode` varchar(256) NOT NULL,\n  `city` text NOT NULL,\n  `phone` text NOT NULL,\n  `addressLine1` text NOT NULL,\n  `addressLine2` text,\n  `state` text,\n  `country` text NOT NULL,\n  `postalCode` text NOT NULL,\n  `territory` text NOT NULL,\n  PRIMARY KEY (`officeCode`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 41a59dd9d4e1a0af6f44727a9466af72fda242acb618f82b5a239a6b8402ee84
  passageSha256: f55841b6b6756809eeb90ad8a824f12ed902e36319cd6edac609671c59ef0c7a
  label: 'Declared MySQL schema: offices'
- '@id': references/database-schema#orderdetails
  '@type': Passage
  locator: SHOW CREATE TABLE#orderdetails
  text: "CREATE TABLE `orderdetails` (\n  `orderNumber` int NOT NULL,\n  `productCode` varchar(256) NOT NULL,\n  `quantityOrdered` int NOT NULL,\n  `priceEach` double NOT NULL,\n  `orderLineNumber` int NOT NULL,\n  PRIMARY KEY (`orderNumber`,`productCode`),\n  KEY `fk_orderdetails_0` (`productCode`),\n  CONSTRAINT `fk_orderdetails_0` FOREIGN KEY (`productCode`) REFERENCES `products` (`productCode`),\n  CONSTRAINT `fk_orderdetails_1` FOREIGN KEY (`orderNumber`) REFERENCES `orders` (`orderNumber`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 41a59dd9d4e1a0af6f44727a9466af72fda242acb618f82b5a239a6b8402ee84
  passageSha256: 18ed67fa6f09d96122a0aeac6d8cdba39af339c21017a240281090b742e192e2
  label: 'Declared MySQL schema: orderdetails'
- '@id': references/database-schema#orders
  '@type': Passage
  locator: SHOW CREATE TABLE#orders
  text: "CREATE TABLE `orders` (\n  `orderNumber` int NOT NULL,\n  `orderDate` date NOT NULL,\n  `requiredDate` date NOT NULL,\n  `shippedDate` date DEFAULT NULL,\n  `status` text NOT NULL,\n  `comments` text,\n  `customerNumber` int NOT NULL,\n  PRIMARY KEY (`orderNumber`),\n  KEY `fk_orders_0` (`customerNumber`),\n  CONSTRAINT `fk_orders_0` FOREIGN KEY (`customerNumber`) REFERENCES `customers` (`customerNumber`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 41a59dd9d4e1a0af6f44727a9466af72fda242acb618f82b5a239a6b8402ee84
  passageSha256: d425d3acda2f5960ef9a051a2e8447f20805b7acac1980c66ecba0f7cb393881
  label: 'Declared MySQL schema: orders'
- '@id': references/database-schema#payments
  '@type': Passage
  locator: SHOW CREATE TABLE#payments
  text: "CREATE TABLE `payments` (\n  `customerNumber` int NOT NULL,\n  `checkNumber` varchar(256) NOT NULL,\n  `paymentDate` date NOT NULL,\n  `amount` double NOT NULL,\n  PRIMARY KEY (`customerNumber`,`checkNumber`),\n  CONSTRAINT `fk_payments_0` FOREIGN KEY (`customerNumber`) REFERENCES `customers` (`customerNumber`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 41a59dd9d4e1a0af6f44727a9466af72fda242acb618f82b5a239a6b8402ee84
  passageSha256: 863d274dc668f4c9a90d5cb0dbc537a7e027751b68734092879805ef292bacd3
  label: 'Declared MySQL schema: payments'
- '@id': references/database-schema#productlines
  '@type': Passage
  locator: SHOW CREATE TABLE#productlines
  text: "CREATE TABLE `productlines` (\n  `productLine` varchar(256) NOT NULL,\n  `textDescription` text,\n  `htmlDescription` text,\n  `image` longblob,\n  PRIMARY KEY (`productLine`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 41a59dd9d4e1a0af6f44727a9466af72fda242acb618f82b5a239a6b8402ee84
  passageSha256: 15862d7d34615ce72c811d871a95309c62ccdc6bb73bd3ad6687ac69aabb7169
  label: 'Declared MySQL schema: productlines'
- '@id': references/database-schema#products
  '@type': Passage
  locator: SHOW CREATE TABLE#products
  text: "CREATE TABLE `products` (\n  `productCode` varchar(256) NOT NULL,\n  `productName` text NOT NULL,\n  `productLine` varchar(256) NOT NULL,\n  `productScale` text NOT NULL,\n  `productVendor` text NOT NULL,\n  `productDescription` text NOT NULL,\n  `quantityInStock` int NOT NULL,\n  `buyPrice` double NOT NULL,\n  `MSRP` double NOT NULL,\n  PRIMARY KEY (`productCode`),\n  KEY `fk_products_0` (`productLine`),\n  CONSTRAINT `fk_products_0` FOREIGN KEY (`productLine`) REFERENCES `productlines` (`productLine`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 41a59dd9d4e1a0af6f44727a9466af72fda242acb618f82b5a239a6b8402ee84
  passageSha256: 6b5ee3a9b55f8517e3910d9114e1a1c29b8f727b0810cd39d660e8fa5e7b18c9
  label: 'Declared MySQL schema: products'
---

# Declared MySQL schema

## customers

Locator: `SHOW CREATE TABLE#customers`

```text
CREATE TABLE `customers` (
  `customerNumber` int NOT NULL,
  `customerName` text NOT NULL,
  `contactLastName` text NOT NULL,
  `contactFirstName` text NOT NULL,
  `phone` text NOT NULL,
  `addressLine1` text NOT NULL,
  `addressLine2` text,
  `city` text NOT NULL,
  `state` text,
  `postalCode` text,
  `country` text NOT NULL,
  `salesRepEmployeeNumber` int DEFAULT NULL,
  `creditLimit` double DEFAULT NULL,
  PRIMARY KEY (`customerNumber`),
  KEY `fk_customers_0` (`salesRepEmployeeNumber`),
  CONSTRAINT `fk_customers_0` FOREIGN KEY (`salesRepEmployeeNumber`) REFERENCES `employees` (`employeeNumber`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## employees

Locator: `SHOW CREATE TABLE#employees`

```text
CREATE TABLE `employees` (
  `employeeNumber` int NOT NULL,
  `lastName` text NOT NULL,
  `firstName` text NOT NULL,
  `extension` text NOT NULL,
  `email` text NOT NULL,
  `officeCode` varchar(256) NOT NULL,
  `reportsTo` int DEFAULT NULL,
  `jobTitle` text NOT NULL,
  PRIMARY KEY (`employeeNumber`),
  KEY `fk_employees_0` (`reportsTo`),
  KEY `fk_employees_1` (`officeCode`),
  CONSTRAINT `fk_employees_0` FOREIGN KEY (`reportsTo`) REFERENCES `employees` (`employeeNumber`),
  CONSTRAINT `fk_employees_1` FOREIGN KEY (`officeCode`) REFERENCES `offices` (`officeCode`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## offices

Locator: `SHOW CREATE TABLE#offices`

```text
CREATE TABLE `offices` (
  `officeCode` varchar(256) NOT NULL,
  `city` text NOT NULL,
  `phone` text NOT NULL,
  `addressLine1` text NOT NULL,
  `addressLine2` text,
  `state` text,
  `country` text NOT NULL,
  `postalCode` text NOT NULL,
  `territory` text NOT NULL,
  PRIMARY KEY (`officeCode`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## orderdetails

Locator: `SHOW CREATE TABLE#orderdetails`

```text
CREATE TABLE `orderdetails` (
  `orderNumber` int NOT NULL,
  `productCode` varchar(256) NOT NULL,
  `quantityOrdered` int NOT NULL,
  `priceEach` double NOT NULL,
  `orderLineNumber` int NOT NULL,
  PRIMARY KEY (`orderNumber`,`productCode`),
  KEY `fk_orderdetails_0` (`productCode`),
  CONSTRAINT `fk_orderdetails_0` FOREIGN KEY (`productCode`) REFERENCES `products` (`productCode`),
  CONSTRAINT `fk_orderdetails_1` FOREIGN KEY (`orderNumber`) REFERENCES `orders` (`orderNumber`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## orders

Locator: `SHOW CREATE TABLE#orders`

```text
CREATE TABLE `orders` (
  `orderNumber` int NOT NULL,
  `orderDate` date NOT NULL,
  `requiredDate` date NOT NULL,
  `shippedDate` date DEFAULT NULL,
  `status` text NOT NULL,
  `comments` text,
  `customerNumber` int NOT NULL,
  PRIMARY KEY (`orderNumber`),
  KEY `fk_orders_0` (`customerNumber`),
  CONSTRAINT `fk_orders_0` FOREIGN KEY (`customerNumber`) REFERENCES `customers` (`customerNumber`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## payments

Locator: `SHOW CREATE TABLE#payments`

```text
CREATE TABLE `payments` (
  `customerNumber` int NOT NULL,
  `checkNumber` varchar(256) NOT NULL,
  `paymentDate` date NOT NULL,
  `amount` double NOT NULL,
  PRIMARY KEY (`customerNumber`,`checkNumber`),
  CONSTRAINT `fk_payments_0` FOREIGN KEY (`customerNumber`) REFERENCES `customers` (`customerNumber`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## productlines

Locator: `SHOW CREATE TABLE#productlines`

```text
CREATE TABLE `productlines` (
  `productLine` varchar(256) NOT NULL,
  `textDescription` text,
  `htmlDescription` text,
  `image` longblob,
  PRIMARY KEY (`productLine`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## products

Locator: `SHOW CREATE TABLE#products`

```text
CREATE TABLE `products` (
  `productCode` varchar(256) NOT NULL,
  `productName` text NOT NULL,
  `productLine` varchar(256) NOT NULL,
  `productScale` text NOT NULL,
  `productVendor` text NOT NULL,
  `productDescription` text NOT NULL,
  `quantityInStock` int NOT NULL,
  `buyPrice` double NOT NULL,
  `MSRP` double NOT NULL,
  PRIMARY KEY (`productCode`),
  KEY `fk_products_0` (`productLine`),
  CONSTRAINT `fk_products_0` FOREIGN KEY (`productLine`) REFERENCES `productlines` (`productLine`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```
