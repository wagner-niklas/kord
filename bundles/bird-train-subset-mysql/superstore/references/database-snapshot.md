---
type: reference
title: Database snapshot
description: Read-only MySQL database superstore as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-mysql/superstore/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-train-subset-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: mysql://superstore
sourceFileSha256: a7c76ca3090f0d5f6d3c2d8337e61859b960d58d02df3bd98995ad1ba18cdd84
lifecycle: accepted
---

# Database snapshot

MySQL 8.4.13, namespace `superstore`; content SHA-256 `a7c76ca3090f0d5f6d3c2d8337e61859b960d58d02df3bd98995ad1ba18cdd84` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `central_superstore` | 4646 |
| `east_superstore` | 5696 |
| `people` | 2501 |
| `product` | 5298 |
| `south_superstore` | 3240 |
| `west_superstore` | 6406 |
