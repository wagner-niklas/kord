---
type: concept
title: university annual statistics
description: University annual statistics are a set of annual statistics for one university in a given year.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/university/
'@id': concepts/university-annual-statistics
'@type': Concept
isPartOf: ./
page: concepts/university-annual-statistics.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/university-year]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/university-annual-statistics#definition
  '@type': Claim
  statement: University annual statistics are a set of annual statistics for one university in a given year.
  about: concepts/university-annual-statistics
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# university annual statistics

University annual statistics are a set of annual statistics for one university in a given year.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`university_year`](../tables/university-year.md); its other columns are on the table page.

## Rules computed per university annual statistics

- [student staff ratio](../rules/student-staff-ratio.md) (candidate): student_staff_ratio = number of students / number of staff
- [pct international students formula](../rules/pct-international-students-formula.md) (candidate): pct_international_student = number of interbational students / number of students
- [pct_female_students formula](../rules/pct-female-students-formula.md) (candidate): pct_female_students = number of female students / number of students

## Relationships of its table

- [university_year.university_id → university.id](../mappings/university-year-university-id-to-university.md) (accepted)

## Open questions about its table

- What does the `year` column in `university_year` represent? Is it the calendar year in which the annual statistics were recorded, the academic year, or some other period? ([table page](../tables/university-year.md))
- What unit does `university_year.student_staff_ratio` use? Is it a ratio of students per staff member, staff per student, or a percentage? ([table page](../tables/university-year.md))
