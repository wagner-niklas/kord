---
type: table
title: schools
description: MySQL table schools with 49 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/california-schools/
'@id': tables/schools
'@type': Table
isPartOf: ./
page: tables/schools.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: mysql://california-schools/schools
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/schools#col-cdscode
    '@type': Column
    name: CDSCode
    belongsToTable: tables/schools
    sqlType: varchar(256)
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: schools.CDSCode
    evidence: [references/database-schema#schools]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 0
      distinctCount: 17686
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: '01100170000000'
      maxValue: '58727695838305'
      description: 'Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
    claim:
    - '@id': tables/schools#col-cdscode-description
      '@type': Claim
      statement: A unique identifier for each school, district, or administrative authority record.
      about: tables/schools#col-cdscode
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#schools, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/schools#col-ncesdist
    '@type': Column
    name: NCESDist
    belongsToTable: tables/schools
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.NCESDist
    evidence: [references/database-schema#schools]
    altLabel: National Center for Educational Statistics school district identification number
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 1030
      distinctCount: 1193
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: '0600001'
      maxValue: '0691137'
      description: 'Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
    claim:
    - '@id': tables/schools#col-ncesdist-description
      '@type': Claim
      statement: This field represents the 7-digit National Center for Educational Statistics (NCES) school district identification number. The first 2 digits identify the state and the last 5 digits identify the school district. Combined, they make a unique 7-digit ID for each school district.
      about: tables/schools#col-ncesdist
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-ncesdist]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-ncesschool
    '@type': Column
    name: NCESSchool
    belongsToTable: tables/schools
    sqlType: text
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.NCESSchool
    evidence: [references/database-schema#schools]
    altLabel: National Center for Educational Statistics school identification number
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 5040
      distinctCount: 12321
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: '00001'
      maxValue: '14003'
      description: 'Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
    claim:
    - '@id': tables/schools#col-ncesschool-description
      '@type': Claim
      statement: This field represents the 5-digit NCES school identification number. The NCESSchool combined with the NCESDist form a unique 12-digit ID for each school.
      about: tables/schools#col-ncesschool
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-ncesschool]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-statustype
    '@type': Column
    name: StatusType
    belongsToTable: tables/schools
    sqlType: text
    position: 4
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: schools.StatusType
    evidence: [references/database-schema#schools]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 0
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: Active
      maxValue: Pending
      frequentValue:
      - {'@type': ValueCount, storedValue: Active, valueRowCount: 11708}
      - {'@type': ValueCount, storedValue: Closed, valueRowCount: 4518}
      - {'@type': ValueCount, storedValue: Merged, valueRowCount: 1448}
      - {'@type': ValueCount, storedValue: Pending, valueRowCount: 12}
      frequentValuesComplete: true
    claim:
    - '@id': tables/schools#col-statustype-description
      '@type': Claim
      statement: This field identifies the status of the district.
      about: tables/schools#col-statustype
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-statustype]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-county
    '@type': Column
    name: County
    belongsToTable: tables/schools
    sqlType: text
    position: 5
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: schools.County
    evidence: [references/database-schema#schools]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 0
      distinctCount: 58
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: Alameda
      maxValue: Yuba
      frequentValue:
      - {'@type': ValueCount, storedValue: Los Angeles, valueRowCount: 3636}
      - {'@type': ValueCount, storedValue: San Diego, valueRowCount: 1139}
      - {'@type': ValueCount, storedValue: Orange, valueRowCount: 886}
      - {'@type': ValueCount, storedValue: San Bernardino, valueRowCount: 861}
      - {'@type': ValueCount, storedValue: Santa Clara, valueRowCount: 780}
      - {'@type': ValueCount, storedValue: Alameda, valueRowCount: 761}
      - {'@type': ValueCount, storedValue: Riverside, valueRowCount: 743}
      - {'@type': ValueCount, storedValue: Sacramento, valueRowCount: 622}
      - {'@type': ValueCount, storedValue: Fresno, valueRowCount: 620}
      - {'@type': ValueCount, storedValue: Contra Costa, valueRowCount: 465}
      frequentValuesComplete: false
    claim:
    - '@id': tables/schools#col-county-description
      '@type': Claim
      statement: County name
      about: tables/schools#col-county
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-county]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-district
    '@type': Column
    name: District
    belongsToTable: tables/schools
    sqlType: text
    position: 6
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: schools.District
    evidence: [references/database-schema#schools]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 0
      distinctCount: 1411
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: ABC Unified
      maxValue: Yucaipa-Calimesa Joint Unified
      frequentValue:
      - {'@type': ValueCount, storedValue: Los Angeles Unified, valueRowCount: 1342}
      - {'@type': ValueCount, storedValue: San Diego Unified, valueRowCount: 326}
      - {'@type': ValueCount, storedValue: Los Angeles County Special Ed, valueRowCount: 297}
      frequentValuesComplete: false
    claim:
    - '@id': tables/schools#col-district-description
      '@type': Claim
      statement: The name of the school district to which the school or administrative authority belongs.
      about: tables/schools#col-district
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#schools, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/schools#col-school
    '@type': Column
    name: School
    belongsToTable: tables/schools
    sqlType: text
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.School
    evidence: [references/database-schema#schools]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 1369
      distinctCount: 13875
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: '''3R'' Middle'
      maxValue: one.Charter
      frequentValue:
      - {'@type': ValueCount, storedValue: Lincoln Elementary, valueRowCount: 48}
      - {'@type': ValueCount, storedValue: Washington Elementary, valueRowCount: 48}
      - {'@type': ValueCount, storedValue: Jefferson Elementary, valueRowCount: 33}
      frequentValuesComplete: false
      foldedDistinctCount: 13869
      collationDistinctCount: 13869
      comparisonCollation: utf8mb4_0900_ai_ci
    claim:
    - '@id': tables/schools#col-school-description
      '@type': Claim
      statement: The name of the school, if the record represents a school; may be null for district or administrative authority records.
      about: tables/schools#col-school
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#schools, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/schools#col-street
    '@type': Column
    name: Street
    belongsToTable: tables/schools
    sqlType: text
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.Street
    evidence: [references/database-schema#schools]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 294
      distinctCount: 13593
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 1 Carnes Road
      maxValue: Zenia Lake Mountain Road & Burgess Ranch Road HC 62 Box 54
      frequentValue:
      - {'@type': ValueCount, storedValue: 1398 Sperber Road, valueRowCount: 12}
      - {'@type': ValueCount, storedValue: 3939 13th Street, valueRowCount: 9}
      - {'@type': ValueCount, storedValue: 6767 Green Valley Road, valueRowCount: 9}
      frequentValuesComplete: false
      foldedDistinctCount: 13570
      collationDistinctCount: 13570
      comparisonCollation: utf8mb4_0900_ai_ci
    claim:
    - '@id': tables/schools#col-street-description
      '@type': Claim
      statement: The unabbreviated street address of the physical location of the school, district, or administrative authority.
      about: tables/schools#col-street
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#schools, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/schools#col-streetabr
    '@type': Column
    name: StreetAbr
    belongsToTable: tables/schools
    sqlType: text
    position: 9
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.StreetAbr
    evidence: [references/database-schema#schools]
    altLabel: street address
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 294
      distinctCount: 13633
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 1 Carnes Rd.
      maxValue: Zenia Lake Mountain Rd. & Burgess Ranch Rd. HC 62 Box 54
      frequentValue:
      - {'@type': ValueCount, storedValue: 1398 Sperber Rd., valueRowCount: 12}
      - {'@type': ValueCount, storedValue: 3939 13th St., valueRowCount: 9}
      - {'@type': ValueCount, storedValue: 6767 Green Valley Rd., valueRowCount: 9}
      frequentValuesComplete: false
      foldedDistinctCount: 13611
      collationDistinctCount: 13611
      comparisonCollation: utf8mb4_0900_ai_ci
    claim:
    - '@id': tables/schools#col-streetabr-description
      '@type': Claim
      statement: The abbreviated street address of the school, district, or administrative authority’s physical location.
      about: tables/schools#col-streetabr
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-streetabr]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/schools#col-streetabr-missing-values
      '@type': Claim
      statement: 'Missing values (null): Some records (primarily records of closed or retired schools) may not have data in this field.. Stored: 294 SQL NULL, 0 empty strings.'
      about: tables/schools#col-streetabr
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-streetabr]
      lifecycle: accepted
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: passed
      quote: Some records (primarily records of closed or retired schools) may not have data in this field.
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-city
    '@type': Column
    name: City
    belongsToTable: tables/schools
    sqlType: text
    position: 10
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.City
    evidence: [references/database-schema#schools]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 293
      distinctCount: 1165
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: Acampo
      maxValue: Zenia
      frequentValue:
      - {'@type': ValueCount, storedValue: Los Angeles, valueRowCount: 837}
      - {'@type': ValueCount, storedValue: San Diego, valueRowCount: 427}
      - {'@type': ValueCount, storedValue: San Jose, valueRowCount: 407}
      frequentValuesComplete: false
      foldedDistinctCount: 1159
      collationDistinctCount: 1159
      comparisonCollation: utf8mb4_0900_ai_ci
    claim:
    - '@id': tables/schools#col-city-description
      '@type': Claim
      statement: The city of the physical location of the school, district, or administrative authority.
      about: tables/schools#col-city
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#schools, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/schools#col-zip
    '@type': Column
    name: Zip
    belongsToTable: tables/schools
    sqlType: text
    position: 11
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.Zip
    evidence: [references/database-schema#schools]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 293
      distinctCount: 11184
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 82025-1703
      maxValue: 97635-0084
      description: 'Stored as text in 2 forms (of 17393 non-NULL rows): like `93618-1825` (12456 rows), like `91723` (4937 rows). Min and Max compare these values as text, not by size.'
      frequentValue:
      - {'@type': ValueCount, storedValue: '91723', valueRowCount: 26}
      - {'@type': ValueCount, storedValue: '94558', valueRowCount: 25}
      - {'@type': ValueCount, storedValue: '95959', valueRowCount: 25}
      frequentValuesComplete: false
    claim:
    - '@id': tables/schools#col-zip-description
      '@type': Claim
      statement: The ZIP code of the physical location of the school, district, or administrative authority.
      about: tables/schools#col-zip
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#schools, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/schools#col-state
    '@type': Column
    name: State
    belongsToTable: tables/schools
    sqlType: text
    position: 12
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.State
    evidence: [references/database-schema#schools]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 293
      distinctCount: 1
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: CA
      maxValue: CA
      frequentValue:
      - {'@type': ValueCount, storedValue: CA, valueRowCount: 17393}
      frequentValuesComplete: true
    claim:
    - '@id': tables/schools#col-state-description
      '@type': Claim
      statement: The state of the physical location, which is always 'CA' for California.
      about: tables/schools#col-state
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#schools, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/schools#col-mailstreet
    '@type': Column
    name: MailStreet
    belongsToTable: tables/schools
    sqlType: text
    position: 13
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.MailStreet
    evidence: [references/database-schema#schools]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 292
      distinctCount: 12395
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: (Never Opened Per Cbeds Dir.)
      maxValue: c/o Arvin High PO Box 518
      frequentValue:
      - {'@type': ValueCount, storedValue: 1234 Arcadia Avenue, valueRowCount: 36}
      - {'@type': ValueCount, storedValue: 5130 Riverside Drive, valueRowCount: 35}
      - {'@type': ValueCount, storedValue: '2985 Bear Street, Building A', valueRowCount: 33}
      frequentValuesComplete: false
      foldedDistinctCount: 12375
      collationDistinctCount: 12375
      comparisonCollation: utf8mb4_0900_ai_ci
    claim:
    - '@id': tables/schools#col-mailstreet-description
      '@type': Claim
      statement: The unabbreviated mailing address of the school, district, or administrative authority; if not provided, it is filled with the street address.
      about: tables/schools#col-mailstreet
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-mailstreet]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: The unabbreviated mailing address of the school, district, or administrative authority.
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/schools#col-mailstreet-missing-values
      '@type': Claim
      statement: 'Missing values (null): Some entities (primarily closed or retired schools) may not have data in this field; many active entities have not provided a mailing street address, and unpopulated MailStreet cells are filled with Street data.. Stored: 292 SQL NULL, 0 empty strings.'
      about: tables/schools#col-mailstreet
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-mailstreet]
      lifecycle: accepted
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: passed
      quote: Some entities (primarily closed or retired schools) may not have data in this field; 2) Many active entities have not provided a mailing street address. For your convenience we have filled the unpopulated MailStreet cells with Street data.
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-mailstrabr
    '@type': Column
    name: MailStrAbr
    belongsToTable: tables/schools
    sqlType: text
    position: 14
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.MailStrAbr
    evidence: [references/database-schema#schools]
    altLabel: mailing street address
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 292
      distinctCount: 12429
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: (Never Opened Per Cbeds Dir.)
      maxValue: c/o Arvin High PO Box 518
      frequentValue:
      - {'@type': ValueCount, storedValue: 1234 Arcadia Ave., valueRowCount: 36}
      - {'@type': ValueCount, storedValue: 5130 Riverside Dr., valueRowCount: 35}
      - {'@type': ValueCount, storedValue: '2985 Bear St., Bldg. A', valueRowCount: 33}
      frequentValuesComplete: false
      foldedDistinctCount: 12409
      collationDistinctCount: 12409
      comparisonCollation: utf8mb4_0900_ai_ci
    claim:
    - '@id': tables/schools#col-mailstrabr-description
      '@type': Claim
      statement: The abbreviated mailing street address of the school, district, or administrative authority; if not provided, it is filled with the abbreviated street address.
      about: tables/schools#col-mailstrabr
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-mailstrabr]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: the abbreviated mailing street address of the school, district, or administrative authority.
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/schools#col-mailstrabr-missing-values
      '@type': Claim
      statement: 'Missing values (null): Many active entities have not provided a mailing street address, and unpopulated MailStrAbr cells are filled with StreetAbr data.. Stored: 292 SQL NULL, 0 empty strings.'
      about: tables/schools#col-mailstrabr
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-mailstrabr]
      lifecycle: accepted
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: passed
      quote: Many active entities have not provided a mailing street address. For your convenience we have filled the unpopulated MailStrAbr cells with StreetAbr data.
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-mailcity
    '@type': Column
    name: MailCity
    belongsToTable: tables/schools
    sqlType: text
    position: 15
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.MailCity
    evidence: [references/database-schema#schools]
    altLabel: mailing city
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 292
      distinctCount: 1132
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: Acampo
      maxValue: Yucca Valley
      frequentValue:
      - {'@type': ValueCount, storedValue: Los Angeles, valueRowCount: 835}
      - {'@type': ValueCount, storedValue: San Diego, valueRowCount: 434}
      - {'@type': ValueCount, storedValue: San Jose, valueRowCount: 401}
      frequentValuesComplete: false
      foldedDistinctCount: 1127
      collationDistinctCount: 1127
      comparisonCollation: utf8mb4_0900_ai_ci
    claim:
    - '@id': tables/schools#col-mailcity-description
      '@type': Claim
      statement: The city associated with the mailing address of the school, district, or administrative authority; if not provided, it is filled with the city.
      about: tables/schools#col-mailcity
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-mailcity]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: The city associated with the mailing address of the school, district, or administrative authority.
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/schools#col-mailcity-missing-values
      '@type': Claim
      statement: 'Missing values (null): Many entities have not provided a mailing address city, and unpopulated MailCity cells are filled with City data.. Stored: 292 SQL NULL, 0 empty strings.'
      about: tables/schools#col-mailcity
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-mailcity]
      lifecycle: accepted
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: passed
      quote: Many entities have not provided a mailing address city. For your convenience we have filled the unpopulated MailCity cells with City data.
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-mailzip
    '@type': Column
    name: MailZip
    belongsToTable: tables/schools
    sqlType: text
    position: 16
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.MailZip
    evidence: [references/database-schema#schools]
    altLabel: mailing zip
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 292
      distinctCount: 10298
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: '65546'
      maxValue: 97635-0084
      description: 'Stored as text in 2 forms (of 17394 non-NULL rows): like `91710-4130` (11773 rows), like `94606` (5621 rows). Min and Max compare these values as text, not by size.'
      frequentValue:
      - {'@type': ValueCount, storedValue: '94606', valueRowCount: 51}
      - {'@type': ValueCount, storedValue: 91710-4130, valueRowCount: 34}
      - {'@type': ValueCount, storedValue: 92626-4300, valueRowCount: 32}
      frequentValuesComplete: false
    claim:
    - '@id': tables/schools#col-mailzip-description
      '@type': Claim
      statement: The ZIP code associated with the mailing address of the school, district, or administrative authority; if not provided, it is filled with the ZIP code.
      about: tables/schools#col-mailzip
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-mailzip]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: The zip code associated with the mailing address of the school, district, or administrative authority.
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/schools#col-mailzip-missing-values
      '@type': Claim
      statement: 'Missing values (null): Many entities have not provided a mailing address zip code, and unpopulated MailZip cells are filled with Zip data.. Stored: 292 SQL NULL, 0 empty strings.'
      about: tables/schools#col-mailzip
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-mailzip]
      lifecycle: accepted
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: passed
      quote: Many entities have not provided a mailing address zip code. For your convenience we have filled the unpopulated MailZip cells with Zip data.
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-mailstate
    '@type': Column
    name: MailState
    belongsToTable: tables/schools
    sqlType: text
    position: 17
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.MailState
    evidence: [references/database-schema#schools]
    altLabel: mailing state
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 292
      distinctCount: 1
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: CA
      maxValue: CA
      frequentValue:
      - {'@type': ValueCount, storedValue: CA, valueRowCount: 17394}
      frequentValuesComplete: true
    claim:
    - '@id': tables/schools#col-mailstate-description
      '@type': Claim
      statement: The state within the mailing address; if not provided, it is filled with the state.
      about: tables/schools#col-mailstate
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-mailstate]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: The state within the mailing address.
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/schools#col-mailstate-missing-values
      '@type': Claim
      statement: 'Missing values (null): Unpopulated MailState cells are filled with State data.. Stored: 292 SQL NULL, 0 empty strings.'
      about: tables/schools#col-mailstate
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-mailstate]
      lifecycle: accepted
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: passed
      quote: For your convenience we have filled the unpopulated MailState cells with State data.
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-phone
    '@type': Column
    name: Phone
    belongsToTable: tables/schools
    sqlType: text
    position: 18
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.Phone
    evidence: [references/database-schema#schools]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 5969
      distinctCount: 10632
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: (209) 223-1750
      maxValue: (970) 258-0518
      description: 'Stored as text in 1 form (of 11717 non-NULL rows): like `(805) 581-0202` (11717 rows). Min and Max compare these values as text, not by size.'
    claim:
    - '@id': tables/schools#col-phone-description
      '@type': Claim
      statement: The phone number of the school, district, or administrative authority.
      about: tables/schools#col-phone
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#schools, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/schools#col-ext
    '@type': Column
    name: Ext
    belongsToTable: tables/schools
    sqlType: text
    position: 19
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.Ext
    evidence: [references/database-schema#schools]
    altLabel: extension
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 17146
      distinctCount: 379
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: '0'
      maxValue: '9100'
      description: 'Stored as text: number stored as text; in the first 540 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
    claim:
    - '@id': tables/schools#col-ext-description
      '@type': Claim
      statement: The phone number extension of the school, district, or administrative authority.
      about: tables/schools#col-ext
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-ext]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-website
    '@type': Column
    name: Website
    belongsToTable: tables/schools
    sqlType: text
    position: 20
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.Website
    evidence: [references/database-schema#schools]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 10722
      distinctCount: 4082
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: acornstooakscharter.org
      maxValue: www.yumingschool.org
      frequentValue:
      - {'@type': ValueCount, storedValue: www.fusd.net, valueRowCount: 49}
      - {'@type': ValueCount, storedValue: www.pusd.org, valueRowCount: 46}
      - {'@type': ValueCount, storedValue: www.vusd.org, valueRowCount: 42}
      frequentValuesComplete: false
    claim:
    - '@id': tables/schools#col-website-description
      '@type': Claim
      statement: The website address of the school, district, or administrative authority.
      about: tables/schools#col-website
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-website]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-opendate
    '@type': Column
    name: OpenDate
    belongsToTable: tables/schools
    sqlType: date
    position: 21
    required: false
    declaredNotNull: false
    datatype: xsd:date
    label: schools.OpenDate
    evidence: [references/database-schema#schools]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 1369
      distinctCount: 1406
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: '1850-07-01'
      maxValue: '2017-09-22'
      frequentValue:
      - {'@type': ValueCount, storedValue: '1980-07-01', valueRowCount: 10679}
      - {'@type': ValueCount, storedValue: '2005-09-06', valueRowCount: 55}
      - {'@type': ValueCount, storedValue: '2004-09-07', valueRowCount: 46}
      - {'@type': ValueCount, storedValue: '2003-09-02', valueRowCount: 43}
      - {'@type': ValueCount, storedValue: '2004-08-30', valueRowCount: 43}
      - {'@type': ValueCount, storedValue: '2006-09-05', valueRowCount: 43}
      - {'@type': ValueCount, storedValue: '2000-09-05', valueRowCount: 42}
      - {'@type': ValueCount, storedValue: '2007-08-20', valueRowCount: 42}
      - {'@type': ValueCount, storedValue: '2001-09-04', valueRowCount: 41}
      - {'@type': ValueCount, storedValue: '1993-09-01', valueRowCount: 40}
      frequentValuesComplete: false
    claim:
    - '@id': tables/schools#col-opendate-description
      '@type': Claim
      statement: The date the school opened.
      about: tables/schools#col-opendate
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-opendate]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-closeddate
    '@type': Column
    name: ClosedDate
    belongsToTable: tables/schools
    sqlType: date
    position: 22
    required: false
    declaredNotNull: false
    datatype: xsd:date
    label: schools.ClosedDate
    evidence: [references/database-schema#schools]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 11992
      distinctCount: 899
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: '1980-07-01'
      maxValue: '2016-09-01'
      frequentValue:
      - {'@type': ValueCount, storedValue: '1989-06-30', valueRowCount: 2009}
      - {'@type': ValueCount, storedValue: '1987-06-22', valueRowCount: 128}
      - {'@type': ValueCount, storedValue: '1986-11-04', valueRowCount: 117}
      - {'@type': ValueCount, storedValue: '2015-06-30', valueRowCount: 104}
      - {'@type': ValueCount, storedValue: '2016-06-30', valueRowCount: 104}
      - {'@type': ValueCount, storedValue: '2013-06-30', valueRowCount: 103}
      - {'@type': ValueCount, storedValue: '2010-06-30', valueRowCount: 94}
      - {'@type': ValueCount, storedValue: '1998-06-30', valueRowCount: 73}
      - {'@type': ValueCount, storedValue: '2011-06-30', valueRowCount: 70}
      - {'@type': ValueCount, storedValue: '1987-11-23', valueRowCount: 66}
      frequentValuesComplete: false
    claim:
    - '@id': tables/schools#col-closeddate-description
      '@type': Claim
      statement: The date the school closed.
      about: tables/schools#col-closeddate
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-closeddate]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-charter
    '@type': Column
    name: Charter
    belongsToTable: tables/schools
    sqlType: int
    position: 23
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: schools.Charter
    evidence: [references/database-schema#schools]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 1369
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 0
      maxValue: 1
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 14588}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 1729}
      frequentValuesComplete: true
    claim:
    - '@id': tables/schools#col-charter-description
      '@type': Claim
      statement: This field identifies a charter school.
      about: tables/schools#col-charter
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-charter]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-charternum
    '@type': Column
    name: CharterNum
    belongsToTable: tables/schools
    sqlType: text
    position: 24
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.CharterNum
    evidence: [references/database-schema#schools]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 15885
      distinctCount: 1763
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: '0000'
      maxValue: '1838'
      description: 'Stored as text in 2 forms (of 1801 non-NULL rows): like `0756` (1781 rows), like `00D2` (20 rows). Min and Max compare these values as text, not by size.'
    claim:
    - '@id': tables/schools#col-charternum-description
      '@type': Claim
      statement: The charter school number,
      about: tables/schools#col-charternum
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-charternum]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/schools#col-charternum-format
      '@type': Claim
      statement: 'Format: 4-digit number'
      about: tables/schools#col-charternum
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-charternum]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: 4-digit number assigned to a charter school.
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-fundingtype
    '@type': Column
    name: FundingType
    belongsToTable: tables/schools
    sqlType: text
    position: 25
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.FundingType
    evidence: [references/database-schema#schools]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 16044
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: Directly funded
      maxValue: Not in CS funding model
      frequentValue:
      - {'@type': ValueCount, storedValue: Directly funded, valueRowCount: 1176}
      - {'@type': ValueCount, storedValue: Locally funded, valueRowCount: 460}
      - {'@type': ValueCount, storedValue: Not in CS funding model, valueRowCount: 6}
      frequentValuesComplete: true
    claim:
    - '@id': tables/schools#col-fundingtype-description
      '@type': Claim
      statement: Indicates the charter school funding type
      about: tables/schools#col-fundingtype
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-fundingtype]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-doc
    '@type': Column
    name: DOC
    belongsToTable: tables/schools
    sqlType: text
    position: 26
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: schools.DOC
    evidence: [references/database-schema#schools]
    altLabel: District Ownership Code
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 0
      distinctCount: 12
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: '00'
      maxValue: '99'
      description: 'Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
      frequentValue:
      - {'@type': ValueCount, storedValue: '54', valueRowCount: 10190}
      - {'@type': ValueCount, storedValue: '52', valueRowCount: 4378}
      - {'@type': ValueCount, storedValue: '00', valueRowCount: 1703}
      - {'@type': ValueCount, storedValue: '56', valueRowCount: 1079}
      - {'@type': ValueCount, storedValue: '98', valueRowCount: 156}
      - {'@type': ValueCount, storedValue: '02', valueRowCount: 69}
      - {'@type': ValueCount, storedValue: '34', valueRowCount: 49}
      - {'@type': ValueCount, storedValue: '58', valueRowCount: 33}
      - {'@type': ValueCount, storedValue: '03', valueRowCount: 11}
      - {'@type': ValueCount, storedValue: '99', valueRowCount: 10}
      frequentValuesComplete: false
    claim:
    - '@id': tables/schools#col-doc-description
      '@type': Claim
      statement: A numeric code identifying the category of the administrative authority, such as County Office of Education or Unified School District.
      about: tables/schools#col-doc
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-doc]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: The District Ownership Code (DOC) is the numeric code used to identify the category of the Administrative Authority.
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-doctype
    '@type': Column
    name: DOCType
    belongsToTable: tables/schools
    sqlType: text
    position: 27
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: schools.DOCType
    evidence: [references/database-schema#schools]
    altLabel: The District Ownership Code Type
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 0
      distinctCount: 12
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: Administration Only
      maxValue: Unified School District
      frequentValue:
      - {'@type': ValueCount, storedValue: Unified School District, valueRowCount: 10190}
      - {'@type': ValueCount, storedValue: Elementary School District, valueRowCount: 4378}
      - {'@type': ValueCount, storedValue: County Office of Education (COE), valueRowCount: 1703}
      - {'@type': ValueCount, storedValue: High School District, valueRowCount: 1079}
      - {'@type': ValueCount, storedValue: Regional Occupation Center/Program (ROC/P), valueRowCount: 156}
      - {'@type': ValueCount, storedValue: State Board of Education, valueRowCount: 69}
      - {'@type': ValueCount, storedValue: Non-School Locations, valueRowCount: 49}
      - {'@type': ValueCount, storedValue: Community College District, valueRowCount: 33}
      - {'@type': ValueCount, storedValue: Statewide Benefit Charter, valueRowCount: 11}
      - {'@type': ValueCount, storedValue: Administration Only, valueRowCount: 10}
      frequentValuesComplete: false
    claim:
    - '@id': tables/schools#col-doctype-description
      '@type': Claim
      statement: The District Ownership Code Type is the text description of the DOC category.
      about: tables/schools#col-doctype
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-doctype]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-soc
    '@type': Column
    name: SOC
    belongsToTable: tables/schools
    sqlType: text
    position: 28
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.SOC
    evidence: [references/database-schema#schools]
    altLabel: School Ownership Code
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 1369
      distinctCount: 20
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: '08'
      maxValue: '98'
      description: 'Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
      frequentValue:
      - {'@type': ValueCount, storedValue: '60', valueRowCount: 7591}
      - {'@type': ValueCount, storedValue: '66', valueRowCount: 1776}
      - {'@type': ValueCount, storedValue: '62', valueRowCount: 1652}
      - {'@type': ValueCount, storedValue: '68', valueRowCount: 754}
      - {'@type': ValueCount, storedValue: '09', valueRowCount: 750}
      - {'@type': ValueCount, storedValue: '69', valueRowCount: 615}
      - {'@type': ValueCount, storedValue: '70', valueRowCount: 551}
      - {'@type': ValueCount, storedValue: '10', valueRowCount: 500}
      - {'@type': ValueCount, storedValue: '63', valueRowCount: 500}
      - {'@type': ValueCount, storedValue: '65', valueRowCount: 438}
      frequentValuesComplete: false
    claim:
    - '@id': tables/schools#col-soc-description
      '@type': Claim
      statement: The School Ownership Code is a numeric code used to identify the type of school.
      about: tables/schools#col-soc
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-soc]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-soctype
    '@type': Column
    name: SOCType
    belongsToTable: tables/schools
    sqlType: text
    position: 29
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.SOCType
    evidence: [references/database-schema#schools]
    altLabel: School Ownership Code Type
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 1369
      distinctCount: 20
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: Adult Education Centers
      maxValue: Youth Authority Facilities
      frequentValue:
      - {'@type': ValueCount, storedValue: Elementary Schools (Public), valueRowCount: 7591}
      - {'@type': ValueCount, storedValue: High Schools (Public), valueRowCount: 1776}
      - {'@type': ValueCount, storedValue: Intermediate/Middle Schools (Public), valueRowCount: 1652}
      - {'@type': ValueCount, storedValue: Continuation High Schools, valueRowCount: 754}
      - {'@type': ValueCount, storedValue: Special Education Schools (Public), valueRowCount: 750}
      - {'@type': ValueCount, storedValue: District Community Day Schools, valueRowCount: 615}
      - {'@type': ValueCount, storedValue: Adult Education Centers, valueRowCount: 551}
      - {'@type': ValueCount, storedValue: Alternative Schools of Choice, valueRowCount: 500}
      - {'@type': ValueCount, storedValue: County Community, valueRowCount: 500}
      - {'@type': ValueCount, storedValue: K-12 Schools (Public), valueRowCount: 438}
      frequentValuesComplete: false
    claim:
    - '@id': tables/schools#col-soctype-description
      '@type': Claim
      statement: The School Ownership Code Type is the text description of the type of school.
      about: tables/schools#col-soctype
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-soctype]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-edopscode
    '@type': Column
    name: EdOpsCode
    belongsToTable: tables/schools
    sqlType: text
    position: 30
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.EdOpsCode
    evidence: [references/database-schema#schools]
    altLabel: Education Option Code
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 5711
      distinctCount: 13
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: ALTSOC
      maxValue: YTH
      frequentValue:
      - {'@type': ValueCount, storedValue: TRAD, valueRowCount: 10103}
      - {'@type': ValueCount, storedValue: CON, valueRowCount: 539}
      - {'@type': ValueCount, storedValue: COMMDAY, valueRowCount: 486}
      - {'@type': ValueCount, storedValue: ALTSOC, valueRowCount: 320}
      - {'@type': ValueCount, storedValue: SPEC, valueRowCount: 228}
      - {'@type': ValueCount, storedValue: COMM, valueRowCount: 133}
      - {'@type': ValueCount, storedValue: JUV, valueRowCount: 94}
      - {'@type': ValueCount, storedValue: OPP, valueRowCount: 47}
      - {'@type': ValueCount, storedValue: ROP, valueRowCount: 6}
      - {'@type': ValueCount, storedValue: YTH, valueRowCount: 6}
      frequentValuesComplete: false
    claim:
    - '@id': tables/schools#col-edopscode-description
      '@type': Claim
      statement: The Education Option Code is a short text description of the type of education offered.
      about: tables/schools#col-edopscode
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-edopscode]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-edopsname
    '@type': Column
    name: EdOpsName
    belongsToTable: tables/schools
    sqlType: text
    position: 31
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.EdOpsName
    evidence: [references/database-schema#schools]
    altLabel: Educational Option Name
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 5711
      distinctCount: 13
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: Alternative School of Choice
      maxValue: Youth Authority School
      frequentValue:
      - {'@type': ValueCount, storedValue: Traditional, valueRowCount: 10103}
      - {'@type': ValueCount, storedValue: Continuation School, valueRowCount: 539}
      - {'@type': ValueCount, storedValue: Community Day School, valueRowCount: 486}
      - {'@type': ValueCount, storedValue: Alternative School of Choice, valueRowCount: 320}
      - {'@type': ValueCount, storedValue: Special Education School, valueRowCount: 228}
      - {'@type': ValueCount, storedValue: County Community School, valueRowCount: 133}
      - {'@type': ValueCount, storedValue: Juvenile Court School, valueRowCount: 94}
      - {'@type': ValueCount, storedValue: Opportunity School, valueRowCount: 47}
      - {'@type': ValueCount, storedValue: ROP, valueRowCount: 6}
      - {'@type': ValueCount, storedValue: Youth Authority School, valueRowCount: 6}
      frequentValuesComplete: false
    claim:
    - '@id': tables/schools#col-edopsname-description
      '@type': Claim
      statement: The long text description of the type of education being offered, corresponding to the EdOpsCode.
      about: tables/schools#col-edopsname
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-edopsname]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: The Educational Option Name is the long text description of the type of education being offered.
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-eilcode
    '@type': Column
    name: EILCode
    belongsToTable: tables/schools
    sqlType: text
    position: 32
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.EILCode
    evidence: [references/database-schema#schools]
    altLabel: Educational Instruction Level Code
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 1369
      distinctCount: 7
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: A
      maxValue: UG
      frequentValue:
      - {'@type': ValueCount, storedValue: ELEM, valueRowCount: 7298}
      - {'@type': ValueCount, storedValue: HS, valueRowCount: 3367}
      - {'@type': ValueCount, storedValue: UG, valueRowCount: 2525}
      - {'@type': ValueCount, storedValue: INTMIDJR, valueRowCount: 1845}
      - {'@type': ValueCount, storedValue: ELEMHIGH, valueRowCount: 774}
      - {'@type': ValueCount, storedValue: A, valueRowCount: 352}
      - {'@type': ValueCount, storedValue: PS, valueRowCount: 156}
      frequentValuesComplete: true
    claim:
    - '@id': tables/schools#col-eilcode-description
      '@type': Claim
      statement: The Educational Instruction Level Code is a short text description of the institution's type relative to the grade range served.
      about: tables/schools#col-eilcode
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-eilcode]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-eilname
    '@type': Column
    name: EILName
    belongsToTable: tables/schools
    sqlType: text
    position: 33
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.EILName
    evidence: [references/database-schema#schools]
    altLabel: Educational Instruction Level Name
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 1369
      distinctCount: 7
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: Adult
      maxValue: Ungraded
      frequentValue:
      - {'@type': ValueCount, storedValue: Elementary, valueRowCount: 7298}
      - {'@type': ValueCount, storedValue: High School, valueRowCount: 3367}
      - {'@type': ValueCount, storedValue: Ungraded, valueRowCount: 2525}
      - {'@type': ValueCount, storedValue: Intermediate/Middle/Junior High, valueRowCount: 1845}
      - {'@type': ValueCount, storedValue: Elementary-High Combination, valueRowCount: 774}
      - {'@type': ValueCount, storedValue: Adult, valueRowCount: 352}
      - {'@type': ValueCount, storedValue: Preschool, valueRowCount: 156}
      frequentValuesComplete: true
    claim:
    - '@id': tables/schools#col-eilname-description
      '@type': Claim
      statement: The Educational Instruction Level Name is the long text description of the institution’s type relative to the grade range served.
      about: tables/schools#col-eilname
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-eilname]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-gsoffered
    '@type': Column
    name: GSoffered
    belongsToTable: tables/schools
    sqlType: text
    position: 34
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.GSoffered
    evidence: [references/database-schema#schools]
    altLabel: grade span offered
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 3882
      distinctCount: 94
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: '1'
      maxValue: P-Post Secondary
      frequentValue:
      - {'@type': ValueCount, storedValue: K-5, valueRowCount: 2724}
      - {'@type': ValueCount, storedValue: 9-12, valueRowCount: 2368}
      - {'@type': ValueCount, storedValue: K-6, valueRowCount: 2362}
      - {'@type': ValueCount, storedValue: K-8, valueRowCount: 1292}
      - {'@type': ValueCount, storedValue: 6-8, valueRowCount: 1123}
      - {'@type': ValueCount, storedValue: K-12, valueRowCount: 674}
      - {'@type': ValueCount, storedValue: 7-12, valueRowCount: 570}
      - {'@type': ValueCount, storedValue: 7-8, valueRowCount: 432}
      - {'@type': ValueCount, storedValue: Adult, valueRowCount: 380}
      - {'@type': ValueCount, storedValue: P, valueRowCount: 189}
      frequentValuesComplete: false
    claim:
    - '@id': tables/schools#col-gsoffered-description
      '@type': Claim
      statement: The grade span offered is the lowest grade and the highest grade offered or supported by the school, district, or administrative authority. This field might differ from the grade span served as reported in the most recent certified California Longitudinal Pupil Achievement (CALPADS) Fall 1 data collection.
      about: tables/schools#col-gsoffered
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-gsoffered]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-gsserved
    '@type': Column
    name: GSserved
    belongsToTable: tables/schools
    sqlType: text
    position: 35
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.GSserved
    evidence: [references/database-schema#schools]
    altLabel: grade span served.
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 5743
      distinctCount: 81
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: '1'
      maxValue: K-9
      frequentValue:
      - {'@type': ValueCount, storedValue: K-5, valueRowCount: 2688}
      - {'@type': ValueCount, storedValue: K-6, valueRowCount: 2221}
      - {'@type': ValueCount, storedValue: 9-12, valueRowCount: 1672}
      - {'@type': ValueCount, storedValue: K-8, valueRowCount: 1024}
      - {'@type': ValueCount, storedValue: 6-8, valueRowCount: 1019}
      - {'@type': ValueCount, storedValue: 7-8, valueRowCount: 433}
      - {'@type': ValueCount, storedValue: 10-12, valueRowCount: 335}
      - {'@type': ValueCount, storedValue: K-12, valueRowCount: 330}
      - {'@type': ValueCount, storedValue: 7-12, valueRowCount: 246}
      - {'@type': ValueCount, storedValue: 11-12, valueRowCount: 156}
      frequentValuesComplete: false
    claim:
    - '@id': tables/schools#col-gsserved-description
      '@type': Claim
      statement: It is the lowest grade and the highest grade of student enrollment as reported in the most recent certified CALPADS Fall 1 data collection. Only K–12 enrollment is reported through CALPADS. This field may differ from the grade span offered.
      about: tables/schools#col-gsserved
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-gsserved]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-virtual
    '@type': Column
    name: Virtual
    belongsToTable: tables/schools
    sqlType: text
    position: 36
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.Virtual
    evidence: [references/database-schema#schools]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 6868
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: F
      maxValue: P
      frequentValue:
      - {'@type': ValueCount, storedValue: N, valueRowCount: 9703}
      - {'@type': ValueCount, storedValue: P, valueRowCount: 1046}
      - {'@type': ValueCount, storedValue: F, valueRowCount: 69}
      frequentValuesComplete: true
    claim:
    - '@id': tables/schools#col-virtual-description
      '@type': Claim
      statement: This field identifies the type of virtual instruction offered by the school. Virtual instruction is instruction in which students and teachers are separated by time and/or location, and interaction occurs via computers and/or telecommunications technologies.
      about: tables/schools#col-virtual
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-virtual]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-magnet
    '@type': Column
    name: Magnet
    belongsToTable: tables/schools
    sqlType: int
    position: 37
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: schools.Magnet
    evidence: [references/database-schema#schools]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 7076
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 0
      maxValue: 1
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 10091}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 519}
      frequentValuesComplete: true
    claim:
    - '@id': tables/schools#col-magnet-description
      '@type': Claim
      statement: This field identifies whether a school is a magnet school and/or provides a magnet program.
      about: tables/schools#col-magnet
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-magnet]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-latitude
    '@type': Column
    name: Latitude
    belongsToTable: tables/schools
    sqlType: double
    position: 38
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: schools.Latitude
    evidence: [references/database-schema#schools]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 4823
      distinctCount: 11436
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: {'@value': '32.547737', '@type': 'xsd:decimal'}
      maxValue: {'@value': '44.219305', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/schools#col-latitude-description
      '@type': Claim
      statement: The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the equator measured north to south.
      about: tables/schools#col-latitude
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-latitude]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/schools#col-latitude-unit
      '@type': Claim
      statement: 'Unit: degrees'
      about: tables/schools#col-latitude
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-latitude]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: expressed in degrees
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/schools#col-latitude-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Latitude is a geographic coordinate in degrees; summing coordinates across schools has no meaningful interpretation.'
      about: tables/schools#col-latitude
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#schools, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/schools#col-longitude
    '@type': Column
    name: Longitude
    belongsToTable: tables/schools
    sqlType: double
    position: 39
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: schools.Longitude
    evidence: [references/database-schema#schools]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 4823
      distinctCount: 11278
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: {'@value': '-124.28481', '@type': 'xsd:decimal'}
      maxValue: {'@value': '-83.781133', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/schools#col-longitude-description
      '@type': Claim
      statement: The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the prime meridian (Greenwich, England) measured from west to east.
      about: tables/schools#col-longitude
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-longitude]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/schools#col-longitude-unit
      '@type': Claim
      statement: 'Unit: degrees'
      about: tables/schools#col-longitude
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-longitude]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: expressed in degrees
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/schools#col-longitude-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Longitude is a geographic coordinate in degrees; summing coordinates across schools has no meaningful interpretation.'
      about: tables/schools#col-longitude
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#schools, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/schools#col-admfname1
    '@type': Column
    name: AdmFName1
    belongsToTable: tables/schools
    sqlType: text
    position: 40
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.AdmFName1
    evidence: [references/database-schema#schools]
    altLabel: administrator's first name
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 5986
      distinctCount: 2327
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: Aaron
      maxValue: Ziggy
      frequentValue:
      - {'@type': ValueCount, storedValue: David, valueRowCount: 158}
      - {'@type': ValueCount, storedValue: Michael, valueRowCount: 149}
      - {'@type': ValueCount, storedValue: John, valueRowCount: 137}
      frequentValuesComplete: false
      foldedDistinctCount: 2319
      collationDistinctCount: 2318
      comparisonCollation: utf8mb4_0900_ai_ci
    claim:
    - '@id': tables/schools#col-admfname1-description
      '@type': Claim
      statement: The first name of the superintendent or principal of the school or district.
      about: tables/schools#col-admfname1
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-admfname1]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: The superintendent’s or principal’s first name.
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-admlname1
    '@type': Column
    name: AdmLName1
    belongsToTable: tables/schools
    sqlType: text
    position: 41
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.AdmLName1
    evidence: [references/database-schema#schools]
    altLabel: administrator's last name
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 5986
      distinctCount: 6394
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: Aaberg
      maxValue: kuykendall
      frequentValue:
      - {'@type': ValueCount, storedValue: Johnson, valueRowCount: 68}
      - {'@type': ValueCount, storedValue: Smith, valueRowCount: 66}
      - {'@type': ValueCount, storedValue: Garcia, valueRowCount: 62}
      frequentValuesComplete: false
      foldedDistinctCount: 6390
      collationDistinctCount: 6382
      comparisonCollation: utf8mb4_0900_ai_ci
    claim:
    - '@id': tables/schools#col-admlname1-description
      '@type': Claim
      statement: The last name of the superintendent or principal of the school or district.
      about: tables/schools#col-admlname1
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-admlname1]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: The superintendent’s or principal’s last name.
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-admemail1
    '@type': Column
    name: AdmEmail1
    belongsToTable: tables/schools
    sqlType: text
    position: 42
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.AdmEmail1
    evidence: [references/database-schema#schools]
    altLabel: administrator's email address
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 6012
      distinctCount: 10492
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: Albritton.j@monet.k12.ca.us
      maxValue: zthurman@maxwell.k12.ca.us
      frequentValue:
      - {'@type': ValueCount, storedValue: delphine.sherman@aspirepublicschools.org, valueRowCount: 25}
      - {'@type': ValueCount, storedValue: jcrawford@campbellusd.org, valueRowCount: 11}
      - {'@type': ValueCount, storedValue: snicol@yosemiteusd.org, valueRowCount: 8}
      frequentValuesComplete: false
      foldedDistinctCount: 10491
      collationDistinctCount: 10491
      comparisonCollation: utf8mb4_0900_ai_ci
    claim:
    - '@id': tables/schools#col-admemail1-description
      '@type': Claim
      statement: The email address of the superintendent or principal of the school or district.
      about: tables/schools#col-admemail1
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-admemail1]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: The superintendent’s or principal’s email address.
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-admfname2
    '@type': Column
    name: AdmFName2
    belongsToTable: tables/schools
    sqlType: text
    position: 43
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.AdmFName2
    evidence: [references/database-schema#schools]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 17255
      distinctCount: 285
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: Adam
      maxValue: Zuzy
      frequentValue:
      - {'@type': ValueCount, storedValue: Steve, valueRowCount: 12}
      - {'@type': ValueCount, storedValue: Delphine, valueRowCount: 9}
      - {'@type': ValueCount, storedValue: Michael, valueRowCount: 7}
      frequentValuesComplete: false
    claim:
    - '@id': tables/schools#col-admfname2-description
      '@type': Claim
      statement: The first name of a second administrator, with the same meaning as AdmFName1.
      about: tables/schools#col-admfname2
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-admfname2]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: SAME as 1
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-admlname2
    '@type': Column
    name: AdmLName2
    belongsToTable: tables/schools
    sqlType: text
    position: 44
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.AdmLName2
    evidence: [references/database-schema#schools]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 17255
      distinctCount: 363
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: Adams
      maxValue: Zamora-Day
    claim:
    - '@id': tables/schools#col-admlname2-description
      '@type': Claim
      statement: The last name of a second administrator, with the same meaning as AdmLName1.
      about: tables/schools#col-admlname2
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#schools, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/schools#col-admemail2
    '@type': Column
    name: AdmEmail2
    belongsToTable: tables/schools
    sqlType: text
    position: 45
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.AdmEmail2
    evidence: [references/database-schema#schools]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 17262
      distinctCount: 382
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: Pccshigh@mcn.org
      maxValue: wwilliams@aoaschools.org
    claim:
    - '@id': tables/schools#col-admemail2-description
      '@type': Claim
      statement: The email address of a second administrator, with the same meaning as AdmEmail1.
      about: tables/schools#col-admemail2
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#schools, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/schools#col-admfname3
    '@type': Column
    name: AdmFName3
    belongsToTable: tables/schools
    sqlType: text
    position: 46
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.AdmFName3
    evidence: [references/database-schema#schools]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 17644
      distinctCount: 40
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: Alex
      maxValue: Vickie
    claim:
    - '@id': tables/schools#col-admfname3-description
      '@type': Claim
      statement: The first name of a third administrator, but the documentation provides no useful description.
      about: tables/schools#col-admfname3
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-admfname3]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: not useful
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-admlname3
    '@type': Column
    name: AdmLName3
    belongsToTable: tables/schools
    sqlType: text
    position: 47
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.AdmLName3
    evidence: [references/database-schema#schools]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 17644
      distinctCount: 42
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: Andreasen
      maxValue: Zerpoli
    claim:
    - '@id': tables/schools#col-admlname3-description
      '@type': Claim
      statement: The last name of a third administrator, but the documentation provides no useful description.
      about: tables/schools#col-admlname3
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-admlname3]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: not useful
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-admemail3
    '@type': Column
    name: AdmEmail3
    belongsToTable: tables/schools
    sqlType: text
    position: 48
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: schools.AdmEmail3
    evidence: [references/database-schema#schools]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 17644
      distinctCount: 42
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: amos.nugent@gcccharters.org
      maxValue: vickiechang@acoe.org
    claim:
    - '@id': tables/schools#col-admemail3-description
      '@type': Claim
      statement: The email address of a third administrator, but the documentation provides no useful description.
      about: tables/schools#col-admemail3
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-admemail3]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: not useful
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/schools#col-lastupdate
    '@type': Column
    name: LastUpdate
    belongsToTable: tables/schools
    sqlType: date
    position: 49
    required: true
    declaredNotNull: true
    datatype: xsd:date
    label: schools.LastUpdate
    evidence: [references/database-schema#schools]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 17686
      nullCount: 0
      distinctCount: 757
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: '1999-06-24'
      maxValue: '2016-10-12'
      frequentValue:
      - {'@type': ValueCount, storedValue: '2015-06-18', valueRowCount: 4455}
      - {'@type': ValueCount, storedValue: '1999-06-24', valueRowCount: 3201}
      - {'@type': ValueCount, storedValue: '2013-07-02', valueRowCount: 555}
      - {'@type': ValueCount, storedValue: '2009-01-30', valueRowCount: 504}
      - {'@type': ValueCount, storedValue: '2016-03-03', valueRowCount: 387}
      - {'@type': ValueCount, storedValue: '2015-06-23', valueRowCount: 355}
      - {'@type': ValueCount, storedValue: '2009-10-02', valueRowCount: 248}
      - {'@type': ValueCount, storedValue: '2016-07-19', valueRowCount: 199}
      - {'@type': ValueCount, storedValue: '2016-08-23', valueRowCount: 197}
      - {'@type': ValueCount, storedValue: '2016-07-01', valueRowCount: 162}
      frequentValuesComplete: false
    claim:
    - '@id': tables/schools#col-lastupdate-description
      '@type': Claim
      statement: The date when the record was last updated.
      about: tables/schools#col-lastupdate
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#schools-lastupdate]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: when is this record updated last time
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [CDSCode]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 17686
claim:
- '@id': tables/schools#row-meaning
  '@type': Claim
  statement: Each row represents a school, school district, or administrative authority in California, identified by a unique CDSCode.
  about: tables/schools
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#schools, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/schools#table-description
  '@type': Claim
  statement: This table contains information about California schools, districts, and administrative authorities, including their identification, location, contact details, operational status, and administrative personnel. It also includes classification codes for ownership, education options, and grade levels.
  about: tables/schools
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#schools, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/schools#gap-8
  '@type': KnowledgeGap
  label: Meaning of State and MailState values
  description: What do the values in schools.State and schools.MailState represent? Are they state abbreviations, and what does the documentation's statement about filling MailState with State data imply?
  scope: scopes/snapshot-v1
  about: [tables/schools#col-state, tables/schools#col-mailstate]
- '@id': tables/schools#gap-9
  '@type': KnowledgeGap
  label: Meaning of EdOpsName values
  description: What do the values in schools.EdOpsName (e.g., 'Traditional', 'Continuation School') represent? Are they educational option categories?
  scope: scopes/snapshot-v1
  about: [tables/schools#col-edopsname]
- '@id': tables/schools#gap-10
  '@type': KnowledgeGap
  label: Meaning of AdmEmail2 and AdmLName2
  description: What do the values in schools.AdmEmail2 and schools.AdmLName2 represent? Are they the second administrator's email and last name?
  scope: scopes/snapshot-v1
  about: [tables/schools#col-admemail2, tables/schools#col-admlname2]
- '@id': tables/schools#gap-11
  '@type': KnowledgeGap
  label: Which date is the business date in schools
  description: Which of schools.OpenDate, schools.ClosedDate, and schools.LastUpdate is the relevant date for determining a school's operational status or for time-based queries?
  scope: scopes/snapshot-v1
  about: [tables/schools#col-opendate, tables/schools#col-closeddate, tables/schools#col-lastupdate]
---

# Table `schools`

- **row meaning** (candidate, hypothesized, model-proposal): Each row represents a school, school district, or administrative authority in California, identified by a unique CDSCode.
- **table description** (candidate, hypothesized, model-proposal): This table contains information about California schools, districts, and administrative authorities, including their identification, location, contact details, operational status, and administrative personnel. It also includes classification codes for ownership, education options, and grade levels.

Each row is one [school](../concepts/school.md) (candidate): A school, school district, or administrative authority in California, identified by a unique CDSCode, that is referenced by FRPM and SAT score records. Named by `School`.

Rows: 17686.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `CDSCode` | varchar(256) | PK | 0 | 17686 | 01100170000000 (as text) | 58727695838305 (as text) |  | A unique identifier for each school, district, or administrative authority record. (candidate, hypothesized, model-proposal) |
| `NCESDist` | text |  | 1030 | 1193 | 0600001 (as text) | 0691137 (as text) |  | This field represents the 7-digit National Center for Educational Statistics (NCES) school district identification number. The first 2 digits identify the state and the last 5 digits identify the school district. Combined, they make a unique 7-digit ID for each school district. (accepted, documented, verbatim) |
| `NCESSchool` | text |  | 5040 | 12321 | 00001 (as text) | 14003 (as text) |  | This field represents the 5-digit NCES school identification number. The NCESSchool combined with the NCESDist form a unique 12-digit ID for each school. (accepted, documented, verbatim) |
| `StatusType` | text |  | 0 | 4 | Active | Pending | all 4 values: `Active` (11708), `Closed` (4518), `Merged` (1448), `Pending` (12) | This field identifies the status of the district. (accepted, documented, verbatim) <br> documented codes: `Active` = The district is in operation and providing instructional services.; `Closed` = The district is not in operation and no longer providing instructional services.; `Merged` = The district has combined with another district or districts.; `Pending` = The district has not opened for operation and instructional services yet, but plans to open within the next 9–12 months. ([codes with quotes](../values/schools-col-statustype.md)) |
| `County` | text |  | 0 | 58 | Alameda | Yuba | 10 most frequent of 58 values, 59% of the non-NULL rows: `Los Angeles` (3636), `San Diego` (1139), `Orange` (886), `San Bernardino` (861), `Santa Clara` (780), `Alameda` (761), `Riverside` (743), `Sacramento` (622), `Fresno` (620), `Contra Costa` (465) | County name (accepted, documented, verbatim) <br> names concept [county name](../concepts/county-name.md): county name of the school, district, or administrative authority (candidate) |
| `District` | text |  | 0 | 1411 | ABC Unified | Yucaipa-Calimesa Joint Unified | 3 most frequent of 1411 values, 11% of the non-NULL rows: `Los Angeles Unified` (1342), `San Diego Unified` (326), `Los Angeles County Special Ed` (297) | The name of the school district to which the school or administrative authority belongs. (candidate, hypothesized, model-proposal) <br> names concept [district name](../concepts/district-name.md): name of the school district to which the school or administrative authority belongs (candidate) |
| `School` | text |  | 1369 | 13875 | '3R' Middle | one.Charter | 3 most frequent of 13875 values, under 1% of the non-NULL rows: `Lincoln Elementary` (48), `Washington Elementary` (48), `Jefferson Elementary` (33) | The name of the school, if the record represents a school; may be null for district or administrative authority records. (candidate, hypothesized, model-proposal) <br> names concept [school](../concepts/school.md): name of the school, if the record represents a school (candidate) <br> names concept [school name](../concepts/school-name.md): name of the school, if the record represents a school (candidate) |
| `Street` | text |  | 294 | 13593 | 1 Carnes Road | Zenia Lake Mountain Road & Burgess Ranch… | 3 most frequent of 13593 values, under 1% of the non-NULL rows: `1398 Sperber Road` (12), `3939 13th Street` (9), `6767 Green Valley Road` (9) | The unabbreviated street address of the physical location of the school, district, or administrative authority. (candidate, hypothesized, model-proposal) |
| `StreetAbr` | text |  | 294 | 13633 | 1 Carnes Rd. | Zenia Lake Mountain Rd. & Burgess Ranch… | 3 most frequent of 13633 values, under 1% of the non-NULL rows: `1398 Sperber Rd.` (12), `3939 13th St.` (9), `6767 Green Valley Rd.` (9) | The abbreviated street address of the school, district, or administrative authority’s physical location. (accepted, documented, verbatim) <br> missing-values: Missing values (null): Some records (primarily records of closed or retired schools) may not have data in this field.. Stored: 294 SQL NULL, 0 empty strings. (accepted, documented, model-extraction, data check passed) Quote: “Some records (primarily records of closed or retired schools) may not have data in this field.” |
| `City` | text |  | 293 | 1165 | Acampo | Zenia | 3 most frequent of 1165 values, 9% of the non-NULL rows: `Los Angeles` (837), `San Diego` (427), `San Jose` (407) | The city of the physical location of the school, district, or administrative authority. (candidate, hypothesized, model-proposal) |
| `Zip` | text |  | 293 | 11184 | 82025-1703 (as text) | 97635-0084 (as text) | 3 most frequent of 11184 values, under 1% of the non-NULL rows: `91723` (26), `94558` (25), `95959` (25) | The ZIP code of the physical location of the school, district, or administrative authority. (candidate, hypothesized, model-proposal) |
| `State` | text |  | 293 | 1 | CA | CA | the only value: `CA` (17393) | The state of the physical location, which is always 'CA' for California. (candidate, hypothesized, model-proposal) |
| `MailStreet` | text |  | 292 | 12395 | (Never Opened Per Cbeds Dir.) | c/o Arvin High PO Box 518 | 3 most frequent of 12395 values, under 1% of the non-NULL rows: `1234 Arcadia Avenue` (36), `5130 Riverside Drive` (35), `2985 Bear Street, Building A` (33) | The unabbreviated mailing address of the school, district, or administrative authority; if not provided, it is filled with the street address. (candidate, documented, model-extraction, data check not-possible) Quote: “The unabbreviated mailing address of the school, district, or administrative authority.” <br> missing-values: Missing values (null): Some entities (primarily closed or retired schools) may not have data in this field; many active entities have not provided a mailing street address, and unpopulated MailStreet cells are filled with Street data.. Stored: 292 SQL NULL, 0 empty strings. (accepted, documented, model-extraction, data check passed) Quote: “Some entities (primarily closed or retired schools) may not have data in this field; 2) Many active entities have not provided a mailing street address. For your convenience we have filled the unpopulated MailStreet cells with Street data.” |
| `MailStrAbr` | text |  | 292 | 12429 | (Never Opened Per Cbeds Dir.) | c/o Arvin High PO Box 518 | 3 most frequent of 12429 values, under 1% of the non-NULL rows: `1234 Arcadia Ave.` (36), `5130 Riverside Dr.` (35), `2985 Bear St., Bldg. A` (33) | The abbreviated mailing street address of the school, district, or administrative authority; if not provided, it is filled with the abbreviated street address. (candidate, documented, model-extraction, data check not-possible) Quote: “the abbreviated mailing street address of the school, district, or administrative authority.” <br> missing-values: Missing values (null): Many active entities have not provided a mailing street address, and unpopulated MailStrAbr cells are filled with StreetAbr data.. Stored: 292 SQL NULL, 0 empty strings. (accepted, documented, model-extraction, data check passed) Quote: “Many active entities have not provided a mailing street address. For your convenience we have filled the unpopulated MailStrAbr cells with StreetAbr data.” |
| `MailCity` | text |  | 292 | 1132 | Acampo | Yucca Valley | 3 most frequent of 1132 values, 9% of the non-NULL rows: `Los Angeles` (835), `San Diego` (434), `San Jose` (401) | The city associated with the mailing address of the school, district, or administrative authority; if not provided, it is filled with the city. (candidate, documented, model-extraction, data check not-possible) Quote: “The city associated with the mailing address of the school, district, or administrative authority.” <br> missing-values: Missing values (null): Many entities have not provided a mailing address city, and unpopulated MailCity cells are filled with City data.. Stored: 292 SQL NULL, 0 empty strings. (accepted, documented, model-extraction, data check passed) Quote: “Many entities have not provided a mailing address city. For your convenience we have filled the unpopulated MailCity cells with City data.” |
| `MailZip` | text |  | 292 | 10298 | 65546 (as text) | 97635-0084 (as text) | 3 most frequent of 10298 values, under 1% of the non-NULL rows: `94606` (51), `91710-4130` (34), `92626-4300` (32) | The ZIP code associated with the mailing address of the school, district, or administrative authority; if not provided, it is filled with the ZIP code. (candidate, documented, model-extraction, data check not-possible) Quote: “The zip code associated with the mailing address of the school, district, or administrative authority.” <br> missing-values: Missing values (null): Many entities have not provided a mailing address zip code, and unpopulated MailZip cells are filled with Zip data.. Stored: 292 SQL NULL, 0 empty strings. (accepted, documented, model-extraction, data check passed) Quote: “Many entities have not provided a mailing address zip code. For your convenience we have filled the unpopulated MailZip cells with Zip data.” |
| `MailState` | text |  | 292 | 1 | CA | CA | the only value: `CA` (17394) | The state within the mailing address; if not provided, it is filled with the state. (candidate, documented, model-extraction, data check not-possible) Quote: “The state within the mailing address.” <br> missing-values: Missing values (null): Unpopulated MailState cells are filled with State data.. Stored: 292 SQL NULL, 0 empty strings. (accepted, documented, model-extraction, data check passed) Quote: “For your convenience we have filled the unpopulated MailState cells with State data.” |
| `Phone` | text |  | 5969 | 10632 | (209) 223-1750 (as text) | (970) 258-0518 (as text) |  | The phone number of the school, district, or administrative authority. (candidate, hypothesized, model-proposal) |
| `Ext` | text |  | 17146 | 379 | 0 (as text) | 9100 (as text) |  | The phone number extension of the school, district, or administrative authority. (accepted, documented, verbatim) |
| `Website` | text |  | 10722 | 4082 | acornstooakscharter.org | www.yumingschool.org | 3 most frequent of 4082 values, 1% of the non-NULL rows: `www.fusd.net` (49), `www.pusd.org` (46), `www.vusd.org` (42) | The website address of the school, district, or administrative authority. (accepted, documented, verbatim) |
| `OpenDate` | date |  | 1369 | 1406 | 1850-07-01 | 2017-09-22 | 10 most frequent of 1406 values, 67% of the non-NULL rows: `1980-07-01` (10679), `2005-09-06` (55), `2004-09-07` (46), `2003-09-02` (43), `2004-08-30` (43), `2006-09-05` (43), `2000-09-05` (42), `2007-08-20` (42), `2001-09-04` (41), `1993-09-01` (40) | The date the school opened. (accepted, documented, verbatim) |
| `ClosedDate` | date |  | 11992 | 899 | 1980-07-01 | 2016-09-01 | 10 most frequent of 899 values, 50% of the non-NULL rows: `1989-06-30` (2009), `1987-06-22` (128), `1986-11-04` (117), `2015-06-30` (104), `2016-06-30` (104), `2013-06-30` (103), `2010-06-30` (94), `1998-06-30` (73), `2011-06-30` (70), `1987-11-23` (66) | The date the school closed. (accepted, documented, verbatim) |
| `Charter` | int |  | 1369 | 2 | 0 | 1 | all 2 values: `0` (14588), `1` (1729) | This field identifies a charter school. (accepted, documented, verbatim) <br> documented codes: `1` = The school is a charter; `0` = The school is not a charter ([codes with quotes](../values/schools-col-charter.md)) |
| `CharterNum` | text |  | 15885 | 1763 | 0000 (as text) | 1838 (as text) |  | The charter school number, (accepted, documented, verbatim) <br> Format: 4-digit number (candidate, documented, model-extraction, data check not-possible) Quote: “4-digit number assigned to a charter school.” |
| `FundingType` | text |  | 16044 | 3 | Directly funded | Not in CS funding model | all 3 values: `Directly funded` (1176), `Locally funded` (460), `Not in CS funding model` (6) | Indicates the charter school funding type (accepted, documented, verbatim) <br> documented codes: `Not in CS (California School) funding model` (candidate); `Locally funded`; `Directly funded` ([codes with quotes](../values/schools-col-fundingtype.md)) |
| `DOC` | text |  | 0 | 12 | 00 (as text) | 99 (as text) | 10 most frequent of 12 values, 99% of the non-NULL rows: `54` (10190), `52` (4378), `00` (1703), `56` (1079), `98` (156), `02` (69), `34` (49), `58` (33), `03` (11), `99` (10) | A numeric code identifying the category of the administrative authority, such as County Office of Education or Unified School District. (candidate, documented, model-extraction, data check not-possible) Quote: “The District Ownership Code (DOC) is the numeric code used to identify the category of the Administrative Authority.” <br> documented codes: `00` = County Office of Education; `02` = State Board of Education; `03` = Statewide Benefit Charter; `31` = State Special Schools; `34` = Non-school Location*; `52` = Elementary School District; `54` = Unified School District; `56` = High School District; `98` = Regional Occupational Center/Program (ROC/P) ([codes with quotes](../values/schools-col-doc.md)) |
| `DOCType` | text |  | 0 | 12 | Administration Only | Unified School District | 10 most frequent of 12 values, 99% of the non-NULL rows: `Unified School District` (10190), `Elementary School District` (4378), `County Office of Education (COE)` (1703), `High School District` (1079), `Regional Occupation Center/Program (ROC/P)` (156), `State Board of Education` (69), `Non-School Locations` (49), `Community College District` (33), `Statewide Benefit Charter` (11), `Administration Only` (10) | The District Ownership Code Type is the text description of the DOC category. (accepted, documented, verbatim) |
| `SOC` | text |  | 1369 | 20 | 08 (as text) | 98 (as text) | 10 most frequent of 20 values, 92% of the non-NULL rows: `60` (7591), `66` (1776), `62` (1652), `68` (754), `09` (750), `69` (615), `70` (551), `10` (500), `63` (500), `65` (438) | The School Ownership Code is a numeric code used to identify the type of school. (accepted, documented, verbatim) <br> documented codes: `08` = Preschool; `09` = Special Education Schools (Public); `11` = Youth Authority Facilities (CEA); `13` = Opportunity Schools; `14` = Juvenile Court Schools; `15` = Other County or District Programs; `31` = State Special Schools; `60` = Elementary School (Public); `61` = Elementary School in 1 School District (Public); `62` = Intermediate/Middle Schools (Public); `63` = Alternative Schools of Choice; `64` = Junior High Schools (Public); … 7 more ([all 19 codes](../values/schools-col-soc.md)) |
| `SOCType` | text |  | 1369 | 20 | Adult Education Centers | Youth Authority Facilities | 10 most frequent of 20 values, 92% of the non-NULL rows: `Elementary Schools (Public)` (7591), `High Schools (Public)` (1776), `Intermediate/Middle Schools (Public)` (1652), `Continuation High Schools` (754), `Special Education Schools (Public)` (750), `District Community Day Schools` (615), `Adult Education Centers` (551), `Alternative Schools of Choice` (500), `County Community` (500), `K-12 Schools (Public)` (438) | The School Ownership Code Type is the text description of the type of school. (accepted, documented, verbatim) |
| `EdOpsCode` | text |  | 5711 | 13 | ALTSOC | YTH | 10 most frequent of 13 values, 99% of the non-NULL rows: `TRAD` (10103), `CON` (539), `COMMDAY` (486), `ALTSOC` (320), `SPEC` (228), `COMM` (133), `JUV` (94), `OPP` (47), `ROP` (6), `YTH` (6) | The Education Option Code is a short text description of the type of education offered. (accepted, documented, verbatim) <br> documented codes: `ALTSOC` = Alternative School of Choice; `COMM` = County Community School; `COMMDAY` = Community Day School; `CON` = Continuation School; `JUV` = Juvenile Court School; `OPP` = Opportunity School; `YTH` = Youth Authority School; `SSS` = State Special School; `SPEC` = Special Education School; `TRAD` = Traditional; `ROP` = Regional Occupational Program; `HOMHOS` = Home and Hospital; … 1 more ([all 13 codes](../values/schools-col-edopscode.md)) |
| `EdOpsName` | text |  | 5711 | 13 | Alternative School of Choice | Youth Authority School | 10 most frequent of 13 values, 99% of the non-NULL rows: `Traditional` (10103), `Continuation School` (539), `Community Day School` (486), `Alternative School of Choice` (320), `Special Education School` (228), `County Community School` (133), `Juvenile Court School` (94), `Opportunity School` (47), `ROP` (6), `Youth Authority School` (6) | The long text description of the type of education being offered, corresponding to the EdOpsCode. (candidate, documented, model-extraction, data check not-possible) Quote: “The Educational Option Name is the long text description of the type of education being offered.” |
| `EILCode` | text |  | 1369 | 7 | A | UG | all 7 values: `ELEM` (7298), `HS` (3367), `UG` (2525), `INTMIDJR` (1845), `ELEMHIGH` (774), `A` (352), `PS` (156) | The Educational Instruction Level Code is a short text description of the institution's type relative to the grade range served. (accepted, documented, verbatim) <br> documented codes: `A` = Adult; `ELEM` = Elementary; `ELEMHIGH` = Elementary-High Combination; `HS` = High School; `INTMIDJR` = Intermediate/Middle/Junior High; `PS` = Preschool; `UG` = Ungraded ([codes with quotes](../values/schools-col-eilcode.md)) |
| `EILName` | text |  | 1369 | 7 | Adult | Ungraded | all 7 values: `Elementary` (7298), `High School` (3367), `Ungraded` (2525), `Intermediate/Middle/Junior High` (1845), `Elementary-High Combination` (774), `Adult` (352), `Preschool` (156) | The Educational Instruction Level Name is the long text description of the institution’s type relative to the grade range served. (accepted, documented, verbatim) |
| `GSoffered` | text |  | 3882 | 94 | 1 | P-Post Secondary | 10 most frequent of 94 values, 87% of the non-NULL rows: `K-5` (2724), `9-12` (2368), `K-6` (2362), `K-8` (1292), `6-8` (1123), `K-12` (674), `7-12` (570), `7-8` (432), `Adult` (380), `P` (189) | The grade span offered is the lowest grade and the highest grade offered or supported by the school, district, or administrative authority. This field might differ from the grade span served as reported in the most recent certified California Longitudinal Pupil Achievement (CALPADS) Fall 1 data collection. (accepted, documented, verbatim) |
| `GSserved` | text |  | 5743 | 81 | 1 | K-9 | 10 most frequent of 81 values, 84% of the non-NULL rows: `K-5` (2688), `K-6` (2221), `9-12` (1672), `K-8` (1024), `6-8` (1019), `7-8` (433), `10-12` (335), `K-12` (330), `7-12` (246), `11-12` (156) | It is the lowest grade and the highest grade of student enrollment as reported in the most recent certified CALPADS Fall 1 data collection. Only K–12 enrollment is reported through CALPADS. This field may differ from the grade span offered. (accepted, documented, verbatim) |
| `Virtual` | text |  | 6868 | 3 | F | P | all 3 values: `N` (9703), `P` (1046), `F` (69) | This field identifies the type of virtual instruction offered by the school. Virtual instruction is instruction in which students and teachers are separated by time and/or location, and interaction occurs via computers and/or telecommunications technologies. (accepted, documented, verbatim) <br> documented codes: `F` = Exclusively Virtual; `V` = Primarily Virtual (candidate); `C` = Primarily Classroom (candidate); `N` = Not Virtual; `P` = Partial Virtual ([codes with quotes](../values/schools-col-virtual.md)) |
| `Magnet` | int |  | 7076 | 2 | 0 | 1 | all 2 values: `0` (10091), `1` (519) | This field identifies whether a school is a magnet school and/or provides a magnet program. (accepted, documented, verbatim) <br> documented codes: `1`; `0` = Not Magnet ([codes with quotes](../values/schools-col-magnet.md)) |
| `Latitude` | double |  | 4823 | 11436 | 32.547737 | 44.219305 |  | The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the equator measured north to south. (accepted, documented, verbatim) <br> Unit: degrees (candidate, documented, model-extraction, data check not-possible) Quote: “expressed in degrees” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Latitude is a geographic coordinate in degrees; summing coordinates across schools has no meaningful interpretation. (candidate, hypothesized, model-proposal, data check not-possible) |
| `Longitude` | double |  | 4823 | 11278 | -124.28481 | -83.781133 |  | The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the prime meridian (Greenwich, England) measured from west to east. (accepted, documented, verbatim) <br> Unit: degrees (candidate, documented, model-extraction, data check not-possible) Quote: “expressed in degrees” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Longitude is a geographic coordinate in degrees; summing coordinates across schools has no meaningful interpretation. (candidate, hypothesized, model-proposal, data check not-possible) |
| `AdmFName1` | text |  | 5986 | 2327 | Aaron | Ziggy | 3 most frequent of 2327 values, 3% of the non-NULL rows: `David` (158), `Michael` (149), `John` (137) | The first name of the superintendent or principal of the school or district. (candidate, documented, model-extraction, data check not-possible) Quote: “The superintendent’s or principal’s first name.” |
| `AdmLName1` | text |  | 5986 | 6394 | Aaberg | kuykendall | 3 most frequent of 6394 values, 1% of the non-NULL rows: `Johnson` (68), `Smith` (66), `Garcia` (62) | The last name of the superintendent or principal of the school or district. (candidate, documented, model-extraction, data check not-possible) Quote: “The superintendent’s or principal’s last name.” |
| `AdmEmail1` | text |  | 6012 | 10492 | Albritton.j@monet.k12.ca.us | zthurman@maxwell.k12.ca.us | 3 most frequent of 10492 values, under 1% of the non-NULL rows: `delphine.sherman@aspirepublicschools.org` (25), `jcrawford@campbellusd.org` (11), `snicol@yosemiteusd.org` (8) | The email address of the superintendent or principal of the school or district. (candidate, documented, model-extraction, data check not-possible) Quote: “The superintendent’s or principal’s email address.” |
| `AdmFName2` | text |  | 17255 | 285 | Adam | Zuzy | 3 most frequent of 285 values, 6% of the non-NULL rows: `Steve` (12), `Delphine` (9), `Michael` (7) | The first name of a second administrator, with the same meaning as AdmFName1. (candidate, documented, model-extraction, data check not-possible) Quote: “SAME as 1” |
| `AdmLName2` | text |  | 17255 | 363 | Adams | Zamora-Day |  | The last name of a second administrator, with the same meaning as AdmLName1. (candidate, hypothesized, model-proposal) |
| `AdmEmail2` | text |  | 17262 | 382 | Pccshigh@mcn.org | wwilliams@aoaschools.org |  | The email address of a second administrator, with the same meaning as AdmEmail1. (candidate, hypothesized, model-proposal) |
| `AdmFName3` | text |  | 17644 | 40 | Alex | Vickie |  | The first name of a third administrator, but the documentation provides no useful description. (candidate, documented, model-extraction, data check not-possible) Quote: “not useful” |
| `AdmLName3` | text |  | 17644 | 42 | Andreasen | Zerpoli |  | The last name of a third administrator, but the documentation provides no useful description. (candidate, documented, model-extraction, data check not-possible) Quote: “not useful” |
| `AdmEmail3` | text |  | 17644 | 42 | amos.nugent@gcccharters.org | vickiechang@acoe.org |  | The email address of a third administrator, but the documentation provides no useful description. (candidate, documented, model-extraction, data check not-possible) Quote: “not useful” |
| `LastUpdate` | date |  | 0 | 757 | 1999-06-24 | 2016-10-12 | 10 most frequent of 757 values, 58% of the non-NULL rows: `2015-06-18` (4455), `1999-06-24` (3201), `2013-07-02` (555), `2009-01-30` (504), `2016-03-03` (387), `2015-06-23` (355), `2009-10-02` (248), `2016-07-19` (199), `2016-08-23` (197), `2016-07-01` (162) | The date when the record was last updated. (candidate, documented, model-extraction, data check not-possible) Quote: “when is this record updated last time” |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `CDSCode`: Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`). `NCESDist`: Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`). `NCESSchool`: Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`). `Zip`: Stored as text in 2 forms (of 17393 non-NULL rows): like `93618-1825` (12456 rows), like `91723` (4937 rows). Min and Max compare these values as text, not by size. `MailZip`: Stored as text in 2 forms (of 17394 non-NULL rows): like `91710-4130` (11773 rows), like `94606` (5621 rows). Min and Max compare these values as text, not by size. `Phone`: Stored as text in 1 form (of 11717 non-NULL rows): like `(805) 581-0202` (11717 rows). Min and Max compare these values as text, not by size. `Ext`: Stored as text: number stored as text; in the first 540 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`). `CharterNum`: Stored as text in 2 forms (of 1801 non-NULL rows): like `0756` (1781 rows), like `00D2` (20 rows). Min and Max compare these values as text, not by size. `DOC`: Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`). `SOC`: Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).

Documented alternative names: `NCESDist`: National Center for Educational Statistics school district identification number; `NCESSchool`: National Center for Educational Statistics school identification number; `StreetAbr`: street address; `MailStrAbr`: mailing street address; `MailCity`: mailing city; `MailZip`: mailing zip; `MailState`: mailing state; `Ext`: extension; `DOC`: District Ownership Code; `DOCType`: The District Ownership Code Type; `SOC`: School Ownership Code; `SOCType`: School Ownership Code Type; `EdOpsCode`: Education Option Code; `EdOpsName`: Educational Option Name; `EILCode`: Educational Instruction Level Code; `EILName`: Educational Instruction Level Name; `GSoffered`: grade span offered; `GSserved`: grade span served.; `AdmFName1`: administrator's first name; `AdmLName1`: administrator's last name; `AdmEmail1`: administrator's email address

Values that differ only in case or surrounding spaces: `School` has 13875 distinct values, 13869 when case and surrounding spaces are ignored; MySQL compares `School` under its collation utf8mb4_0900_ai_ci, in which `=`, `IN`, `GROUP BY` and `DISTINCT` treat its 13875 stored values as 13869 (case and accents ignored); `Street` has 13593 distinct values, 13570 when case and surrounding spaces are ignored; MySQL compares `Street` under its collation utf8mb4_0900_ai_ci, in which `=`, `IN`, `GROUP BY` and `DISTINCT` treat its 13593 stored values as 13570 (case and accents ignored); `StreetAbr` has 13633 distinct values, 13611 when case and surrounding spaces are ignored; MySQL compares `StreetAbr` under its collation utf8mb4_0900_ai_ci, in which `=`, `IN`, `GROUP BY` and `DISTINCT` treat its 13633 stored values as 13611 (case and accents ignored); `City` has 1165 distinct values, 1159 when case and surrounding spaces are ignored; MySQL compares `City` under its collation utf8mb4_0900_ai_ci, in which `=`, `IN`, `GROUP BY` and `DISTINCT` treat its 1165 stored values as 1159 (case and accents ignored); `MailStreet` has 12395 distinct values, 12375 when case and surrounding spaces are ignored; MySQL compares `MailStreet` under its collation utf8mb4_0900_ai_ci, in which `=`, `IN`, `GROUP BY` and `DISTINCT` treat its 12395 stored values as 12375 (case and accents ignored); `MailStrAbr` has 12429 distinct values, 12409 when case and surrounding spaces are ignored; MySQL compares `MailStrAbr` under its collation utf8mb4_0900_ai_ci, in which `=`, `IN`, `GROUP BY` and `DISTINCT` treat its 12429 stored values as 12409 (case and accents ignored); `MailCity` has 1132 distinct values, 1127 when case and surrounding spaces are ignored; MySQL compares `MailCity` under its collation utf8mb4_0900_ai_ci, in which `=`, `IN`, `GROUP BY` and `DISTINCT` treat its 1132 stored values as 1127 (case and accents ignored); `AdmFName1` has 2327 distinct values, 2319 when case and surrounding spaces are ignored; MySQL compares `AdmFName1` under its collation utf8mb4_0900_ai_ci, in which `=`, `IN`, `GROUP BY` and `DISTINCT` treat its 2327 stored values as 2318 (case and accents ignored); `AdmLName1` has 6394 distinct values, 6390 when case and surrounding spaces are ignored; MySQL compares `AdmLName1` under its collation utf8mb4_0900_ai_ci, in which `=`, `IN`, `GROUP BY` and `DISTINCT` treat its 6394 stored values as 6382 (case and accents ignored); `AdmEmail1` has 10492 distinct values, 10491 when case and surrounding spaces are ignored; MySQL compares `AdmEmail1` under its collation utf8mb4_0900_ai_ci, in which `=`, `IN`, `GROUP BY` and `DISTINCT` treat its 10492 stored values as 10491 (case and accents ignored). Where the collation merges spellings, a filter or GROUP BY treats them as one value; everywhere else SQL compares the stored strings. That they mean the same is not documented.

## Relationships

- [frpm.CDSCode → schools.CDSCode](../mappings/frpm-cdscode-to-schools.md) (accepted, declared): *school* (inverse *FRPM records*), the `schools` row is the school whose FRPM data is recorded in this row ([school](../concepts/school.md))
- [satscores.cds → schools.CDSCode](../mappings/satscores-cds-to-schools.md) (accepted, declared): *school or district* (inverse *SAT score records*), the `schools` row is the school or district whose SAT scores are recorded in this row ([school](../concepts/school.md))

## Open questions

Raised by the builder model; the documentation does not answer them.

- What do the values in schools.State and schools.MailState represent? Are they state abbreviations, and what does the documentation's statement about filling MailState with State data imply? Affects: schools.State, schools.MailState.
- What do the values in schools.EdOpsName (e.g., 'Traditional', 'Continuation School') represent? Are they educational option categories? Affects: schools.EdOpsName.
- What do the values in schools.AdmEmail2 and schools.AdmLName2 represent? Are they the second administrator's email and last name? Affects: schools.AdmEmail2, schools.AdmLName2.
- Which of schools.OpenDate, schools.ClosedDate, and schools.LastUpdate is the relevant date for determining a school's operational status or for time-based queries? Affects: schools.OpenDate, schools.ClosedDate, schools.LastUpdate.

## Values and rules

- Values: [Codes of schools.Charter](../values/schools-col-charter.md)
- Values: [Codes of schools.DOC](../values/schools-col-doc.md)
- Values: [Codes of schools.EdOpsCode](../values/schools-col-edopscode.md)
- Values: [Codes of schools.EILCode](../values/schools-col-eilcode.md)
- Values: [Codes of schools.FundingType](../values/schools-col-fundingtype.md)
- Values: [Codes of schools.Magnet](../values/schools-col-magnet.md)
- Values: [Codes of schools.SOC](../values/schools-col-soc.md)
- Values: [Codes of schools.StatusType](../values/schools-col-statustype.md)
- Values: [Codes of schools.Virtual](../values/schools-col-virtual.md)
