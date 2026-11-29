---
type: lookup_policy
title: Pipeline required lookup policy
description: Uncalibrated development default, version 1, that disallows source and target NULL keys and requires 100% row and distinct-key coverage of non-NULL source keys, unique non-NULL target values, at least three non-NULL source rows and two distinct source keys.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/food-inspection-2/
'@id': policies/pipeline-required-lookup-v1
'@type': LookupPolicy
isPartOf: ./
page: policies/pipeline-required-lookup-v1.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
allowSourceNulls: false
requireNonNullTarget: true
minimumCoverage: {'@value': '1.0', '@type': 'xsd:decimal'}
minimumNonNullRows: 3
minimumDistinctKeys: 2
version: '1'
scope: scopes/snapshot-v1
---

# Pipeline required lookup policy

A lookup policy is a measurable test of whether a column pair works as a lookup: each referring row finds exactly one row of the referenced table. A relationship page states for each policy whether its measured counts pass it. Passing means the counts fit; it does not show that the relationship is meant.

Passing this policy means that every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.

Uncalibrated development default, version 1, that disallows source and target NULL keys and requires 100% row and distinct-key coverage of non-NULL source keys, unique non-NULL target values, at least three non-NULL source rows and two distinct source keys.

| Requirement | Value |
|---|---|
| NULL keys in the referring table | not allowed |
| NULL keys in the referenced table | not allowed |
| Minimum share of referring rows and keys that match | 1.0 |
| Minimum non-NULL referring rows | 3 |
| Minimum distinct referring keys | 2 |

Relationship pages state whether their measurement is compatible with this policy. The thresholds are uncalibrated development defaults; compatibility is a measured property, not proof that the relationship is meant.
