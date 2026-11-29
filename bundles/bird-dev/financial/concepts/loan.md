---
type: concept
title: loan
description: A loan is an amount granted to an account on a date, to be repaid over a duration with regular payments and a status.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/financial/
'@id': concepts/loan
'@type': Concept
isPartOf: ./
page: concepts/loan.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/loan]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/loan#definition
  '@type': Claim
  statement: A loan is an amount granted to an account on a date, to be repaid over a duration with regular payments and a status.
  about: concepts/loan
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# loan

A loan is an amount granted to an account on a date, to be repaid over a duration with regular payments and a status.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`loan`](../tables/loan.md); its other columns are on the table page.

## Relationships of its table

- [loan.account_id → account.account_id](../mappings/loan-account-id-to-account.md) (accepted)

## Code lists of its columns

- [`loan.status`](../values/loan-col-status.md)
