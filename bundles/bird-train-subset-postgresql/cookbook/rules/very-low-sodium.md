---
type: rule
title: Very Low Sodium
description: 35 mg of sodium or less per serving
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cookbook/
'@id': rules/very-low-sodium
'@type': Rule
isPartOf: ./
page: rules/very-low-sodium.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/nutrition-facts
inputGrain: concepts/nutrition-facts
operator: comparison
usesColumn: [tables/nutrition#col-sodium]
executionState: not-supported
lifecycle: candidate
scope: scopes/snapshot-v1
executionLimit: 'An applicability condition names no column: per serving'
operand:
- '@id': rules/very-low-sodium#operand-1
  '@type': Operand
  position: 1
  role: sodium content
  usesColumn: tables/nutrition#col-sodium
bound:
- '@id': rules/very-low-sodium#bound-1
  comparison: <=
  threshold: '35.0'
  inclusive: true
  label: Very Low Sodium
unitText: mg
missingPrerequisite:
- '@id': rules/very-low-sodium#unresolved-condition-1
  '@type': KnowledgeGap
  label: Unresolved applicability condition
  description: per serving
  scope: scopes/snapshot-v1
claim:
- '@id': rules/very-low-sodium#documented
  '@type': Claim
  statement: 'Documented rule: 35 mg of sodium or less per serving'
  about: rules/very-low-sodium
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#nutrition-sodium]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: Very Low Sodium - 35 mg of sodium or less per serving
  assessment: {'@type': Assessment, supportState: supported}
---

# Very Low Sodium

Documented rule: 35 mg of sodium or less per serving

Operator: `comparison`. Columns: [`nutrition.sodium`](../tables/nutrition.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: not-supported. An applicability condition names no column: per serving.

Operands: 1. sodium content = [`nutrition.sodium`](../tables/nutrition.md).

Computed per instance of [nutrition facts](../concepts/nutrition-facts.md): one value per `nutrition` row.

Bounds: Very Low Sodium <= 35 (inclusive).

Unresolved applicability conditions (no column identified): per serving

Unit as written: mg.

Documented in [`references/database-description#nutrition-sodium`](../references/database-description.md#nutrition-sodium): “Very Low Sodium - 35 mg of sodium or less per serving”
