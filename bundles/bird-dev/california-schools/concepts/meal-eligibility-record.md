---
type: concept
title: meal eligibility record
description: A meal eligibility record is a set of enrollment and meal eligibility counts for a California public school or district office for the 2014-2015 academic year, identified by its CDSCode.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/california-schools/
'@id': concepts/meal-eligibility-record
'@type': Concept
isPartOf: ./
page: concepts/meal-eligibility-record.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/frpm]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/meal-eligibility-record#definition
  '@type': Claim
  statement: A meal eligibility record is a set of enrollment and meal eligibility counts for a California public school or district office for the 2014-2015 academic year, identified by its CDSCode.
  about: concepts/meal-eligibility-record
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# meal eligibility record

A meal eligibility record is a set of enrollment and meal eligibility counts for a California public school or district office for the 2014-2015 academic year, identified by its CDSCode.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`frpm`](../tables/frpm.md); its other columns are on the table page.

## Rules computed per meal eligibility record

- [eligible free rate (Enrollment (K-12), Free Meal Count (K-12))](../rules/eligible-free-rate.md) (candidate): eligible free rate = Free Meal Count / Enrollment
- [eligible FRPM rate](../rules/eligible-frpm-rate.md) (candidate): eligible FRPM rate = FRPM / Enrollment
- [eligible free rate (Enrollment (Ages 5-17), Free Meal Count (Ages 5-17))](../rules/eligible-free-rate-2.md) (candidate): eligible free rate = Free Meal Count / Enrollment

## Relationships of its table

- [frpm.CDSCode → schools.CDSCode](../mappings/frpm-cdscode-to-schools.md) (accepted)

## Code lists of its columns

- [`frpm.Charter School (Y/N)`](../values/frpm-col-charter-school-y-n.md)

## Open questions about its table

- Which units do the FRPM count and percentage columns use? ([table page](../tables/frpm.md))
- What does the value '2014-2015' in `frpm.Academic Year` represent? ([table page](../tables/frpm.md))
- What do the values of `frpm.NSLP Provision Status` mean? ([table page](../tables/frpm.md))
- What do the values 0 and 1 in `frpm.IRC` represent? ([table page](../tables/frpm.md))
- What do the values in `frpm.Low Grade` and `frpm.High Grade` represent? ([table page](../tables/frpm.md))
- What does the value 1 in `frpm.2013-14 CALPADS Fall 1 Certification Status` mean? ([table page](../tables/frpm.md))
