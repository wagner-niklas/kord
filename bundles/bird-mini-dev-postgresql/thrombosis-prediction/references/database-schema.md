---
type: reference
title: Declared PostgreSQL schema
description: The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#examination
  '@type': Passage
  locator: information_schema.columns#examination
  text: "CREATE TABLE \"examination\" (\n    \"id\" bigint,\n    \"Examination Date\" date,\n    \"aCL IgG\" real,\n    \"aCL IgM\" real,\n    \"ana\" bigint,\n    \"ANA Pattern\" text,\n    \"aCL IgA\" bigint,\n    \"diagnosis\" text,\n    \"kct\" text,\n    \"rvvt\" text,\n    \"lac\" text,\n    \"symptoms\" text,\n    \"thrombosis\" bigint,\n    FOREIGN KEY (\"id\") REFERENCES \"patient\" (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 40958890cbe11f628b11417f8848194fed161728c9fbf9e4b033de9916e069e5
  passageSha256: c707ab643eb999730e5e1351e1a23e6f6ecdd33bab6fd1ba09a56f85519fac02
  label: 'Declared PostgreSQL schema: examination'
- '@id': references/database-schema#laboratory
  '@type': Passage
  locator: information_schema.columns#laboratory
  text: "CREATE TABLE \"laboratory\" (\n    \"id\" bigint DEFAULT '0'::bigint,\n    \"date\" date,\n    \"got\" bigint,\n    \"gpt\" bigint,\n    \"ldh\" bigint,\n    \"alp\" bigint,\n    \"tp\" real,\n    \"alb\" real,\n    \"ua\" real,\n    \"un\" bigint,\n    \"cre\" real,\n    \"T-BIL\" real,\n    \"T-CHO\" bigint,\n    \"tg\" bigint,\n    \"cpk\" bigint,\n    \"glu\" bigint,\n    \"wbc\" real,\n    \"rbc\" real,\n    \"hgb\" real,\n    \"hct\" real,\n    \"plt\" bigint,\n    \"pt\" real,\n    \"aptt\" bigint,\n    \"fg\" real,\n    \"pic\" bigint,\n    \"tat\" bigint,\n    \"tat2\" bigint,\n    \"U-PRO\" text,\n    \"igg\" bigint,\n    \"iga\" bigint,\n    \"igm\" bigint,\n    \"crp\" text,\n    \"ra\" text,\n    \"rf\" text,\n    \"c3\" bigint,\n    \"c4\" bigint,\n    \"rnp\" text,\n    \"sm\" text,\n    \"sc170\" text,\n    \"ssa\" text,\n    \"ssb\" text,\n    \"centromea\" text,\n    \"dna\" text,\n    \"DNA-II\" bigint,\n    FOREIGN KEY (\"id\") REFERENCES \"patient\" (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 40958890cbe11f628b11417f8848194fed161728c9fbf9e4b033de9916e069e5
  passageSha256: ab746a77e2f1350281136d6fa1b6f0d9936d97a776ab22116ad866f4a80456c5
  label: 'Declared PostgreSQL schema: laboratory'
- '@id': references/database-schema#patient
  '@type': Passage
  locator: information_schema.columns#patient
  text: "CREATE TABLE \"patient\" (\n    \"id\" bigint NOT NULL DEFAULT '0'::bigint,\n    \"sex\" text,\n    \"birthday\" date,\n    \"description\" date,\n    \"First Date\" date,\n    \"admission\" text,\n    \"diagnosis\" text,\n    PRIMARY KEY (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 40958890cbe11f628b11417f8848194fed161728c9fbf9e4b033de9916e069e5
  passageSha256: 6da0abe03ef133ba492b5222352c671b9ed7f323c7a796cee03e909357ebf5ac
  label: 'Declared PostgreSQL schema: patient'
---

# Declared PostgreSQL schema

## examination

Locator: `information_schema.columns#examination`

```text
CREATE TABLE "examination" (
    "id" bigint,
    "Examination Date" date,
    "aCL IgG" real,
    "aCL IgM" real,
    "ana" bigint,
    "ANA Pattern" text,
    "aCL IgA" bigint,
    "diagnosis" text,
    "kct" text,
    "rvvt" text,
    "lac" text,
    "symptoms" text,
    "thrombosis" bigint,
    FOREIGN KEY ("id") REFERENCES "patient" ("id")
)
```

## laboratory

Locator: `information_schema.columns#laboratory`

```text
CREATE TABLE "laboratory" (
    "id" bigint DEFAULT '0'::bigint,
    "date" date,
    "got" bigint,
    "gpt" bigint,
    "ldh" bigint,
    "alp" bigint,
    "tp" real,
    "alb" real,
    "ua" real,
    "un" bigint,
    "cre" real,
    "T-BIL" real,
    "T-CHO" bigint,
    "tg" bigint,
    "cpk" bigint,
    "glu" bigint,
    "wbc" real,
    "rbc" real,
    "hgb" real,
    "hct" real,
    "plt" bigint,
    "pt" real,
    "aptt" bigint,
    "fg" real,
    "pic" bigint,
    "tat" bigint,
    "tat2" bigint,
    "U-PRO" text,
    "igg" bigint,
    "iga" bigint,
    "igm" bigint,
    "crp" text,
    "ra" text,
    "rf" text,
    "c3" bigint,
    "c4" bigint,
    "rnp" text,
    "sm" text,
    "sc170" text,
    "ssa" text,
    "ssb" text,
    "centromea" text,
    "dna" text,
    "DNA-II" bigint,
    FOREIGN KEY ("id") REFERENCES "patient" ("id")
)
```

## patient

Locator: `information_schema.columns#patient`

```text
CREATE TABLE "patient" (
    "id" bigint NOT NULL DEFAULT '0'::bigint,
    "sex" text,
    "birthday" date,
    "description" date,
    "First Date" date,
    "admission" text,
    "diagnosis" text,
    PRIMARY KEY ("id")
)
```
