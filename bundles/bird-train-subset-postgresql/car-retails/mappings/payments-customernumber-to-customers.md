---
type: relationship
title: payments.customernumber → customers.customernumber
description: Rows of payments refer to rows of customers, the customer who made the payment; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/car-retails/
'@id': mappings/payments-customernumber-to-customers
'@type': Relationship
isPartOf: ./
page: mappings/payments-customernumber-to-customers.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/payments
referencedTable: tables/customers
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/payments#col-customernumber
  rightColumn: tables/customers#col-customernumber
profile:
  '@id': mappings/payments-customernumber-to-customers#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 273
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 98
  matchedSourceRowCount: 273
  matchedDistinctKeyCount: 98
  orphanRowCount: 0
  targetRowCount: 122
  targetDistinctKeyCount: 122
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 1
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/payments-customernumber-to-customers#predicate
  '@type': ObjectProperty
  label: customer
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/payments-customernumber-to-customers#inverse
    '@type': ObjectProperty
    label: payments
    namingBasis: concept-binding
  subjectConcept: concepts/payment
  objectConcept: concepts/customer
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/payments-customernumber-to-customers
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/payments-customernumber-to-customers#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/payments-customernumber-to-customers
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/payments-customernumber-to-customers#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/payments-customernumber-to-customers#membership
  '@type': Claim
  statement: payments rows refer to customers rows through payments.customernumber = customers.customernumber.
  about: mappings/payments-customernumber-to-customers
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#payments]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship payments.customernumber → customers.customernumber

payments rows refer to customers rows through payments.customernumber = customers.customernumber.

Predicate *customer* (`payments` → `customers`), inverse *payments* (`customers` → `payments`); named in the concept [customer](../concepts/customer.md). Measured: each `payments` row has exactly one customer; 98 of 122 `customers` keys have payments, 2.8 on average.

Meaning: for a `payments` row, the referenced `customers` row is the customer who made the payment, as the concept [customer](../concepts/customer.md) (candidate) states for `payments.customernumber`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `payments` row refers to exactly 1 `customers` row; each `customers` row is referred to by any number of `payments` rows.

## What the data shows

- `payments` has 273 rows; all have a value in `customernumber`.
- 273 of the 273 rows with a value match a row in `customers`; none is unmatched.
- `customernumber` is unique in `customers` (122 rows, 122 distinct values): the join returns at most one `customers` row for each `payments` row.
- The rows of `payments` use 98 of these 122 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
