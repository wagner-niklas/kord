---
type: reference
title: Database snapshot
description: Read-only PostgreSQL database public as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/debit-card-specializing/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: postgresql://debit-card-specializing
sourceFileSha256: 4c40eea2dd35f975e012cf84fd01dfe293bfe0d2ad14d535cb94a1d60a51ee2e
lifecycle: accepted
---

# Database snapshot

PostgreSQL 14.25 (Debian 14.25-1.pgdg13+1), namespace `public`, the tables of `debit_card_specializing` (those with a description file); content SHA-256 `4c40eea2dd35f975e012cf84fd01dfe293bfe0d2ad14d535cb94a1d60a51ee2e` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `customers` | 32461 |
| `gasstations` | 5716 |
| `products` | 591 |
| `transactions_1k` | 1000 |
| `yearmonth` | 383282 |
