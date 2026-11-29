---
type: table
title: frpm
description: PostgreSQL table frpm with 29 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/california-schools/
'@id': tables/frpm
'@type': Table
isPartOf: ./
page: tables/frpm.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://california-schools/frpm
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/frpm#col-cdscode
    '@type': Column
    name: cdscode
    belongsToTable: tables/frpm
    sqlType: text
    position: 1
    required: true
    declaredNotNull: false
    datatype: xsd:string
    label: frpm.cdscode
    evidence: [references/database-schema#frpm]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 9986
      nullCount: 0
      distinctCount: 9986
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '01100170109835'
      maxValue: '58727695838305'
      description: 'Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
    claim:
    - '@id': tables/frpm#col-cdscode-description
      '@type': Claim
      statement: A unique identifier for the school, which is also a foreign key referencing the schools table.
      about: tables/frpm#col-cdscode
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#frpm, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/frpm#col-academic-year
    '@type': Column
    name: Academic Year
    belongsToTable: tables/frpm
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: frpm.Academic Year
    evidence: [references/database-schema#frpm]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 9986
      nullCount: 0
      distinctCount: 1
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2014-2015
      maxValue: 2014-2015
      description: 'Stored as text in 1 form (of 9986 non-NULL rows): like `2014-2015` (9986 rows). Min and Max compare these values as text, not by size.'
      frequentValue:
      - {'@type': ValueCount, storedValue: 2014-2015, valueRowCount: 9986}
      frequentValuesComplete: true
    claim:
    - '@id': tables/frpm#col-academic-year-description
      '@type': Claim
      statement: The academic year to which the data pertains, which is '2014-2015' for all rows.
      about: tables/frpm#col-academic-year
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#frpm, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/frpm#col-county-code
    '@type': Column
    name: County Code
    belongsToTable: tables/frpm
    sqlType: text
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: frpm.County Code
    evidence: [references/database-schema#frpm]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 9986
      nullCount: 0
      distinctCount: 58
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '01'
      maxValue: '58'
      description: 'Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
      frequentValue:
      - {'@type': ValueCount, storedValue: '19', valueRowCount: 2218}
      - {'@type': ValueCount, storedValue: '37', valueRowCount: 755}
      - {'@type': ValueCount, storedValue: '30', valueRowCount: 571}
      - {'@type': ValueCount, storedValue: '36', valueRowCount: 543}
      - {'@type': ValueCount, storedValue: '33', valueRowCount: 483}
      - {'@type': ValueCount, storedValue: '43', valueRowCount: 409}
      - {'@type': ValueCount, storedValue: '34', valueRowCount: 381}
      - {'@type': ValueCount, storedValue: '01', valueRowCount: 379}
      - {'@type': ValueCount, storedValue: '10', valueRowCount: 344}
      - {'@type': ValueCount, storedValue: '07', valueRowCount: 268}
      frequentValuesComplete: false
    claim:
    - '@id': tables/frpm#col-county-code-description
      '@type': Claim
      statement: A code representing the county in which the school is located.
      about: tables/frpm#col-county-code
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#frpm, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/frpm#col-district-code
    '@type': Column
    name: District Code
    belongsToTable: tables/frpm
    sqlType: bigint
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: frpm.District Code
    evidence: [references/database-schema#frpm]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 9986
      nullCount: 0
      distinctCount: 1012
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 10017
      maxValue: 76901
    claim:
    - '@id': tables/frpm#col-district-code-description
      '@type': Claim
      statement: A code representing the school district to which the school belongs.
      about: tables/frpm#col-district-code
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#frpm, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/frpm#col-school-code
    '@type': Column
    name: School Code
    belongsToTable: tables/frpm
    sqlType: text
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: frpm.School Code
    evidence: [references/database-schema#frpm]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 9986
      nullCount: 0
      distinctCount: 9942
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '0000000'
      maxValue: '9010745'
      description: 'Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
    claim:
    - '@id': tables/frpm#col-school-code-description
      '@type': Claim
      statement: A code that, together with county and district codes, identifies the school.
      about: tables/frpm#col-school-code
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#frpm, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/frpm#col-county-name
    '@type': Column
    name: County Name
    belongsToTable: tables/frpm
    sqlType: text
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: frpm.County Name
    evidence: [references/database-schema#frpm]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 9986
      nullCount: 0
      distinctCount: 58
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Alameda
      maxValue: Yuba
      frequentValue:
      - {'@type': ValueCount, storedValue: Los Angeles, valueRowCount: 2218}
      - {'@type': ValueCount, storedValue: San Diego, valueRowCount: 755}
      - {'@type': ValueCount, storedValue: Orange, valueRowCount: 571}
      - {'@type': ValueCount, storedValue: San Bernardino, valueRowCount: 543}
      - {'@type': ValueCount, storedValue: Riverside, valueRowCount: 483}
      - {'@type': ValueCount, storedValue: Santa Clara, valueRowCount: 409}
      - {'@type': ValueCount, storedValue: Sacramento, valueRowCount: 381}
      - {'@type': ValueCount, storedValue: Alameda, valueRowCount: 379}
      - {'@type': ValueCount, storedValue: Fresno, valueRowCount: 344}
      - {'@type': ValueCount, storedValue: Contra Costa, valueRowCount: 268}
      frequentValuesComplete: false
    claim:
    - '@id': tables/frpm#col-county-name-description
      '@type': Claim
      statement: County Code
      about: tables/frpm#col-county-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#frpm-county-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The passage describes the column as ''County Name'' with description ''County Code'', but the record''s text field is ''County Code'' and the stored values are county names, not codes. The description ''County Code'' contradicts the column name and the actual data.'}
  - '@id': tables/frpm#col-district-name
    '@type': Column
    name: District Name
    belongsToTable: tables/frpm
    sqlType: text
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: frpm.District Name
    evidence: [references/database-schema#frpm]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 9986
      nullCount: 0
      distinctCount: 1000
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: ABC Unified
      maxValue: Yucaipa-Calimesa Joint Unified
      frequentValue:
      - {'@type': ValueCount, storedValue: Los Angeles Unified, valueRowCount: 996}
      - {'@type': ValueCount, storedValue: San Diego Unified, valueRowCount: 225}
      - {'@type': ValueCount, storedValue: Oakland Unified, valueRowCount: 121}
      frequentValuesComplete: false
    claim:
    - '@id': tables/frpm#col-district-name-description
      '@type': Claim
      statement: The name of the school district to which the school belongs.
      about: tables/frpm#col-district-name
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#frpm, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/frpm#col-school-name
    '@type': Column
    name: School Name
    belongsToTable: tables/frpm
    sqlType: text
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: frpm.School Name
    evidence: [references/database-schema#frpm]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 9986
      nullCount: 0
      distinctCount: 8652
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 21st Century Learning Institute
      maxValue: Zupanic High
      frequentValue:
      - {'@type': ValueCount, storedValue: District Office, valueRowCount: 45}
      - {'@type': ValueCount, storedValue: Lincoln Elementary, valueRowCount: 33}
      - {'@type': ValueCount, storedValue: Washington Elementary, valueRowCount: 28}
      frequentValuesComplete: false
      foldedDistinctCount: 8651
    claim:
    - '@id': tables/frpm#col-school-name-description
      '@type': Claim
      statement: The name of the school.
      about: tables/frpm#col-school-name
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#frpm, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/frpm#col-district-type
    '@type': Column
    name: District Type
    belongsToTable: tables/frpm
    sqlType: text
    position: 9
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: frpm.District Type
    evidence: [references/database-schema#frpm]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 9986
      nullCount: 0
      distinctCount: 8
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: County Office of Education (COE)
      maxValue: Unified School District
      frequentValue:
      - {'@type': ValueCount, storedValue: Unified School District, valueRowCount: 6744}
      - {'@type': ValueCount, storedValue: Elementary School District, valueRowCount: 2356}
      - {'@type': ValueCount, storedValue: High School District, valueRowCount: 529}
      - {'@type': ValueCount, storedValue: County Office of Education (COE), valueRowCount: 334}
      - {'@type': ValueCount, storedValue: State Board of Education, valueRowCount: 10}
      - {'@type': ValueCount, storedValue: Statewide Benefit Charter, valueRowCount: 6}
      - {'@type': ValueCount, storedValue: Non-School Locations, valueRowCount: 4}
      - {'@type': ValueCount, storedValue: State Special Schools, valueRowCount: 3}
      frequentValuesComplete: true
    claim:
    - '@id': tables/frpm#col-district-type-description
      '@type': Claim
      statement: The type of school district, such as 'Unified School District' or 'County Office of Education'.
      about: tables/frpm#col-district-type
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#frpm, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/frpm#col-school-type
    '@type': Column
    name: School Type
    belongsToTable: tables/frpm
    sqlType: text
    position: 10
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: frpm.School Type
    evidence: [references/database-schema#frpm]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 9986
      nullCount: 45
      distinctCount: 17
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Alternative Schools of Choice
      maxValue: Youth Authority Facilities
      frequentValue:
      - {'@type': ValueCount, storedValue: Elementary Schools (Public), valueRowCount: 5584}
      - {'@type': ValueCount, storedValue: High Schools (Public), valueRowCount: 1331}
      - {'@type': ValueCount, storedValue: Intermediate/Middle Schools (Public), valueRowCount: 1299}
      - {'@type': ValueCount, storedValue: Continuation High Schools, valueRowCount: 459}
      - {'@type': ValueCount, storedValue: Alternative Schools of Choice, valueRowCount: 259}
      - {'@type': ValueCount, storedValue: K-12 Schools (Public), valueRowCount: 240}
      - {'@type': ValueCount, storedValue: Elemen Schools In 1 School Dist. (Public), valueRowCount: 206}
      - {'@type': ValueCount, storedValue: District Community Day Schools, valueRowCount: 203}
      - {'@type': ValueCount, storedValue: Special Education Schools (Public), valueRowCount: 132}
      - {'@type': ValueCount, storedValue: County Community, valueRowCount: 75}
      frequentValuesComplete: false
    claim:
    - '@id': tables/frpm#col-school-type-description
      '@type': Claim
      statement: The type of school, such as 'Elementary Schools (Public)' or 'High Schools (Public)'.
      about: tables/frpm#col-school-type
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#frpm, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/frpm#col-educational-option-type
    '@type': Column
    name: Educational Option Type
    belongsToTable: tables/frpm
    sqlType: text
    position: 11
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: frpm.Educational Option Type
    evidence: [references/database-schema#frpm]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 9986
      nullCount: 45
      distinctCount: 12
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Alternative School of Choice
      maxValue: Youth Authority School
      frequentValue:
      - {'@type': ValueCount, storedValue: Traditional, valueRowCount: 8696}
      - {'@type': ValueCount, storedValue: Continuation School, valueRowCount: 459}
      - {'@type': ValueCount, storedValue: Alternative School of Choice, valueRowCount: 259}
      - {'@type': ValueCount, storedValue: Community Day School, valueRowCount: 203}
      - {'@type': ValueCount, storedValue: Special Education School, valueRowCount: 128}
      - {'@type': ValueCount, storedValue: County Community School, valueRowCount: 84}
      - {'@type': ValueCount, storedValue: Juvenile Court School, valueRowCount: 74}
      - {'@type': ValueCount, storedValue: Opportunity School, valueRowCount: 24}
      - {'@type': ValueCount, storedValue: District Special Education Consortia School, valueRowCount: 4}
      - {'@type': ValueCount, storedValue: Youth Authority School, valueRowCount: 4}
      frequentValuesComplete: false
    claim:
    - '@id': tables/frpm#col-educational-option-type-description
      '@type': Claim
      statement: The educational option or program type of the school, such as 'Traditional' or 'Continuation School'.
      about: tables/frpm#col-educational-option-type
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#frpm, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/frpm#col-nslp-provision-status
    '@type': Column
    name: NSLP Provision Status
    belongsToTable: tables/frpm
    sqlType: text
    position: 12
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: frpm.NSLP Provision Status
    evidence: [references/database-schema#frpm]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 9986
      nullCount: 8139
      distinctCount: 7
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Breakfast Provision 2
      maxValue: Provision 3
      frequentValue:
      - {'@type': ValueCount, storedValue: Provision 2, valueRowCount: 1365}
      - {'@type': ValueCount, storedValue: Breakfast Provision 2, valueRowCount: 285}
      - {'@type': ValueCount, storedValue: CEP, valueRowCount: 172}
      - {'@type': ValueCount, storedValue: Multiple Provision Types, valueRowCount: 11}
      - {'@type': ValueCount, storedValue: Provision 1, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: Lunch Provision 2, valueRowCount: 5}
      - {'@type': ValueCount, storedValue: Provision 3, valueRowCount: 2}
      frequentValuesComplete: true
    claim:
    - '@id': tables/frpm#col-nslp-provision-status-description
      '@type': Claim
      statement: The National School Lunch Program provision status under which the school operates, if any.
      about: tables/frpm#col-nslp-provision-status
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#frpm, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/frpm#col-charter-school-y-n
    '@type': Column
    name: Charter School (Y/N)
    belongsToTable: tables/frpm
    sqlType: bigint
    position: 13
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: frpm.Charter School (Y/N)
    evidence: [references/database-schema#frpm]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 9986
      nullCount: 45
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 1
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 8774}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 1167}
      frequentValuesComplete: true
    claim:
    - '@id': tables/frpm#col-charter-school-y-n-description
      '@type': Claim
      statement: Indicates whether the school is a charter school, with 0 meaning 'N' and 1 meaning 'Y'.
      about: tables/frpm#col-charter-school-y-n
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#frpm-charter-school-y-n]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: '0: N;

        1: Y'
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/frpm#col-charter-school-number
    '@type': Column
    name: Charter School Number
    belongsToTable: tables/frpm
    sqlType: text
    position: 14
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: frpm.Charter School Number
    evidence: [references/database-schema#frpm]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 9986
      nullCount: 8819
      distinctCount: 1152
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '0001'
      maxValue: '1700'
      description: 'Stored as text in 2 forms (of 1167 non-NULL rows): like `0756` (1149 rows), like `00D2` (18 rows). Min and Max compare these values as text, not by size.'
    claim:
    - '@id': tables/frpm#col-charter-school-number-description
      '@type': Claim
      statement: A number assigned to the charter school, if applicable.
      about: tables/frpm#col-charter-school-number
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#frpm, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/frpm#col-charter-funding-type
    '@type': Column
    name: Charter Funding Type
    belongsToTable: tables/frpm
    sqlType: text
    position: 15
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: frpm.Charter Funding Type
    evidence: [references/database-schema#frpm]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 9986
      nullCount: 8819
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Directly funded
      maxValue: Not in CS funding model
      frequentValue:
      - {'@type': ValueCount, storedValue: Directly funded, valueRowCount: 838}
      - {'@type': ValueCount, storedValue: Locally funded, valueRowCount: 328}
      - {'@type': ValueCount, storedValue: Not in CS funding model, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/frpm#col-charter-funding-type-description
      '@type': Claim
      statement: The funding type for the charter school, such as 'Directly funded' or 'Locally funded'.
      about: tables/frpm#col-charter-funding-type
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#frpm, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/frpm#col-irc
    '@type': Column
    name: irc
    belongsToTable: tables/frpm
    sqlType: bigint
    position: 16
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: frpm.irc
    evidence: [references/database-schema#frpm]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 9986
      nullCount: 45
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 1
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 9212}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 729}
      frequentValuesComplete: true
    claim:
    - '@id': tables/frpm#col-irc-description
      '@type': Claim
      statement: An integer indicator column whose documented value description is 'Not useful'.
      about: tables/frpm#col-irc
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#frpm-irc]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: Not useful
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/frpm#col-low-grade
    '@type': Column
    name: Low Grade
    belongsToTable: tables/frpm
    sqlType: text
    position: 17
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: frpm.Low Grade
    evidence: [references/database-schema#frpm]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 9986
      nullCount: 0
      distinctCount: 15
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '1'
      maxValue: P
      frequentValue:
      - {'@type': ValueCount, storedValue: K, valueRowCount: 6057}
      - {'@type': ValueCount, storedValue: '9', valueRowCount: 1733}
      - {'@type': ValueCount, storedValue: '6', valueRowCount: 1024}
      - {'@type': ValueCount, storedValue: '7', valueRowCount: 651}
      - {'@type': ValueCount, storedValue: P, valueRowCount: 181}
      - {'@type': ValueCount, storedValue: '5', valueRowCount: 99}
      - {'@type': ValueCount, storedValue: '4', valueRowCount: 68}
      - {'@type': ValueCount, storedValue: '10', valueRowCount: 44}
      - {'@type': ValueCount, storedValue: '1', valueRowCount: 42}
      - {'@type': ValueCount, storedValue: '3', valueRowCount: 38}
      frequentValuesComplete: false
    claim:
    - '@id': tables/frpm#col-low-grade-description
      '@type': Claim
      statement: The lowest grade level offered by the school, such as 'K' for kindergarten.
      about: tables/frpm#col-low-grade
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#frpm, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/frpm#col-high-grade
    '@type': Column
    name: High Grade
    belongsToTable: tables/frpm
    sqlType: text
    position: 18
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: frpm.High Grade
    evidence: [references/database-schema#frpm]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 9986
      nullCount: 0
      distinctCount: 17
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '1'
      maxValue: Post Secondary
      frequentValue:
      - {'@type': ValueCount, storedValue: '12', valueRowCount: 2641}
      - {'@type': ValueCount, storedValue: '5', valueRowCount: 2534}
      - {'@type': ValueCount, storedValue: '8', valueRowCount: 2401}
      - {'@type': ValueCount, storedValue: '6', valueRowCount: 2091}
      - {'@type': ValueCount, storedValue: '3', valueRowCount: 68}
      - {'@type': ValueCount, storedValue: '4', valueRowCount: 65}
      - {'@type': ValueCount, storedValue: '2', valueRowCount: 40}
      - {'@type': ValueCount, storedValue: Adult, valueRowCount: 35}
      - {'@type': ValueCount, storedValue: '7', valueRowCount: 30}
      - {'@type': ValueCount, storedValue: '1', valueRowCount: 22}
      frequentValuesComplete: false
    claim:
    - '@id': tables/frpm#col-high-grade-description
      '@type': Claim
      statement: The highest grade level offered by the school, such as '12' for twelfth grade.
      about: tables/frpm#col-high-grade
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#frpm, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/frpm#col-enrollment-k-12
    '@type': Column
    name: Enrollment (K-12)
    belongsToTable: tables/frpm
    sqlType: real
    position: 19
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: frpm.Enrollment (K-12)
    evidence: [references/database-schema#frpm]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 9986
      nullCount: 0
      distinctCount: 1882
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '5333.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/frpm#col-enrollment-k-12-description
      '@type': Claim
      statement: The number of students enrolled in grades K-12, where K-12 is described as '1st grade - 12nd grade'.
      about: tables/frpm#col-enrollment-k-12
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#frpm-enrollment-k-12]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: 'K-12: 1st grade - 12nd grade'
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/frpm#col-enrollment-k-12-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. A count of students enrolled in K-12 at a school; summing over schools gives the total number of students.'
      about: tables/frpm#col-enrollment-k-12
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#frpm, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/frpm#col-free-meal-count-k-12
    '@type': Column
    name: Free Meal Count (K-12)
    belongsToTable: tables/frpm
    sqlType: real
    position: 20
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: frpm.Free Meal Count (K-12)
    evidence: [references/database-schema#frpm]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 9986
      nullCount: 56
      distinctCount: 1216
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '3927.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/frpm#col-free-meal-count-k-12-description
      '@type': Claim
      statement: The number of students eligible for free meals in grades K-12, and the eligible free rate is calculated as Free Meal Count divided by Enrollment.
      about: tables/frpm#col-free-meal-count-k-12
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#frpm-free-meal-count-k-12]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: eligible free rate = Free Meal Count / Enrollment
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/frpm#col-free-meal-count-k-12-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. A count of students eligible for free meals; summing over schools gives the total count.'
      about: tables/frpm#col-free-meal-count-k-12
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#frpm, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/frpm#col-percent-eligible-free-k-12
    '@type': Column
    name: Percent (%) Eligible Free (K-12)
    belongsToTable: tables/frpm
    sqlType: real
    position: 21
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: frpm.Percent (%) Eligible Free (K-12)
    evidence: [references/database-schema#frpm]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 9986
      nullCount: 56
      distinctCount: 8658
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '0.0017605633', '@type': 'xsd:decimal'}
      maxValue: {'@value': '1.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/frpm#col-percent-eligible-free-k-12-description
      '@type': Claim
      statement: The percentage of K-12 students eligible for free meals, calculated as Free Meal Count divided by Enrollment.
      about: tables/frpm#col-percent-eligible-free-k-12
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#frpm, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/frpm#col-percent-eligible-free-k-12-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity; the ratio `Free Meal Count (K-12)` / `Enrollment (K-12)` of the same row; the ratio of a group of rows is SUM(`Free Meal Count (K-12)`) / SUM(`Enrollment (K-12)`). A percentage calculated as a ratio of two counts; summing percentages is not meaningful, but the ratio can be recomputed from the counts.'
      about: tables/frpm#col-percent-eligible-free-k-12
      scope: scopes/snapshot-v1
      evidenceBasis: observed
      evidence: [references/database-schema#frpm, references/database-snapshot]
      lifecycle: accepted
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: passed
      profile:
        '@type': Profile
        snapshot: references/database-snapshot
        sampled: false
        populationSize: 9930
        validValueCount: 9930
        invalidValueCount: 0
        sqlQuery: SELECT COUNT(*), COALESCE(SUM(CASE WHEN ABS("Percent (%) Eligible Free (K-12)" - 1 * CAST("Free Meal Count (K-12)" AS DOUBLE PRECISION) / "Enrollment (K-12)") <= 0.001 * GREATEST(1, ABS("Percent (%) Eligible Free (K-12)")) THEN 1 ELSE 0 END), 0), COALESCE(SUM(CASE WHEN ABS("Percent (%) Eligible Free (K-12)" - 100 * CAST("Free Meal Count (K-12)" AS DOUBLE PRECISION) / "Enrollment (K-12)") <= 0.001 * GREATEST(1, ABS("Percent (%) Eligible Free (K-12)")) THEN 1 ELSE 0 END), 0), COALESCE(SUM(CASE WHEN "Free Meal Count (K-12)" <> 0 THEN 1 ELSE 0 END), 0) FROM "frpm" WHERE "Percent (%) Eligible Free (K-12)" IS NOT NULL AND "Free Meal Count (K-12)" IS NOT NULL AND "Enrollment (K-12)" IS NOT NULL AND "Enrollment (K-12)" <> 0
        description: Rows where `Percent (%) Eligible Free (K-12)` equals `Free Meal Count (K-12)` / `Enrollment (K-12)` within 0.1% relative (9930 rows fit the plain quotient, 0 the quotient times 100); rows with a NULL or zero denominator are not tested.
      aggregation: non-additive
      ratioNumerator: tables/frpm#col-free-meal-count-k-12
      ratioDenominator: tables/frpm#col-enrollment-k-12
      ratioScale: 1
      assessment: {'@type': Assessment, supportState: supported, rationale: The data establish the ratio in every tested row; a ratio is not additive.}
  - '@id': tables/frpm#col-frpm-count-k-12
    '@type': Column
    name: FRPM Count (K-12)
    belongsToTable: tables/frpm
    sqlType: real
    position: 22
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: frpm.FRPM Count (K-12)
    evidence: [references/database-schema#frpm]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 9986
      nullCount: 50
      distinctCount: 1361
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '4419.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/frpm#col-frpm-count-k-12-description
      '@type': Claim
      statement: Free or Reduced Price Meal Count (K-12)
      about: tables/frpm#col-frpm-count-k-12
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#frpm-frpm-count-k-12]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/frpm#col-frpm-count-k-12-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. A count of students eligible for free or reduced-price meals; summing over schools gives the total count.'
      about: tables/frpm#col-frpm-count-k-12
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#frpm, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/frpm#col-percent-eligible-frpm-k-12
    '@type': Column
    name: Percent (%) Eligible FRPM (K-12)
    belongsToTable: tables/frpm
    sqlType: real
    position: 23
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: frpm.Percent (%) Eligible FRPM (K-12)
    evidence: [references/database-schema#frpm]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 9986
      nullCount: 50
      distinctCount: 8623
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '0.0022050717', '@type': 'xsd:decimal'}
      maxValue: {'@value': '1.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/frpm#col-percent-eligible-frpm-k-12-description
      '@type': Claim
      statement: The percentage of K-12 students eligible for free or reduced-price meals, calculated as FRPM Count divided by Enrollment.
      about: tables/frpm#col-percent-eligible-frpm-k-12
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#frpm, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/frpm#col-percent-eligible-frpm-k-12-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity; the ratio `FRPM Count (K-12)` / `Enrollment (K-12)` of the same row; the ratio of a group of rows is SUM(`FRPM Count (K-12)`) / SUM(`Enrollment (K-12)`). A percentage calculated as a ratio of two counts; summing percentages is not meaningful, but the ratio can be recomputed from the counts.'
      about: tables/frpm#col-percent-eligible-frpm-k-12
      scope: scopes/snapshot-v1
      evidenceBasis: observed
      evidence: [references/database-schema#frpm, references/database-snapshot]
      lifecycle: accepted
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: passed
      profile:
        '@type': Profile
        snapshot: references/database-snapshot
        sampled: false
        populationSize: 9936
        validValueCount: 9936
        invalidValueCount: 0
        sqlQuery: SELECT COUNT(*), COALESCE(SUM(CASE WHEN ABS("Percent (%) Eligible FRPM (K-12)" - 1 * CAST("FRPM Count (K-12)" AS DOUBLE PRECISION) / "Enrollment (K-12)") <= 0.001 * GREATEST(1, ABS("Percent (%) Eligible FRPM (K-12)")) THEN 1 ELSE 0 END), 0), COALESCE(SUM(CASE WHEN ABS("Percent (%) Eligible FRPM (K-12)" - 100 * CAST("FRPM Count (K-12)" AS DOUBLE PRECISION) / "Enrollment (K-12)") <= 0.001 * GREATEST(1, ABS("Percent (%) Eligible FRPM (K-12)")) THEN 1 ELSE 0 END), 0), COALESCE(SUM(CASE WHEN "FRPM Count (K-12)" <> 0 THEN 1 ELSE 0 END), 0) FROM "frpm" WHERE "Percent (%) Eligible FRPM (K-12)" IS NOT NULL AND "FRPM Count (K-12)" IS NOT NULL AND "Enrollment (K-12)" IS NOT NULL AND "Enrollment (K-12)" <> 0
        description: Rows where `Percent (%) Eligible FRPM (K-12)` equals `FRPM Count (K-12)` / `Enrollment (K-12)` within 0.1% relative (9936 rows fit the plain quotient, 0 the quotient times 100); rows with a NULL or zero denominator are not tested.
      aggregation: non-additive
      ratioNumerator: tables/frpm#col-frpm-count-k-12
      ratioDenominator: tables/frpm#col-enrollment-k-12
      ratioScale: 1
      assessment: {'@type': Assessment, supportState: supported, rationale: The data establish the ratio in every tested row; a ratio is not additive.}
  - '@id': tables/frpm#col-enrollment-ages-5-17
    '@type': Column
    name: Enrollment (Ages 5-17)
    belongsToTable: tables/frpm
    sqlType: real
    position: 24
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: frpm.Enrollment (Ages 5-17)
    evidence: [references/database-schema#frpm]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 9986
      nullCount: 14
      distinctCount: 1845
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '5271.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/frpm#col-enrollment-ages-5-17-description
      '@type': Claim
      statement: The number of students enrolled who are between the ages of 5 and 17.
      about: tables/frpm#col-enrollment-ages-5-17
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#frpm, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/frpm#col-enrollment-ages-5-17-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. A count of students enrolled aged 5-17 at a school; summing over schools gives the total number of students.'
      about: tables/frpm#col-enrollment-ages-5-17
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#frpm, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/frpm#col-free-meal-count-ages-5-17
    '@type': Column
    name: Free Meal Count (Ages 5-17)
    belongsToTable: tables/frpm
    sqlType: real
    position: 25
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: frpm.Free Meal Count (Ages 5-17)
    evidence: [references/database-schema#frpm]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 9986
      nullCount: 78
      distinctCount: 1205
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '3864.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/frpm#col-free-meal-count-ages-5-17-description
      '@type': Claim
      statement: The number of students aged 5-17 eligible for free meals, and the eligible free rate is calculated as Free Meal Count divided by Enrollment.
      about: tables/frpm#col-free-meal-count-ages-5-17
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#frpm-free-meal-count-ages-5-17]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: eligible free rate = Free Meal Count / Enrollment
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/frpm#col-free-meal-count-ages-5-17-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. A count of students aged 5-17 eligible for free meals; summing over schools gives the total count.'
      about: tables/frpm#col-free-meal-count-ages-5-17
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#frpm, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/frpm#col-percent-eligible-free-ages-5-17
    '@type': Column
    name: Percent (%) Eligible Free (Ages 5-17)
    belongsToTable: tables/frpm
    sqlType: real
    position: 26
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: frpm.Percent (%) Eligible Free (Ages 5-17)
    evidence: [references/database-schema#frpm]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 9986
      nullCount: 78
      distinctCount: 8552
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '0.0017985612', '@type': 'xsd:decimal'}
      maxValue: {'@value': '1.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/frpm#col-percent-eligible-free-ages-5-17-description
      '@type': Claim
      statement: The percentage of students aged 5-17 eligible for free meals, calculated as Free Meal Count divided by Enrollment.
      about: tables/frpm#col-percent-eligible-free-ages-5-17
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#frpm, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/frpm#col-percent-eligible-free-ages-5-17-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity; the ratio `Free Meal Count (Ages 5-17)` / `Enrollment (Ages 5-17)` of the same row; the ratio of a group of rows is SUM(`Free Meal Count (Ages 5-17)`) / SUM(`Enrollment (Ages 5-17)`). A percentage calculated as a ratio of two counts; summing percentages is not meaningful, but the ratio can be recomputed from the counts.'
      about: tables/frpm#col-percent-eligible-free-ages-5-17
      scope: scopes/snapshot-v1
      evidenceBasis: observed
      evidence: [references/database-schema#frpm, references/database-snapshot]
      lifecycle: accepted
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: passed
      profile:
        '@type': Profile
        snapshot: references/database-snapshot
        sampled: false
        populationSize: 9908
        validValueCount: 9908
        invalidValueCount: 0
        sqlQuery: SELECT COUNT(*), COALESCE(SUM(CASE WHEN ABS("Percent (%) Eligible Free (Ages 5-17)" - 1 * CAST("Free Meal Count (Ages 5-17)" AS DOUBLE PRECISION) / "Enrollment (Ages 5-17)") <= 0.001 * GREATEST(1, ABS("Percent (%) Eligible Free (Ages 5-17)")) THEN 1 ELSE 0 END), 0), COALESCE(SUM(CASE WHEN ABS("Percent (%) Eligible Free (Ages 5-17)" - 100 * CAST("Free Meal Count (Ages 5-17)" AS DOUBLE PRECISION) / "Enrollment (Ages 5-17)") <= 0.001 * GREATEST(1, ABS("Percent (%) Eligible Free (Ages 5-17)")) THEN 1 ELSE 0 END), 0), COALESCE(SUM(CASE WHEN "Free Meal Count (Ages 5-17)" <> 0 THEN 1 ELSE 0 END), 0) FROM "frpm" WHERE "Percent (%) Eligible Free (Ages 5-17)" IS NOT NULL AND "Free Meal Count (Ages 5-17)" IS NOT NULL AND "Enrollment (Ages 5-17)" IS NOT NULL AND "Enrollment (Ages 5-17)" <> 0
        description: Rows where `Percent (%) Eligible Free (Ages 5-17)` equals `Free Meal Count (Ages 5-17)` / `Enrollment (Ages 5-17)` within 0.1% relative (9908 rows fit the plain quotient, 0 the quotient times 100); rows with a NULL or zero denominator are not tested.
      aggregation: non-additive
      ratioNumerator: tables/frpm#col-free-meal-count-ages-5-17
      ratioDenominator: tables/frpm#col-enrollment-ages-5-17
      ratioScale: 1
      assessment: {'@type': Assessment, supportState: supported, rationale: The data establish the ratio in every tested row; a ratio is not additive.}
  - '@id': tables/frpm#col-frpm-count-ages-5-17
    '@type': Column
    name: FRPM Count (Ages 5-17)
    belongsToTable: tables/frpm
    sqlType: real
    position: 27
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: frpm.FRPM Count (Ages 5-17)
    evidence: [references/database-schema#frpm]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 9986
      nullCount: 72
      distinctCount: 1330
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '4347.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/frpm#col-frpm-count-ages-5-17-description
      '@type': Claim
      statement: The number of students aged 5-17 eligible for free or reduced-price meals.
      about: tables/frpm#col-frpm-count-ages-5-17
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#frpm, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/frpm#col-frpm-count-ages-5-17-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. A count of students aged 5-17 eligible for free or reduced-price meals; summing over schools gives the total count.'
      about: tables/frpm#col-frpm-count-ages-5-17
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#frpm, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/frpm#col-percent-eligible-frpm-ages-5-17
    '@type': Column
    name: Percent (%) Eligible FRPM (Ages 5-17)
    belongsToTable: tables/frpm
    sqlType: real
    position: 28
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: frpm.Percent (%) Eligible FRPM (Ages 5-17)
    evidence: [references/database-schema#frpm]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 9986
      nullCount: 72
      distinctCount: 8557
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '0.0022050717', '@type': 'xsd:decimal'}
      maxValue: {'@value': '1.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/frpm#col-percent-eligible-frpm-ages-5-17-description
      '@type': Claim
      statement: The percentage of students aged 5-17 eligible for free or reduced-price meals, calculated as FRPM Count divided by Enrollment.
      about: tables/frpm#col-percent-eligible-frpm-ages-5-17
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#frpm, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/frpm#col-percent-eligible-frpm-ages-5-17-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity; the ratio `FRPM Count (Ages 5-17)` / `Enrollment (Ages 5-17)` of the same row; the ratio of a group of rows is SUM(`FRPM Count (Ages 5-17)`) / SUM(`Enrollment (Ages 5-17)`). This is a percentage calculated as FRPM Count divided by Enrollment, so summing it over rows is not meaningful.'
      about: tables/frpm#col-percent-eligible-frpm-ages-5-17
      scope: scopes/snapshot-v1
      evidenceBasis: observed
      evidence: [references/database-schema#frpm, references/database-snapshot]
      lifecycle: accepted
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: passed
      profile:
        '@type': Profile
        snapshot: references/database-snapshot
        sampled: false
        populationSize: 9914
        validValueCount: 9914
        invalidValueCount: 0
        sqlQuery: SELECT COUNT(*), COALESCE(SUM(CASE WHEN ABS("Percent (%) Eligible FRPM (Ages 5-17)" - 1 * CAST("FRPM Count (Ages 5-17)" AS DOUBLE PRECISION) / "Enrollment (Ages 5-17)") <= 0.001 * GREATEST(1, ABS("Percent (%) Eligible FRPM (Ages 5-17)")) THEN 1 ELSE 0 END), 0), COALESCE(SUM(CASE WHEN ABS("Percent (%) Eligible FRPM (Ages 5-17)" - 100 * CAST("FRPM Count (Ages 5-17)" AS DOUBLE PRECISION) / "Enrollment (Ages 5-17)") <= 0.001 * GREATEST(1, ABS("Percent (%) Eligible FRPM (Ages 5-17)")) THEN 1 ELSE 0 END), 0), COALESCE(SUM(CASE WHEN "FRPM Count (Ages 5-17)" <> 0 THEN 1 ELSE 0 END), 0) FROM "frpm" WHERE "Percent (%) Eligible FRPM (Ages 5-17)" IS NOT NULL AND "FRPM Count (Ages 5-17)" IS NOT NULL AND "Enrollment (Ages 5-17)" IS NOT NULL AND "Enrollment (Ages 5-17)" <> 0
        description: Rows where `Percent (%) Eligible FRPM (Ages 5-17)` equals `FRPM Count (Ages 5-17)` / `Enrollment (Ages 5-17)` within 0.1% relative (9914 rows fit the plain quotient, 0 the quotient times 100); rows with a NULL or zero denominator are not tested.
      aggregation: non-additive
      ratioNumerator: tables/frpm#col-frpm-count-ages-5-17
      ratioDenominator: tables/frpm#col-enrollment-ages-5-17
      ratioScale: 1
      assessment: {'@type': Assessment, supportState: supported, rationale: The data establish the ratio in every tested row; a ratio is not additive.}
  - '@id': tables/frpm#col-2013-14-calpads-fall-1-certification-status
    '@type': Column
    name: 2013-14 CALPADS Fall 1 Certification Status
    belongsToTable: tables/frpm
    sqlType: bigint
    position: 29
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: frpm.2013-14 CALPADS Fall 1 Certification Status
    evidence: [references/database-schema#frpm]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 9986
      nullCount: 0
      distinctCount: 1
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 1
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 9986}
      frequentValuesComplete: true
    claim:
    - '@id': tables/frpm#col-2013-14-calpads-fall-1-certification-status-description
      '@type': Claim
      statement: A certification status indicator for the 2013-14 CALPADS Fall 1 data, with a value of 1 for all rows.
      about: tables/frpm#col-2013-14-calpads-fall-1-certification-status
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#frpm, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [cdscode]
foreignKey: [mappings/frpm-cdscode-to-schools]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 9986
claim:
- '@id': tables/frpm#row-meaning
  '@type': Claim
  statement: One row represents a school's Free and Reduced Price Meal (FRPM) data for the 2014-2015 academic year, identified by its CDSCode.
  about: tables/frpm
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#frpm, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/frpm#table-description
  '@type': Claim
  statement: The frpm table contains school-level data on enrollment and counts of students eligible for free or reduced-price meals, along with related percentages, for the 2014-2015 academic year. It includes identifying information about the school, district, and county, as well as charter school status and grade ranges.
  about: tables/frpm
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#frpm, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/frpm#conceptual-role
  '@type': Claim
  statement: 'Its key is a key of `schools`, so it is a facet: each row describes one row of `schools`. Each frpm row describes a school''s meal statistics for a year, not a kind of school, so it is a facet of the schools table.'
  about: tables/frpm
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#frpm, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/frpm#gap-1
  '@type': KnowledgeGap
  label: Units of FRPM percentage columns
  description: Are the values in the Percent (%) Eligible Free and Percent (%) Eligible FRPM columns expressed as fractions (0 to 1) or as percentages (0 to 100)?
  scope: scopes/snapshot-v1
  about: [tables/frpm#col-percent-eligible-free-k-12, tables/frpm#col-percent-eligible-frpm-k-12, tables/frpm#col-percent-eligible-free-ages-5-17, tables/frpm#col-percent-eligible-frpm-ages-5-17]
- '@id': tables/frpm#gap-2
  '@type': KnowledgeGap
  label: Meaning of Academic Year code
  description: What does the value '2014-2015' in frpm.Academic Year represent? Is it a school year label, a fiscal year, or a coded identifier?
  scope: scopes/snapshot-v1
  about: [tables/frpm#col-academic-year]
- '@id': tables/frpm#gap-3
  '@type': KnowledgeGap
  label: Meaning of NSLP Provision Status codes
  description: What do the values in frpm.NSLP Provision Status (e.g., 'Provision 2', 'Breakfast Provision 2', 'CEP', 'Multiple Provision Types', 'Provision 1') mean, and how do they affect FRPM eligibility calculations?
  scope: scopes/snapshot-v1
  about: [tables/frpm#col-nslp-provision-status]
- '@id': tables/frpm#gap-4
  '@type': KnowledgeGap
  label: Meaning of IRC code
  description: What does the integer value in frpm.IRC (0 or 1) represent?
  scope: scopes/snapshot-v1
  about: [tables/frpm#col-irc]
- '@id': tables/frpm#gap-5
  '@type': KnowledgeGap
  label: Meaning of Low Grade and High Grade values
  description: What do the text values in frpm.Low Grade (e.g., 'K', 'P') and frpm.High Grade (e.g., '12') represent? Are they grade levels, and what does 'P' stand for?
  scope: scopes/snapshot-v1
  about: [tables/frpm#col-low-grade, tables/frpm#col-high-grade]
- '@id': tables/frpm#gap-6
  '@type': KnowledgeGap
  label: Meaning of CALPADS certification status
  description: What does the integer value 1 in frpm.2013-14 CALPADS Fall 1 Certification Status represent?
  scope: scopes/snapshot-v1
  about: [tables/frpm#col-2013-14-calpads-fall-1-certification-status]
---

# Table `frpm`

- **row meaning** (candidate, hypothesized, model-proposal): One row represents a school's Free and Reduced Price Meal (FRPM) data for the 2014-2015 academic year, identified by its CDSCode.
- **table description** (candidate, hypothesized, model-proposal): The frpm table contains school-level data on enrollment and counts of students eligible for free or reduced-price meals, along with related percentages, for the 2014-2015 academic year. It includes identifying information about the school, district, and county, as well as charter school status and grade ranges.
- **conceptual role** (candidate, hypothesized, model-proposal): Its key is a key of `schools`, so it is a facet: each row describes one row of `schools`. Each frpm row describes a school's meal statistics for a year, not a kind of school, so it is a facet of the schools table.

Each row is one [meal statistics](../concepts/meal-statistics.md) (candidate): A meal statistics is a school's Free and Reduced Price Meal data for the 2014-2015 academic year, identified by its CDSCode.

Rows: 9986.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `cdscode` | text | PK, FK | 0 | 9986 | 01100170109835 (as text) | 58727695838305 (as text) |  | A unique identifier for the school, which is also a foreign key referencing the schools table. (candidate, hypothesized, model-proposal) <br> refers to concept [school](../concepts/school.md): school whose FRPM data is recorded in this row (candidate); a school is named by `schools.school` |
| `Academic Year` | text |  | 0 | 1 | 2014-2015 (as text) | 2014-2015 (as text) | the only value: `2014-2015` (9986) | The academic year to which the data pertains, which is '2014-2015' for all rows. (candidate, hypothesized, model-proposal) |
| `County Code` | text |  | 0 | 58 | 01 (as text) | 58 (as text) | 10 most frequent of 58 values, 63% of the non-NULL rows: `19` (2218), `37` (755), `30` (571), `36` (543), `33` (483), `43` (409), `34` (381), `01` (379), `10` (344), `07` (268) | A code representing the county in which the school is located. (candidate, hypothesized, model-proposal) |
| `District Code` | bigint |  | 0 | 1012 | 10017 | 76901 |  | A code representing the school district to which the school belongs. (candidate, hypothesized, model-proposal) |
| `School Code` | text |  | 0 | 9942 | 0000000 (as text) | 9010745 (as text) |  | A code that, together with county and district codes, identifies the school. (candidate, hypothesized, model-proposal) |
| `County Name` | text |  | 0 | 58 | Alameda | Yuba | 10 most frequent of 58 values, 63% of the non-NULL rows: `Los Angeles` (2218), `San Diego` (755), `Orange` (571), `San Bernardino` (543), `Riverside` (483), `Santa Clara` (409), `Sacramento` (381), `Alameda` (379), `Fresno` (344), `Contra Costa` (268) | County Code (accepted, documented, verbatim) Note: Critic: The passage describes the column as 'County Name' with description 'County Code', but the record's text field is 'County Code' and the stored values are county names, not codes. The description 'County Code' contradicts the column name and the actual data. <br> names concept [county name](../concepts/county-name.md): county in which the school is located (candidate) |
| `District Name` | text |  | 0 | 1000 | ABC Unified | Yucaipa-Calimesa Joint Unified | 3 most frequent of 1000 values, 13% of the non-NULL rows: `Los Angeles Unified` (996), `San Diego Unified` (225), `Oakland Unified` (121) | The name of the school district to which the school belongs. (candidate, hypothesized, model-proposal) <br> names concept [district name](../concepts/district-name.md): name of the school district to which the school belongs (candidate) |
| `School Name` | text |  | 0 | 8652 | 21st Century Learning Institute | Zupanic High | 3 most frequent of 8652 values, 1% of the non-NULL rows: `District Office` (45), `Lincoln Elementary` (33), `Washington Elementary` (28) | The name of the school. (candidate, hypothesized, model-proposal) <br> names concept [school name](../concepts/school-name.md): name of the school whose FRPM data is recorded (candidate) |
| `District Type` | text |  | 0 | 8 | County Office of Education (COE) | Unified School District | all 8 values: `Unified School District` (6744), `Elementary School District` (2356), `High School District` (529), `County Office of Education (COE)` (334), `State Board of Education` (10), `Statewide Benefit Charter` (6), `Non-School Locations` (4), `State Special Schools` (3) | The type of school district, such as 'Unified School District' or 'County Office of Education'. (candidate, hypothesized, model-proposal) |
| `School Type` | text |  | 45 | 17 | Alternative Schools of Choice | Youth Authority Facilities | 10 most frequent of 17 values, 98% of the non-NULL rows: `Elementary Schools (Public)` (5584), `High Schools (Public)` (1331), `Intermediate/Middle Schools (Public)` (1299), `Continuation High Schools` (459), `Alternative Schools of Choice` (259), `K-12 Schools (Public)` (240), `Elemen Schools In 1 School Dist. (Public)` (206), `District Community Day Schools` (203), `Special Education Schools (Public)` (132), `County Community` (75) | The type of school, such as 'Elementary Schools (Public)' or 'High Schools (Public)'. (candidate, hypothesized, model-proposal) |
| `Educational Option Type` | text |  | 45 | 12 | Alternative School of Choice | Youth Authority School | 10 most frequent of 12 values, 99% of the non-NULL rows: `Traditional` (8696), `Continuation School` (459), `Alternative School of Choice` (259), `Community Day School` (203), `Special Education School` (128), `County Community School` (84), `Juvenile Court School` (74), `Opportunity School` (24), `District Special Education Consortia School` (4), `Youth Authority School` (4) | The educational option or program type of the school, such as 'Traditional' or 'Continuation School'. (candidate, hypothesized, model-proposal) |
| `NSLP Provision Status` | text |  | 8139 | 7 | Breakfast Provision 2 | Provision 3 | all 7 values: `Provision 2` (1365), `Breakfast Provision 2` (285), `CEP` (172), `Multiple Provision Types` (11), `Provision 1` (7), `Lunch Provision 2` (5), `Provision 3` (2) | The National School Lunch Program provision status under which the school operates, if any. (candidate, hypothesized, model-proposal) |
| `Charter School (Y/N)` | bigint |  | 45 | 2 | 0 | 1 | all 2 values: `0` (8774), `1` (1167) | Indicates whether the school is a charter school, with 0 meaning 'N' and 1 meaning 'Y'. (candidate, documented, model-extraction, data check not-possible) Quote: “0: N; 1: Y” <br> documented codes: `0` = N; `1` = Y ([codes with quotes](../values/frpm-col-charter-school-y-n.md)) |
| `Charter School Number` | text |  | 8819 | 1152 | 0001 (as text) | 1700 (as text) |  | A number assigned to the charter school, if applicable. (candidate, hypothesized, model-proposal) |
| `Charter Funding Type` | text |  | 8819 | 3 | Directly funded | Not in CS funding model | all 3 values: `Directly funded` (838), `Locally funded` (328), `Not in CS funding model` (1) | The funding type for the charter school, such as 'Directly funded' or 'Locally funded'. (candidate, hypothesized, model-proposal) |
| `irc` | bigint |  | 45 | 2 | 0 | 1 | all 2 values: `0` (9212), `1` (729) | An integer indicator column whose documented value description is 'Not useful'. (candidate, documented, model-extraction, data check not-possible) Quote: “Not useful” |
| `Low Grade` | text |  | 0 | 15 | 1 | P | 10 most frequent of 15 values, 99% of the non-NULL rows: `K` (6057), `9` (1733), `6` (1024), `7` (651), `P` (181), `5` (99), `4` (68), `10` (44), `1` (42), `3` (38) | The lowest grade level offered by the school, such as 'K' for kindergarten. (candidate, hypothesized, model-proposal) |
| `High Grade` | text |  | 0 | 17 | 1 | Post Secondary | 10 most frequent of 17 values, 99% of the non-NULL rows: `12` (2641), `5` (2534), `8` (2401), `6` (2091), `3` (68), `4` (65), `2` (40), `Adult` (35), `7` (30), `1` (22) | The highest grade level offered by the school, such as '12' for twelfth grade. (candidate, hypothesized, model-proposal) |
| `Enrollment (K-12)` | real |  | 0 | 1882 | 1.0 | 5333.0 |  | The number of students enrolled in grades K-12, where K-12 is described as '1st grade - 12nd grade'. (candidate, documented, model-extraction, data check not-possible) Quote: “K-12: 1st grade - 12nd grade” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. A count of students enrolled in K-12 at a school; summing over schools gives the total number of students. (candidate, hypothesized, model-proposal, data check not-possible) <br> measurement of concept [enrollment](../concepts/enrollment.md): number of students enrolled in grades K-12 (candidate) |
| `Free Meal Count (K-12)` | real |  | 56 | 1216 | 1.0 | 3927.0 |  | The number of students eligible for free meals in grades K-12, and the eligible free rate is calculated as Free Meal Count divided by Enrollment. (candidate, documented, model-extraction, data check not-possible) Quote: “eligible free rate = Free Meal Count / Enrollment” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. A count of students eligible for free meals; summing over schools gives the total count. (candidate, hypothesized, model-proposal, data check not-possible) |
| `Percent (%) Eligible Free (K-12)` | real |  | 56 | 8658 | 0.0017605633 | 1.0 |  | The percentage of K-12 students eligible for free meals, calculated as Free Meal Count divided by Enrollment. (candidate, hypothesized, model-proposal) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity; the ratio `Free Meal Count (K-12)` / `Enrollment (K-12)` of the same row; the ratio of a group of rows is SUM(`Free Meal Count (K-12)`) / SUM(`Enrollment (K-12)`). A percentage calculated as a ratio of two counts; summing percentages is not meaningful, but the ratio can be recomputed from the counts. (accepted, observed, model-proposal, data check passed: 9930 of 9930 hold (Rows where `Percent (%) Eligible Free (K-12)` equals `Free Meal Count (K-12)` / `Enrollment (K-12)` within 0.1% relative (9930 rows fit the plain quotient, 0 the quotient times 100); rows with a NULL or zero denominator are not tested)) Note: The data establish the ratio in every tested row; a ratio is not additive. |
| `FRPM Count (K-12)` | real |  | 50 | 1361 | 1.0 | 4419.0 |  | Free or Reduced Price Meal Count (K-12) (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. A count of students eligible for free or reduced-price meals; summing over schools gives the total count. (candidate, hypothesized, model-proposal, data check not-possible) |
| `Percent (%) Eligible FRPM (K-12)` | real |  | 50 | 8623 | 0.0022050717 | 1.0 |  | The percentage of K-12 students eligible for free or reduced-price meals, calculated as FRPM Count divided by Enrollment. (candidate, hypothesized, model-proposal) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity; the ratio `FRPM Count (K-12)` / `Enrollment (K-12)` of the same row; the ratio of a group of rows is SUM(`FRPM Count (K-12)`) / SUM(`Enrollment (K-12)`). A percentage calculated as a ratio of two counts; summing percentages is not meaningful, but the ratio can be recomputed from the counts. (accepted, observed, model-proposal, data check passed: 9936 of 9936 hold (Rows where `Percent (%) Eligible FRPM (K-12)` equals `FRPM Count (K-12)` / `Enrollment (K-12)` within 0.1% relative (9936 rows fit the plain quotient, 0 the quotient times 100); rows with a NULL or zero denominator are not tested)) Note: The data establish the ratio in every tested row; a ratio is not additive. |
| `Enrollment (Ages 5-17)` | real |  | 14 | 1845 | 1.0 | 5271.0 |  | The number of students enrolled who are between the ages of 5 and 17. (candidate, hypothesized, model-proposal) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. A count of students enrolled aged 5-17 at a school; summing over schools gives the total number of students. (candidate, hypothesized, model-proposal, data check not-possible) <br> measurement of concept [enrollment](../concepts/enrollment.md): number of students enrolled who are between the ages of 5 and 17 (candidate) |
| `Free Meal Count (Ages 5-17)` | real |  | 78 | 1205 | 1.0 | 3864.0 |  | The number of students aged 5-17 eligible for free meals, and the eligible free rate is calculated as Free Meal Count divided by Enrollment. (candidate, documented, model-extraction, data check not-possible) Quote: “eligible free rate = Free Meal Count / Enrollment” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. A count of students aged 5-17 eligible for free meals; summing over schools gives the total count. (candidate, hypothesized, model-proposal, data check not-possible) |
| `Percent (%) Eligible Free (Ages 5-17)` | real |  | 78 | 8552 | 0.0017985612 | 1.0 |  | The percentage of students aged 5-17 eligible for free meals, calculated as Free Meal Count divided by Enrollment. (candidate, hypothesized, model-proposal) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity; the ratio `Free Meal Count (Ages 5-17)` / `Enrollment (Ages 5-17)` of the same row; the ratio of a group of rows is SUM(`Free Meal Count (Ages 5-17)`) / SUM(`Enrollment (Ages 5-17)`). A percentage calculated as a ratio of two counts; summing percentages is not meaningful, but the ratio can be recomputed from the counts. (accepted, observed, model-proposal, data check passed: 9908 of 9908 hold (Rows where `Percent (%) Eligible Free (Ages 5-17)` equals `Free Meal Count (Ages 5-17)` / `Enrollment (Ages 5-17)` within 0.1% relative (9908 rows fit the plain quotient, 0 the quotient times 100); rows with a NULL or zero denominator are not tested)) Note: The data establish the ratio in every tested row; a ratio is not additive. |
| `FRPM Count (Ages 5-17)` | real |  | 72 | 1330 | 1.0 | 4347.0 |  | The number of students aged 5-17 eligible for free or reduced-price meals. (candidate, hypothesized, model-proposal) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. A count of students aged 5-17 eligible for free or reduced-price meals; summing over schools gives the total count. (candidate, hypothesized, model-proposal, data check not-possible) |
| `Percent (%) Eligible FRPM (Ages 5-17)` | real |  | 72 | 8557 | 0.0022050717 | 1.0 |  | The percentage of students aged 5-17 eligible for free or reduced-price meals, calculated as FRPM Count divided by Enrollment. (candidate, hypothesized, model-proposal) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity; the ratio `FRPM Count (Ages 5-17)` / `Enrollment (Ages 5-17)` of the same row; the ratio of a group of rows is SUM(`FRPM Count (Ages 5-17)`) / SUM(`Enrollment (Ages 5-17)`). This is a percentage calculated as FRPM Count divided by Enrollment, so summing it over rows is not meaningful. (accepted, observed, model-proposal, data check passed: 9914 of 9914 hold (Rows where `Percent (%) Eligible FRPM (Ages 5-17)` equals `FRPM Count (Ages 5-17)` / `Enrollment (Ages 5-17)` within 0.1% relative (9914 rows fit the plain quotient, 0 the quotient times 100); rows with a NULL or zero denominator are not tested)) Note: The data establish the ratio in every tested row; a ratio is not additive. |
| `2013-14 CALPADS Fall 1 Certification Status` | bigint |  | 0 | 1 | 1 | 1 | the only value: `1` (9986) | A certification status indicator for the 2013-14 CALPADS Fall 1 data, with a value of 1 for all rows. (candidate, hypothesized, model-proposal) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `cdscode`: Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`). `Academic Year`: Stored as text in 1 form (of 9986 non-NULL rows): like `2014-2015` (9986 rows). Min and Max compare these values as text, not by size. `County Code`: Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`). `School Code`: Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`). `Charter School Number`: Stored as text in 2 forms (of 1167 non-NULL rows): like `0756` (1149 rows), like `00D2` (18 rows). Min and Max compare these values as text, not by size.

Keys from the original SQLite schema of the database, not declared by this server; the server's data hold them at this snapshot (no duplicate, and no NULL in a primary key): primary key `cdscode` (the server declares it as a unique key) ([original schema](../references/original-schema.md)).

Values that differ only in case or surrounding spaces: `School Name` has 8652 distinct values, 8651 when case and surrounding spaces are ignored. SQL compares the stored strings, so a filter or GROUP BY treats them as different values; that they mean the same is not documented.

## Relationships

- [frpm.cdscode → schools.cdscode](../mappings/frpm-cdscode-to-schools.md) (accepted, declared): *school* (inverse *FRPM records*), the `schools` row is the school whose FRPM data is recorded in this row ([school](../concepts/school.md))

## Open questions

Raised by the builder model; the documentation does not answer them.

- Are the values in the Percent (%) Eligible Free and Percent (%) Eligible FRPM columns expressed as fractions (0 to 1) or as percentages (0 to 100)? Affects: frpm.Percent (%) Eligible Free (K-12), frpm.Percent (%) Eligible FRPM (K-12), frpm.Percent (%) Eligible Free (Ages 5-17), frpm.Percent (%) Eligible FRPM (Ages 5-17).
- What does the value '2014-2015' in frpm.Academic Year represent? Is it a school year label, a fiscal year, or a coded identifier? Affects: frpm.Academic Year.
- What do the values in frpm.NSLP Provision Status (e.g., 'Provision 2', 'Breakfast Provision 2', 'CEP', 'Multiple Provision Types', 'Provision 1') mean, and how do they affect FRPM eligibility calculations? Affects: frpm.NSLP Provision Status.
- What does the integer value in frpm.IRC (0 or 1) represent? Affects: frpm.irc.
- What do the text values in frpm.Low Grade (e.g., 'K', 'P') and frpm.High Grade (e.g., '12') represent? Are they grade levels, and what does 'P' stand for? Affects: frpm.Low Grade, frpm.High Grade.
- What does the integer value 1 in frpm.2013-14 CALPADS Fall 1 Certification Status represent? Affects: frpm.2013-14 CALPADS Fall 1 Certification Status.

## Values and rules

- Values: [Codes of frpm.Charter School (Y/N)](../values/frpm-col-charter-school-y-n.md)
- Rule: [eligible free rate (Enrollment (K-12), Free Meal Count (K-12))](../rules/eligible-free-rate.md)
- Rule: [eligible free rate (Enrollment (Ages 5-17), Free Meal Count (Ages 5-17))](../rules/eligible-free-rate-2.md)
- Rule: [eligible FRPM rate](../rules/eligible-frpm-rate.md)
