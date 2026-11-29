---
type: relationship
title: disp.client_id → client.client_id
description: Rows of disp refer to rows of client, the client involved in the disposition; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/financial/
'@id': mappings/disp-client-id-to-client
'@type': Relationship
isPartOf: ./
page: mappings/disp-client-id-to-client.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/disp
referencedTable: tables/client
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/disp#col-client-id
  rightColumn: tables/client#col-client-id
profile:
  '@id': mappings/disp-client-id-to-client#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 5369
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 5369
  matchedSourceRowCount: 5369
  matchedDistinctKeyCount: 5369
  orphanRowCount: 0
  targetRowCount: 5369
  targetDistinctKeyCount: 5369
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/disp-client-id-to-client#predicate
  '@type': ObjectProperty
  label: client
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/disp-client-id-to-client#inverse
    '@type': ObjectProperty
    label: dispositions
    namingBasis: concept-binding
  subjectConcept: concepts/disposition
  objectConcept: concepts/client
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/disp-client-id-to-client
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/disp-client-id-to-client#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/disp-client-id-to-client
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/disp-client-id-to-client#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/disp-client-id-to-client#membership
  '@type': Claim
  statement: disp rows refer to client rows through disp.client_id = client.client_id.
  about: mappings/disp-client-id-to-client
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#disp]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship disp.client_id → client.client_id

disp rows refer to client rows through disp.client_id = client.client_id.

Predicate *client* (`disp` → `client`), inverse *dispositions* (`client` → `disp`); named in the concept [client](../concepts/client.md). Measured: each `disp` row has exactly one client; 5369 of 5369 `client` keys have dispositions, 1.0 on average.

Meaning: for a `disp` row, the referenced `client` row is the client involved in the disposition, as the concept [client](../concepts/client.md) (candidate) states for `disp.client_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `disp` row refers to 0 or 1 `client` row; each `client` row is referred to by any number of `disp` rows.

## What the data shows

- `disp` has 5369 rows; all have a value in `client_id`.
- 5369 of the 5369 rows with a value match a row in `client`; none is unmatched.
- `client_id` is unique in `client` (5369 rows, 5369 distinct values): the join returns at most one `client` row for each `disp` row.
- The rows of `disp` use 5369 of these 5369 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
