---
type: lookup_policy
title: Pipeline optional lookup policy
description: Uncalibrated development default, version 1, that allows source and target NULL keys and requires at least 95% row and distinct-key coverage of non-NULL source keys (tolerated orphans remain recorded), unique non-NULL target values, at least three non-NULL source rows and two distinct source keys.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/food-inspection-2/
'@id': policies/pipeline-optional-lookup-v1
'@type': LookupPolicy
isPartOf: ./
page: policies/pipeline-optional-lookup-v1.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
allowSourceNulls: true
requireNonNullTarget: false
minimumCoverage: {'@value': '0.95', '@type': 'xsd:decimal'}
minimumNonNullRows: 3
minimumDistinctKeys: 2
version: '1'
scope: scopes/snapshot-v1
---

# Pipeline optional lookup policy

A lookup policy is a measurable test of whether a column pair works as a lookup: each referring row finds exactly one row of the referenced table. A relationship page states for each policy whether its measured counts pass it. Passing means the counts fit; it does not show that the relationship is meant.

Passing this policy means that a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.

Uncalibrated development default, version 1, that allows source and target NULL keys and requires at least 95% row and distinct-key coverage of non-NULL source keys (tolerated orphans remain recorded), unique non-NULL target values, at least three non-NULL source rows and two distinct source keys.

| Requirement | Value |
|---|---|
| NULL keys in the referring table | allowed |
| NULL keys in the referenced table | allowed |
| Minimum share of referring rows and keys that match | 0.95 |
| Minimum non-NULL referring rows | 3 |
| Minimum distinct referring keys | 2 |

Relationship pages state whether their measurement is compatible with this policy. The thresholds are uncalibrated development defaults; compatibility is a measured property, not proof that the relationship is meant.
