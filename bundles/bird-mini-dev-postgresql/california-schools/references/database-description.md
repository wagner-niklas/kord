---
type: reference
title: Database description files
description: The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/california-schools/
'@id': references/database-description
'@type': Reference
isPartOf: ./
page: references/database-description.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: benchmark-database-description
lifecycle: accepted
passage:
- '@id': references/database-description#frpm-cdscode
  '@type': Passage
  locator: database_description/frpm.csv#row=2
  text: 'column: CDSCode

    description: CDSCode

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: f2c3fa53a02c5d711866a192f580c6a545389192a096441767f40d72ffa41334
  passageSha256: 1532d6699b1428a4d25e442d88d88d0f16700f479f24d10808f5042051f53e19
  label: 'Database description files: frpm-cdscode'
- '@id': references/database-description#frpm-academic-year
  '@type': Passage
  locator: database_description/frpm.csv#row=3
  text: 'column: Academic Year

    description: Academic Year

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: f2c3fa53a02c5d711866a192f580c6a545389192a096441767f40d72ffa41334
  passageSha256: d95cf1a65a9d97bf776f8e1b6f3269341fc2f5a63faa4f2a796e03a0ce6e10f3
  label: 'Database description files: frpm-academic-year'
- '@id': references/database-description#frpm-county-code
  '@type': Passage
  locator: database_description/frpm.csv#row=4
  text: 'column: County Code

    description: County Code

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: f2c3fa53a02c5d711866a192f580c6a545389192a096441767f40d72ffa41334
  passageSha256: 005f19a622d0bf85e9f0bd8573fb06a8b687d5b99dbca3bd48de3e12d9a31a28
  label: 'Database description files: frpm-county-code'
- '@id': references/database-description#frpm-district-code
  '@type': Passage
  locator: database_description/frpm.csv#row=5
  text: 'column: District Code

    description: District Code

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: f2c3fa53a02c5d711866a192f580c6a545389192a096441767f40d72ffa41334
  passageSha256: 5589768fbdebdf53c752b2538cedb85b72650b01d74cfa089bc8c1c173d63136
  label: 'Database description files: frpm-district-code'
- '@id': references/database-description#frpm-school-code
  '@type': Passage
  locator: database_description/frpm.csv#row=6
  text: 'column: School Code

    description: School Code

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: f2c3fa53a02c5d711866a192f580c6a545389192a096441767f40d72ffa41334
  passageSha256: 561f7d50ecc0a1cd746ea66502e34727bc4ddae7cf365f59f3b247e24598ac6b
  label: 'Database description files: frpm-school-code'
- '@id': references/database-description#frpm-county-name
  '@type': Passage
  locator: database_description/frpm.csv#row=7
  text: 'column: County Name

    description: County Code

    data format: text'
  textKind: csv-row-fields
  sourceVersion: f2c3fa53a02c5d711866a192f580c6a545389192a096441767f40d72ffa41334
  passageSha256: f1e6dfd534487cdc267eac78e19f76261f65b68141e40717386b9bb34fad4859
  label: 'Database description files: frpm-county-name'
- '@id': references/database-description#frpm-district-name
  '@type': Passage
  locator: database_description/frpm.csv#row=8
  text: 'column: District Name

    description: District Name

    data format: text'
  textKind: csv-row-fields
  sourceVersion: f2c3fa53a02c5d711866a192f580c6a545389192a096441767f40d72ffa41334
  passageSha256: 322fd5333c0868f15400813d8078aaee90caebfa12232a2a55b99c8330c490a9
  label: 'Database description files: frpm-district-name'
- '@id': references/database-description#frpm-school-name
  '@type': Passage
  locator: database_description/frpm.csv#row=9
  text: 'column: School Name

    description: School Name

    data format: text'
  textKind: csv-row-fields
  sourceVersion: f2c3fa53a02c5d711866a192f580c6a545389192a096441767f40d72ffa41334
  passageSha256: 48e1c1124b815aefd78b49bb7c1fc44fe79d2c4900b8833f182ebd18a148c301
  label: 'Database description files: frpm-school-name'
- '@id': references/database-description#frpm-district-type
  '@type': Passage
  locator: database_description/frpm.csv#row=10
  text: 'column: District Type

    description: District Type

    data format: text'
  textKind: csv-row-fields
  sourceVersion: f2c3fa53a02c5d711866a192f580c6a545389192a096441767f40d72ffa41334
  passageSha256: 1b0efaf8a2791aee1ad50a72dfad6f4216469f4ee6166676b52adf40e156a5a2
  label: 'Database description files: frpm-district-type'
- '@id': references/database-description#frpm-school-type
  '@type': Passage
  locator: database_description/frpm.csv#row=11
  text: 'column: School Type

    description: School Type

    data format: text'
  textKind: csv-row-fields
  sourceVersion: f2c3fa53a02c5d711866a192f580c6a545389192a096441767f40d72ffa41334
  passageSha256: 1042c65684f317e406a61a910fc9980f081d942083e6a3769e8f45535b024492
  label: 'Database description files: frpm-school-type'
- '@id': references/database-description#frpm-educational-option-type
  '@type': Passage
  locator: database_description/frpm.csv#row=12
  text: 'column: Educational Option Type

    description: Educational Option Type

    data format: text'
  textKind: csv-row-fields
  sourceVersion: f2c3fa53a02c5d711866a192f580c6a545389192a096441767f40d72ffa41334
  passageSha256: b621d60f779ce17f5f2d0047e8c9876c42c7c3eecb0fa8edc7ba605481d41b61
  label: 'Database description files: frpm-educational-option-type'
- '@id': references/database-description#frpm-nslp-provision-status
  '@type': Passage
  locator: database_description/frpm.csv#row=13
  text: 'column: NSLP Provision Status

    description: NSLP Provision Status

    data format: text'
  textKind: csv-row-fields
  sourceVersion: f2c3fa53a02c5d711866a192f580c6a545389192a096441767f40d72ffa41334
  passageSha256: 2a50950e6beb9d1f29f886b7f061c57ce1d34e491edb1f44d4e80dc211bce15d
  label: 'Database description files: frpm-nslp-provision-status'
- '@id': references/database-description#frpm-charter-school-y-n
  '@type': Passage
  locator: database_description/frpm.csv#row=14
  text: 'column: Charter School (Y/N)

    description: Charter School (Y/N)

    data format: integer

    value description: 0: N;

    1: Y'
  textKind: csv-row-fields
  sourceVersion: f2c3fa53a02c5d711866a192f580c6a545389192a096441767f40d72ffa41334
  passageSha256: 0000a43d9921e0a66acee02f84260f5025324668b4811822b708107e4e2ab76d
  label: 'Database description files: frpm-charter-school-y-n'
- '@id': references/database-description#frpm-charter-school-number
  '@type': Passage
  locator: database_description/frpm.csv#row=15
  text: 'column: Charter School Number

    description: Charter School Number

    data format: text'
  textKind: csv-row-fields
  sourceVersion: f2c3fa53a02c5d711866a192f580c6a545389192a096441767f40d72ffa41334
  passageSha256: d3231124d87f3b27a9287e91a2b3aaa844ee51661ce464fed2a3d03989f5efac
  label: 'Database description files: frpm-charter-school-number'
- '@id': references/database-description#frpm-charter-funding-type
  '@type': Passage
  locator: database_description/frpm.csv#row=16
  text: 'column: Charter Funding Type

    description: Charter Funding Type

    data format: text'
  textKind: csv-row-fields
  sourceVersion: f2c3fa53a02c5d711866a192f580c6a545389192a096441767f40d72ffa41334
  passageSha256: be2c398de2581318e37bc86c2c150c63b637d86cdbb31618a4da5e4380922f91
  label: 'Database description files: frpm-charter-funding-type'
- '@id': references/database-description#frpm-irc
  '@type': Passage
  locator: database_description/frpm.csv#row=17
  text: 'column: IRC

    data format: integer

    value description: Not useful'
  textKind: csv-row-fields
  sourceVersion: f2c3fa53a02c5d711866a192f580c6a545389192a096441767f40d72ffa41334
  passageSha256: e8f9e856ccb30af7728f28832683f100718ad0f5dde495009425b4629c2e91bf
  label: 'Database description files: frpm-irc'
- '@id': references/database-description#frpm-low-grade
  '@type': Passage
  locator: database_description/frpm.csv#row=18
  text: 'column: Low Grade

    description: Low Grade

    data format: text'
  textKind: csv-row-fields
  sourceVersion: f2c3fa53a02c5d711866a192f580c6a545389192a096441767f40d72ffa41334
  passageSha256: c9f6e58a5db91c3dda61323c0fa1054ee9602433e0199877b1329c09d2fd5b81
  label: 'Database description files: frpm-low-grade'
- '@id': references/database-description#frpm-high-grade
  '@type': Passage
  locator: database_description/frpm.csv#row=19
  text: 'column: High Grade

    description: High Grade

    data format: text'
  textKind: csv-row-fields
  sourceVersion: f2c3fa53a02c5d711866a192f580c6a545389192a096441767f40d72ffa41334
  passageSha256: 7c604fa34328ce92fd5fcf34e52f554dae2a49b1bcce7854ffbd243a77b79583
  label: 'Database description files: frpm-high-grade'
- '@id': references/database-description#frpm-enrollment-k-12
  '@type': Passage
  locator: database_description/frpm.csv#row=20
  text: 'column: Enrollment (K-12)

    description: Enrollment (K-12)

    data format: real

    value description: commonsense evidence:


    K-12: 1st grade - 12nd grade'
  textKind: csv-row-fields
  sourceVersion: f2c3fa53a02c5d711866a192f580c6a545389192a096441767f40d72ffa41334
  passageSha256: 994f7b146f9048846b2340928b127f4340e2ba5301e576d46aa37aede8cbfaa3
  label: 'Database description files: frpm-enrollment-k-12'
- '@id': references/database-description#frpm-free-meal-count-k-12
  '@type': Passage
  locator: database_description/frpm.csv#row=21
  text: 'column: Free Meal Count (K-12)

    description: Free Meal Count (K-12)

    data format: real

    value description: commonsense evidence:


    eligible free rate = Free Meal Count / Enrollment'
  textKind: csv-row-fields
  sourceVersion: f2c3fa53a02c5d711866a192f580c6a545389192a096441767f40d72ffa41334
  passageSha256: 14316e003bbc854ecb2a697bc816f3bd5062177f9324d32ab6c67c3053ce9a39
  label: 'Database description files: frpm-free-meal-count-k-12'
- '@id': references/database-description#frpm-percent-eligible-free-k-12
  '@type': Passage
  locator: database_description/frpm.csv#row=22
  text: 'column: Percent (%) Eligible Free (K-12)

    data format: real'
  textKind: csv-row-fields
  sourceVersion: f2c3fa53a02c5d711866a192f580c6a545389192a096441767f40d72ffa41334
  passageSha256: 57386c29970e1198edf64ab2f7321c4e0411203ccfefc6ea2ee422d29b846ee5
  label: 'Database description files: frpm-percent-eligible-free-k-12'
- '@id': references/database-description#frpm-frpm-count-k-12
  '@type': Passage
  locator: database_description/frpm.csv#row=23
  text: 'column: FRPM Count (K-12)

    description: Free or Reduced Price Meal Count (K-12)

    data format: real

    value description: commonsense evidence:


    eligible FRPM rate = FRPM / Enrollment'
  textKind: csv-row-fields
  sourceVersion: f2c3fa53a02c5d711866a192f580c6a545389192a096441767f40d72ffa41334
  passageSha256: a1868c812de7c9b57a45275d5fde575d3aea41e0149eca3af8bf75b57517ea16
  label: 'Database description files: frpm-frpm-count-k-12'
- '@id': references/database-description#frpm-percent-eligible-frpm-k-12
  '@type': Passage
  locator: database_description/frpm.csv#row=24
  text: 'column: Percent (%) Eligible FRPM (K-12)

    data format: real'
  textKind: csv-row-fields
  sourceVersion: f2c3fa53a02c5d711866a192f580c6a545389192a096441767f40d72ffa41334
  passageSha256: c34c5cd8d95f4071a7f22c5b4fee312098176a18e9106f3a41041caebc388b76
  label: 'Database description files: frpm-percent-eligible-frpm-k-12'
- '@id': references/database-description#frpm-enrollment-ages-5-17
  '@type': Passage
  locator: database_description/frpm.csv#row=25
  text: 'column: Enrollment (Ages 5-17)

    description: Enrollment (Ages 5-17)

    data format: real'
  textKind: csv-row-fields
  sourceVersion: f2c3fa53a02c5d711866a192f580c6a545389192a096441767f40d72ffa41334
  passageSha256: b511d37d0b85b7801d05fe3922185a35b20b65cf982e239515ac2bec94f50cd2
  label: 'Database description files: frpm-enrollment-ages-5-17'
- '@id': references/database-description#frpm-free-meal-count-ages-5-17
  '@type': Passage
  locator: database_description/frpm.csv#row=26
  text: 'column: Free Meal Count (Ages 5-17)

    description: Free Meal Count (Ages 5-17)

    data format: real

    value description: commonsense evidence:


    eligible free rate = Free Meal Count / Enrollment'
  textKind: csv-row-fields
  sourceVersion: f2c3fa53a02c5d711866a192f580c6a545389192a096441767f40d72ffa41334
  passageSha256: bdc02f4fa17c9b0250ab123d04573b153e383fc2ff46b5f5443059440c0f0379
  label: 'Database description files: frpm-free-meal-count-ages-5-17'
- '@id': references/database-description#frpm-percent-eligible-free-ages-5-17
  '@type': Passage
  locator: database_description/frpm.csv#row=27
  text: 'column: Percent (%) Eligible Free (Ages 5-17)

    data format: real'
  textKind: csv-row-fields
  sourceVersion: f2c3fa53a02c5d711866a192f580c6a545389192a096441767f40d72ffa41334
  passageSha256: 9caf911fd666b5b685645ddb79e747116188c0824d748d88dfe3def49b86ea50
  label: 'Database description files: frpm-percent-eligible-free-ages-5-17'
- '@id': references/database-description#frpm-frpm-count-ages-5-17
  '@type': Passage
  locator: database_description/frpm.csv#row=28
  text: 'column: FRPM Count (Ages 5-17)

    data format: real'
  textKind: csv-row-fields
  sourceVersion: f2c3fa53a02c5d711866a192f580c6a545389192a096441767f40d72ffa41334
  passageSha256: 3efd6a784642f497eddfad8c0616dbd588d9219208a06a8e9e71d11b87c68134
  label: 'Database description files: frpm-frpm-count-ages-5-17'
- '@id': references/database-description#frpm-percent-eligible-frpm-ages-5-17
  '@type': Passage
  locator: database_description/frpm.csv#row=29
  text: 'column: Percent (%) Eligible FRPM (Ages 5-17)

    data format: real'
  textKind: csv-row-fields
  sourceVersion: f2c3fa53a02c5d711866a192f580c6a545389192a096441767f40d72ffa41334
  passageSha256: e2de788bdb8bd61d43e104a782ff76ebc21cdb7520adfdaca4de5cd546459600
  label: 'Database description files: frpm-percent-eligible-frpm-ages-5-17'
- '@id': references/database-description#frpm-2013-14-calpads-fall-1-certification-status
  '@type': Passage
  locator: database_description/frpm.csv#row=30
  text: 'column: 2013-14 CALPADS Fall 1 Certification Status

    description: 2013-14 CALPADS Fall 1 Certification Status

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: f2c3fa53a02c5d711866a192f580c6a545389192a096441767f40d72ffa41334
  passageSha256: bccd72402c85bd0569a2304bfa5e7cdd4eaeb4e6078b5e656fe0093caf193377
  label: 'Database description files: frpm-2013-14-calpads-fall-1-certification-status'
- '@id': references/database-description#satscores-cds
  '@type': Passage
  locator: database_description/satscores.csv#row=2
  text: 'column: cds

    description: California Department Schools

    data format: text'
  textKind: csv-row-fields
  sourceVersion: a44145158100894387d05a96987c487e3c83742892b13127b486de309bb8f138
  passageSha256: 0f56615682971c3af6b8e82fd3ce92c1ed0559d01aef178392eaefdae6d1bf68
  label: 'Database description files: satscores-cds'
- '@id': references/database-description#satscores-rtype
  '@type': Passage
  locator: database_description/satscores.csv#row=3
  text: 'column: rtype

    description: rtype

    data format: text

    value description: unuseful'
  textKind: csv-row-fields
  sourceVersion: a44145158100894387d05a96987c487e3c83742892b13127b486de309bb8f138
  passageSha256: 6c66651269a4929e45f888034a34f962952e0043b4e91a55c04ab6b472fe633b
  label: 'Database description files: satscores-rtype'
- '@id': references/database-description#satscores-sname
  '@type': Passage
  locator: database_description/satscores.csv#row=4
  text: 'column: sname

    expanded name: school name

    description: school name

    data format: text'
  textKind: csv-row-fields
  sourceVersion: a44145158100894387d05a96987c487e3c83742892b13127b486de309bb8f138
  passageSha256: fd9dbeacec716fa00eb4b04a95fc3f53225120ed6de8c683e53d59378174b354
  label: 'Database description files: satscores-sname'
- '@id': references/database-description#satscores-dname
  '@type': Passage
  locator: database_description/satscores.csv#row=5
  text: 'column: dname

    expanded name: district name

    description: district segment

    data format: text'
  textKind: csv-row-fields
  sourceVersion: a44145158100894387d05a96987c487e3c83742892b13127b486de309bb8f138
  passageSha256: 9de92961b8a0390bd744fddc5854729279c15e57b27f0afc55c6f9e79251c36c
  label: 'Database description files: satscores-dname'
- '@id': references/database-description#satscores-cname
  '@type': Passage
  locator: database_description/satscores.csv#row=6
  text: 'column: cname

    expanded name: county name

    description: county name

    data format: text'
  textKind: csv-row-fields
  sourceVersion: a44145158100894387d05a96987c487e3c83742892b13127b486de309bb8f138
  passageSha256: f6a43bbbc20aa85fc29affccafdbc58dc2152b1c511eecdb686a506da199295a
  label: 'Database description files: satscores-cname'
- '@id': references/database-description#satscores-enroll12
  '@type': Passage
  locator: database_description/satscores.csv#row=7
  text: 'column: enroll12

    expanded name: enrollment (1st-12nd grade)

    description: enrollment (1st-12nd grade)

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: a44145158100894387d05a96987c487e3c83742892b13127b486de309bb8f138
  passageSha256: 11334c920766cd3151a2fe21a213021ad02a0469d698621d256eedfe4c19be39
  label: 'Database description files: satscores-enroll12'
- '@id': references/database-description#satscores-numtsttakr
  '@type': Passage
  locator: database_description/satscores.csv#row=8
  text: 'column: NumTstTakr

    expanded name: Number of Test Takers

    description: Number of Test Takers in this school

    data format: integer

    value description: number of test takers in each school'
  textKind: csv-row-fields
  sourceVersion: a44145158100894387d05a96987c487e3c83742892b13127b486de309bb8f138
  passageSha256: 22ad6f5543e3e6362133857eee9b1015b879ed2f1f482452664a4a02d83216ef
  label: 'Database description files: satscores-numtsttakr'
- '@id': references/database-description#satscores-avgscrread
  '@type': Passage
  locator: database_description/satscores.csv#row=9
  text: 'column: AvgScrRead

    expanded name: average scores in Reading

    description: average scores in Reading

    data format: integer

    value description: average scores in Reading'
  textKind: csv-row-fields
  sourceVersion: a44145158100894387d05a96987c487e3c83742892b13127b486de309bb8f138
  passageSha256: c19d2d421b046b8352bb0b8eccfda22739be195efec3693f35502698fccfb570
  label: 'Database description files: satscores-avgscrread'
- '@id': references/database-description#satscores-avgscrmath
  '@type': Passage
  locator: database_description/satscores.csv#row=10
  text: 'column: AvgScrMath

    expanded name: average scores in Math

    description: average scores in Math

    data format: integer

    value description: average scores in Math'
  textKind: csv-row-fields
  sourceVersion: a44145158100894387d05a96987c487e3c83742892b13127b486de309bb8f138
  passageSha256: d597ab4d3d34170c596023bb579e9096c2847c91116f9ed0e31e27a1187959fa
  label: 'Database description files: satscores-avgscrmath'
- '@id': references/database-description#satscores-avgscrwrite
  '@type': Passage
  locator: database_description/satscores.csv#row=11
  text: 'column: AvgScrWrite

    expanded name: average scores in writing

    description: average scores in writing

    data format: integer

    value description: average scores in writing'
  textKind: csv-row-fields
  sourceVersion: a44145158100894387d05a96987c487e3c83742892b13127b486de309bb8f138
  passageSha256: aa97d895195eedc173d45eb8f4fcfad33d31922222d884033222dfc14b7cefb3
  label: 'Database description files: satscores-avgscrwrite'
- '@id': references/database-description#satscores-numge1500
  '@type': Passage
  locator: database_description/satscores.csv#row=12
  text: 'column: NumGE1500

    expanded name: Number of Test Takers Whose Total SAT Scores Are Greater or Equal to 1500

    description: Number of Test Takers Whose Total SAT Scores Are Greater or Equal to 1500

    data format: integer

    value description: Number of Test Takers Whose Total SAT Scores Are Greater or Equal to 1500


    commonsense evidence:


    Excellence Rate = NumGE1500 / NumTstTakr'
  textKind: csv-row-fields
  sourceVersion: a44145158100894387d05a96987c487e3c83742892b13127b486de309bb8f138
  passageSha256: 0b1b26d2ae7009dfab46aabd08e057f3a9d9360fe2780cb6cdbe9f529ebe98ad
  label: 'Database description files: satscores-numge1500'
- '@id': references/database-description#schools-cdscode
  '@type': Passage
  locator: database_description/schools.csv#row=2
  text: 'column: CDSCode

    expanded name: CDSCode

    description: CDSCode

    data format: text'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: ceae99018843843e816f768eb2fbf66c9caa2a2119c69de1513b1538989dbe99
  label: 'Database description files: schools-cdscode'
- '@id': references/database-description#schools-ncesdist
  '@type': Passage
  locator: database_description/schools.csv#row=3
  text: 'column: NCESDist

    expanded name: National Center for Educational Statistics school district identification number

    description: This field represents the 7-digit National Center for Educational Statistics (NCES) school district identification number. The first 2 digits identify the state and the last 5 digits identify the school district. Combined, they make a unique 7-digit ID for each school district.

    data format: text'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: c2970a634954d09861cc2eeb407bcbc3edfe212ff72a371b1be6d488187fc285
  label: 'Database description files: schools-ncesdist'
- '@id': references/database-description#schools-ncesschool
  '@type': Passage
  locator: database_description/schools.csv#row=4
  text: 'column: NCESSchool

    expanded name: National Center for Educational Statistics school identification number

    description: This field represents the 5-digit NCES school identification number. The NCESSchool combined with the NCESDist form a unique 12-digit ID for each school.

    data format: text'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: 9a2db71e4e78558eb4924f73c056cad4409f31c27b1cee50a16606661dca184c
  label: 'Database description files: schools-ncesschool'
- '@id': references/database-description#schools-statustype
  '@type': Passage
  locator: database_description/schools.csv#row=5
  text: 'column: StatusType

    description: This field identifies the status of the district.

    data format: text

    value description: Definitions of the valid status types are listed below:

    ·       Active: The district is in operation and providing instructional services.

    ·       Closed: The district is not in operation and no longer providing instructional services.

    ·       Merged: The district has combined with another district or districts.

    ·       Pending: The district has not opened for operation and instructional services yet, but plans to open within the next 9–12 months.'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: 3634b4107c3dfa14f662417cfcadfbd337acbe0304bc888ec46b80bbd37d9131
  label: 'Database description files: schools-statustype'
- '@id': references/database-description#schools-county
  '@type': Passage
  locator: database_description/schools.csv#row=6
  text: 'column: County

    description: County name

    data format: text'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: 5a43874371f6f95bfa49ecd216b009ca3d4933f8dfb11166f64a482a6f8a0446
  label: 'Database description files: schools-county'
- '@id': references/database-description#schools-district
  '@type': Passage
  locator: database_description/schools.csv#row=7
  text: 'column: District

    description: District

    data format: text'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: 379d5f808bce72c59e2e4462ff3fa57ae201f5ab534dc46c41a1e201cfb6f3ec
  label: 'Database description files: schools-district'
- '@id': references/database-description#schools-school
  '@type': Passage
  locator: database_description/schools.csv#row=8
  text: 'column: School

    description: School

    data format: text'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: f4b9f34ef5bc423ed70572d17e65ff9ff13affb202e0779e1846fa5dad833432
  label: 'Database description files: schools-school'
- '@id': references/database-description#schools-street
  '@type': Passage
  locator: database_description/schools.csv#row=9
  text: 'column: Street

    description: Street

    data format: text'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: 679129e9ccf3ea7437f2946924edbf56c316472c4fb7ab4f6db98a897db12ebb
  label: 'Database description files: schools-street'
- '@id': references/database-description#schools-streetabr
  '@type': Passage
  locator: database_description/schools.csv#row=10
  text: 'column: StreetAbr

    expanded name: street address

    description: The abbreviated street address of the school, district, or administrative authority’s physical location.

    data format: text

    value description: The abbreviated street address of the school, district, or administrative authority’s physical location. Note: Some records (primarily records of closed or retired schools) may not have data in this field.'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: 6fd11eed8b7e9905b32fbbe310f63d4e7cf5c760baaa59120ffcce7f49e29cbe
  label: 'Database description files: schools-streetabr'
- '@id': references/database-description#schools-city
  '@type': Passage
  locator: database_description/schools.csv#row=11
  text: 'column: City

    description: City

    data format: text'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: 343736206265b8674356710dfcab8cac181e108a659243c2b6c52f9666301fe1
  label: 'Database description files: schools-city'
- '@id': references/database-description#schools-zip
  '@type': Passage
  locator: database_description/schools.csv#row=12
  text: 'column: Zip

    description: Zip

    data format: text'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: 2056161d1d1855e5d5f492d3b8c7082290d36a2ba1000ca60278e0aa3e649412
  label: 'Database description files: schools-zip'
- '@id': references/database-description#schools-state
  '@type': Passage
  locator: database_description/schools.csv#row=13
  text: 'column: State

    description: State

    data format: text'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: 13245bd7dc9f6e5ec37503279fa65016ad3f953ef67439809fc5753da36ff5b5
  label: 'Database description files: schools-state'
- '@id': references/database-description#schools-mailstreet
  '@type': Passage
  locator: database_description/schools.csv#row=14
  text: 'column: MailStreet

    description: MailStreet

    data format: text

    value description: The unabbreviated mailing address of the school, district, or administrative authority. Note: 1) Some entities (primarily closed or retired schools) may not have data in this field; 2) Many active entities have not provided a mailing street address. For your convenience we have filled the unpopulated MailStreet cells with Street data.'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: d35a7102cf886d07a73b7484b0bf6cefceaa27f9df35ee074706548a8a037f64
  label: 'Database description files: schools-mailstreet'
- '@id': references/database-description#schools-mailstrabr
  '@type': Passage
  locator: database_description/schools.csv#row=15
  text: 'column: MailStrAbr

    expanded name: mailing street address

    data format: text

    value description: the abbreviated mailing street address of the school, district, or administrative authority.Note: Many active entities have not provided a mailing street address. For your convenience we have filled the unpopulated MailStrAbr cells with StreetAbr data.'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: 507b3fb6f7e21c3b7e8ba09f9ecde06672768a09b9386fa1dd65c00c929a5c18
  label: 'Database description files: schools-mailstrabr'
- '@id': references/database-description#schools-mailcity
  '@type': Passage
  locator: database_description/schools.csv#row=16
  text: 'column: MailCity

    expanded name: mailing city

    data format: text

    value description: The city associated with the mailing address of the school, district, or administrative authority. Note: Many entities have not provided a mailing address city. For your convenience we have filled the unpopulated MailCity cells with City data.'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: 60248277960278e3dbaada85595ea94ab607e94baf6cbf4360fbe7a497091605
  label: 'Database description files: schools-mailcity'
- '@id': references/database-description#schools-mailzip
  '@type': Passage
  locator: database_description/schools.csv#row=17
  text: 'column: MailZip

    expanded name: mailing zip

    data format: text

    value description: The zip code associated with the mailing address of the school, district, or administrative authority. Note: Many entities have not provided a mailing address zip code. For your convenience we have filled the unpopulated MailZip cells with Zip data.'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: 3da12eb834f716f025561d962851876cbdc1ffff1b8d34dd293feaa3fb5e3cdb
  label: 'Database description files: schools-mailzip'
- '@id': references/database-description#schools-mailstate
  '@type': Passage
  locator: database_description/schools.csv#row=18
  text: 'column: MailState

    expanded name: mailing state

    data format: text

    value description: The state within the mailing address. For your convenience we have filled the unpopulated MailState cells with State data.'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: 02bd5f835bcf167e3ca079bd2b3fce6e168519487da96a195d6eef0016eb093d
  label: 'Database description files: schools-mailstate'
- '@id': references/database-description#schools-phone
  '@type': Passage
  locator: database_description/schools.csv#row=19
  text: 'column: Phone

    description: Phone

    data format: text'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: fdb0502537751c7205f59a94d118154595a72a3841c982cb5a45127528286014
  label: 'Database description files: schools-phone'
- '@id': references/database-description#schools-ext
  '@type': Passage
  locator: database_description/schools.csv#row=20
  text: 'column: Ext

    expanded name: extension

    description: The phone number extension of the school, district, or administrative authority.

    data format: text

    value description: The phone number extension of the school, district, or administrative authority.'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: c942938d6f543fd95a443b2b4c9bac2010a2cb2773c3bc71ae46808dacc4d588
  label: 'Database description files: schools-ext'
- '@id': references/database-description#schools-website
  '@type': Passage
  locator: database_description/schools.csv#row=21
  text: 'column: Website

    description: The website address of the school, district, or administrative authority.

    data format: text

    value description: The website address of the school, district, or administrative authority.'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: fbd841c1f8f26dfe9d0cef6f5215dccdbf636239df0e30a02a8e8d8a7389a6f8
  label: 'Database description files: schools-website'
- '@id': references/database-description#schools-opendate
  '@type': Passage
  locator: database_description/schools.csv#row=22
  text: 'column: OpenDate

    description: The date the school opened.

    data format: date'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: 1ad1e9b6681bfb19ff8e7c417b625033330dc6db7c9ba7bc691cdf0d57f99618
  label: 'Database description files: schools-opendate'
- '@id': references/database-description#schools-closeddate
  '@type': Passage
  locator: database_description/schools.csv#row=23
  text: 'column: ClosedDate

    description: The date the school closed.

    data format: date'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: 16f615f5014ddc21d0591e17899f5de5fa3dfa1825046496c919d3bb4676d564
  label: 'Database description files: schools-closeddate'
- '@id': references/database-description#schools-charter
  '@type': Passage
  locator: database_description/schools.csv#row=24
  text: 'column: Charter

    description: This field identifies a charter school.

    data format: integer

    value description: The field is coded as follows:


    ·       1 = The school is a charter


    ·       0 = The school is not a charter'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: a66acd4a979ba33445606e50be0d7aaf5a980062691bb0104481f5d78ae6499f
  label: 'Database description files: schools-charter'
- '@id': references/database-description#schools-charternum
  '@type': Passage
  locator: database_description/schools.csv#row=25
  text: 'column: CharterNum

    description: The charter school number,

    data format: text

    value description: 4-digit number assigned to a charter school.'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: 37ba94aaca59227a58adb17f76a30197eab7b38139362863a71fb50a1802950a
  label: 'Database description files: schools-charternum'
- '@id': references/database-description#schools-fundingtype
  '@type': Passage
  locator: database_description/schools.csv#row=26
  text: 'column: FundingType

    description: Indicates the charter school funding type

    data format: text

    value description: Values are as follows:


    ·       Not in CS (California School) funding model


    ·       Locally funded


    ·       Directly funded'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: e67d2fc3a8d6e9b7a08ca259184f45d8de37f2e8e1e396286be834642a1c67ef
  label: 'Database description files: schools-fundingtype'
- '@id': references/database-description#schools-doc
  '@type': Passage
  locator: database_description/schools.csv#row=27
  text: 'column: DOC

    expanded name: District Ownership Code

    description: District Ownership Code

    data format: text

    value description: The District Ownership Code (DOC) is the numeric code used to identify the category of the Administrative Authority.

    •       00 - County Office of Education

    •       02 – State Board of Education

    •       03 – Statewide Benefit Charter

    •       31 – State Special Schools

    •       34 – Non-school Location*

    •       52 – Elementary School District

    •       54 – Unified School District

    •       56 – High School District

    •       98 – Regional Occupational Center/Program (ROC/P)

    commonsense evidence:

    *Only the California Education Authority has been included in the non-school location category.'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: e2ae9d10ff1e8a9048da38850a96a58bd8eca6a863c54c853eda38a44636eb46
  label: 'Database description files: schools-doc'
- '@id': references/database-description#schools-doctype
  '@type': Passage
  locator: database_description/schools.csv#row=28
  text: 'column: DOCType

    expanded name: The District Ownership Code Type

    description: The District Ownership Code Type is the text description of the DOC category.

    data format: text

    value description: (See text values in DOC field description above)'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: 24efedfcb6ab1dd9e10fec7305254830916911455567a1f76b8f3a6f7fba68ee
  label: 'Database description files: schools-doctype'
- '@id': references/database-description#schools-soc
  '@type': Passage
  locator: database_description/schools.csv#row=29
  text: "column: SOC\nexpanded name: School Ownership Code\ndescription: The School Ownership Code is a numeric code used to identify the type of school.\ndata format: text\nvalue description: •      08 - Preschool      \n•       09 – Special Education Schools (Public)\n•      11 – Youth Authority Facilities (CEA)\n•       13 – Opportunity Schools\n•       14 – Juvenile Court Schools\n•       15 – Other County or District Programs\n•       31 – State Special Schools\n•       60 – Elementary School (Public)\n•       61 – Elementary School in 1 School District (Public)\n•       62 – Intermediate/Middle Schools (Public)\n•       63 – Alternative Schools of Choice\n•       64 – Junior High Schools (Public)\n•       65 – K-12 Schools (Public)\n•       66 – High Schools (Public)\n•       67 – High Schools in 1 School District (Public)\n•       68 – Continuation High Schools\n•       69 – District Community Day Schools\n•       70 – Adult Education Centers\n•       98 – Regional Occupational Center/Program (ROC/P)"
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: 0675708883e6bce4c8ada2226fe924cff81a1ebdc6768bc2ab01db5176004268
  label: 'Database description files: schools-soc'
- '@id': references/database-description#schools-soctype
  '@type': Passage
  locator: database_description/schools.csv#row=30
  text: 'column: SOCType

    expanded name: School Ownership Code Type

    description: The School Ownership Code Type is the text description of the type of school.

    data format: text

    value description: The School Ownership Code Type is the text description of the type of school.'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: fc299d678f32e43c767e0dd53fc78221a0a86fbb7c56f826ebf00d0ae33332ec
  label: 'Database description files: schools-soctype'
- '@id': references/database-description#schools-edopscode
  '@type': Passage
  locator: database_description/schools.csv#row=31
  text: 'column: EdOpsCode

    expanded name: Education Option Code

    description: The Education Option Code is a short text description of the type of education offered.

    data format: text

    value description: •      ALTSOC – Alternative School of Choice

    •      COMM – County Community School

    •       COMMDAY – Community Day School

    •       CON – Continuation School

    •       JUV – Juvenile Court School

    •       OPP – Opportunity School

    •       YTH – Youth Authority School

    •       SSS – State Special School

    •       SPEC – Special Education School

    •       TRAD – Traditional

    •       ROP – Regional Occupational Program

    •       HOMHOS – Home and Hospital

    •       SPECON – District Consortia Special Education School'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: 4ef522f2d6f36a96b15abb343e659df44d7936a6bba14127e6eb318908304415
  label: 'Database description files: schools-edopscode'
- '@id': references/database-description#schools-edopsname
  '@type': Passage
  locator: database_description/schools.csv#row=32
  text: 'column: EdOpsName

    expanded name: Educational Option Name

    description: Educational Option Name

    data format: text

    value description: The Educational Option Name is the long text description of the type of education being offered.'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: 17984b908100ec6106b9115d8015b7d560ae47264cbf402b38fdaa7c8788d31c
  label: 'Database description files: schools-edopsname'
- '@id': references/database-description#schools-eilcode
  '@type': Passage
  locator: database_description/schools.csv#row=33
  text: 'column: EILCode

    expanded name: Educational Instruction Level Code

    description: The Educational Instruction Level Code is a short text description of the institution''s type relative to the grade range served.

    data format: text

    value description: •       A – Adult

    •       ELEM – Elementary

    •       ELEMHIGH – Elementary-High Combination

    •       HS – High School

    •       INTMIDJR – Intermediate/Middle/Junior High

    •       PS – Preschool

    •       UG – Ungraded'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: ec3a19673923df68fe37add30c78f9acde2fa5e32c93fe03e1a166292522cbf7
  label: 'Database description files: schools-eilcode'
- '@id': references/database-description#schools-eilname
  '@type': Passage
  locator: database_description/schools.csv#row=34
  text: 'column: EILName

    expanded name: Educational Instruction Level Name

    description: The Educational Instruction Level Name is the long text description of the institution’s type relative to the grade range served.

    data format: text

    value description: The Educational Instruction Level Name is the long text description of the institution’s type relative to the grade range served.'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: 6716b9fa6fe888b909af76ec66076bf635275824f97f3a21832a617831afb42c
  label: 'Database description files: schools-eilname'
- '@id': references/database-description#schools-gsoffered
  '@type': Passage
  locator: database_description/schools.csv#row=35
  text: 'column: GSoffered

    expanded name: grade span offered

    description: The grade span offered is the lowest grade and the highest grade offered or supported by the school, district, or administrative authority. This field might differ from the grade span served as reported in the most recent certified California Longitudinal Pupil Achievement (CALPADS) Fall 1 data collection.

    data format: text

    value description: For example XYZ School might display the following data:


    GSoffered = P–Adult


    GSserved = K–12'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: 3eab7694b3160bb438a8883f7a87465523c467790e7b9216652255cf722055ed
  label: 'Database description files: schools-gsoffered'
- '@id': references/database-description#schools-gsserved
  '@type': Passage
  locator: database_description/schools.csv#row=36
  text: 'column: GSserved

    expanded name: grade span served.

    description: It is the lowest grade and the highest grade of student enrollment as reported in the most recent certified CALPADS Fall 1 data collection. Only K–12 enrollment is reported through CALPADS. This field may differ from the grade span offered.

    data format: text

    value description: commonsense evidence:


    1.     Only K–12 enrollment is reported through CALPADS


    2.     Note: Special programs at independent study, alternative education, and special education schools will often exceed the typical grade span for schools of that type'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: 772d6b56e55e75b705af36d9862e37399eb739f868c0540b135a97c7e74c7f02
  label: 'Database description files: schools-gsserved'
- '@id': references/database-description#schools-virtual
  '@type': Passage
  locator: database_description/schools.csv#row=37
  text: 'column: Virtual

    description: This field identifies the type of virtual instruction offered by the school. Virtual instruction is instruction in which students and teachers are separated by time and/or location, and interaction occurs via computers and/or telecommunications technologies.

    data format: text

    value description: The field is coded as follows:


    ·       F = Exclusively Virtual – The school has no physical building where students meet with each other or with teachers, all instruction is virtual.


    ·       V = Primarily Virtual – The school focuses on a systematic program of virtual instruction but includes some physical meetings among students or with teachers.


    ·       C = Primarily Classroom – The school offers virtual courses but virtual instruction is not the primary means of instruction.


    ·       N = Not Virtual – The school does not offer any virtual instruction.


    ·       P = Partial Virtual – The school offers some, but not all, instruction through virtual instruction. Note: This value was retired and replaced with the Primarily Virtual and Primarily Classroom values beginning with the 2016–17 school year.'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: fd9810ee3871e4a79d35541ac768ca7cef83edc1b2973b37285d24a243956f51
  label: 'Database description files: schools-virtual'
- '@id': references/database-description#schools-magnet
  '@type': Passage
  locator: database_description/schools.csv#row=38
  text: 'column: Magnet

    description: This field identifies whether a school is a magnet school and/or provides a magnet program.

    data format: integer

    value description: The field is coded as follows:


    ·       1 = Magnet - The school is a magnet school and/or offers a magnet program.


    ·       0 = Not Magnet - The school is not a magnet school and/or does not offer a magnet program.


    commonsense evidence:


    Note: Preschools and adult education centers do not contain a magnet school indicator.'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: 51b31fe1cd5b966467c2b54cb1c61e2d612dfc8a65c41902cf747731a4d4e3c8
  label: 'Database description files: schools-magnet'
- '@id': references/database-description#schools-latitude
  '@type': Passage
  locator: database_description/schools.csv#row=39
  text: 'column: Latitude

    description: The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the equator measured north to south.

    data format: real

    value description: The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the equator measured north to south.'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: c7fa684343dfd62e212fe7b9666d7cd69fab149d3d0a4942c7479eb790cc27c6
  label: 'Database description files: schools-latitude'
- '@id': references/database-description#schools-longitude
  '@type': Passage
  locator: database_description/schools.csv#row=40
  text: 'column: Longitude

    description: The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the prime meridian (Greenwich, England) measured from west to east.

    data format: real

    value description: The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the prime meridian (Greenwich, England) measured from west to east.'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: 8e446067f0b6825cce218ff2f65246e60cd9d301122d5374e80e4105b828e965
  label: 'Database description files: schools-longitude'
- '@id': references/database-description#schools-admfname1
  '@type': Passage
  locator: database_description/schools.csv#row=41
  text: 'column: AdmFName1

    expanded name: administrator''s first name

    description: administrator''s first name

    data format: text

    value description: The superintendent’s or principal’s first name.


    commonsense evidence:


    Only active and pending districts and schools will display administrator information, if applicable.'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: c3a18374475f95cd5b5434df439490f1d94062495012e57c64b6e64291ae9ac6
  label: 'Database description files: schools-admfname1'
- '@id': references/database-description#schools-admlname1
  '@type': Passage
  locator: database_description/schools.csv#row=42
  text: 'column: AdmLName1

    expanded name: administrator''s last name

    description: administrator''s last name

    data format: text

    value description: The superintendent’s or principal’s last name.


    commonsense evidence:

    Only active and pending districts and schools will display administrator information, if applicable.'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: ef9711b625f236c7cfd619f2e0cc8471ce047f9b91c19eea79db557dd0b3b585
  label: 'Database description files: schools-admlname1'
- '@id': references/database-description#schools-admemail1
  '@type': Passage
  locator: database_description/schools.csv#row=43
  text: 'column: AdmEmail1

    expanded name: administrator''s email address

    description: administrator''s email address

    data format: text

    value description: The superintendent’s or principal’s email address.


    commonsense evidence:


    Only active and pending districts and schools will display administrator information, if applicable.'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: ade2952af2264d954532d358d6a6db101590a2bff78f034bfbd176fac372aaba
  label: 'Database description files: schools-admemail1'
- '@id': references/database-description#schools-admfname2
  '@type': Passage
  locator: database_description/schools.csv#row=44
  text: 'column: AdmFName2

    data format: text

    value description: SAME as 1'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: c46a875e6fdb6f7a01d328e818349aba472a045f9eed93778a13bc7992f4faf4
  label: 'Database description files: schools-admfname2'
- '@id': references/database-description#schools-admlname2
  '@type': Passage
  locator: database_description/schools.csv#row=45
  text: 'column: AdmLName2

    data format: text'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: 2859664564d4ea89d52c7613d1ace3e73d40b9ff7e44e2be7548e8174c5c5a42
  label: 'Database description files: schools-admlname2'
- '@id': references/database-description#schools-admemail2
  '@type': Passage
  locator: database_description/schools.csv#row=46
  text: 'column: AdmEmail2

    data format: text'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: fa85979bfecd37d2210f6cc91d116436b3b538294ad340fb626279368031f46e
  label: 'Database description files: schools-admemail2'
- '@id': references/database-description#schools-admfname3
  '@type': Passage
  locator: database_description/schools.csv#row=47
  text: 'column: AdmFName3

    data format: text

    value description: not useful'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: 41cf3689ef2732159227701b19d9f59ad635ac0e9c976008376b3aef2cf991da
  label: 'Database description files: schools-admfname3'
- '@id': references/database-description#schools-admlname3
  '@type': Passage
  locator: database_description/schools.csv#row=48
  text: 'column: AdmLName3

    data format: text

    value description: not useful'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: b933d394d47e1bd449d030165135f8ff2d742cee60d48a5fb4732269ff0fc2a2
  label: 'Database description files: schools-admlname3'
- '@id': references/database-description#schools-admemail3
  '@type': Passage
  locator: database_description/schools.csv#row=49
  text: 'column: AdmEmail3

    data format: text

    value description: not useful'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: 5fdd6fbd94172cb8ba8ce9a665ca515896f78a5ff508c31bce6418b0609c271b
  label: 'Database description files: schools-admemail3'
- '@id': references/database-description#schools-lastupdate
  '@type': Passage
  locator: database_description/schools.csv#row=50
  text: 'column: LastUpdate

    data format: date

    value description: when is this record updated last time'
  textKind: csv-row-fields
  sourceVersion: f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f
  passageSha256: 918c9031ab1f754ce1ade9d6697095dca62f8768ad3a8bb6d926d9f05acc8e3c
  label: 'Database description files: schools-lastupdate'
prov:wasDerivedFrom:
  '@id': https://drive.google.com/file/d/13VLWIwpw5E3d5DUkMvzw7hvHE67a4XkG/view
  label: BIRD Mini-Dev complete package minidev_0703.zip (2025-07-03)
  sourceFileSha256: aeb211c0e39010bbdae3838bb5e8bd27dc446ed77495b1709f85ccc9bf67f2be
  resource: minidev/MINIDEV/dev_databases/california_schools/database_description
snapshot: references/database-snapshot
scopeNote: Description files taken unchanged from BIRD Mini-Dev complete package minidev_0703.zip (2025-07-03) (minidev/MINIDEV/dev_databases/california_schools/database_description, archive SHA-256 aeb211c0e39010bbdae3838bb5e8bd27dc446ed77495b1709f85ccc9bf67f2be) and used with BIRD Mini-Dev 2026 SQLite snapshot (Mini-Dev 1024) (snapshot SHA-256 c0903eec662e63068fd1d14403d3d6c1d473287fc10c4356333ea58f878db983).
---

# Database description files

## Provenance

Description files taken unchanged from BIRD Mini-Dev complete package minidev_0703.zip (2025-07-03) (minidev/MINIDEV/dev_databases/california_schools/database_description, archive SHA-256 aeb211c0e39010bbdae3838bb5e8bd27dc446ed77495b1709f85ccc9bf67f2be) and used with BIRD Mini-Dev 2026 SQLite snapshot (Mini-Dev 1024) (snapshot SHA-256 c0903eec662e63068fd1d14403d3d6c1d473287fc10c4356333ea58f878db983). Source: <https://drive.google.com/file/d/13VLWIwpw5E3d5DUkMvzw7hvHE67a4XkG/view>.

| File | SHA-256 |
|---|---|
| `frpm.csv` | `f2c3fa53a02c5d711866a192f580c6a545389192a096441767f40d72ffa41334` |
| `satscores.csv` | `a44145158100894387d05a96987c487e3c83742892b13127b486de309bb8f138` |
| `schools.csv` | `f18d96abf47892e4bd8094dd47d6978ea6bbc11821eccdf91f3f54dd1685979f` |

## frpm-cdscode

Locator: `database_description/frpm.csv#row=2`

```text
column: CDSCode
description: CDSCode
data format: integer
```

## frpm-academic-year

Locator: `database_description/frpm.csv#row=3`

```text
column: Academic Year
description: Academic Year
data format: integer
```

## frpm-county-code

Locator: `database_description/frpm.csv#row=4`

```text
column: County Code
description: County Code
data format: integer
```

## frpm-district-code

Locator: `database_description/frpm.csv#row=5`

```text
column: District Code
description: District Code
data format: integer
```

## frpm-school-code

Locator: `database_description/frpm.csv#row=6`

```text
column: School Code
description: School Code
data format: integer
```

## frpm-county-name

Locator: `database_description/frpm.csv#row=7`

```text
column: County Name
description: County Code
data format: text
```

## frpm-district-name

Locator: `database_description/frpm.csv#row=8`

```text
column: District Name
description: District Name
data format: text
```

## frpm-school-name

Locator: `database_description/frpm.csv#row=9`

```text
column: School Name
description: School Name
data format: text
```

## frpm-district-type

Locator: `database_description/frpm.csv#row=10`

```text
column: District Type
description: District Type
data format: text
```

## frpm-school-type

Locator: `database_description/frpm.csv#row=11`

```text
column: School Type
description: School Type
data format: text
```

## frpm-educational-option-type

Locator: `database_description/frpm.csv#row=12`

```text
column: Educational Option Type
description: Educational Option Type
data format: text
```

## frpm-nslp-provision-status

Locator: `database_description/frpm.csv#row=13`

```text
column: NSLP Provision Status
description: NSLP Provision Status
data format: text
```

## frpm-charter-school-y-n

Locator: `database_description/frpm.csv#row=14`

```text
column: Charter School (Y/N)
description: Charter School (Y/N)
data format: integer
value description: 0: N;
1: Y
```

## frpm-charter-school-number

Locator: `database_description/frpm.csv#row=15`

```text
column: Charter School Number
description: Charter School Number
data format: text
```

## frpm-charter-funding-type

Locator: `database_description/frpm.csv#row=16`

```text
column: Charter Funding Type
description: Charter Funding Type
data format: text
```

## frpm-irc

Locator: `database_description/frpm.csv#row=17`

```text
column: IRC
data format: integer
value description: Not useful
```

## frpm-low-grade

Locator: `database_description/frpm.csv#row=18`

```text
column: Low Grade
description: Low Grade
data format: text
```

## frpm-high-grade

Locator: `database_description/frpm.csv#row=19`

```text
column: High Grade
description: High Grade
data format: text
```

## frpm-enrollment-k-12

Locator: `database_description/frpm.csv#row=20`

```text
column: Enrollment (K-12)
description: Enrollment (K-12)
data format: real
value description: commonsense evidence:

K-12: 1st grade - 12nd grade
```

## frpm-free-meal-count-k-12

Locator: `database_description/frpm.csv#row=21`

```text
column: Free Meal Count (K-12)
description: Free Meal Count (K-12)
data format: real
value description: commonsense evidence:

eligible free rate = Free Meal Count / Enrollment
```

## frpm-percent-eligible-free-k-12

Locator: `database_description/frpm.csv#row=22`

```text
column: Percent (%) Eligible Free (K-12)
data format: real
```

## frpm-frpm-count-k-12

Locator: `database_description/frpm.csv#row=23`

```text
column: FRPM Count (K-12)
description: Free or Reduced Price Meal Count (K-12)
data format: real
value description: commonsense evidence:

eligible FRPM rate = FRPM / Enrollment
```

## frpm-percent-eligible-frpm-k-12

Locator: `database_description/frpm.csv#row=24`

```text
column: Percent (%) Eligible FRPM (K-12)
data format: real
```

## frpm-enrollment-ages-5-17

Locator: `database_description/frpm.csv#row=25`

```text
column: Enrollment (Ages 5-17)
description: Enrollment (Ages 5-17)
data format: real
```

## frpm-free-meal-count-ages-5-17

Locator: `database_description/frpm.csv#row=26`

```text
column: Free Meal Count (Ages 5-17)
description: Free Meal Count (Ages 5-17)
data format: real
value description: commonsense evidence:

eligible free rate = Free Meal Count / Enrollment
```

## frpm-percent-eligible-free-ages-5-17

Locator: `database_description/frpm.csv#row=27`

```text
column: Percent (%) Eligible Free (Ages 5-17)
data format: real
```

## frpm-frpm-count-ages-5-17

Locator: `database_description/frpm.csv#row=28`

```text
column: FRPM Count (Ages 5-17)
data format: real
```

## frpm-percent-eligible-frpm-ages-5-17

Locator: `database_description/frpm.csv#row=29`

```text
column: Percent (%) Eligible FRPM (Ages 5-17)
data format: real
```

## frpm-2013-14-calpads-fall-1-certification-status

Locator: `database_description/frpm.csv#row=30`

```text
column: 2013-14 CALPADS Fall 1 Certification Status
description: 2013-14 CALPADS Fall 1 Certification Status
data format: integer
```

## satscores-cds

Locator: `database_description/satscores.csv#row=2`

```text
column: cds
description: California Department Schools
data format: text
```

## satscores-rtype

Locator: `database_description/satscores.csv#row=3`

```text
column: rtype
description: rtype
data format: text
value description: unuseful
```

## satscores-sname

Locator: `database_description/satscores.csv#row=4`

```text
column: sname
expanded name: school name
description: school name
data format: text
```

## satscores-dname

Locator: `database_description/satscores.csv#row=5`

```text
column: dname
expanded name: district name
description: district segment
data format: text
```

## satscores-cname

Locator: `database_description/satscores.csv#row=6`

```text
column: cname
expanded name: county name
description: county name
data format: text
```

## satscores-enroll12

Locator: `database_description/satscores.csv#row=7`

```text
column: enroll12
expanded name: enrollment (1st-12nd grade)
description: enrollment (1st-12nd grade)
data format: integer
```

## satscores-numtsttakr

Locator: `database_description/satscores.csv#row=8`

```text
column: NumTstTakr
expanded name: Number of Test Takers
description: Number of Test Takers in this school
data format: integer
value description: number of test takers in each school
```

## satscores-avgscrread

Locator: `database_description/satscores.csv#row=9`

```text
column: AvgScrRead
expanded name: average scores in Reading
description: average scores in Reading
data format: integer
value description: average scores in Reading
```

## satscores-avgscrmath

Locator: `database_description/satscores.csv#row=10`

```text
column: AvgScrMath
expanded name: average scores in Math
description: average scores in Math
data format: integer
value description: average scores in Math
```

## satscores-avgscrwrite

Locator: `database_description/satscores.csv#row=11`

```text
column: AvgScrWrite
expanded name: average scores in writing
description: average scores in writing
data format: integer
value description: average scores in writing
```

## satscores-numge1500

Locator: `database_description/satscores.csv#row=12`

```text
column: NumGE1500
expanded name: Number of Test Takers Whose Total SAT Scores Are Greater or Equal to 1500
description: Number of Test Takers Whose Total SAT Scores Are Greater or Equal to 1500
data format: integer
value description: Number of Test Takers Whose Total SAT Scores Are Greater or Equal to 1500

commonsense evidence:

Excellence Rate = NumGE1500 / NumTstTakr
```

## schools-cdscode

Locator: `database_description/schools.csv#row=2`

```text
column: CDSCode
expanded name: CDSCode
description: CDSCode
data format: text
```

## schools-ncesdist

Locator: `database_description/schools.csv#row=3`

```text
column: NCESDist
expanded name: National Center for Educational Statistics school district identification number
description: This field represents the 7-digit National Center for Educational Statistics (NCES) school district identification number. The first 2 digits identify the state and the last 5 digits identify the school district. Combined, they make a unique 7-digit ID for each school district.
data format: text
```

## schools-ncesschool

Locator: `database_description/schools.csv#row=4`

```text
column: NCESSchool
expanded name: National Center for Educational Statistics school identification number
description: This field represents the 5-digit NCES school identification number. The NCESSchool combined with the NCESDist form a unique 12-digit ID for each school.
data format: text
```

## schools-statustype

Locator: `database_description/schools.csv#row=5`

```text
column: StatusType
description: This field identifies the status of the district.
data format: text
value description: Definitions of the valid status types are listed below:
·       Active: The district is in operation and providing instructional services.
·       Closed: The district is not in operation and no longer providing instructional services.
·       Merged: The district has combined with another district or districts.
·       Pending: The district has not opened for operation and instructional services yet, but plans to open within the next 9–12 months.
```

## schools-county

Locator: `database_description/schools.csv#row=6`

```text
column: County
description: County name
data format: text
```

## schools-district

Locator: `database_description/schools.csv#row=7`

```text
column: District
description: District
data format: text
```

## schools-school

Locator: `database_description/schools.csv#row=8`

```text
column: School
description: School
data format: text
```

## schools-street

Locator: `database_description/schools.csv#row=9`

```text
column: Street
description: Street
data format: text
```

## schools-streetabr

Locator: `database_description/schools.csv#row=10`

```text
column: StreetAbr
expanded name: street address
description: The abbreviated street address of the school, district, or administrative authority’s physical location.
data format: text
value description: The abbreviated street address of the school, district, or administrative authority’s physical location. Note: Some records (primarily records of closed or retired schools) may not have data in this field.
```

## schools-city

Locator: `database_description/schools.csv#row=11`

```text
column: City
description: City
data format: text
```

## schools-zip

Locator: `database_description/schools.csv#row=12`

```text
column: Zip
description: Zip
data format: text
```

## schools-state

Locator: `database_description/schools.csv#row=13`

```text
column: State
description: State
data format: text
```

## schools-mailstreet

Locator: `database_description/schools.csv#row=14`

```text
column: MailStreet
description: MailStreet
data format: text
value description: The unabbreviated mailing address of the school, district, or administrative authority. Note: 1) Some entities (primarily closed or retired schools) may not have data in this field; 2) Many active entities have not provided a mailing street address. For your convenience we have filled the unpopulated MailStreet cells with Street data.
```

## schools-mailstrabr

Locator: `database_description/schools.csv#row=15`

```text
column: MailStrAbr
expanded name: mailing street address
data format: text
value description: the abbreviated mailing street address of the school, district, or administrative authority.Note: Many active entities have not provided a mailing street address. For your convenience we have filled the unpopulated MailStrAbr cells with StreetAbr data.
```

## schools-mailcity

Locator: `database_description/schools.csv#row=16`

```text
column: MailCity
expanded name: mailing city
data format: text
value description: The city associated with the mailing address of the school, district, or administrative authority. Note: Many entities have not provided a mailing address city. For your convenience we have filled the unpopulated MailCity cells with City data.
```

## schools-mailzip

Locator: `database_description/schools.csv#row=17`

```text
column: MailZip
expanded name: mailing zip
data format: text
value description: The zip code associated with the mailing address of the school, district, or administrative authority. Note: Many entities have not provided a mailing address zip code. For your convenience we have filled the unpopulated MailZip cells with Zip data.
```

## schools-mailstate

Locator: `database_description/schools.csv#row=18`

```text
column: MailState
expanded name: mailing state
data format: text
value description: The state within the mailing address. For your convenience we have filled the unpopulated MailState cells with State data.
```

## schools-phone

Locator: `database_description/schools.csv#row=19`

```text
column: Phone
description: Phone
data format: text
```

## schools-ext

Locator: `database_description/schools.csv#row=20`

```text
column: Ext
expanded name: extension
description: The phone number extension of the school, district, or administrative authority.
data format: text
value description: The phone number extension of the school, district, or administrative authority.
```

## schools-website

Locator: `database_description/schools.csv#row=21`

```text
column: Website
description: The website address of the school, district, or administrative authority.
data format: text
value description: The website address of the school, district, or administrative authority.
```

## schools-opendate

Locator: `database_description/schools.csv#row=22`

```text
column: OpenDate
description: The date the school opened.
data format: date
```

## schools-closeddate

Locator: `database_description/schools.csv#row=23`

```text
column: ClosedDate
description: The date the school closed.
data format: date
```

## schools-charter

Locator: `database_description/schools.csv#row=24`

```text
column: Charter
description: This field identifies a charter school.
data format: integer
value description: The field is coded as follows:

·       1 = The school is a charter

·       0 = The school is not a charter
```

## schools-charternum

Locator: `database_description/schools.csv#row=25`

```text
column: CharterNum
description: The charter school number,
data format: text
value description: 4-digit number assigned to a charter school.
```

## schools-fundingtype

Locator: `database_description/schools.csv#row=26`

```text
column: FundingType
description: Indicates the charter school funding type
data format: text
value description: Values are as follows:

·       Not in CS (California School) funding model

·       Locally funded

·       Directly funded
```

## schools-doc

Locator: `database_description/schools.csv#row=27`

```text
column: DOC
expanded name: District Ownership Code
description: District Ownership Code
data format: text
value description: The District Ownership Code (DOC) is the numeric code used to identify the category of the Administrative Authority.
•       00 - County Office of Education
•       02 – State Board of Education
•       03 – Statewide Benefit Charter
•       31 – State Special Schools
•       34 – Non-school Location*
•       52 – Elementary School District
•       54 – Unified School District
•       56 – High School District
•       98 – Regional Occupational Center/Program (ROC/P)
commonsense evidence:
*Only the California Education Authority has been included in the non-school location category.
```

## schools-doctype

Locator: `database_description/schools.csv#row=28`

```text
column: DOCType
expanded name: The District Ownership Code Type
description: The District Ownership Code Type is the text description of the DOC category.
data format: text
value description: (See text values in DOC field description above)
```

## schools-soc

Locator: `database_description/schools.csv#row=29`

```text
column: SOC
expanded name: School Ownership Code
description: The School Ownership Code is a numeric code used to identify the type of school.
data format: text
value description: •      08 - Preschool      
•       09 – Special Education Schools (Public)
•      11 – Youth Authority Facilities (CEA)
•       13 – Opportunity Schools
•       14 – Juvenile Court Schools
•       15 – Other County or District Programs
•       31 – State Special Schools
•       60 – Elementary School (Public)
•       61 – Elementary School in 1 School District (Public)
•       62 – Intermediate/Middle Schools (Public)
•       63 – Alternative Schools of Choice
•       64 – Junior High Schools (Public)
•       65 – K-12 Schools (Public)
•       66 – High Schools (Public)
•       67 – High Schools in 1 School District (Public)
•       68 – Continuation High Schools
•       69 – District Community Day Schools
•       70 – Adult Education Centers
•       98 – Regional Occupational Center/Program (ROC/P)
```

## schools-soctype

Locator: `database_description/schools.csv#row=30`

```text
column: SOCType
expanded name: School Ownership Code Type
description: The School Ownership Code Type is the text description of the type of school.
data format: text
value description: The School Ownership Code Type is the text description of the type of school.
```

## schools-edopscode

Locator: `database_description/schools.csv#row=31`

```text
column: EdOpsCode
expanded name: Education Option Code
description: The Education Option Code is a short text description of the type of education offered.
data format: text
value description: •      ALTSOC – Alternative School of Choice
•      COMM – County Community School
•       COMMDAY – Community Day School
•       CON – Continuation School
•       JUV – Juvenile Court School
•       OPP – Opportunity School
•       YTH – Youth Authority School
•       SSS – State Special School
•       SPEC – Special Education School
•       TRAD – Traditional
•       ROP – Regional Occupational Program
•       HOMHOS – Home and Hospital
•       SPECON – District Consortia Special Education School
```

## schools-edopsname

Locator: `database_description/schools.csv#row=32`

```text
column: EdOpsName
expanded name: Educational Option Name
description: Educational Option Name
data format: text
value description: The Educational Option Name is the long text description of the type of education being offered.
```

## schools-eilcode

Locator: `database_description/schools.csv#row=33`

```text
column: EILCode
expanded name: Educational Instruction Level Code
description: The Educational Instruction Level Code is a short text description of the institution's type relative to the grade range served.
data format: text
value description: •       A – Adult
•       ELEM – Elementary
•       ELEMHIGH – Elementary-High Combination
•       HS – High School
•       INTMIDJR – Intermediate/Middle/Junior High
•       PS – Preschool
•       UG – Ungraded
```

## schools-eilname

Locator: `database_description/schools.csv#row=34`

```text
column: EILName
expanded name: Educational Instruction Level Name
description: The Educational Instruction Level Name is the long text description of the institution’s type relative to the grade range served.
data format: text
value description: The Educational Instruction Level Name is the long text description of the institution’s type relative to the grade range served.
```

## schools-gsoffered

Locator: `database_description/schools.csv#row=35`

```text
column: GSoffered
expanded name: grade span offered
description: The grade span offered is the lowest grade and the highest grade offered or supported by the school, district, or administrative authority. This field might differ from the grade span served as reported in the most recent certified California Longitudinal Pupil Achievement (CALPADS) Fall 1 data collection.
data format: text
value description: For example XYZ School might display the following data:

GSoffered = P–Adult

GSserved = K–12
```

## schools-gsserved

Locator: `database_description/schools.csv#row=36`

```text
column: GSserved
expanded name: grade span served.
description: It is the lowest grade and the highest grade of student enrollment as reported in the most recent certified CALPADS Fall 1 data collection. Only K–12 enrollment is reported through CALPADS. This field may differ from the grade span offered.
data format: text
value description: commonsense evidence:

1.     Only K–12 enrollment is reported through CALPADS

2.     Note: Special programs at independent study, alternative education, and special education schools will often exceed the typical grade span for schools of that type
```

## schools-virtual

Locator: `database_description/schools.csv#row=37`

```text
column: Virtual
description: This field identifies the type of virtual instruction offered by the school. Virtual instruction is instruction in which students and teachers are separated by time and/or location, and interaction occurs via computers and/or telecommunications technologies.
data format: text
value description: The field is coded as follows:

·       F = Exclusively Virtual – The school has no physical building where students meet with each other or with teachers, all instruction is virtual.

·       V = Primarily Virtual – The school focuses on a systematic program of virtual instruction but includes some physical meetings among students or with teachers.

·       C = Primarily Classroom – The school offers virtual courses but virtual instruction is not the primary means of instruction.

·       N = Not Virtual – The school does not offer any virtual instruction.

·       P = Partial Virtual – The school offers some, but not all, instruction through virtual instruction. Note: This value was retired and replaced with the Primarily Virtual and Primarily Classroom values beginning with the 2016–17 school year.
```

## schools-magnet

Locator: `database_description/schools.csv#row=38`

```text
column: Magnet
description: This field identifies whether a school is a magnet school and/or provides a magnet program.
data format: integer
value description: The field is coded as follows:

·       1 = Magnet - The school is a magnet school and/or offers a magnet program.

·       0 = Not Magnet - The school is not a magnet school and/or does not offer a magnet program.

commonsense evidence:

Note: Preschools and adult education centers do not contain a magnet school indicator.
```

## schools-latitude

Locator: `database_description/schools.csv#row=39`

```text
column: Latitude
description: The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the equator measured north to south.
data format: real
value description: The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the equator measured north to south.
```

## schools-longitude

Locator: `database_description/schools.csv#row=40`

```text
column: Longitude
description: The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the prime meridian (Greenwich, England) measured from west to east.
data format: real
value description: The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the prime meridian (Greenwich, England) measured from west to east.
```

## schools-admfname1

Locator: `database_description/schools.csv#row=41`

```text
column: AdmFName1
expanded name: administrator's first name
description: administrator's first name
data format: text
value description: The superintendent’s or principal’s first name.

commonsense evidence:

Only active and pending districts and schools will display administrator information, if applicable.
```

## schools-admlname1

Locator: `database_description/schools.csv#row=42`

```text
column: AdmLName1
expanded name: administrator's last name
description: administrator's last name
data format: text
value description: The superintendent’s or principal’s last name.

commonsense evidence:
Only active and pending districts and schools will display administrator information, if applicable.
```

## schools-admemail1

Locator: `database_description/schools.csv#row=43`

```text
column: AdmEmail1
expanded name: administrator's email address
description: administrator's email address
data format: text
value description: The superintendent’s or principal’s email address.

commonsense evidence:

Only active and pending districts and schools will display administrator information, if applicable.
```

## schools-admfname2

Locator: `database_description/schools.csv#row=44`

```text
column: AdmFName2
data format: text
value description: SAME as 1
```

## schools-admlname2

Locator: `database_description/schools.csv#row=45`

```text
column: AdmLName2
data format: text
```

## schools-admemail2

Locator: `database_description/schools.csv#row=46`

```text
column: AdmEmail2
data format: text
```

## schools-admfname3

Locator: `database_description/schools.csv#row=47`

```text
column: AdmFName3
data format: text
value description: not useful
```

## schools-admlname3

Locator: `database_description/schools.csv#row=48`

```text
column: AdmLName3
data format: text
value description: not useful
```

## schools-admemail3

Locator: `database_description/schools.csv#row=49`

```text
column: AdmEmail3
data format: text
value description: not useful
```

## schools-lastupdate

Locator: `database_description/schools.csv#row=50`

```text
column: LastUpdate
data format: date
value description: when is this record updated last time
```
