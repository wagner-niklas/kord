---
type: reference
title: Database snapshot
description: Read-only SQLite file financial.sqlite as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-sqlite/financial/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-mini-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: sqlite://financial
sourceFileSha256: d15d89cdb068a202b6f2b99342af44dffc1d52545b39ceaf62efdc0ba570101e
lifecycle: accepted
---

# Database snapshot

File `financial.sqlite`, SHA-256 `d15d89cdb068a202b6f2b99342af44dffc1d52545b39ceaf62efdc0ba570101e`, 71294976 bytes. Inspected with SQLite 3.54.1 in read-only mode.

| Table | Rows |
|---|---|
| `account` | 4500 |
| `card` | 892 |
| `client` | 5369 |
| `disp` | 5369 |
| `district` | 77 |
| `loan` | 682 |
| `order` | 6471 |
| `trans` | 1056320 |
