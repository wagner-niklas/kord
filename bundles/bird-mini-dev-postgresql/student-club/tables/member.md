---
type: table
title: member
description: PostgreSQL table member with 9 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/student-club/
'@id': tables/member
'@type': Table
isPartOf: ./
page: tables/member.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://student-club/member
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/member#col-member-id
    '@type': Column
    name: member_id
    belongsToTable: tables/member
    sqlType: text
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: member.member_id
    evidence: [references/database-schema#member]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 33
      nullCount: 0
      distinctCount: 33
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: rec1x5zBFIqoOuPW8
      maxValue: recZN8afUWlE5fZHG
    claim:
    - '@id': tables/member#col-member-id-description
      '@type': Claim
      statement: unique id of member
      about: tables/member#col-member-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#member-member-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/member#col-first-name
    '@type': Column
    name: first_name
    belongsToTable: tables/member
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: member.first_name
    evidence: [references/database-schema#member]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 33
      nullCount: 0
      distinctCount: 33
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Adela
      maxValue: Vincent
    claim:
    - '@id': tables/member#col-first-name-description
      '@type': Claim
      statement: member's first name
      about: tables/member#col-first-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#member-first-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/member#col-last-name
    '@type': Column
    name: last_name
    belongsToTable: tables/member
    sqlType: text
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: member.last_name
    evidence: [references/database-schema#member]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 33
      nullCount: 0
      distinctCount: 33
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Allen
      maxValue: Woodard
    claim:
    - '@id': tables/member#col-last-name-description
      '@type': Claim
      statement: member's last name
      about: tables/member#col-last-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#member-last-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/member#col-email
    '@type': Column
    name: email
    belongsToTable: tables/member
    sqlType: text
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: member.email
    evidence: [references/database-schema#member]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 33
      nullCount: 0
      distinctCount: 33
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: adela.o'gallagher@lpu.edu
      maxValue: vincent.ratcliffe@lpu.edu
    claim:
    - '@id': tables/member#col-email-description
      '@type': Claim
      statement: member's email
      about: tables/member#col-email
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#member-email]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/member#col-position
    '@type': Column
    name: position
    belongsToTable: tables/member
    sqlType: text
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: member.position
    evidence: [references/database-schema#member]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 33
      nullCount: 0
      distinctCount: 6
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Inactive
      maxValue: Vice President
      frequentValue:
      - {'@type': ValueCount, storedValue: Member, valueRowCount: 26}
      - {'@type': ValueCount, storedValue: Inactive, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: President, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Secretary, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Treasurer, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Vice President, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/member#col-position-description
      '@type': Claim
      statement: The position the member holds in the club
      about: tables/member#col-position
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#member-position]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/member#col-t-shirt-size
    '@type': Column
    name: t_shirt_size
    belongsToTable: tables/member
    sqlType: text
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: member.t_shirt_size
    evidence: [references/database-schema#member]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 33
      nullCount: 0
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Large
      maxValue: X-Large
      frequentValue:
      - {'@type': ValueCount, storedValue: Large, valueRowCount: 13}
      - {'@type': ValueCount, storedValue: Medium, valueRowCount: 10}
      - {'@type': ValueCount, storedValue: X-Large, valueRowCount: 8}
      - {'@type': ValueCount, storedValue: Small, valueRowCount: 2}
      frequentValuesComplete: true
    claim:
    - '@id': tables/member#col-t-shirt-size-description
      '@type': Claim
      statement: The size of tee shirt that member wants when shirts are ordered
      about: tables/member#col-t-shirt-size
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#member-t-shirt-size]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/member#col-phone
    '@type': Column
    name: phone
    belongsToTable: tables/member
    sqlType: text
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: member.phone
    evidence: [references/database-schema#member]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 33
      nullCount: 0
      distinctCount: 33
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 109-555-7016
      maxValue: 954-555-6240
      description: 'Stored as text in 2 forms (of 33 non-NULL rows): like `109-555-7016` (31 rows), like `(651) 928-4507` (2 rows). Min and Max compare these values as text, not by size.'
    claim:
    - '@id': tables/member#col-phone-description
      '@type': Claim
      statement: The best telephone at which to contact the member
      about: tables/member#col-phone
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#member-phone]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/member#col-zip
    '@type': Column
    name: zip
    belongsToTable: tables/member
    sqlType: bigint
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: member.zip
    evidence: [references/database-schema#member]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 33
      nullCount: 0
      distinctCount: 33
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1020
      maxValue: 98290
    claim:
    - '@id': tables/member#col-zip-description
      '@type': Claim
      statement: the zip code of the member's hometown
      about: tables/member#col-zip
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#member-zip]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/member#col-link-to-major
    '@type': Column
    name: link_to_major
    belongsToTable: tables/member
    sqlType: text
    position: 9
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: member.link_to_major
    evidence: [references/database-schema#member]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 33
      nullCount: 1
      distinctCount: 26
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: rec09LedkREyskCNv
      maxValue: recxRBSgVYeSEGvyo
    claim:
    - '@id': tables/member#col-link-to-major-description
      '@type': Claim
      statement: The unique identifier of the major of the member. References the Major table
      about: tables/member#col-link-to-major
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#member-link-to-major]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [member_id]
foreignKey: [mappings/member-link-to-major-to-major, mappings/member-zip-to-zip-code]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 33
claim:
- '@id': tables/member#row-meaning
  '@type': Claim
  statement: A row represents one member of the student club, including their personal details, club position, t-shirt size, contact information, and optionally their major.
  about: tables/member
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#member, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/member#table-description
  '@type': Claim
  statement: The member table stores information about individuals who are members of the student club. It includes their name, email, phone, zip code, position in the club, t-shirt size, and a link to their major. The table appears to be the central entity for club membership.
  about: tables/member
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#member, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `member`

- **row meaning** (candidate, hypothesized, model-proposal): A row represents one member of the student club, including their personal details, club position, t-shirt size, contact information, and optionally their major.
- **table description** (candidate, hypothesized, model-proposal): The member table stores information about individuals who are members of the student club. It includes their name, email, phone, zip code, position in the club, t-shirt size, and a link to their major. The table appears to be the central entity for club membership.

Each row is one [member](../concepts/member.md) (candidate): A member of the student club, identified by member_id, with personal details, club position, t-shirt size, contact information, and optionally a major. Named by `first_name`, `last_name`.

Rows: 33.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `member_id` | text | PK | 0 | 33 | rec1x5zBFIqoOuPW8 | recZN8afUWlE5fZHG |  | unique id of member (accepted, documented, verbatim) |
| `first_name` | text |  | 0 | 33 | Adela | Vincent |  | member's first name (accepted, documented, verbatim) <br> names concept [member](../concepts/member.md): member's first name (candidate) |
| `last_name` | text |  | 0 | 33 | Allen | Woodard |  | member's last name (accepted, documented, verbatim) <br> names concept [member](../concepts/member.md): member's last name (candidate) |
| `email` | text |  | 0 | 33 | adela.o'gallagher@lpu.edu | vincent.ratcliffe@lpu.edu |  | member's email (accepted, documented, verbatim) |
| `position` | text |  | 0 | 6 | Inactive | Vice President | all 6 values: `Member` (26), `Inactive` (3), `President` (1), `Secretary` (1), `Treasurer` (1), `Vice President` (1) | The position the member holds in the club (accepted, documented, verbatim) |
| `t_shirt_size` | text |  | 0 | 4 | Large | X-Large | all 4 values: `Large` (13), `Medium` (10), `X-Large` (8), `Small` (2) | The size of tee shirt that member wants when shirts are ordered (accepted, documented, verbatim) |
| `phone` | text |  | 0 | 33 | 109-555-7016 (as text) | 954-555-6240 (as text) |  | The best telephone at which to contact the member (accepted, documented, verbatim) |
| `zip` | bigint | FK | 0 | 33 | 1020 | 98290 |  | the zip code of the member's hometown (accepted, documented, verbatim) <br> refers to concept [ZIP code](../concepts/zip-code.md): ZIP code of the member's hometown (candidate) |
| `link_to_major` | text | FK | 1 | 26 | rec09LedkREyskCNv | recxRBSgVYeSEGvyo |  | The unique identifier of the major of the member. References the Major table (accepted, documented, verbatim) <br> refers to concept [major](../concepts/major.md): major of the member (candidate); a major is named by `major.major_name` |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `phone`: Stored as text in 2 forms (of 33 non-NULL rows): like `109-555-7016` (31 rows), like `(651) 928-4507` (2 rows). Min and Max compare these values as text, not by size.

## Relationships

- [attendance.link_to_member → member.member_id](../mappings/attendance-link-to-member-to-member.md) (accepted, declared): *attendee* (inverse *attendance records*), the `member` row is the member who attended the event ([member](../concepts/member.md))
- [expense.link_to_member → member.member_id](../mappings/expense-link-to-member-to-member.md) (accepted, declared): *expense incurrer* (inverse *expenses*), the `member` row is the member who incurred the expense ([member](../concepts/member.md))
- [income.link_to_member → member.member_id](../mappings/income-link-to-member-to-member.md) (accepted, declared): *associated member* (inverse *income records*), the `member` row is the member associated with the income record ([member](../concepts/member.md))
- [member.link_to_major → major.major_id](../mappings/member-link-to-major-to-major.md) (accepted, declared): *major* (inverse *members*), the `major` row is the major of the member ([major](../concepts/major.md))
- [member.zip → zip_code.zip_code](../mappings/member-zip-to-zip-code.md) (accepted, declared): *hometown ZIP code* (inverse *members*), the `zip_code` row is the ZIP code of the member's hometown ([ZIP code](../concepts/zip-code.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`attendance`](../tables/attendance.md) to [`event`](../tables/event.md); `attendance` rows per `member` row that has any (`attendance.link_to_member`: 10.9 on average).
- through [`expense`](../tables/expense.md) to [`budget`](../tables/budget.md); `expense` rows per `member` row that has any (`expense.link_to_member`: 10.7 on average).
