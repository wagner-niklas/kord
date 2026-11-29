---
type: reference
title: Declared PostgreSQL schema
description: The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/california-schools/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#frpm
  '@type': Passage
  locator: information_schema.columns#frpm
  text: "CREATE TABLE \"frpm\" (\n    \"cdscode\" text,\n    \"Academic Year\" text,\n    \"County Code\" text,\n    \"District Code\" bigint,\n    \"School Code\" text,\n    \"County Name\" text,\n    \"District Name\" text,\n    \"School Name\" text,\n    \"District Type\" text,\n    \"School Type\" text,\n    \"Educational Option Type\" text,\n    \"NSLP Provision Status\" text,\n    \"Charter School (Y/N)\" bigint,\n    \"Charter School Number\" text,\n    \"Charter Funding Type\" text,\n    \"irc\" bigint,\n    \"Low Grade\" text,\n    \"High Grade\" text,\n    \"Enrollment (K-12)\" real,\n    \"Free Meal Count (K-12)\" real,\n    \"Percent (%) Eligible Free (K-12)\" real,\n    \"FRPM Count (K-12)\" real,\n    \"Percent (%) Eligible FRPM (K-12)\" real,\n    \"Enrollment (Ages 5-17)\" real,\n    \"Free Meal Count (Ages 5-17)\" real,\n    \"Percent (%) Eligible Free (Ages 5-17)\" real,\n    \"FRPM Count (Ages 5-17)\" real,\n    \"Percent (%) Eligible FRPM (Ages 5-17)\" real,\n    \"2013-14 CALPADS Fall 1 Certification Status\" bigint,\n    FOREIGN KEY (\"cdscode\") REFERENCES \"schools\" (\"cdscode\")\n)"
  textKind: verbatim-ddl
  sourceVersion: fc9d56800b8b42b40358594f424bd913f2917f9d59449ab712d82504e3b037b4
  passageSha256: cb2b2bbdb9b70ed405693f77358be34afbe75ece988f70d52af7db1eae9027b5
  label: 'Declared PostgreSQL schema: frpm'
- '@id': references/database-schema#satscores
  '@type': Passage
  locator: information_schema.columns#satscores
  text: "CREATE TABLE \"satscores\" (\n    \"cds\" text NOT NULL,\n    \"rtype\" text,\n    \"sname\" text,\n    \"dname\" text,\n    \"cname\" text,\n    \"enroll12\" bigint,\n    \"numtsttakr\" bigint,\n    \"avgscrread\" bigint,\n    \"avgscrmath\" bigint,\n    \"avgscrwrite\" bigint,\n    \"numge1500\" bigint,\n    PRIMARY KEY (\"cds\"),\n    FOREIGN KEY (\"cds\") REFERENCES \"schools\" (\"cdscode\")\n)"
  textKind: verbatim-ddl
  sourceVersion: fc9d56800b8b42b40358594f424bd913f2917f9d59449ab712d82504e3b037b4
  passageSha256: a09d9e1281885da23f3332ee3975ba1f62a687b92d55d3ac33eb03c7121febbb
  label: 'Declared PostgreSQL schema: satscores'
- '@id': references/database-schema#schools
  '@type': Passage
  locator: information_schema.columns#schools
  text: "CREATE TABLE \"schools\" (\n    \"cdscode\" text,\n    \"ncesdist\" text,\n    \"ncesschool\" text,\n    \"statustype\" text,\n    \"county\" text,\n    \"district\" text,\n    \"school\" text,\n    \"street\" text,\n    \"streetabr\" text,\n    \"city\" text,\n    \"zip\" text,\n    \"state\" text,\n    \"mailstreet\" text,\n    \"mailstrabr\" text,\n    \"mailcity\" text,\n    \"mailzip\" text,\n    \"mailstate\" text,\n    \"phone\" text,\n    \"ext\" text,\n    \"website\" text,\n    \"opendate\" date,\n    \"closeddate\" date,\n    \"charter\" bigint,\n    \"charternum\" text,\n    \"fundingtype\" text,\n    \"doc\" text,\n    \"doctype\" text,\n    \"soc\" text,\n    \"soctype\" text,\n    \"edopscode\" text,\n    \"edopsname\" text,\n    \"eilcode\" text,\n    \"eilname\" text,\n    \"gsoffered\" text,\n    \"gsserved\" text,\n    \"virtual\" text,\n    \"magnet\" bigint,\n    \"latitude\" real,\n    \"longitude\" real,\n    \"admfname1\" text,\n    \"admlname1\" text,\n    \"admemail1\" text,\n    \"admfname2\" text,\n    \"admlname2\" text,\n    \"admemail2\" text,\n    \"admfname3\" text,\n    \"admlname3\" text,\n    \"admemail3\" text,\n    \"lastupdate\" date\n)"
  textKind: verbatim-ddl
  sourceVersion: fc9d56800b8b42b40358594f424bd913f2917f9d59449ab712d82504e3b037b4
  passageSha256: db4d0be75750692726f75e703d05600a8c77198ed9f36d76e08b5b983a6b56e3
  label: 'Declared PostgreSQL schema: schools'
---

# Declared PostgreSQL schema

## frpm

Locator: `information_schema.columns#frpm`

```text
CREATE TABLE "frpm" (
    "cdscode" text,
    "Academic Year" text,
    "County Code" text,
    "District Code" bigint,
    "School Code" text,
    "County Name" text,
    "District Name" text,
    "School Name" text,
    "District Type" text,
    "School Type" text,
    "Educational Option Type" text,
    "NSLP Provision Status" text,
    "Charter School (Y/N)" bigint,
    "Charter School Number" text,
    "Charter Funding Type" text,
    "irc" bigint,
    "Low Grade" text,
    "High Grade" text,
    "Enrollment (K-12)" real,
    "Free Meal Count (K-12)" real,
    "Percent (%) Eligible Free (K-12)" real,
    "FRPM Count (K-12)" real,
    "Percent (%) Eligible FRPM (K-12)" real,
    "Enrollment (Ages 5-17)" real,
    "Free Meal Count (Ages 5-17)" real,
    "Percent (%) Eligible Free (Ages 5-17)" real,
    "FRPM Count (Ages 5-17)" real,
    "Percent (%) Eligible FRPM (Ages 5-17)" real,
    "2013-14 CALPADS Fall 1 Certification Status" bigint,
    FOREIGN KEY ("cdscode") REFERENCES "schools" ("cdscode")
)
```

## satscores

Locator: `information_schema.columns#satscores`

```text
CREATE TABLE "satscores" (
    "cds" text NOT NULL,
    "rtype" text,
    "sname" text,
    "dname" text,
    "cname" text,
    "enroll12" bigint,
    "numtsttakr" bigint,
    "avgscrread" bigint,
    "avgscrmath" bigint,
    "avgscrwrite" bigint,
    "numge1500" bigint,
    PRIMARY KEY ("cds"),
    FOREIGN KEY ("cds") REFERENCES "schools" ("cdscode")
)
```

## schools

Locator: `information_schema.columns#schools`

```text
CREATE TABLE "schools" (
    "cdscode" text,
    "ncesdist" text,
    "ncesschool" text,
    "statustype" text,
    "county" text,
    "district" text,
    "school" text,
    "street" text,
    "streetabr" text,
    "city" text,
    "zip" text,
    "state" text,
    "mailstreet" text,
    "mailstrabr" text,
    "mailcity" text,
    "mailzip" text,
    "mailstate" text,
    "phone" text,
    "ext" text,
    "website" text,
    "opendate" date,
    "closeddate" date,
    "charter" bigint,
    "charternum" text,
    "fundingtype" text,
    "doc" text,
    "doctype" text,
    "soc" text,
    "soctype" text,
    "edopscode" text,
    "edopsname" text,
    "eilcode" text,
    "eilname" text,
    "gsoffered" text,
    "gsserved" text,
    "virtual" text,
    "magnet" bigint,
    "latitude" real,
    "longitude" real,
    "admfname1" text,
    "admlname1" text,
    "admemail1" text,
    "admfname2" text,
    "admlname2" text,
    "admemail2" text,
    "admfname3" text,
    "admlname3" text,
    "admemail3" text,
    "lastupdate" date
)
```
