---
type: reference
title: Declared MySQL schema
description: The CREATE TABLE statements of the database, read from its MySQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/california-schools/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#frpm
  '@type': Passage
  locator: SHOW CREATE TABLE#frpm
  text: "CREATE TABLE `frpm` (\n  `CDSCode` varchar(256) NOT NULL,\n  `Academic Year` text,\n  `County Code` text,\n  `District Code` int DEFAULT NULL,\n  `School Code` text,\n  `County Name` text,\n  `District Name` text,\n  `School Name` text,\n  `District Type` text,\n  `School Type` text,\n  `Educational Option Type` text,\n  `NSLP Provision Status` text,\n  `Charter School (Y/N)` int DEFAULT NULL,\n  `Charter School Number` text,\n  `Charter Funding Type` text,\n  `IRC` int DEFAULT NULL,\n  `Low Grade` text,\n  `High Grade` text,\n  `Enrollment (K-12)` double DEFAULT NULL,\n  `Free Meal Count (K-12)` double DEFAULT NULL,\n  `Percent (%) Eligible Free (K-12)` double DEFAULT NULL,\n  `FRPM Count (K-12)` double DEFAULT NULL,\n  `Percent (%) Eligible FRPM (K-12)` double DEFAULT NULL,\n  `Enrollment (Ages 5-17)` double DEFAULT NULL,\n  `Free Meal Count (Ages 5-17)` double DEFAULT NULL,\n  `Percent (%) Eligible Free (Ages 5-17)` double DEFAULT NULL,\n  `FRPM Count (Ages 5-17)` double DEFAULT NULL,\n  `Percent (%) Eligible FRPM (Ages 5-17)` double DEFAULT NULL,\n  `2013-14 CALPADS Fall 1 Certification Status` int DEFAULT NULL,\n  PRIMARY KEY (`CDSCode`),\n  CONSTRAINT `frpm_ibfk_1` FOREIGN KEY (`CDSCode`) REFERENCES `schools` (`CDSCode`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 191ad50ef0c7892d614a1f960b7c46410b6721c4657de4b4e4c86d42bd63a1c1
  passageSha256: 22afe44d76d323e600924188d1a7f360e3a2688995596f5dc9a959877bf06e25
  label: 'Declared MySQL schema: frpm'
- '@id': references/database-schema#satscores
  '@type': Passage
  locator: SHOW CREATE TABLE#satscores
  text: "CREATE TABLE `satscores` (\n  `cds` varchar(256) NOT NULL,\n  `rtype` text NOT NULL,\n  `sname` text,\n  `dname` text,\n  `cname` text,\n  `enroll12` int NOT NULL,\n  `NumTstTakr` int NOT NULL,\n  `AvgScrRead` int DEFAULT NULL,\n  `AvgScrMath` int DEFAULT NULL,\n  `AvgScrWrite` int DEFAULT NULL,\n  `NumGE1500` int DEFAULT NULL,\n  PRIMARY KEY (`cds`),\n  CONSTRAINT `satscores_ibfk_1` FOREIGN KEY (`cds`) REFERENCES `schools` (`CDSCode`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 191ad50ef0c7892d614a1f960b7c46410b6721c4657de4b4e4c86d42bd63a1c1
  passageSha256: 6281b1c93e0ab321a0626ca8391fa2be220a5ec0c1543ab7c4ee68f7be31de72
  label: 'Declared MySQL schema: satscores'
- '@id': references/database-schema#schools
  '@type': Passage
  locator: SHOW CREATE TABLE#schools
  text: "CREATE TABLE `schools` (\n  `CDSCode` varchar(256) NOT NULL,\n  `NCESDist` text,\n  `NCESSchool` text,\n  `StatusType` text NOT NULL,\n  `County` text NOT NULL,\n  `District` text NOT NULL,\n  `School` text,\n  `Street` text,\n  `StreetAbr` text,\n  `City` text,\n  `Zip` text,\n  `State` text,\n  `MailStreet` text,\n  `MailStrAbr` text,\n  `MailCity` text,\n  `MailZip` text,\n  `MailState` text,\n  `Phone` text,\n  `Ext` text,\n  `Website` text,\n  `OpenDate` date DEFAULT NULL,\n  `ClosedDate` date DEFAULT NULL,\n  `Charter` int DEFAULT NULL,\n  `CharterNum` text,\n  `FundingType` text,\n  `DOC` text NOT NULL,\n  `DOCType` text NOT NULL,\n  `SOC` text,\n  `SOCType` text,\n  `EdOpsCode` text,\n  `EdOpsName` text,\n  `EILCode` text,\n  `EILName` text,\n  `GSoffered` text,\n  `GSserved` text,\n  `Virtual` text,\n  `Magnet` int DEFAULT NULL,\n  `Latitude` double DEFAULT NULL,\n  `Longitude` double DEFAULT NULL,\n  `AdmFName1` text,\n  `AdmLName1` text,\n  `AdmEmail1` text,\n  `AdmFName2` text,\n  `AdmLName2` text,\n  `AdmEmail2` text,\n  `AdmFName3` text,\n  `AdmLName3` text,\n  `AdmEmail3` text,\n  `LastUpdate` date NOT NULL,\n  PRIMARY KEY (`CDSCode`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 191ad50ef0c7892d614a1f960b7c46410b6721c4657de4b4e4c86d42bd63a1c1
  passageSha256: d7eb66aaa1baa479039d0e1b34e7df28d4089f844e211cb423e71dafccea09a7
  label: 'Declared MySQL schema: schools'
---

# Declared MySQL schema

## frpm

Locator: `SHOW CREATE TABLE#frpm`

```text
CREATE TABLE `frpm` (
  `CDSCode` varchar(256) NOT NULL,
  `Academic Year` text,
  `County Code` text,
  `District Code` int DEFAULT NULL,
  `School Code` text,
  `County Name` text,
  `District Name` text,
  `School Name` text,
  `District Type` text,
  `School Type` text,
  `Educational Option Type` text,
  `NSLP Provision Status` text,
  `Charter School (Y/N)` int DEFAULT NULL,
  `Charter School Number` text,
  `Charter Funding Type` text,
  `IRC` int DEFAULT NULL,
  `Low Grade` text,
  `High Grade` text,
  `Enrollment (K-12)` double DEFAULT NULL,
  `Free Meal Count (K-12)` double DEFAULT NULL,
  `Percent (%) Eligible Free (K-12)` double DEFAULT NULL,
  `FRPM Count (K-12)` double DEFAULT NULL,
  `Percent (%) Eligible FRPM (K-12)` double DEFAULT NULL,
  `Enrollment (Ages 5-17)` double DEFAULT NULL,
  `Free Meal Count (Ages 5-17)` double DEFAULT NULL,
  `Percent (%) Eligible Free (Ages 5-17)` double DEFAULT NULL,
  `FRPM Count (Ages 5-17)` double DEFAULT NULL,
  `Percent (%) Eligible FRPM (Ages 5-17)` double DEFAULT NULL,
  `2013-14 CALPADS Fall 1 Certification Status` int DEFAULT NULL,
  PRIMARY KEY (`CDSCode`),
  CONSTRAINT `frpm_ibfk_1` FOREIGN KEY (`CDSCode`) REFERENCES `schools` (`CDSCode`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## satscores

Locator: `SHOW CREATE TABLE#satscores`

```text
CREATE TABLE `satscores` (
  `cds` varchar(256) NOT NULL,
  `rtype` text NOT NULL,
  `sname` text,
  `dname` text,
  `cname` text,
  `enroll12` int NOT NULL,
  `NumTstTakr` int NOT NULL,
  `AvgScrRead` int DEFAULT NULL,
  `AvgScrMath` int DEFAULT NULL,
  `AvgScrWrite` int DEFAULT NULL,
  `NumGE1500` int DEFAULT NULL,
  PRIMARY KEY (`cds`),
  CONSTRAINT `satscores_ibfk_1` FOREIGN KEY (`cds`) REFERENCES `schools` (`CDSCode`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## schools

Locator: `SHOW CREATE TABLE#schools`

```text
CREATE TABLE `schools` (
  `CDSCode` varchar(256) NOT NULL,
  `NCESDist` text,
  `NCESSchool` text,
  `StatusType` text NOT NULL,
  `County` text NOT NULL,
  `District` text NOT NULL,
  `School` text,
  `Street` text,
  `StreetAbr` text,
  `City` text,
  `Zip` text,
  `State` text,
  `MailStreet` text,
  `MailStrAbr` text,
  `MailCity` text,
  `MailZip` text,
  `MailState` text,
  `Phone` text,
  `Ext` text,
  `Website` text,
  `OpenDate` date DEFAULT NULL,
  `ClosedDate` date DEFAULT NULL,
  `Charter` int DEFAULT NULL,
  `CharterNum` text,
  `FundingType` text,
  `DOC` text NOT NULL,
  `DOCType` text NOT NULL,
  `SOC` text,
  `SOCType` text,
  `EdOpsCode` text,
  `EdOpsName` text,
  `EILCode` text,
  `EILName` text,
  `GSoffered` text,
  `GSserved` text,
  `Virtual` text,
  `Magnet` int DEFAULT NULL,
  `Latitude` double DEFAULT NULL,
  `Longitude` double DEFAULT NULL,
  `AdmFName1` text,
  `AdmLName1` text,
  `AdmEmail1` text,
  `AdmFName2` text,
  `AdmLName2` text,
  `AdmEmail2` text,
  `AdmFName3` text,
  `AdmLName3` text,
  `AdmEmail3` text,
  `LastUpdate` date NOT NULL,
  PRIMARY KEY (`CDSCode`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```
