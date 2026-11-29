---
type: reference
title: Declared MySQL schema
description: The CREATE TABLE statements of the database, read from its MySQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/financial/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#account
  '@type': Passage
  locator: SHOW CREATE TABLE#account
  text: "CREATE TABLE `account` (\n  `account_id` int NOT NULL DEFAULT '0',\n  `district_id` int NOT NULL DEFAULT '0',\n  `frequency` text NOT NULL,\n  `date` date NOT NULL,\n  PRIMARY KEY (`account_id`),\n  KEY `district_id` (`district_id`),\n  CONSTRAINT `account_ibfk_1` FOREIGN KEY (`district_id`) REFERENCES `district` (`district_id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: b22dbc19d0fc1b75207cb8c7d51d749ed03a92290c53ea93d2047b22fcf95b5c
  passageSha256: 0d53f2f9f49314cd5d413136b49f9cd84efc76b89132a38312370df2bd8a8e37
  label: 'Declared MySQL schema: account'
- '@id': references/database-schema#card
  '@type': Passage
  locator: SHOW CREATE TABLE#card
  text: "CREATE TABLE `card` (\n  `card_id` int NOT NULL DEFAULT '0',\n  `disp_id` int NOT NULL,\n  `type` text NOT NULL,\n  `issued` date NOT NULL,\n  PRIMARY KEY (`card_id`),\n  KEY `disp_id` (`disp_id`),\n  CONSTRAINT `card_ibfk_1` FOREIGN KEY (`disp_id`) REFERENCES `disp` (`disp_id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: b22dbc19d0fc1b75207cb8c7d51d749ed03a92290c53ea93d2047b22fcf95b5c
  passageSha256: b3e6b7d1b14efbf35c850ad52b665c9466244a7dd3a4b25ec7a59be965aaea98
  label: 'Declared MySQL schema: card'
- '@id': references/database-schema#client
  '@type': Passage
  locator: SHOW CREATE TABLE#client
  text: "CREATE TABLE `client` (\n  `client_id` int NOT NULL,\n  `gender` text NOT NULL,\n  `birth_date` date NOT NULL,\n  `district_id` int NOT NULL,\n  PRIMARY KEY (`client_id`),\n  KEY `district_id` (`district_id`),\n  CONSTRAINT `client_ibfk_1` FOREIGN KEY (`district_id`) REFERENCES `district` (`district_id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: b22dbc19d0fc1b75207cb8c7d51d749ed03a92290c53ea93d2047b22fcf95b5c
  passageSha256: 818be774889e12d264c6d2eb0103bd6b5689a9efb1fcf085b9adadcb4993c170
  label: 'Declared MySQL schema: client'
- '@id': references/database-schema#disp
  '@type': Passage
  locator: SHOW CREATE TABLE#disp
  text: "CREATE TABLE `disp` (\n  `disp_id` int NOT NULL,\n  `client_id` int NOT NULL,\n  `account_id` int NOT NULL,\n  `type` text NOT NULL,\n  PRIMARY KEY (`disp_id`),\n  KEY `account_id` (`account_id`),\n  KEY `client_id` (`client_id`),\n  CONSTRAINT `disp_ibfk_1` FOREIGN KEY (`account_id`) REFERENCES `account` (`account_id`),\n  CONSTRAINT `disp_ibfk_2` FOREIGN KEY (`client_id`) REFERENCES `client` (`client_id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: b22dbc19d0fc1b75207cb8c7d51d749ed03a92290c53ea93d2047b22fcf95b5c
  passageSha256: 244ce2c35c5d1896112a2b9f544535566fa69c1a9e8275e1e59f12896aaa6219
  label: 'Declared MySQL schema: disp'
- '@id': references/database-schema#district
  '@type': Passage
  locator: SHOW CREATE TABLE#district
  text: "CREATE TABLE `district` (\n  `district_id` int NOT NULL DEFAULT '0',\n  `A2` text NOT NULL,\n  `A3` text NOT NULL,\n  `A4` text NOT NULL,\n  `A5` text NOT NULL,\n  `A6` text NOT NULL,\n  `A7` text NOT NULL,\n  `A8` int NOT NULL,\n  `A9` int NOT NULL,\n  `A10` double NOT NULL,\n  `A11` int NOT NULL,\n  `A12` double DEFAULT NULL,\n  `A13` double NOT NULL,\n  `A14` int NOT NULL,\n  `A15` int DEFAULT NULL,\n  `A16` int NOT NULL,\n  PRIMARY KEY (`district_id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: b22dbc19d0fc1b75207cb8c7d51d749ed03a92290c53ea93d2047b22fcf95b5c
  passageSha256: 86b915b9eb97fac129093e0108ce8e5dd65ebb3ebd6246b7dc948449ff63804e
  label: 'Declared MySQL schema: district'
- '@id': references/database-schema#loan
  '@type': Passage
  locator: SHOW CREATE TABLE#loan
  text: "CREATE TABLE `loan` (\n  `loan_id` int NOT NULL DEFAULT '0',\n  `account_id` int NOT NULL,\n  `date` date NOT NULL,\n  `amount` int NOT NULL,\n  `duration` int NOT NULL,\n  `payments` double NOT NULL,\n  `status` text NOT NULL,\n  PRIMARY KEY (`loan_id`),\n  KEY `account_id` (`account_id`),\n  CONSTRAINT `loan_ibfk_1` FOREIGN KEY (`account_id`) REFERENCES `account` (`account_id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: b22dbc19d0fc1b75207cb8c7d51d749ed03a92290c53ea93d2047b22fcf95b5c
  passageSha256: af48c6e7c7b662e5847d8e95180ed26a2dc8fc13a7054ea153ff2e468fdb89cc
  label: 'Declared MySQL schema: loan'
- '@id': references/database-schema#order
  '@type': Passage
  locator: SHOW CREATE TABLE#order
  text: "CREATE TABLE `order` (\n  `order_id` int NOT NULL DEFAULT '0',\n  `account_id` int NOT NULL,\n  `bank_to` text NOT NULL,\n  `account_to` int NOT NULL,\n  `amount` double NOT NULL,\n  `k_symbol` text NOT NULL,\n  PRIMARY KEY (`order_id`),\n  KEY `account_id` (`account_id`),\n  CONSTRAINT `order_ibfk_1` FOREIGN KEY (`account_id`) REFERENCES `account` (`account_id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: b22dbc19d0fc1b75207cb8c7d51d749ed03a92290c53ea93d2047b22fcf95b5c
  passageSha256: 4a8943da4d5f74b72b96ff5567de9aecd07ecc7021fc0b8142f7dc2c4ab3b668
  label: 'Declared MySQL schema: order'
- '@id': references/database-schema#trans
  '@type': Passage
  locator: SHOW CREATE TABLE#trans
  text: "CREATE TABLE `trans` (\n  `trans_id` int NOT NULL DEFAULT '0',\n  `account_id` int NOT NULL DEFAULT '0',\n  `date` date NOT NULL,\n  `type` text NOT NULL,\n  `operation` text,\n  `amount` int NOT NULL,\n  `balance` int NOT NULL,\n  `k_symbol` text,\n  `bank` text,\n  `account` int DEFAULT NULL,\n  PRIMARY KEY (`trans_id`),\n  KEY `account_id` (`account_id`),\n  CONSTRAINT `trans_ibfk_1` FOREIGN KEY (`account_id`) REFERENCES `account` (`account_id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: b22dbc19d0fc1b75207cb8c7d51d749ed03a92290c53ea93d2047b22fcf95b5c
  passageSha256: 0b2d3a9b784e0464b8d6d3332f3b08bf75fdc0247901b1d8b6902503cae90ad0
  label: 'Declared MySQL schema: trans'
---

# Declared MySQL schema

## account

Locator: `SHOW CREATE TABLE#account`

```text
CREATE TABLE `account` (
  `account_id` int NOT NULL DEFAULT '0',
  `district_id` int NOT NULL DEFAULT '0',
  `frequency` text NOT NULL,
  `date` date NOT NULL,
  PRIMARY KEY (`account_id`),
  KEY `district_id` (`district_id`),
  CONSTRAINT `account_ibfk_1` FOREIGN KEY (`district_id`) REFERENCES `district` (`district_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## card

Locator: `SHOW CREATE TABLE#card`

```text
CREATE TABLE `card` (
  `card_id` int NOT NULL DEFAULT '0',
  `disp_id` int NOT NULL,
  `type` text NOT NULL,
  `issued` date NOT NULL,
  PRIMARY KEY (`card_id`),
  KEY `disp_id` (`disp_id`),
  CONSTRAINT `card_ibfk_1` FOREIGN KEY (`disp_id`) REFERENCES `disp` (`disp_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## client

Locator: `SHOW CREATE TABLE#client`

```text
CREATE TABLE `client` (
  `client_id` int NOT NULL,
  `gender` text NOT NULL,
  `birth_date` date NOT NULL,
  `district_id` int NOT NULL,
  PRIMARY KEY (`client_id`),
  KEY `district_id` (`district_id`),
  CONSTRAINT `client_ibfk_1` FOREIGN KEY (`district_id`) REFERENCES `district` (`district_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## disp

Locator: `SHOW CREATE TABLE#disp`

```text
CREATE TABLE `disp` (
  `disp_id` int NOT NULL,
  `client_id` int NOT NULL,
  `account_id` int NOT NULL,
  `type` text NOT NULL,
  PRIMARY KEY (`disp_id`),
  KEY `account_id` (`account_id`),
  KEY `client_id` (`client_id`),
  CONSTRAINT `disp_ibfk_1` FOREIGN KEY (`account_id`) REFERENCES `account` (`account_id`),
  CONSTRAINT `disp_ibfk_2` FOREIGN KEY (`client_id`) REFERENCES `client` (`client_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## district

Locator: `SHOW CREATE TABLE#district`

```text
CREATE TABLE `district` (
  `district_id` int NOT NULL DEFAULT '0',
  `A2` text NOT NULL,
  `A3` text NOT NULL,
  `A4` text NOT NULL,
  `A5` text NOT NULL,
  `A6` text NOT NULL,
  `A7` text NOT NULL,
  `A8` int NOT NULL,
  `A9` int NOT NULL,
  `A10` double NOT NULL,
  `A11` int NOT NULL,
  `A12` double DEFAULT NULL,
  `A13` double NOT NULL,
  `A14` int NOT NULL,
  `A15` int DEFAULT NULL,
  `A16` int NOT NULL,
  PRIMARY KEY (`district_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## loan

Locator: `SHOW CREATE TABLE#loan`

```text
CREATE TABLE `loan` (
  `loan_id` int NOT NULL DEFAULT '0',
  `account_id` int NOT NULL,
  `date` date NOT NULL,
  `amount` int NOT NULL,
  `duration` int NOT NULL,
  `payments` double NOT NULL,
  `status` text NOT NULL,
  PRIMARY KEY (`loan_id`),
  KEY `account_id` (`account_id`),
  CONSTRAINT `loan_ibfk_1` FOREIGN KEY (`account_id`) REFERENCES `account` (`account_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## order

Locator: `SHOW CREATE TABLE#order`

```text
CREATE TABLE `order` (
  `order_id` int NOT NULL DEFAULT '0',
  `account_id` int NOT NULL,
  `bank_to` text NOT NULL,
  `account_to` int NOT NULL,
  `amount` double NOT NULL,
  `k_symbol` text NOT NULL,
  PRIMARY KEY (`order_id`),
  KEY `account_id` (`account_id`),
  CONSTRAINT `order_ibfk_1` FOREIGN KEY (`account_id`) REFERENCES `account` (`account_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## trans

Locator: `SHOW CREATE TABLE#trans`

```text
CREATE TABLE `trans` (
  `trans_id` int NOT NULL DEFAULT '0',
  `account_id` int NOT NULL DEFAULT '0',
  `date` date NOT NULL,
  `type` text NOT NULL,
  `operation` text,
  `amount` int NOT NULL,
  `balance` int NOT NULL,
  `k_symbol` text,
  `bank` text,
  `account` int DEFAULT NULL,
  PRIMARY KEY (`trans_id`),
  KEY `account_id` (`account_id`),
  CONSTRAINT `trans_ibfk_1` FOREIGN KEY (`account_id`) REFERENCES `account` (`account_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```
