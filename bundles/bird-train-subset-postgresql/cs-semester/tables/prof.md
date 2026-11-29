---
type: table
title: prof
description: PostgreSQL table prof with 8 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cs-semester/
'@id': tables/prof
'@type': Table
isPartOf: ./
page: tables/prof.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://cs-semester/prof
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/prof#col-prof-id
    '@type': Column
    name: prof_id
    belongsToTable: tables/prof
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: prof.prof_id
    evidence: [references/database-schema#prof]
    primaryKeyPosition: 1
    semanticRole: identifier
    altLabel: professor id
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 10
      nullCount: 0
      distinctCount: 10
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 10
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/prof#col-prof-id-description
      '@type': Claim
      statement: unique id for professors
      about: tables/prof#col-prof-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#prof-prof-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/prof#col-gender
    '@type': Column
    name: gender
    belongsToTable: tables/prof
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: prof.gender
    evidence: [references/database-schema#prof]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 10
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Female
      maxValue: Male
      frequentValue:
      - {'@type': ValueCount, storedValue: Male, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: Female, valueRowCount: 3}
      frequentValuesComplete: true
    claim:
    - '@id': tables/prof#col-gender-description
      '@type': Claim
      statement: gender of the professor
      about: tables/prof#col-gender
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#prof-gender]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/prof#col-first-name
    '@type': Column
    name: first_name
    belongsToTable: tables/prof
    sqlType: text
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: prof.first_name
    evidence: [references/database-schema#prof]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 10
      nullCount: 0
      distinctCount: 10
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Bernhard
      maxValue: Zhihua
      frequentValue:
      - {'@type': ValueCount, storedValue: Bernhard, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Hattie, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Mateo, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Merwyn, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Millie, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Nathaniel, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Ogdon, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Rosamond, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Sauveur, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Zhihua, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/prof#col-first-name-description
      '@type': Claim
      statement: the first name of the professor
      about: tables/prof#col-first-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#prof-first-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/prof#col-last-name
    '@type': Column
    name: last_name
    belongsToTable: tables/prof
    sqlType: text
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: prof.last_name
    evidence: [references/database-schema#prof]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 10
      nullCount: 0
      distinctCount: 10
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Conkay
      maxValue: Zywicki
      frequentValue:
      - {'@type': ValueCount, storedValue: Conkay, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Cunningham, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Ewenson, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Medmore, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Molen, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Pigford, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Skyme, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Smythin, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Zhou, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Zywicki, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/prof#col-last-name-description
      '@type': Claim
      statement: the last name of the professor
      about: tables/prof#col-last-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#prof-last-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/prof#col-email
    '@type': Column
    name: email
    belongsToTable: tables/prof
    sqlType: text
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: prof.email
    evidence: [references/database-schema#prof]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 10
      nullCount: 0
      distinctCount: 10
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: bmolen4@hku.hk
      maxValue: zzhihua@hku.hk
      frequentValue:
      - {'@type': ValueCount, storedValue: bmolen4@hku.hk, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: hsmythin9@hku.hk, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: mconkay3@ucla.edu, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: mcunningham6@stanford.edu, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: mmedmore8@hku.hk, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: npigford0@hku.hk, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: ozywicki2@hku.hk, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: rewenson7@hku.hk, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: sskyme5@columbia.edu, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: zzhihua@hku.hk, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/prof#col-email-description
      '@type': Claim
      statement: email of the professor
      about: tables/prof#col-email
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#prof-email]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/prof#col-popularity
    '@type': Column
    name: popularity
    belongsToTable: tables/prof
    sqlType: bigint
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: prof.popularity
    evidence: [references/database-schema#prof]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 10
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2
      maxValue: 3
      frequentValue:
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 5}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 5}
      frequentValuesComplete: true
    claim:
    - '@id': tables/prof#col-popularity-description
      '@type': Claim
      statement: popularity of the professor
      about: tables/prof#col-popularity
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#prof-popularity]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/prof#col-popularity-scale
      '@type': Claim
      statement: 'Scale: higher --> more popular'
      about: tables/prof#col-popularity
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#prof-popularity]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: higher --> more popular
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/prof#col-popularity-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Popularity is a rating on an ordinal scale, so summing it across professors is not meaningful.'
      about: tables/prof#col-popularity
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#prof, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/prof#col-teachingability
    '@type': Column
    name: teachingability
    belongsToTable: tables/prof
    sqlType: bigint
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: prof.teachingability
    evidence: [references/database-schema#prof]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 10
      nullCount: 0
      distinctCount: 5
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 5
      frequentValue:
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 4}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/prof#col-teachingability-description
      '@type': Claim
      statement: the teaching ability of the professor
      about: tables/prof#col-teachingability
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#prof-teachingability]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/prof#col-teachingability-scale
      '@type': Claim
      statement: 'Scale: higher --> more teaching ability, his / her lectures may have better quality'
      about: tables/prof#col-teachingability
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#prof-teachingability]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: higher --> more teaching ability, his / her lectures may have better quality
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/prof#col-teachingability-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Teaching ability is a rating on an ordinal scale, so summing it across professors is not meaningful.'
      about: tables/prof#col-teachingability
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#prof, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/prof#col-graduate-from
    '@type': Column
    name: graduate_from
    belongsToTable: tables/prof
    sqlType: text
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: prof.graduate_from
    evidence: [references/database-schema#prof]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 10
      nullCount: 0
      distinctCount: 10
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Beijing Polytechnic University
      maxValue: University of Washington
      frequentValue:
      - {'@type': ValueCount, storedValue: Beijing Polytechnic University, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Carnegie Mellon University, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: ETH Zurich, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Massachusetts Institute of Technology, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Miyazaki Municipal University, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Mount Aloysius College, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Princeton University, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: University of Boston, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: University of Pennsylvania, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: University of Washington, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/prof#col-graduate-from-description
      '@type': Claim
      statement: the school where the professor graduated from
      about: tables/prof#col-graduate-from
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#prof-graduate-from]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [prof_id]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 10
claim:
- '@id': tables/prof#row-meaning
  '@type': Claim
  statement: Each row represents one professor, identified by a unique professor ID, with personal details, contact email, popularity and teaching ability ratings, and the school from which they graduated.
  about: tables/prof
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#prof, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/prof#table-description
  '@type': Claim
  statement: The table contains information about professors, including their gender, name, email, popularity and teaching ability scores, and the institution they graduated from. The data appears to be a small set of professor records used in a course or semester context.
  about: tables/prof
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#prof, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `prof`

- **row meaning** (candidate, hypothesized, model-proposal): Each row represents one professor, identified by a unique professor ID, with personal details, contact email, popularity and teaching ability ratings, and the school from which they graduated.
- **table description** (candidate, hypothesized, model-proposal): The table contains information about professors, including their gender, name, email, popularity and teaching ability scores, and the institution they graduated from. The data appears to be a small set of professor records used in a course or semester context.

Each row is one [professor](../concepts/professor.md) (candidate): A professor identified by a unique professor ID, with personal details, contact email, popularity and teaching ability ratings, and the school from which they graduated. Named by `first_name`, `last_name`.

Rows: 10.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `prof_id` | bigint | PK | 0 | 10 | 1 | 10 | all 10 values: `1` (1), `2` (1), `3` (1), `4` (1), `5` (1), `6` (1), `7` (1), `8` (1), `9` (1), `10` (1) | unique id for professors (accepted, documented, verbatim) |
| `gender` | text |  | 0 | 2 | Female | Male | all 2 values: `Male` (7), `Female` (3) | gender of the professor (accepted, documented, verbatim) |
| `first_name` | text |  | 0 | 10 | Bernhard | Zhihua | all 10 values: `Bernhard` (1), `Hattie` (1), `Mateo` (1), `Merwyn` (1), `Millie` (1), `Nathaniel` (1), `Ogdon` (1), `Rosamond` (1), `Sauveur` (1), `Zhihua` (1) | the first name of the professor (accepted, documented, verbatim) <br> names concept [professor](../concepts/professor.md): first name of the professor (candidate) |
| `last_name` | text |  | 0 | 10 | Conkay | Zywicki | all 10 values: `Conkay` (1), `Cunningham` (1), `Ewenson` (1), `Medmore` (1), `Molen` (1), `Pigford` (1), `Skyme` (1), `Smythin` (1), `Zhou` (1), `Zywicki` (1) | the last name of the professor (accepted, documented, verbatim) <br> names concept [professor](../concepts/professor.md): last name of the professor (candidate) |
| `email` | text |  | 0 | 10 | bmolen4@hku.hk | zzhihua@hku.hk | all 10 values: `bmolen4@hku.hk` (1), `hsmythin9@hku.hk` (1), `mconkay3@ucla.edu` (1), `mcunningham6@stanford.edu` (1), `mmedmore8@hku.hk` (1), `npigford0@hku.hk` (1), `ozywicki2@hku.hk` (1), `rewenson7@hku.hk` (1), `sskyme5@columbia.edu` (1), `zzhihua@hku.hk` (1) | email of the professor (accepted, documented, verbatim) |
| `popularity` | bigint |  | 0 | 2 | 2 | 3 | all 2 values: `2` (5), `3` (5) | popularity of the professor (accepted, documented, verbatim) <br> Scale: higher --> more popular (candidate, documented, model-extraction, data check not-possible) Quote: “higher --> more popular” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Popularity is a rating on an ordinal scale, so summing it across professors is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `teachingability` | bigint |  | 0 | 5 | 1 | 5 | all 5 values: `5` (4), `1` (3), `2` (1), `3` (1), `4` (1) | the teaching ability of the professor (accepted, documented, verbatim) <br> Scale: higher --> more teaching ability, his / her lectures may have better quality (candidate, documented, model-extraction, data check not-possible) Quote: “higher --> more teaching ability, his / her lectures may have better quality” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Teaching ability is a rating on an ordinal scale, so summing it across professors is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `graduate_from` | text |  | 0 | 10 | Beijing Polytechnic University | University of Washington | all 10 values: `Beijing Polytechnic University` (1), `Carnegie Mellon University` (1), `ETH Zurich` (1), `Massachusetts Institute of Technology` (1), `Miyazaki Municipal University` (1), `Mount Aloysius College` (1), `Princeton University` (1), `University of Boston` (1), `University of Pennsylvania` (1), `University of Washington` (1) | the school where the professor graduated from (accepted, documented, verbatim) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Documented alternative names: `prof_id`: professor id

## Relationships

- [ra.prof_id → prof.prof_id](../mappings/ra-prof-id-to-prof.md) (accepted, original-schema): *advisor* (inverse *RA records*), the `prof` row is the professor who advises the research assistant ([professor](../concepts/professor.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`ra`](../tables/ra.md) to [`student`](../tables/student.md); `ra` rows per `prof` row that has any (`ra.prof_id`: 2.7 on average).
