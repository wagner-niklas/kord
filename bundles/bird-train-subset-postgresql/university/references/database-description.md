---
type: reference
title: Database description files
description: The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/university/
'@id': references/database-description
'@type': Reference
isPartOf: ./
page: references/database-description.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: benchmark-database-description
lifecycle: accepted
passage:
- '@id': references/database-description#country-id
  '@type': Passage
  locator: database_description/country.csv#row=2
  text: 'column: id

    expanded name: id

    description: unique id number identifying country

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 8999fd5e369e6cd00c2599351767f6f2366168c0577b3560961b79c7f4cb3bba
  passageSha256: 5b674d4d0828220e62fd422926806bf87a417a7187b0c65dd8a5321392d24596
  label: 'Database description files: country-id'
- '@id': references/database-description#country-country-name
  '@type': Passage
  locator: database_description/country.csv#row=3
  text: 'column: country_name

    expanded name: country name

    description: the name of the country

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 8999fd5e369e6cd00c2599351767f6f2366168c0577b3560961b79c7f4cb3bba
  passageSha256: 701d7cab1386a8702f30eba3ce93697128e15dfd73f4bb66cdaad8627c946ce3
  label: 'Database description files: country-country-name'
- '@id': references/database-description#ranking-criteria-id
  '@type': Passage
  locator: database_description/ranking_criteria.csv#row=2
  text: 'column: id

    expanded name: id

    description: unique id number identifying ranking criteria

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: a607d52df0b7afd0cc090a383c506f93e3736ebea9958ec3b5247cda4f9c4a20
  passageSha256: 3281645c297e7d2a32bd60e8406e60fe037691333b7457371528eee29de88b53
  label: 'Database description files: ranking-criteria-id'
- '@id': references/database-description#ranking-criteria-ranking-system-id
  '@type': Passage
  locator: database_description/ranking_criteria.csv#row=3
  text: 'column: ranking_system_id

    expanded name: ranking system id

    description: id number identifying ranking system

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: a607d52df0b7afd0cc090a383c506f93e3736ebea9958ec3b5247cda4f9c4a20
  passageSha256: dd15c2a6a4b0ab72d18f94e41f76337fa9642d0e0887b97a98ccf25e2adedf02
  label: 'Database description files: ranking-criteria-ranking-system-id'
- '@id': references/database-description#ranking-criteria-criteria-name
  '@type': Passage
  locator: database_description/ranking_criteria.csv#row=4
  text: 'column: criteria_name

    expanded name: criteria name

    description: name of the criteria

    data format: text'
  textKind: csv-row-fields
  sourceVersion: a607d52df0b7afd0cc090a383c506f93e3736ebea9958ec3b5247cda4f9c4a20
  passageSha256: dfd0621f8dc3ef3c53bb7a55b3582e1e959d1d93ec19d7df10fd03eb95581838
  label: 'Database description files: ranking-criteria-criteria-name'
- '@id': references/database-description#ranking-system-id
  '@type': Passage
  locator: database_description/ranking_system.csv#row=2
  text: 'column: id

    expanded name: id

    description: unique id number identifying ranking system

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: f336676ce445c6b4f2909270bffec46be225ff5f8df725aca5f52fdd5f33035f
  passageSha256: a62c931071e500a6c339fd9c7782609e17335beb586763c73ac7a622cbf48557
  label: 'Database description files: ranking-system-id'
- '@id': references/database-description#ranking-system-system-name
  '@type': Passage
  locator: database_description/ranking_system.csv#row=3
  text: 'column: system_name

    expanded name: system name

    description: id number identifying ranking system

    data format: text'
  textKind: csv-row-fields
  sourceVersion: f336676ce445c6b4f2909270bffec46be225ff5f8df725aca5f52fdd5f33035f
  passageSha256: c48a44e7265d288b2645cf6b773e7949121308a87ef43a564f15faf599ef41cf
  label: 'Database description files: ranking-system-system-name'
- '@id': references/database-description#university-id
  '@type': Passage
  locator: database_description/university.csv#row=2
  text: 'column: id

    expanded name: id

    description: unique id number identifying university

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 067675f1655db47b127508bdb99535635eddde143d2ce3486fa1ac24adb859a9
  passageSha256: 4385c9dcc8c3a014df4fc9532d9d87ea70162aabc5416a1fdbe991d6e1a49103
  label: 'Database description files: university-id'
- '@id': references/database-description#university-country-id
  '@type': Passage
  locator: database_description/university.csv#row=3
  text: 'column: country_id

    expanded name: country id

    description: the country where the university locates

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 067675f1655db47b127508bdb99535635eddde143d2ce3486fa1ac24adb859a9
  passageSha256: 880eb30928bfdaffad0e9849bcdb57a7297b8da5573a0d882fff1d7854cf9c7b
  label: 'Database description files: university-country-id'
- '@id': references/database-description#university-university-name
  '@type': Passage
  locator: database_description/university.csv#row=4
  text: 'column: university_name

    expanded name: university name

    description: name of the university

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 067675f1655db47b127508bdb99535635eddde143d2ce3486fa1ac24adb859a9
  passageSha256: 27573d210555e81737a684d7a70015f383cad4595b2c9cb1e2b984634e9188cc
  label: 'Database description files: university-university-name'
- '@id': references/database-description#university-ranking-year-university-id
  '@type': Passage
  locator: database_description/university_ranking_year.csv#row=2
  text: 'column: university_id

    expanded name: university id

    description: the id of the university

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: b6b2b55cb8be825994b7611d789192e5052d735288bba6679672cfde223f5923
  passageSha256: 77904072e6358d2cd223e2bcf6b4a5b68cd86b3e49f183d31670bc8c8be3c938
  label: 'Database description files: university-ranking-year-university-id'
- '@id': references/database-description#university-ranking-year-ranking-criteria-id
  '@type': Passage
  locator: database_description/university_ranking_year.csv#row=3
  text: 'column: ranking_criteria_id

    expanded name: ranking criteria id

    description: the id of the ranking criteria

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: b6b2b55cb8be825994b7611d789192e5052d735288bba6679672cfde223f5923
  passageSha256: 845ae16179e59f52826d299df65db3ca955685aa62cdd4e30d3453278101b3e6
  label: 'Database description files: university-ranking-year-ranking-criteria-id'
- '@id': references/database-description#university-ranking-year-year
  '@type': Passage
  locator: database_description/university_ranking_year.csv#row=4
  text: 'column: year

    description: ranking year

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: b6b2b55cb8be825994b7611d789192e5052d735288bba6679672cfde223f5923
  passageSha256: 6691de313a4869355e9da7778e9778f4c6a7aa863fd95e7ff10a9ccdc5478e38
  label: 'Database description files: university-ranking-year-year'
- '@id': references/database-description#university-ranking-year-score
  '@type': Passage
  locator: database_description/university_ranking_year.csv#row=5
  text: 'column: score

    description: ranking score

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: b6b2b55cb8be825994b7611d789192e5052d735288bba6679672cfde223f5923
  passageSha256: 5298ed5aacc976d57916e971bf6a42ab8cede561063fe5d1356fd585efb04cfc
  label: 'Database description files: university-ranking-year-score'
- '@id': references/database-description#university-year-university-id
  '@type': Passage
  locator: database_description/university_year.csv#row=2
  text: 'column: university_id

    expanded name: university id

    description: id of the university

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: cca18a4b447eed487b29257be7cb8ef3e68d74cf3d2bafbda79d1ad3a3f87abd
  passageSha256: 17d9b819bf5968e9b07b4365030f9860a2586eb5313122fad3498b2958b44b94
  label: 'Database description files: university-year-university-id'
- '@id': references/database-description#university-year-year
  '@type': Passage
  locator: database_description/university_year.csv#row=3
  text: 'column: year

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: cca18a4b447eed487b29257be7cb8ef3e68d74cf3d2bafbda79d1ad3a3f87abd
  passageSha256: f27c7b6e6d0730baeb818ac4f9951fcc137b3616d6d45873016b2544b87de100
  label: 'Database description files: university-year-year'
- '@id': references/database-description#university-year-num-students
  '@type': Passage
  locator: database_description/university_year.csv#row=4
  text: 'column: num_students

    expanded name: number of students

    description: the total number of students for the year

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: cca18a4b447eed487b29257be7cb8ef3e68d74cf3d2bafbda79d1ad3a3f87abd
  passageSha256: 922fe02c7af84bb4282fd24268e4e990d1e7bf3cb48d5f9b5da1967a6fa24df2
  label: 'Database description files: university-year-num-students'
- '@id': references/database-description#university-year-student-staff-ratio
  '@type': Passage
  locator: database_description/university_year.csv#row=5
  text: 'column: student_staff_ratio

    expanded name: student staff ratio

    data format: real

    value description: commonsense evidence: student_staff_ratio = number of students / number of staff'
  textKind: csv-row-fields
  sourceVersion: cca18a4b447eed487b29257be7cb8ef3e68d74cf3d2bafbda79d1ad3a3f87abd
  passageSha256: 12604dbdfbc8885f7389158d1ffc251f11788248e4701cececb080a55339ab7a
  label: 'Database description files: university-year-student-staff-ratio'
- '@id': references/database-description#university-year-pct-international-students
  '@type': Passage
  locator: database_description/university_year.csv#row=6
  text: 'column: pct_international_students

    expanded name: pct internation student

    description: the percentage of international students among all students

    data format: real

    value description: commonsense evidence: pct_international_student = number of interbational students / number of students'
  textKind: csv-row-fields
  sourceVersion: cca18a4b447eed487b29257be7cb8ef3e68d74cf3d2bafbda79d1ad3a3f87abd
  passageSha256: 5f4218294f908fc0fc20de781e92b144887e410cfa7cbf8573e7b69d3b86ca95
  label: 'Database description files: university-year-pct-international-students'
- '@id': references/database-description#university-year-pct-female-students
  '@type': Passage
  locator: database_description/university_year.csv#row=7
  text: 'column: pct_female_students

    expanded name: pct female students

    description: the percentage of female students

    data format: real

    value description: commonsense evidence: pct_female_students = number of female students / number of students'
  textKind: csv-row-fields
  sourceVersion: cca18a4b447eed487b29257be7cb8ef3e68d74cf3d2bafbda79d1ad3a3f87abd
  passageSha256: 66b3ec6ac0c4791f4a29c3efd4a211fe87d6a3258ec32ab3cd3755043bb8e281
  label: 'Database description files: university-year-pct-female-students'
---

# Database description files

## country-id

Locator: `database_description/country.csv#row=2`

```text
column: id
expanded name: id
description: unique id number identifying country
data format: integer
```

## country-country-name

Locator: `database_description/country.csv#row=3`

```text
column: country_name
expanded name: country name
description: the name of the country
data format: text
```

## ranking-criteria-id

Locator: `database_description/ranking_criteria.csv#row=2`

```text
column: id
expanded name: id
description: unique id number identifying ranking criteria
data format: integer
```

## ranking-criteria-ranking-system-id

Locator: `database_description/ranking_criteria.csv#row=3`

```text
column: ranking_system_id
expanded name: ranking system id
description: id number identifying ranking system
data format: integer
```

## ranking-criteria-criteria-name

Locator: `database_description/ranking_criteria.csv#row=4`

```text
column: criteria_name
expanded name: criteria name
description: name of the criteria
data format: text
```

## ranking-system-id

Locator: `database_description/ranking_system.csv#row=2`

```text
column: id
expanded name: id
description: unique id number identifying ranking system
data format: integer
```

## ranking-system-system-name

Locator: `database_description/ranking_system.csv#row=3`

```text
column: system_name
expanded name: system name
description: id number identifying ranking system
data format: text
```

## university-id

Locator: `database_description/university.csv#row=2`

```text
column: id
expanded name: id
description: unique id number identifying university
data format: integer
```

## university-country-id

Locator: `database_description/university.csv#row=3`

```text
column: country_id
expanded name: country id
description: the country where the university locates
data format: text
```

## university-university-name

Locator: `database_description/university.csv#row=4`

```text
column: university_name
expanded name: university name
description: name of the university
data format: text
```

## university-ranking-year-university-id

Locator: `database_description/university_ranking_year.csv#row=2`

```text
column: university_id
expanded name: university id
description: the id of the university
data format: integer
```

## university-ranking-year-ranking-criteria-id

Locator: `database_description/university_ranking_year.csv#row=3`

```text
column: ranking_criteria_id
expanded name: ranking criteria id
description: the id of the ranking criteria
data format: integer
```

## university-ranking-year-year

Locator: `database_description/university_ranking_year.csv#row=4`

```text
column: year
description: ranking year
data format: integer
```

## university-ranking-year-score

Locator: `database_description/university_ranking_year.csv#row=5`

```text
column: score
description: ranking score
data format: integer
```

## university-year-university-id

Locator: `database_description/university_year.csv#row=2`

```text
column: university_id
expanded name: university id
description: id of the university
data format: integer
```

## university-year-year

Locator: `database_description/university_year.csv#row=3`

```text
column: year
data format: integer
```

## university-year-num-students

Locator: `database_description/university_year.csv#row=4`

```text
column: num_students
expanded name: number of students
description: the total number of students for the year
data format: integer
```

## university-year-student-staff-ratio

Locator: `database_description/university_year.csv#row=5`

```text
column: student_staff_ratio
expanded name: student staff ratio
data format: real
value description: commonsense evidence: student_staff_ratio = number of students / number of staff
```

## university-year-pct-international-students

Locator: `database_description/university_year.csv#row=6`

```text
column: pct_international_students
expanded name: pct internation student
description: the percentage of international students among all students
data format: real
value description: commonsense evidence: pct_international_student = number of interbational students / number of students
```

## university-year-pct-female-students

Locator: `database_description/university_year.csv#row=7`

```text
column: pct_female_students
expanded name: pct female students
description: the percentage of female students
data format: real
value description: commonsense evidence: pct_female_students = number of female students / number of students
```
