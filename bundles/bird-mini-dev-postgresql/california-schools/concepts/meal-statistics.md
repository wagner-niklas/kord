---
type: concept
title: meal statistics
description: A meal statistics is a school's Free and Reduced Price Meal data for the 2014-2015 academic year, identified by its CDSCode.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/california-schools/
'@id': concepts/meal-statistics
'@type': Concept
isPartOf: ./
page: concepts/meal-statistics.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/frpm]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/meal-statistics#definition
  '@type': Claim
  statement: A meal statistics is a school's Free and Reduced Price Meal data for the 2014-2015 academic year, identified by its CDSCode.
  about: concepts/meal-statistics
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# meal statistics

A meal statistics is a school's Free and Reduced Price Meal data for the 2014-2015 academic year, identified by its CDSCode.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`frpm`](../tables/frpm.md); its other columns are on the table page.

## Rules computed per meal statistics

- [eligible free rate (Enrollment (K-12), Free Meal Count (K-12))](../rules/eligible-free-rate.md) (candidate): eligible free rate = Free Meal Count / Enrollment
- [eligible FRPM rate](../rules/eligible-frpm-rate.md) (candidate): eligible FRPM rate = FRPM / Enrollment
- [eligible free rate (Enrollment (Ages 5-17), Free Meal Count (Ages 5-17))](../rules/eligible-free-rate-2.md) (candidate): eligible free rate = Free Meal Count / Enrollment

## Relationships of its table

- [frpm.cdscode → schools.cdscode](../mappings/frpm-cdscode-to-schools.md) (accepted)

## Code lists of its columns

- [`frpm.Charter School (Y/N)`](../values/frpm-col-charter-school-y-n.md)

## Open questions about its table

- Are the values in the Percent (%) Eligible Free and Percent (%) Eligible FRPM columns expressed as fractions (0 to 1) or as percentages (0 to 100)? ([table page](../tables/frpm.md))
- What does the value '2014-2015' in frpm.Academic Year represent? Is it a school year label, a fiscal year, or a coded identifier? ([table page](../tables/frpm.md))
- What do the values in frpm.NSLP Provision Status (e.g., 'Provision 2', 'Breakfast Provision 2', 'CEP', 'Multiple Provision Types', 'Provision 1') mean, and how do they affect FRPM eligibility calculations? ([table page](../tables/frpm.md))
- What does the integer value in frpm.IRC (0 or 1) represent? ([table page](../tables/frpm.md))
- What do the text values in frpm.Low Grade (e.g., 'K', 'P') and frpm.High Grade (e.g., '12') represent? Are they grade levels, and what does 'P' stand for? ([table page](../tables/frpm.md))
- What does the integer value 1 in frpm.2013-14 CALPADS Fall 1 Certification Status represent? ([table page](../tables/frpm.md))
