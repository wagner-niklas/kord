---
type: reference
title: Database snapshot
description: Read-only MySQL database BIRD as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/formula-1/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: mysql://formula-1
sourceFileSha256: 103617f7cbcc671761be3b25a067f9c9d15fd0052fe05d2ea29abbea2c522810
lifecycle: accepted
---

# Database snapshot

MySQL 8.4.13, namespace `BIRD`, the tables of `formula_1` (those with a description file); content SHA-256 `103617f7cbcc671761be3b25a067f9c9d15fd0052fe05d2ea29abbea2c522810` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `circuits` | 72 |
| `constructorResults` | 10843 |
| `constructorStandings` | 11638 |
| `constructors` | 208 |
| `driverStandings` | 31236 |
| `drivers` | 840 |
| `lapTimes` | 400524 |
| `pitStops` | 5815 |
| `qualifying` | 6967 |
| `races` | 954 |
| `results` | 23179 |
| `seasons` | 68 |
| `status` | 134 |
