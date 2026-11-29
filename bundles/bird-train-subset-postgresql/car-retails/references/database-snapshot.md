---
type: reference
title: Database snapshot
description: Read-only PostgreSQL database car_retails as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/car-retails/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: postgresql://car-retails
sourceFileSha256: a3597157035b6adf94d04c35b9bb5ed942c0c2e6d99d54db8e1c0f847bbe6300
lifecycle: accepted
---

# Database snapshot

PostgreSQL 14.25 (Debian 14.25-1.pgdg13+1), namespace `car_retails`; content SHA-256 `a3597157035b6adf94d04c35b9bb5ed942c0c2e6d99d54db8e1c0f847bbe6300` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `customers` | 122 |
| `employees` | 23 |
| `offices` | 7 |
| `orderdetails` | 2996 |
| `orders` | 326 |
| `payments` | 273 |
| `productlines` | 7 |
| `products` | 110 |
