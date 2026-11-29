---
type: table
title: molecule
description: PostgreSQL table molecule with 2 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/toxicology/
'@id': tables/molecule
'@type': Table
isPartOf: ./
page: tables/molecule.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://toxicology/molecule
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/molecule#col-molecule-id
    '@type': Column
    name: molecule_id
    belongsToTable: tables/molecule
    sqlType: text
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: molecule.molecule_id
    evidence: [references/database-schema#molecule]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 343
      nullCount: 0
      distinctCount: 343
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: TR000
      maxValue: TR501
    claim:
    - '@id': tables/molecule#col-molecule-id-description
      '@type': Claim
      statement: unique id of molecule
      about: tables/molecule#col-molecule-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#molecule-molecule-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/molecule#col-label
    '@type': Column
    name: label
    belongsToTable: tables/molecule
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: molecule.label
    evidence: [references/database-schema#molecule]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 343
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: +
      maxValue: '-'
      frequentValue:
      - {'@type': ValueCount, storedValue: '-', valueRowCount: 191}
      - {'@type': ValueCount, storedValue: +, valueRowCount: 152}
      frequentValuesComplete: true
    claim:
    - '@id': tables/molecule#col-label-description
      '@type': Claim
      statement: whether this molecule is carcinogenic or not
      about: tables/molecule#col-label
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#molecule-label]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [molecule_id]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 343
claim:
- '@id': tables/molecule#row-meaning
  '@type': Claim
  statement: A row represents a unique molecule or compound identified by its molecule_id.
  about: tables/molecule
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#molecule, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/molecule#table-description
  '@type': Claim
  statement: The table lists molecules or compounds and indicates whether each is carcinogenic or not, as recorded in the label column. The label column uses '+' to denote carcinogenic and '-' to denote not carcinogenic, according to the documented value description.
  about: tables/molecule
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#molecule, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/molecule#gap-1
  '@type': KnowledgeGap
  label: Meaning of molecule.label values
  description: What do the values '-' and '+' in `molecule.label` mean, and which value indicates carcinogenic versus non-carcinogenic?
  scope: scopes/snapshot-v1
  about: [tables/molecule#col-label]
---

# Table `molecule`

- **row meaning** (candidate, hypothesized, model-proposal): A row represents a unique molecule or compound identified by its molecule_id.
- **table description** (candidate, hypothesized, model-proposal): The table lists molecules or compounds and indicates whether each is carcinogenic or not, as recorded in the label column. The label column uses '+' to denote carcinogenic and '-' to denote not carcinogenic, according to the documented value description.

Each row is one [molecule](../concepts/molecule.md) (candidate): A molecule or compound identified by a unique molecule ID, with a label indicating whether it is carcinogenic.

Rows: 343.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `molecule_id` | text | PK | 0 | 343 | TR000 | TR501 |  | unique id of molecule (accepted, documented, verbatim) <br> documented codes: `+` = this molecule / compound is carcinogenic (candidate) (meaning disputed, see the values page); `-` = this molecule is not / compound carcinogenic (candidate) (meaning disputed, see the values page) ([codes with quotes](../values/molecule-col-molecule-id.md)) |
| `label` | text |  | 0 | 2 | + | - | all 2 values: `-` (191), `+` (152) | whether this molecule is carcinogenic or not (accepted, documented, verbatim) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [atom.molecule_id → molecule.molecule_id](../mappings/atom-molecule-id-to-molecule.md) (accepted, declared): *molecule* (inverse *atoms*), the `molecule` row is the molecule to which the atom belongs ([molecule](../concepts/molecule.md))
- [bond.molecule_id → molecule.molecule_id](../mappings/bond-molecule-id-to-molecule.md) (accepted, declared): *molecule* (inverse *bonds*), the `molecule` row is the molecule in which the bond appears ([molecule](../concepts/molecule.md))

## Open questions

Raised by the builder model; the documentation does not answer them.

- What do the values '-' and '+' in `molecule.label` mean, and which value indicates carcinogenic versus non-carcinogenic? Affects: molecule.label.

## Values and rules

- Values: [Codes of molecule.molecule_id](../values/molecule-col-molecule-id.md)
