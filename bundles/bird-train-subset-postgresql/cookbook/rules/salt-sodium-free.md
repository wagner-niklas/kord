---
type: rule
title: Salt/Sodium-Free
description: Less than 5 mg of sodium per serving
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cookbook/
'@id': rules/salt-sodium-free
'@type': Rule
isPartOf: ./
page: rules/salt-sodium-free.md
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
- '@id': rules/salt-sodium-free#operand-1
  '@type': Operand
  position: 1
  role: sodium content
  usesColumn: tables/nutrition#col-sodium
bound:
- '@id': rules/salt-sodium-free#bound-1
  comparison: <
  threshold: '5.0'
  inclusive: false
  label: Salt/Sodium-Free
unitText: mg
missingPrerequisite:
- '@id': rules/salt-sodium-free#unresolved-condition-1
  '@type': KnowledgeGap
  label: Unresolved applicability condition
  description: per serving
  scope: scopes/snapshot-v1
claim:
- '@id': rules/salt-sodium-free#documented
  '@type': Claim
  statement: 'Documented rule: Less than 5 mg of sodium per serving'
  about: rules/salt-sodium-free
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#nutrition-sodium]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: Salt/Sodium-Free - Less than 5 mg of sodium per serving
  assessment: {'@type': Assessment, supportState: supported}
---

# Salt/Sodium-Free

Documented rule: Less than 5 mg of sodium per serving

Operator: `comparison`. Columns: [`nutrition.sodium`](../tables/nutrition.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: not-supported. An applicability condition names no column: per serving.

Operands: 1. sodium content = [`nutrition.sodium`](../tables/nutrition.md).

Computed per instance of [nutrition facts](../concepts/nutrition-facts.md): one value per `nutrition` row.

Bounds: Salt/Sodium-Free < 5 (exclusive).

Unresolved applicability conditions (no column identified): per serving

Unit as written: mg.

Documented in [`references/database-description#nutrition-sodium`](../references/database-description.md#nutrition-sodium): “Salt/Sodium-Free - Less than 5 mg of sodium per serving”
