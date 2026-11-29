---
type: reference
title: Database snapshot
description: Read-only MySQL database BIRD as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/superhero/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: mysql://superhero
sourceFileSha256: ce9296bb603842124ecc0345cba2c2a976746e0b4d088c7180fdcb60fd267f01
lifecycle: accepted
---

# Database snapshot

MySQL 8.4.13, namespace `BIRD`, the tables of `superhero` (those with a description file); content SHA-256 `ce9296bb603842124ecc0345cba2c2a976746e0b4d088c7180fdcb60fd267f01` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `alignment` | 4 |
| `attribute` | 6 |
| `colour` | 35 |
| `gender` | 3 |
| `hero_attribute` | 3738 |
| `hero_power` | 5825 |
| `publisher` | 25 |
| `race` | 61 |
| `superhero` | 750 |
| `superpower` | 167 |
