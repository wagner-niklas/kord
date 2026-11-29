---
type: reference
title: Declared MySQL schema
description: The CREATE TABLE statements of the database, read from its MySQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/thrombosis-prediction/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#examination
  '@type': Passage
  locator: SHOW CREATE TABLE#Examination
  text: "CREATE TABLE `Examination` (\n  `ID` int DEFAULT NULL,\n  `Examination Date` date DEFAULT NULL,\n  `aCL IgG` double DEFAULT NULL,\n  `aCL IgM` double DEFAULT NULL,\n  `ANA` int DEFAULT NULL,\n  `ANA Pattern` text,\n  `aCL IgA` int DEFAULT NULL,\n  `Diagnosis` text,\n  `KCT` text,\n  `RVVT` text,\n  `LAC` text,\n  `Symptoms` text,\n  `Thrombosis` int DEFAULT NULL,\n  KEY `ID` (`ID`),\n  CONSTRAINT `examination_ibfk_1` FOREIGN KEY (`ID`) REFERENCES `Patient` (`ID`) ON DELETE CASCADE ON UPDATE CASCADE\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 73ff5e3c6d88b903fe7c8f9713290f2967b61fa961984466541c0d3deda2291e
  passageSha256: e6a07484acce8c2c60e7b587d04791e05ecbb81532f6a0b029113084418f5092
  label: 'Declared MySQL schema: examination'
- '@id': references/database-schema#laboratory
  '@type': Passage
  locator: SHOW CREATE TABLE#Laboratory
  text: "CREATE TABLE `Laboratory` (\n  `ID` int NOT NULL DEFAULT '0',\n  `Date` date NOT NULL,\n  `GOT` int DEFAULT NULL,\n  `GPT` int DEFAULT NULL,\n  `LDH` int DEFAULT NULL,\n  `ALP` int DEFAULT NULL,\n  `TP` double DEFAULT NULL,\n  `ALB` double DEFAULT NULL,\n  `UA` double DEFAULT NULL,\n  `UN` int DEFAULT NULL,\n  `CRE` double DEFAULT NULL,\n  `T-BIL` double DEFAULT NULL,\n  `T-CHO` int DEFAULT NULL,\n  `TG` int DEFAULT NULL,\n  `CPK` int DEFAULT NULL,\n  `GLU` int DEFAULT NULL,\n  `WBC` double DEFAULT NULL,\n  `RBC` double DEFAULT NULL,\n  `HGB` double DEFAULT NULL,\n  `HCT` double DEFAULT NULL,\n  `PLT` int DEFAULT NULL,\n  `PT` double DEFAULT NULL,\n  `APTT` int DEFAULT NULL,\n  `FG` double DEFAULT NULL,\n  `PIC` int DEFAULT NULL,\n  `TAT` int DEFAULT NULL,\n  `TAT2` int DEFAULT NULL,\n  `U-PRO` text,\n  `IGG` int DEFAULT NULL,\n  `IGA` int DEFAULT NULL,\n  `IGM` int DEFAULT NULL,\n  `CRP` text,\n  `RA` text,\n  `RF` text,\n  `C3` int DEFAULT NULL,\n  `C4` int DEFAULT NULL,\n  `RNP` text,\n  `SM` text,\n  `SC170` text,\n  `SSA` text,\n  `SSB` text,\n  `CENTROMEA` text,\n  `DNA` text,\n  `DNA-II` int DEFAULT NULL,\n  PRIMARY KEY (`ID`,`Date`),\n  CONSTRAINT `laboratory_ibfk_1` FOREIGN KEY (`ID`) REFERENCES `Patient` (`ID`) ON DELETE CASCADE ON UPDATE CASCADE\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 73ff5e3c6d88b903fe7c8f9713290f2967b61fa961984466541c0d3deda2291e
  passageSha256: 8ce9a28b4bed711ceb3178fb5029c13b46b6063f8f7d1d10abb7b4fe2b4ac378
  label: 'Declared MySQL schema: laboratory'
- '@id': references/database-schema#patient
  '@type': Passage
  locator: SHOW CREATE TABLE#Patient
  text: "CREATE TABLE `Patient` (\n  `ID` int NOT NULL DEFAULT '0',\n  `SEX` text,\n  `Birthday` date DEFAULT NULL,\n  `Description` date DEFAULT NULL,\n  `First Date` date DEFAULT NULL,\n  `Admission` text,\n  `Diagnosis` text,\n  PRIMARY KEY (`ID`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 73ff5e3c6d88b903fe7c8f9713290f2967b61fa961984466541c0d3deda2291e
  passageSha256: 32210a7546efee9c739f5bc4f66c23990198378953daf31f8a1b475521d39279
  label: 'Declared MySQL schema: patient'
---

# Declared MySQL schema

## examination

Locator: `SHOW CREATE TABLE#Examination`

```text
CREATE TABLE `Examination` (
  `ID` int DEFAULT NULL,
  `Examination Date` date DEFAULT NULL,
  `aCL IgG` double DEFAULT NULL,
  `aCL IgM` double DEFAULT NULL,
  `ANA` int DEFAULT NULL,
  `ANA Pattern` text,
  `aCL IgA` int DEFAULT NULL,
  `Diagnosis` text,
  `KCT` text,
  `RVVT` text,
  `LAC` text,
  `Symptoms` text,
  `Thrombosis` int DEFAULT NULL,
  KEY `ID` (`ID`),
  CONSTRAINT `examination_ibfk_1` FOREIGN KEY (`ID`) REFERENCES `Patient` (`ID`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## laboratory

Locator: `SHOW CREATE TABLE#Laboratory`

```text
CREATE TABLE `Laboratory` (
  `ID` int NOT NULL DEFAULT '0',
  `Date` date NOT NULL,
  `GOT` int DEFAULT NULL,
  `GPT` int DEFAULT NULL,
  `LDH` int DEFAULT NULL,
  `ALP` int DEFAULT NULL,
  `TP` double DEFAULT NULL,
  `ALB` double DEFAULT NULL,
  `UA` double DEFAULT NULL,
  `UN` int DEFAULT NULL,
  `CRE` double DEFAULT NULL,
  `T-BIL` double DEFAULT NULL,
  `T-CHO` int DEFAULT NULL,
  `TG` int DEFAULT NULL,
  `CPK` int DEFAULT NULL,
  `GLU` int DEFAULT NULL,
  `WBC` double DEFAULT NULL,
  `RBC` double DEFAULT NULL,
  `HGB` double DEFAULT NULL,
  `HCT` double DEFAULT NULL,
  `PLT` int DEFAULT NULL,
  `PT` double DEFAULT NULL,
  `APTT` int DEFAULT NULL,
  `FG` double DEFAULT NULL,
  `PIC` int DEFAULT NULL,
  `TAT` int DEFAULT NULL,
  `TAT2` int DEFAULT NULL,
  `U-PRO` text,
  `IGG` int DEFAULT NULL,
  `IGA` int DEFAULT NULL,
  `IGM` int DEFAULT NULL,
  `CRP` text,
  `RA` text,
  `RF` text,
  `C3` int DEFAULT NULL,
  `C4` int DEFAULT NULL,
  `RNP` text,
  `SM` text,
  `SC170` text,
  `SSA` text,
  `SSB` text,
  `CENTROMEA` text,
  `DNA` text,
  `DNA-II` int DEFAULT NULL,
  PRIMARY KEY (`ID`,`Date`),
  CONSTRAINT `laboratory_ibfk_1` FOREIGN KEY (`ID`) REFERENCES `Patient` (`ID`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## patient

Locator: `SHOW CREATE TABLE#Patient`

```text
CREATE TABLE `Patient` (
  `ID` int NOT NULL DEFAULT '0',
  `SEX` text,
  `Birthday` date DEFAULT NULL,
  `Description` date DEFAULT NULL,
  `First Date` date DEFAULT NULL,
  `Admission` text,
  `Diagnosis` text,
  PRIMARY KEY (`ID`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```
