---
type: concept
title: income receipt
description: An income receipt is an amount of funds received by the club on a date from a source, with optional notes and a linked member.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/student-club/
'@id': concepts/income-receipt
'@type': Concept
isPartOf: ./
page: concepts/income-receipt.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/income]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/income-receipt#definition
  '@type': Claim
  statement: An income receipt is an amount of funds received by the club on a date from a source, with optional notes and a linked member.
  about: concepts/income-receipt
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# income receipt

An income receipt is an amount of funds received by the club on a date from a source, with optional notes and a linked member.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`income`](../tables/income.md); its other columns are on the table page.

## Relationships of its table

- [income.link_to_member → member.member_id](../mappings/income-link-to-member-to-member.md) (accepted)
