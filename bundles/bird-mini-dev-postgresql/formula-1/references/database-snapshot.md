---
type: reference
title: Database snapshot
description: Read-only PostgreSQL database public as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/formula-1/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: postgresql://formula-1
sourceFileSha256: b567174054cf1dc077b51a7c89f859e5eb4710a68d108c3b0957c69d232461a5
lifecycle: accepted
---

# Database snapshot

PostgreSQL 14.25 (Debian 14.25-1.pgdg13+1), namespace `public`, the tables of `formula_1` (those with a description file); content SHA-256 `b567174054cf1dc077b51a7c89f859e5eb4710a68d108c3b0957c69d232461a5` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `circuits` | 72 |
| `constructorresults` | 11082 |
| `constructors` | 208 |
| `constructorstandings` | 11836 |
| `drivers` | 840 |
| `driverstandings` | 31578 |
| `laptimes` | 400524 |
| `pitstops` | 5815 |
| `qualifying` | 6967 |
| `races` | 954 |
| `results` | 23179 |
| `seasons` | 68 |
| `status` | 134 |
