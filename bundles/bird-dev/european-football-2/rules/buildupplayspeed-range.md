---
type: rule
title: buildUpPlaySpeed range
description: the score which is between 1-00
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/european-football-2/
'@id': rules/buildupplayspeed-range
'@type': Rule
isPartOf: ./
page: rules/buildupplayspeed-range.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/team-attribute-snapshot
inputGrain: concepts/team-attribute-snapshot
operator: range-classification
usesColumn: [tables/team-attributes#col-buildupplayspeed]
executionState: not-supported
lifecycle: candidate
scope: scopes/snapshot-v1
executionLimit: Its bounds are not all numbers
operand:
- '@id': rules/buildupplayspeed-range#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/team-attributes#col-buildupplayspeed
missingPrerequisite:
- '@id': rules/buildupplayspeed-range#open-question-1
  '@type': KnowledgeGap
  label: Open question from a consistency check
  description: The documented range from 1 to 00 has its lower bound above its upper bound; the intended range is not established.
  scope: scopes/snapshot-v1
claim:
- '@id': rules/buildupplayspeed-range#documented
  '@type': Claim
  statement: 'Documented rule: the score which is between 1-00'
  about: rules/buildupplayspeed-range
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#team-attributes-buildupplayspeed]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the score which is between 1-00 to measure the team's attack speed
  assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The formula and bounds state ''1-00'' instead of the documented ''1-100'', and the upper bound is recorded as ''00'' rather than ''100''.'}
---

# buildUpPlaySpeed range

Documented rule: the score which is between 1-00

Note: Critic: The formula and bounds state '1-00' instead of the documented '1-100', and the upper bound is recorded as '00' rather than '100'.

Operator: `range-classification`. Columns: [`Team_Attributes.buildUpPlaySpeed`](../tables/team-attributes.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: not-supported. Its bounds are not all numbers.

Operands: 1. value = [`Team_Attributes.buildUpPlaySpeed`](../tables/team-attributes.md).

Computed per instance of [team attribute snapshot](../concepts/team-attribute-snapshot.md): one value per `Team_Attributes` row.

Open questions (found by a consistency check of this rule against itself, its quote and the stored values):

- The documented range from 1 to 00 has its lower bound above its upper bound; the intended range is not established.

Documented in [`references/database-description#team-attributes-buildupplayspeed`](../references/database-description.md#team-attributes-buildupplayspeed): “the score which is between 1-00 to measure the team's attack speed”
