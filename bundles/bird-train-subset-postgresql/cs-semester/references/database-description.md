---
type: reference
title: Database description files
description: The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cs-semester/
'@id': references/database-description
'@type': Reference
isPartOf: ./
page: references/database-description.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: benchmark-database-description
lifecycle: accepted
passage:
- '@id': references/database-description#ra-student-id
  '@type': Passage
  locator: database_description/RA.csv#row=2
  text: 'column: student_id

    expanded name: student id

    description: the id numbe representing each student

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 68401fdfc13c132cb221736fc0a78bafeca1d1a6d6f56b5a5ffeebbcabb6094b
  passageSha256: 441976e83f59f4520ebe66d3163a18b78e124a36dee9af66db0cba8b4d84549f
  label: 'Database description files: ra-student-id'
- '@id': references/database-description#ra-capability
  '@type': Passage
  locator: database_description/RA.csv#row=3
  text: 'column: capability

    description: the capability of student on research

    (Evaluated by the professor)

    data format: integer

    value description: higher --> higher research ability / capability'
  textKind: csv-row-fields
  sourceVersion: 68401fdfc13c132cb221736fc0a78bafeca1d1a6d6f56b5a5ffeebbcabb6094b
  passageSha256: 8a3053aae148ee2c694cb5817bc20165782e5aa7221d0d5bf0e2092027582cd0
  label: 'Database description files: ra-capability'
- '@id': references/database-description#ra-prof-id
  '@type': Passage
  locator: database_description/RA.csv#row=4
  text: 'column: prof_id

    expanded name: professor id

    description: professor who advises this student

    data format: integer

    value description: this value may be repetitive since one professor may advise many students in this semester

    commonsense evidence:

    if a professor advise > 2 students in this semester, it means this professor''s research work is heavy

    or: this professor''s popularity on research is higher'
  textKind: csv-row-fields
  sourceVersion: 68401fdfc13c132cb221736fc0a78bafeca1d1a6d6f56b5a5ffeebbcabb6094b
  passageSha256: ebbf8a8384253278ac0c16e694888524e86ead9a495b0fda5738cd1547c24718
  label: 'Database description files: ra-prof-id'
- '@id': references/database-description#ra-salary
  '@type': Passage
  locator: database_description/RA.csv#row=5
  text: 'column: salary

    description: the salary of this student.

    data format: text

    value description: med: average salary

    high: higher salary than others

    low: lower salary

    free: unpaid RA'
  textKind: csv-row-fields
  sourceVersion: 68401fdfc13c132cb221736fc0a78bafeca1d1a6d6f56b5a5ffeebbcabb6094b
  passageSha256: 19380c9460694c7ecc585616df6260e5159eb1bab4900660dce588ef39e84912
  label: 'Database description files: ra-salary'
- '@id': references/database-description#course-course-id
  '@type': Passage
  locator: database_description/course.csv#row=2
  text: 'column: course_id

    expanded name: course id

    description: unique id representing the course

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 2d608e3ccf20d0cee304318df5051c6e8189bcf313ddcd53f9be41cf2479d4b2
  passageSha256: 3e88f5f300f2843adaaf71735594487b0fcd2e030638f522177d3f3cdd183a76
  label: 'Database description files: course-course-id'
- '@id': references/database-description#course-name
  '@type': Passage
  locator: database_description/course.csv#row=3
  text: 'column: name

    description: name of the course

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 2d608e3ccf20d0cee304318df5051c6e8189bcf313ddcd53f9be41cf2479d4b2
  passageSha256: cfb3feaa0fe765e911829d334eeaba4c29582f59219083cd565d3d35941adf27
  label: 'Database description files: course-name'
- '@id': references/database-description#course-credit
  '@type': Passage
  locator: database_description/course.csv#row=4
  text: 'column: credit

    description: credit of the course

    data format: integer

    value description: commonsense evidence:

    higher means more important'
  textKind: csv-row-fields
  sourceVersion: 2d608e3ccf20d0cee304318df5051c6e8189bcf313ddcd53f9be41cf2479d4b2
  passageSha256: 648a45abc02c6beb96d19cd4e7c6b5b9baf69936cff38addb961d9e3ade7e515
  label: 'Database description files: course-credit'
- '@id': references/database-description#course-diff
  '@type': Passage
  locator: database_description/course.csv#row=5
  text: 'column: diff

    expanded name: difficulty

    description: difficulty of the course

    data format: integer

    value description: commonsense evidence:

    higher --> more difficult

    smaller --> less difficult'
  textKind: csv-row-fields
  sourceVersion: 2d608e3ccf20d0cee304318df5051c6e8189bcf313ddcd53f9be41cf2479d4b2
  passageSha256: 602e8fadcd398160e2a3d6b27b9363ab9a651823dbaf10735b39836447eb12ca
  label: 'Database description files: course-diff'
- '@id': references/database-description#prof-prof-id
  '@type': Passage
  locator: database_description/prof.csv#row=2
  text: 'column: prof_id

    expanded name: professor id

    description: unique id for professors

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: eecee2b6cfef55a3da8945bf65562d5a0bb877637f85153b6d4bc8b1a0c7ffe6
  passageSha256: 9dfed94be17352983ba98b76d09bd8f9a5ccb81da92ffb2ed82beea1c70825b5
  label: 'Database description files: prof-prof-id'
- '@id': references/database-description#prof-gender
  '@type': Passage
  locator: database_description/prof.csv#row=3
  text: 'column: gender

    expanded name: gender

    description: gender of the professor

    data format: text'
  textKind: csv-row-fields
  sourceVersion: eecee2b6cfef55a3da8945bf65562d5a0bb877637f85153b6d4bc8b1a0c7ffe6
  passageSha256: 3b3873b36d9157bb03bc45e92ef11a5cbc02e2c93555d591e3cc846cd036ebb7
  label: 'Database description files: prof-gender'
- '@id': references/database-description#prof-first-name
  '@type': Passage
  locator: database_description/prof.csv#row=4
  text: 'column: first_name

    expanded name: first name

    description: the first name of the professor

    data format: text'
  textKind: csv-row-fields
  sourceVersion: eecee2b6cfef55a3da8945bf65562d5a0bb877637f85153b6d4bc8b1a0c7ffe6
  passageSha256: fcda3f2edfb44268d42c702c70db7e5560a4dce129d61dfe87f6fac4763e79db
  label: 'Database description files: prof-first-name'
- '@id': references/database-description#prof-last-name
  '@type': Passage
  locator: database_description/prof.csv#row=5
  text: 'column: last_name

    expanded name: last name

    description: the last name of the professor

    data format: text

    value description: commonsense evidence:

    full name: first name, last name'
  textKind: csv-row-fields
  sourceVersion: eecee2b6cfef55a3da8945bf65562d5a0bb877637f85153b6d4bc8b1a0c7ffe6
  passageSha256: c8c395372dede3ebae4a5dcb63d3ee8abe759f2c844b2ef0969d47159d08038d
  label: 'Database description files: prof-last-name'
- '@id': references/database-description#prof-email
  '@type': Passage
  locator: database_description/prof.csv#row=6
  text: 'column: email

    description: email of the professor

    data format: text'
  textKind: csv-row-fields
  sourceVersion: eecee2b6cfef55a3da8945bf65562d5a0bb877637f85153b6d4bc8b1a0c7ffe6
  passageSha256: 79338d19a4e899b229e39dcee2a60dc4263f583e06a52fa3519ac34714cc5606
  label: 'Database description files: prof-email'
- '@id': references/database-description#prof-popularity
  '@type': Passage
  locator: database_description/prof.csv#row=7
  text: 'column: popularity

    description: popularity of the professor

    data format: integer

    value description: commonsense evidence:

    higher --> more popular'
  textKind: csv-row-fields
  sourceVersion: eecee2b6cfef55a3da8945bf65562d5a0bb877637f85153b6d4bc8b1a0c7ffe6
  passageSha256: 0864b60bd0ea92b8fd59ba80b77b22b2b0b7436d09f7cc85765b117f5c936da5
  label: 'Database description files: prof-popularity'
- '@id': references/database-description#prof-teachingability
  '@type': Passage
  locator: database_description/prof.csv#row=8
  text: 'column: teachingability

    expanded name: teaching ability

    description: the teaching ability of the professor

    data format: integer

    value description: commonsense evidence:

    higher --> more teaching ability, his / her lectures may have better quality'
  textKind: csv-row-fields
  sourceVersion: eecee2b6cfef55a3da8945bf65562d5a0bb877637f85153b6d4bc8b1a0c7ffe6
  passageSha256: f574ef67d6cf9c587c6e7631063a42ad87b43ebb9252559bb4cee808a2b96717
  label: 'Database description files: prof-teachingability'
- '@id': references/database-description#prof-graduate-from
  '@type': Passage
  locator: database_description/prof.csv#row=9
  text: 'column: graduate_from

    expanded name: graduate from

    description: the school where the professor graduated from

    data format: text'
  textKind: csv-row-fields
  sourceVersion: eecee2b6cfef55a3da8945bf65562d5a0bb877637f85153b6d4bc8b1a0c7ffe6
  passageSha256: a20bfb17c05c479258ee534cd2a02f95052236ef7ad4cc86adaba18c02de0888
  label: 'Database description files: prof-graduate-from'
- '@id': references/database-description#registration-course-id
  '@type': Passage
  locator: database_description/registration.csv#row=2
  text: 'column: course_id

    expanded name: course id

    description: the id of courses

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 84e75d546d6d4cbcf8a0512501585cebba7d9abd102f4ccb660344921f5ac3be
  passageSha256: a2819db3e59ad3a6caf574eefa6b8f8415eee4f625e772f3fb73925370175147
  label: 'Database description files: registration-course-id'
- '@id': references/database-description#registration-student-id
  '@type': Passage
  locator: database_description/registration.csv#row=3
  text: 'column: student_id

    expanded name: student id

    description: the id of students

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 84e75d546d6d4cbcf8a0512501585cebba7d9abd102f4ccb660344921f5ac3be
  passageSha256: 7c8e6fd5ab21b42d221190af9a11cfc6f66aa04459bc24bf16506f1a8f939879
  label: 'Database description files: registration-student-id'
- '@id': references/database-description#registration-grade
  '@type': Passage
  locator: database_description/registration.csv#row=4
  text: 'column: grade

    description: the grades that the students acquire in this course

    data format: text

    value description: commonsense evidence:

    • A: excellent -- 4

    • B: good -- 3

    • C: fair -- 2

    • D: poorly pass -- 1

    • null or empty: this student fails to pass this course

    • gpa of students for this semester = sum (credits x grade) / sum (credits)'
  textKind: csv-row-fields
  sourceVersion: 84e75d546d6d4cbcf8a0512501585cebba7d9abd102f4ccb660344921f5ac3be
  passageSha256: 330d16dfa068cf903fbfc3cd1c909c3d59c4a9fee14abbb86f17928c386c86b8
  label: 'Database description files: registration-grade'
- '@id': references/database-description#registration-sat
  '@type': Passage
  locator: database_description/registration.csv#row=5
  text: 'column: sat

    expanded name: satisfying degree

    description: student satisfaction with the course

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 84e75d546d6d4cbcf8a0512501585cebba7d9abd102f4ccb660344921f5ac3be
  passageSha256: d2a8abeb62078c4079675f63002c1b30932b36fad54a3c9dfc46e45979b6676c
  label: 'Database description files: registration-sat'
- '@id': references/database-description#student-student-id
  '@type': Passage
  locator: database_description/student.csv#row=2
  text: 'column: student_id

    expanded name: student id

    description: the unique id to identify students

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 0752a3cf62f04a0fd3d6294a01d840200dfe855dfdf821f16763e4538b54a8eb
  passageSha256: 65ba7a770e20465c242d89973d8e7afa721e9c106806756767f25877f0a1f5d0
  label: 'Database description files: student-student-id'
- '@id': references/database-description#student-f-name
  '@type': Passage
  locator: database_description/student.csv#row=3
  text: 'column: f_name

    expanded name: first name

    description: the first name of the student

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 0752a3cf62f04a0fd3d6294a01d840200dfe855dfdf821f16763e4538b54a8eb
  passageSha256: 0ee31d9416e3dc3efafc7897a5283ed866afbee6b2e05674bb6acf9c676f4000
  label: 'Database description files: student-f-name'
- '@id': references/database-description#student-l-name
  '@type': Passage
  locator: database_description/student.csv#row=4
  text: 'column: l_name

    expanded name: last name

    description: the last name of the student

    data format: text

    value description: commonsense evidence:

    full name: f_name, l_name'
  textKind: csv-row-fields
  sourceVersion: 0752a3cf62f04a0fd3d6294a01d840200dfe855dfdf821f16763e4538b54a8eb
  passageSha256: 9cf9775e84b7be9c41d01f0eeaa3287c5e63b3b9c83623708336376d142c1c54
  label: 'Database description files: student-l-name'
- '@id': references/database-description#student-phone-number
  '@type': Passage
  locator: database_description/student.csv#row=5
  text: 'column: phone_number

    expanded name: phone number

    description: phone number

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 0752a3cf62f04a0fd3d6294a01d840200dfe855dfdf821f16763e4538b54a8eb
  passageSha256: da436b75794ac69534b4b01983784e0e92b3a2669493839b78af44f037fb6db3
  label: 'Database description files: student-phone-number'
- '@id': references/database-description#student-email
  '@type': Passage
  locator: database_description/student.csv#row=6
  text: 'column: email

    description: email

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 0752a3cf62f04a0fd3d6294a01d840200dfe855dfdf821f16763e4538b54a8eb
  passageSha256: 601d36b8c7b0c5a7528c015cfc4a13df61f0e7c69313313c235c24347027cf1c
  label: 'Database description files: student-email'
- '@id': references/database-description#student-intelligence
  '@type': Passage
  locator: database_description/student.csv#row=7
  text: 'column: intelligence

    description: intelligence of the student

    data format: integer

    value description: higher --> more intelligent'
  textKind: csv-row-fields
  sourceVersion: 0752a3cf62f04a0fd3d6294a01d840200dfe855dfdf821f16763e4538b54a8eb
  passageSha256: 5d3e12d5cad1e8d0e3197150dfe465cb64c8ccb41a12ccd6cdc4ea07d1ce2e17
  label: 'Database description files: student-intelligence'
- '@id': references/database-description#student-gpa
  '@type': Passage
  locator: database_description/student.csv#row=8
  text: 'column: gpa

    expanded name: graduate point average

    description: gpa

    data format: real'
  textKind: csv-row-fields
  sourceVersion: 0752a3cf62f04a0fd3d6294a01d840200dfe855dfdf821f16763e4538b54a8eb
  passageSha256: a96ec500bcc84beb3f5a361ac6da519b8357a97f1b5ba5cce4abbb2f0fd5b9a3
  label: 'Database description files: student-gpa'
- '@id': references/database-description#student-type
  '@type': Passage
  locator: database_description/student.csv#row=9
  text: 'column: type

    description: type of the student

    data format: text

    value description: • TPG: taught postgraduate student(master)

    • RPG: research postgraduate student (master)

    • UG: undergraduate student(bachelor)

    commonsense evidence:

    both TPG and RPG are students pursuing a master’s degree; UG are students pursuing the bachelor degree'
  textKind: csv-row-fields
  sourceVersion: 0752a3cf62f04a0fd3d6294a01d840200dfe855dfdf821f16763e4538b54a8eb
  passageSha256: ea859dc8d68b892aedb51cee1baa387d1f35560b132c8b1676eebe94c3cb8e8b
  label: 'Database description files: student-type'
---

# Database description files

## ra-student-id

Locator: `database_description/RA.csv#row=2`

```text
column: student_id
expanded name: student id
description: the id numbe representing each student
data format: integer
```

## ra-capability

Locator: `database_description/RA.csv#row=3`

```text
column: capability
description: the capability of student on research
(Evaluated by the professor)
data format: integer
value description: higher --> higher research ability / capability
```

## ra-prof-id

Locator: `database_description/RA.csv#row=4`

```text
column: prof_id
expanded name: professor id
description: professor who advises this student
data format: integer
value description: this value may be repetitive since one professor may advise many students in this semester
commonsense evidence:
if a professor advise > 2 students in this semester, it means this professor's research work is heavy
or: this professor's popularity on research is higher
```

## ra-salary

Locator: `database_description/RA.csv#row=5`

```text
column: salary
description: the salary of this student.
data format: text
value description: med: average salary
high: higher salary than others
low: lower salary
free: unpaid RA
```

## course-course-id

Locator: `database_description/course.csv#row=2`

```text
column: course_id
expanded name: course id
description: unique id representing the course
data format: integer
```

## course-name

Locator: `database_description/course.csv#row=3`

```text
column: name
description: name of the course
data format: text
```

## course-credit

Locator: `database_description/course.csv#row=4`

```text
column: credit
description: credit of the course
data format: integer
value description: commonsense evidence:
higher means more important
```

## course-diff

Locator: `database_description/course.csv#row=5`

```text
column: diff
expanded name: difficulty
description: difficulty of the course
data format: integer
value description: commonsense evidence:
higher --> more difficult
smaller --> less difficult
```

## prof-prof-id

Locator: `database_description/prof.csv#row=2`

```text
column: prof_id
expanded name: professor id
description: unique id for professors
data format: integer
```

## prof-gender

Locator: `database_description/prof.csv#row=3`

```text
column: gender
expanded name: gender
description: gender of the professor
data format: text
```

## prof-first-name

Locator: `database_description/prof.csv#row=4`

```text
column: first_name
expanded name: first name
description: the first name of the professor
data format: text
```

## prof-last-name

Locator: `database_description/prof.csv#row=5`

```text
column: last_name
expanded name: last name
description: the last name of the professor
data format: text
value description: commonsense evidence:
full name: first name, last name
```

## prof-email

Locator: `database_description/prof.csv#row=6`

```text
column: email
description: email of the professor
data format: text
```

## prof-popularity

Locator: `database_description/prof.csv#row=7`

```text
column: popularity
description: popularity of the professor
data format: integer
value description: commonsense evidence:
higher --> more popular
```

## prof-teachingability

Locator: `database_description/prof.csv#row=8`

```text
column: teachingability
expanded name: teaching ability
description: the teaching ability of the professor
data format: integer
value description: commonsense evidence:
higher --> more teaching ability, his / her lectures may have better quality
```

## prof-graduate-from

Locator: `database_description/prof.csv#row=9`

```text
column: graduate_from
expanded name: graduate from
description: the school where the professor graduated from
data format: text
```

## registration-course-id

Locator: `database_description/registration.csv#row=2`

```text
column: course_id
expanded name: course id
description: the id of courses
data format: integer
```

## registration-student-id

Locator: `database_description/registration.csv#row=3`

```text
column: student_id
expanded name: student id
description: the id of students
data format: integer
```

## registration-grade

Locator: `database_description/registration.csv#row=4`

```text
column: grade
description: the grades that the students acquire in this course
data format: text
value description: commonsense evidence:
• A: excellent -- 4
• B: good -- 3
• C: fair -- 2
• D: poorly pass -- 1
• null or empty: this student fails to pass this course
• gpa of students for this semester = sum (credits x grade) / sum (credits)
```

## registration-sat

Locator: `database_description/registration.csv#row=5`

```text
column: sat
expanded name: satisfying degree
description: student satisfaction with the course
data format: integer
```

## student-student-id

Locator: `database_description/student.csv#row=2`

```text
column: student_id
expanded name: student id
description: the unique id to identify students
data format: integer
```

## student-f-name

Locator: `database_description/student.csv#row=3`

```text
column: f_name
expanded name: first name
description: the first name of the student
data format: text
```

## student-l-name

Locator: `database_description/student.csv#row=4`

```text
column: l_name
expanded name: last name
description: the last name of the student
data format: text
value description: commonsense evidence:
full name: f_name, l_name
```

## student-phone-number

Locator: `database_description/student.csv#row=5`

```text
column: phone_number
expanded name: phone number
description: phone number
data format: text
```

## student-email

Locator: `database_description/student.csv#row=6`

```text
column: email
description: email
data format: text
```

## student-intelligence

Locator: `database_description/student.csv#row=7`

```text
column: intelligence
description: intelligence of the student
data format: integer
value description: higher --> more intelligent
```

## student-gpa

Locator: `database_description/student.csv#row=8`

```text
column: gpa
expanded name: graduate point average
description: gpa
data format: real
```

## student-type

Locator: `database_description/student.csv#row=9`

```text
column: type
description: type of the student
data format: text
value description: • TPG: taught postgraduate student(master)
• RPG: research postgraduate student (master)
• UG: undergraduate student(bachelor)
commonsense evidence:
both TPG and RPG are students pursuing a master’s degree; UG are students pursuing the bachelor degree
```
