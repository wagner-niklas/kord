---
type: concept
title: customer
description: A person who places orders, identified by Customer ID and located in a region, with name, segment, and address details.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/superstore/
'@id': concepts/customer
'@type': Concept
isPartOf: ./
page: concepts/customer.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/people]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/people#col-customer-name
  scopeTable: tables/people
  role: label
  description: the name of the customer
  label: people.Customer Name
- '@type': Mapping
  mapsColumn: tables/central-superstore#col-customer-id
  scopeTable: tables/central-superstore
  role: reference
  description: customer who placed the order line item
  label: central_superstore.Customer ID
- '@type': Mapping
  mapsColumn: tables/east-superstore#col-customer-id
  scopeTable: tables/east-superstore
  role: reference
  description: customer who placed the order line item
  label: east_superstore.Customer ID
- '@type': Mapping
  mapsColumn: tables/south-superstore#col-customer-id
  scopeTable: tables/south-superstore
  role: reference
  description: customer who placed the order line item
  label: south_superstore.Customer ID
- '@type': Mapping
  mapsColumn: tables/west-superstore#col-customer-id
  scopeTable: tables/west-superstore
  role: reference
  description: customer who placed the order line item
  label: west_superstore.Customer ID
claim:
- '@id': concepts/customer#definition
  '@type': Claim
  statement: A person who places orders, identified by Customer ID and located in a region, with name, segment, and address details.
  about: concepts/customer
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#people-customer-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the id of the customers
  assessment: {'@type': Assessment, supportState: supported}
---

# customer

A person who places orders, identified by Customer ID and located in a region, with name, segment, and address details.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#people-customer-id`](../references/database-description.md#people-customer-id): “the id of the customers”

Instances: rows of [`people`](../tables/people.md), named by `Customer Name`; its other columns are on the table page.

## Columns

- [`people.Customer Name`](../tables/people.md) (label): the name of the customer. Reached from `central_superstore` via `Customer ID`, `region` ([mappings/central-superstore-customer-id-region-to-people](../mappings/central-superstore-customer-id-region-to-people.md), accepted); `east_superstore` via `Customer ID`, `region` ([mappings/east-superstore-customer-id-region-to-people](../mappings/east-superstore-customer-id-region-to-people.md), accepted); `south_superstore` via `Customer ID`, `region` ([mappings/south-superstore-customer-id-region-to-people](../mappings/south-superstore-customer-id-region-to-people.md), accepted); `west_superstore` via `Customer ID`, `region` ([mappings/west-superstore-customer-id-region-to-people](../mappings/west-superstore-customer-id-region-to-people.md), accepted).
- [`central_superstore.Customer ID`](../tables/central-superstore.md) (reference): customer who placed the order line item. Refers to `people` through [mappings/central-superstore-customer-id-region-to-people](../mappings/central-superstore-customer-id-region-to-people.md) (accepted).
- [`east_superstore.Customer ID`](../tables/east-superstore.md) (reference): customer who placed the order line item. Refers to `people` through [mappings/east-superstore-customer-id-region-to-people](../mappings/east-superstore-customer-id-region-to-people.md) (accepted).
- [`south_superstore.Customer ID`](../tables/south-superstore.md) (reference): customer who placed the order line item. Refers to `people` through [mappings/south-superstore-customer-id-region-to-people](../mappings/south-superstore-customer-id-region-to-people.md) (accepted).
- [`west_superstore.Customer ID`](../tables/west-superstore.md) (reference): customer who placed the order line item. Refers to `people` through [mappings/west-superstore-customer-id-region-to-people](../mappings/west-superstore-customer-id-region-to-people.md) (accepted).

## Relationships of its table

- [central_superstore (Customer ID, region) → people (Customer ID, region)](../mappings/central-superstore-customer-id-region-to-people.md) (accepted)
- [east_superstore (Customer ID, region) → people (Customer ID, region)](../mappings/east-superstore-customer-id-region-to-people.md) (accepted)
- [south_superstore (Customer ID, region) → people (Customer ID, region)](../mappings/south-superstore-customer-id-region-to-people.md) (accepted)
- [west_superstore (Customer ID, region) → people (Customer ID, region)](../mappings/west-superstore-customer-id-region-to-people.md) (accepted)

## Code lists of its columns

- [`people.region`](../values/people-col-region.md)
- [`people.segment`](../values/people-col-segment.md)
