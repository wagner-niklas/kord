---
type: reference
title: Database description files
description: The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/food-inspection-2/
'@id': references/database-description
'@type': Reference
isPartOf: ./
page: references/database-description.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: benchmark-database-description
lifecycle: accepted
passage:
- '@id': references/database-description#employee-employee-id
  '@type': Passage
  locator: database_description/employee.csv#row=2
  text: 'column: employee_id

    expanded name: employee id

    description: the unique id for the employee

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 385f86d5d7485cc7d11b86b9df7c33634cb37cdb5bbd27ee7d9349555b7d514e
  passageSha256: 80235f07a2cb0155927ba79693156b9235ce5bbb3eee682f345456116d741b47
  label: 'Database description files: employee-employee-id'
- '@id': references/database-description#employee-first-name
  '@type': Passage
  locator: database_description/employee.csv#row=3
  text: 'column: first_name

    expanded name: first name

    description: first name of the employee

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 385f86d5d7485cc7d11b86b9df7c33634cb37cdb5bbd27ee7d9349555b7d514e
  passageSha256: d9a9ecbe922045dd3895b7faf47965a411bf5224111ac4f5846c55269bb96374
  label: 'Database description files: employee-first-name'
- '@id': references/database-description#employee-last-name
  '@type': Passage
  locator: database_description/employee.csv#row=4
  text: 'column: last_name

    expanded name: last name

    description: last name of the employee

    data format: text

    value description: commonsense evidence: full name: first name + last_name'
  textKind: csv-row-fields
  sourceVersion: 385f86d5d7485cc7d11b86b9df7c33634cb37cdb5bbd27ee7d9349555b7d514e
  passageSha256: 34098591658d022322bbc2a630d105fbe82b7646be29ecd7287d2d256083c225
  label: 'Database description files: employee-last-name'
- '@id': references/database-description#employee-address
  '@type': Passage
  locator: database_description/employee.csv#row=5
  text: 'column: address

    description: physical street address of the employee

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 385f86d5d7485cc7d11b86b9df7c33634cb37cdb5bbd27ee7d9349555b7d514e
  passageSha256: 83aae5cd0cea19496dfbf06fe7ff342ee4e802c4fcfd177f5cd063aa58c91533
  label: 'Database description files: employee-address'
- '@id': references/database-description#employee-city
  '@type': Passage
  locator: database_description/employee.csv#row=6
  text: 'column: city

    description: city of the employee''s address

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 385f86d5d7485cc7d11b86b9df7c33634cb37cdb5bbd27ee7d9349555b7d514e
  passageSha256: 991b8401bcf456d82dcd81794df49f095341717b4a2b88f74742ef1c7df9d6d3
  label: 'Database description files: employee-city'
- '@id': references/database-description#employee-state
  '@type': Passage
  locator: database_description/employee.csv#row=7
  text: 'column: state

    description: state of the customer''s address

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 385f86d5d7485cc7d11b86b9df7c33634cb37cdb5bbd27ee7d9349555b7d514e
  passageSha256: 02b6c7658eafc46323f7730ecdd43c212c3626f30fc9fff187ff95136cabf92b
  label: 'Database description files: employee-state'
- '@id': references/database-description#employee-zip
  '@type': Passage
  locator: database_description/employee.csv#row=8
  text: 'column: zip

    description: postal code of the employee''s address

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 385f86d5d7485cc7d11b86b9df7c33634cb37cdb5bbd27ee7d9349555b7d514e
  passageSha256: f417e344b167a137d3000b4612e56feb068530ccbf95a4ddc8175f0189b4c758
  label: 'Database description files: employee-zip'
- '@id': references/database-description#employee-phone
  '@type': Passage
  locator: database_description/employee.csv#row=9
  text: 'column: phone

    description: telephone number to reach the customer

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 385f86d5d7485cc7d11b86b9df7c33634cb37cdb5bbd27ee7d9349555b7d514e
  passageSha256: 8e981b2af012bb331a700e55d29bbbcc9a0445de9852b3654963baa44d480dbb
  label: 'Database description files: employee-phone'
- '@id': references/database-description#employee-title
  '@type': Passage
  locator: database_description/employee.csv#row=10
  text: "column: title\ndescription: career title of the employee\ndata format: text\nvalue description: • Sanitarian \n• Supervisor \n• Division Manager"
  textKind: csv-row-fields
  sourceVersion: 385f86d5d7485cc7d11b86b9df7c33634cb37cdb5bbd27ee7d9349555b7d514e
  passageSha256: ee1903096e0f30c9da56315e154005a8ad29432981bc0b13e886c770e2563533
  label: 'Database description files: employee-title'
- '@id': references/database-description#employee-salary
  '@type': Passage
  locator: database_description/employee.csv#row=11
  text: 'column: salary

    description: the salary of the employee

    data format: integer

    value description: us dollars / year

    commonsense evidence: monthly salary: salary / 12'
  textKind: csv-row-fields
  sourceVersion: 385f86d5d7485cc7d11b86b9df7c33634cb37cdb5bbd27ee7d9349555b7d514e
  passageSha256: 3c1c38ad0851857081b625e8491961b5c49875491f4a9212cf0b0959c8f90ddf
  label: 'Database description files: employee-salary'
- '@id': references/database-description#employee-supervisor
  '@type': Passage
  locator: database_description/employee.csv#row=12
  text: 'column: supervisor

    description: the employee id of the employee''s supervisor

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 385f86d5d7485cc7d11b86b9df7c33634cb37cdb5bbd27ee7d9349555b7d514e
  passageSha256: 4f3f94fd0be8bd2ea34c0af03d1139befe96e186645cca9b4c5428f6da043371
  label: 'Database description files: employee-supervisor'
- '@id': references/database-description#establishment-license-no
  '@type': Passage
  locator: database_description/establishment.csv#row=2
  text: 'column: license_no

    expanded name: license number

    description: the license number of the facility

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: b7739187cf9aa3701e7ea625351a5bac9ad6edd2b6f93902d3c3d45a436f1964
  passageSha256: a8a08c84201d7fe5835424f3f87bbf5a30e2d8f11cef18b6fb293b346037b133
  label: 'Database description files: establishment-license-no'
- '@id': references/database-description#establishment-dba-name
  '@type': Passage
  locator: database_description/establishment.csv#row=3
  text: 'column: dba_name

    expanded name: doing business as name

    description: the dba name of the facility

    data format: text

    value description: commonsense evidence: DBA stands for “doing business as.” It''s also referred to as your business''s assumed, trade or fictitious name.'
  textKind: csv-row-fields
  sourceVersion: b7739187cf9aa3701e7ea625351a5bac9ad6edd2b6f93902d3c3d45a436f1964
  passageSha256: ce6bf5e517e65127b7f52c20d3a426b0980e6ce0c2b81629506ba59c2f131edb
  label: 'Database description files: establishment-dba-name'
- '@id': references/database-description#establishment-aka-name
  '@type': Passage
  locator: database_description/establishment.csv#row=4
  text: 'column: aka_name

    expanded name: as know as name

    description: the aka name of the facility

    data format: text

    value description: commonsense evidence: the aka name is used to indicate another name that a person or thing has or uses'
  textKind: csv-row-fields
  sourceVersion: b7739187cf9aa3701e7ea625351a5bac9ad6edd2b6f93902d3c3d45a436f1964
  passageSha256: 015baaf0cc908b387a7f24523951f657db6d5899146498592c0c1f869cea9cd8
  label: 'Database description files: establishment-aka-name'
- '@id': references/database-description#establishment-facility-type
  '@type': Passage
  locator: database_description/establishment.csv#row=5
  text: "column: facility_type\nexpanded name: facility type\ndescription: the facility type\ndata format: text\nvalue description: commonsense evidence: can ask some questions about its categories, for i.e.:  \n• \"Restaurant\" and \"Cafeteria\" refers to restaurants \n• ”PASTRY school“ and \"CULINARY ARTS SCHOOL\" belongs to \"Education\" or \"School\". Please design this and mention your evidence in the commonsense part of questions, thanks"
  textKind: csv-row-fields
  sourceVersion: b7739187cf9aa3701e7ea625351a5bac9ad6edd2b6f93902d3c3d45a436f1964
  passageSha256: c58665a19e33caee9557010760f3498182f483fe9271ccf0a2790eaac24da36a
  label: 'Database description files: establishment-facility-type'
- '@id': references/database-description#establishment-risk-level
  '@type': Passage
  locator: database_description/establishment.csv#row=6
  text: 'column: risk_level

    expanded name: risk level

    description: the risk level of the facility

    data format: integer

    value description: commonsense evidence: Facilities with higher risk level have more serious food safety issues'
  textKind: csv-row-fields
  sourceVersion: b7739187cf9aa3701e7ea625351a5bac9ad6edd2b6f93902d3c3d45a436f1964
  passageSha256: 35bcd2dc8cac59f20e517f6bc57b8c8eb75044e0e206358ccea1e569299681ef
  label: 'Database description files: establishment-risk-level'
- '@id': references/database-description#establishment-address
  '@type': Passage
  locator: database_description/establishment.csv#row=7
  text: 'column: address

    description: physical street address of the facility

    data format: text'
  textKind: csv-row-fields
  sourceVersion: b7739187cf9aa3701e7ea625351a5bac9ad6edd2b6f93902d3c3d45a436f1964
  passageSha256: afb865e9306d1d88c85345367760419289bff43f6a0119f1d523a04846011e1c
  label: 'Database description files: establishment-address'
- '@id': references/database-description#establishment-city
  '@type': Passage
  locator: database_description/establishment.csv#row=8
  text: 'column: city

    description: city of the facility''s address

    data format: text'
  textKind: csv-row-fields
  sourceVersion: b7739187cf9aa3701e7ea625351a5bac9ad6edd2b6f93902d3c3d45a436f1964
  passageSha256: 25b23a7d171c6709bf03ec3417f9f6304dcb7b57d68f5ce9c47e2baa42269973
  label: 'Database description files: establishment-city'
- '@id': references/database-description#establishment-state
  '@type': Passage
  locator: database_description/establishment.csv#row=9
  text: 'column: state

    description: state of the facility''s address

    data format: text'
  textKind: csv-row-fields
  sourceVersion: b7739187cf9aa3701e7ea625351a5bac9ad6edd2b6f93902d3c3d45a436f1964
  passageSha256: fd03097adb5d343aae1ad908baa74d5cce42d52c4d8fc0e66a49455e190a4adc
  label: 'Database description files: establishment-state'
- '@id': references/database-description#establishment-zip
  '@type': Passage
  locator: database_description/establishment.csv#row=10
  text: 'column: zip

    description: postal code of the facility''s address

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: b7739187cf9aa3701e7ea625351a5bac9ad6edd2b6f93902d3c3d45a436f1964
  passageSha256: 16c38aba7b025f7c0c8a7fe38663c0131a8915cf92a0e0150c8c05c83a27c23a
  label: 'Database description files: establishment-zip'
- '@id': references/database-description#establishment-latitude
  '@type': Passage
  locator: database_description/establishment.csv#row=11
  text: 'column: latitude

    description: the latitude of the facility

    data format: real'
  textKind: csv-row-fields
  sourceVersion: b7739187cf9aa3701e7ea625351a5bac9ad6edd2b6f93902d3c3d45a436f1964
  passageSha256: cf890d94a530ba4780f5fe4826723149934531bc900e7292e484a568236173af
  label: 'Database description files: establishment-latitude'
- '@id': references/database-description#establishment-longitude
  '@type': Passage
  locator: database_description/establishment.csv#row=12
  text: 'column: longitude

    description: the longitude of the facility

    data format: real

    value description: commonsense evidence: location = POINT(latitude, longitude)'
  textKind: csv-row-fields
  sourceVersion: b7739187cf9aa3701e7ea625351a5bac9ad6edd2b6f93902d3c3d45a436f1964
  passageSha256: a3fea7f6f81dbf4c3080b666497e19a0ed15094dc5e007e48c6acdbb9786e352
  label: 'Database description files: establishment-longitude'
- '@id': references/database-description#establishment-ward
  '@type': Passage
  locator: database_description/establishment.csv#row=13
  text: 'column: ward

    description: the ward number of the facility

    data format: integer

    value description: commonsense evidence: Ward number is the number assigned by the local authorities to identify the population count in each town, village and district usually for electoral purposes or to extract property and locality details'
  textKind: csv-row-fields
  sourceVersion: b7739187cf9aa3701e7ea625351a5bac9ad6edd2b6f93902d3c3d45a436f1964
  passageSha256: 8435829ba11a0cdd412e6af722858f3f2ed44697dad4991870e2eb73b916305a
  label: 'Database description files: establishment-ward'
- '@id': references/database-description#inspection-inspection-id
  '@type': Passage
  locator: database_description/inspection.csv#row=2
  text: 'column: inspection_id

    expanded name: inspection id

    description: the unique id for the inspection

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 3065bedb4af67dd72f4ef41ceb1a61e40257a604622dbe2ffae630ef82d15711
  passageSha256: 3345196da0511bb45cb6f570c43908c9435e8693380eae5f115e0643904d6f3b
  label: 'Database description files: inspection-inspection-id'
- '@id': references/database-description#inspection-inspection-date
  '@type': Passage
  locator: database_description/inspection.csv#row=3
  text: 'column: inspection_date

    expanded name: inspection date

    description: the date of the inspection

    data format: date

    value description: yyyy-mm-dd'
  textKind: csv-row-fields
  sourceVersion: 3065bedb4af67dd72f4ef41ceb1a61e40257a604622dbe2ffae630ef82d15711
  passageSha256: 1bbc85faa0e0f9e05775061eb624c3be6f314b9d3c4cc619ce956a71d831058b
  label: 'Database description files: inspection-inspection-date'
- '@id': references/database-description#inspection-inspection-type
  '@type': Passage
  locator: database_description/inspection.csv#row=4
  text: 'column: inspection_type

    expanded name: inspection type

    description: the type of the inspection

    data format: text  s'
  textKind: csv-row-fields
  sourceVersion: 3065bedb4af67dd72f4ef41ceb1a61e40257a604622dbe2ffae630ef82d15711
  passageSha256: c779593ed01ccdf9acb74c8b85b41d1d0dc91052efb86c6cf13490651c64b629
  label: 'Database description files: inspection-inspection-type'
- '@id': references/database-description#inspection-results
  '@type': Passage
  locator: database_description/inspection.csv#row=5
  text: "column: results\ndescription: the inspection results\ndata format: text\nvalue description: • Pass \n• Pass w/ Conditions \n• Fail \n• Out of Business \n• Business Not Located \n• No Entry \n• Not Ready \ncommonsense evidence: the quality is verified: Pass + Pass w/ Conditions"
  textKind: csv-row-fields
  sourceVersion: 3065bedb4af67dd72f4ef41ceb1a61e40257a604622dbe2ffae630ef82d15711
  passageSha256: cde2a655bb91caf7c886d3da58cbb4fa534065b036da4d9f0001b1d63330e4c9
  label: 'Database description files: inspection-results'
- '@id': references/database-description#inspection-employee-id
  '@type': Passage
  locator: database_description/inspection.csv#row=6
  text: 'column: employee_id

    expanded name: employee id

    description: the id of the employee who is responsible for the inspection

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 3065bedb4af67dd72f4ef41ceb1a61e40257a604622dbe2ffae630ef82d15711
  passageSha256: 0259a99592082e41878bd6a87b0cb8651b59f857eb75726eeb7a3109e12937f9
  label: 'Database description files: inspection-employee-id'
- '@id': references/database-description#inspection-license-no
  '@type': Passage
  locator: database_description/inspection.csv#row=7
  text: 'column: license_no

    expanded name: license number

    description: the license number of the facility that is inspected

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 3065bedb4af67dd72f4ef41ceb1a61e40257a604622dbe2ffae630ef82d15711
  passageSha256: a711811ae21210be985f16638d931e3926971cd6f52888eec9ede9c3b055c209
  label: 'Database description files: inspection-license-no'
- '@id': references/database-description#inspection-followup-to
  '@type': Passage
  locator: database_description/inspection.csv#row=8
  text: "column: followup_to\nexpanded name: followup to\ndescription: the id of inspections that this inspection is following up\ndata format: integer\nvalue description: commonsense evidence: 'No data' means the inspection has no followup.\nif followup_to has value: \n• it's the parent inspection id, and this value represents child inspection id  \n• the entire inspection: followup_to + inspection_id"
  textKind: csv-row-fields
  sourceVersion: 3065bedb4af67dd72f4ef41ceb1a61e40257a604622dbe2ffae630ef82d15711
  passageSha256: d6864fd4fe1dc82a9aa604ffd34afc76201201981243f5e61393e61b716d82bc
  label: 'Database description files: inspection-followup-to'
- '@id': references/database-description#inspection-point-point-id
  '@type': Passage
  locator: database_description/inspection_point.csv#row=2
  text: 'column: point_id

    expanded name: point id

    description: the unique id for the inspection point

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: f82f7c4a2d82809aeac108c4e36e6b09bb495e6aed995a87de7b84ef47640da9
  passageSha256: 59a1fb81284d217551d4420b961943ed19fe9730027222b1e410cbc7a4799069
  label: 'Database description files: inspection-point-point-id'
- '@id': references/database-description#inspection-point-description
  '@type': Passage
  locator: database_description/inspection_point.csv#row=3
  text: 'column: Description

    description: the specific description of the inspection results

    data format: text'
  textKind: csv-row-fields
  sourceVersion: f82f7c4a2d82809aeac108c4e36e6b09bb495e6aed995a87de7b84ef47640da9
  passageSha256: 66dfd574b4098894417d1a7fb3a0b0333692d0068032a0e75e64f3280785f304
  label: 'Database description files: inspection-point-description'
- '@id': references/database-description#inspection-point-category
  '@type': Passage
  locator: database_description/inspection_point.csv#row=4
  text: 'column: category

    description: the inspection category

    data format: text'
  textKind: csv-row-fields
  sourceVersion: f82f7c4a2d82809aeac108c4e36e6b09bb495e6aed995a87de7b84ef47640da9
  passageSha256: 8032c15a5b55007fd92afce96d44ff6ee6feb57ac541bcae622d1da429b59f37
  label: 'Database description files: inspection-point-category'
- '@id': references/database-description#inspection-point-code
  '@type': Passage
  locator: database_description/inspection_point.csv#row=5
  text: 'column: code

    description: the sanitary operating requirement code

    data format: text

    value description: commonsense evidence: Each code stands for an operating requirement'
  textKind: csv-row-fields
  sourceVersion: f82f7c4a2d82809aeac108c4e36e6b09bb495e6aed995a87de7b84ef47640da9
  passageSha256: bf786e864441730efbb937fd89eaf5debfd39181be8c1da155741ab638d34dd1
  label: 'Database description files: inspection-point-code'
- '@id': references/database-description#inspection-point-fine
  '@type': Passage
  locator: database_description/inspection_point.csv#row=6
  text: "column: fine\ndescription: the fines for food safety problems\ndata format: integer\nvalue description: commonsense evidence: The fine of more serious food safety problems will be higher. \n• Minor: 100 \n• Serious: 250 \n• Critical: 500"
  textKind: csv-row-fields
  sourceVersion: f82f7c4a2d82809aeac108c4e36e6b09bb495e6aed995a87de7b84ef47640da9
  passageSha256: 9a53455f940f3da65187eef2be5a4eaea1029f0091b20fb4c699b3c3f1458a19
  label: 'Database description files: inspection-point-fine'
- '@id': references/database-description#inspection-point-point-level
  '@type': Passage
  locator: database_description/inspection_point.csv#row=7
  text: 'column: point_level

    description: point level

    data format: text

    value description: Critical / Serious/ Minor'
  textKind: csv-row-fields
  sourceVersion: f82f7c4a2d82809aeac108c4e36e6b09bb495e6aed995a87de7b84ef47640da9
  passageSha256: 85b503c21d858965551325683d7855e410db7de8a449152f223ea8ceb7b9e3ab
  label: 'Database description files: inspection-point-point-level'
- '@id': references/database-description#violation-inspection-id
  '@type': Passage
  locator: database_description/violation.csv#row=2
  text: 'column: inspection_id

    expanded name: inspection id

    description: the unique id for the inspection

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 7b4896931879c94b1f6d529f25ac69dd5d7e66d3c17e447902e06b8e1ea9370b
  passageSha256: 3345196da0511bb45cb6f570c43908c9435e8693380eae5f115e0643904d6f3b
  label: 'Database description files: violation-inspection-id'
- '@id': references/database-description#violation-point-id
  '@type': Passage
  locator: database_description/violation.csv#row=3
  text: 'column: point_id

    expanded name: point id

    description: the inspection point id

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 7b4896931879c94b1f6d529f25ac69dd5d7e66d3c17e447902e06b8e1ea9370b
  passageSha256: 5ac88e71efb01be9be27e8699d4c12beb3e92b3f38656802646b2777a4653700
  label: 'Database description files: violation-point-id'
- '@id': references/database-description#violation-fine
  '@type': Passage
  locator: database_description/violation.csv#row=4
  text: "column: fine\ndescription: the fine of the violation\ndata format: integer\nvalue description: commonsense evidence: The fine of more serious food safety problems will be higher. \n• Minor: 100 \n• Serious: 250 \n• Critical: 500"
  textKind: csv-row-fields
  sourceVersion: 7b4896931879c94b1f6d529f25ac69dd5d7e66d3c17e447902e06b8e1ea9370b
  passageSha256: 3358224ecb725571768be44f7e31e54678a4c1287ba2725bb2d63be0dd940ebe
  label: 'Database description files: violation-fine'
- '@id': references/database-description#violation-inspector-comment
  '@type': Passage
  locator: database_description/violation.csv#row=5
  text: 'column: inspector_comment

    description: the comment of the inspector

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 7b4896931879c94b1f6d529f25ac69dd5d7e66d3c17e447902e06b8e1ea9370b
  passageSha256: e7a4d33b5c11c0fd6e8938147ce05e31ea95d4fe3641aa186f5923c914ebb49d
  label: 'Database description files: violation-inspector-comment'
---

# Database description files

## employee-employee-id

Locator: `database_description/employee.csv#row=2`

```text
column: employee_id
expanded name: employee id
description: the unique id for the employee
data format: integer
```

## employee-first-name

Locator: `database_description/employee.csv#row=3`

```text
column: first_name
expanded name: first name
description: first name of the employee
data format: text
```

## employee-last-name

Locator: `database_description/employee.csv#row=4`

```text
column: last_name
expanded name: last name
description: last name of the employee
data format: text
value description: commonsense evidence: full name: first name + last_name
```

## employee-address

Locator: `database_description/employee.csv#row=5`

```text
column: address
description: physical street address of the employee
data format: text
```

## employee-city

Locator: `database_description/employee.csv#row=6`

```text
column: city
description: city of the employee's address
data format: text
```

## employee-state

Locator: `database_description/employee.csv#row=7`

```text
column: state
description: state of the customer's address
data format: text
```

## employee-zip

Locator: `database_description/employee.csv#row=8`

```text
column: zip
description: postal code of the employee's address
data format: integer
```

## employee-phone

Locator: `database_description/employee.csv#row=9`

```text
column: phone
description: telephone number to reach the customer
data format: text
```

## employee-title

Locator: `database_description/employee.csv#row=10`

```text
column: title
description: career title of the employee
data format: text
value description: • Sanitarian 
• Supervisor 
• Division Manager
```

## employee-salary

Locator: `database_description/employee.csv#row=11`

```text
column: salary
description: the salary of the employee
data format: integer
value description: us dollars / year
commonsense evidence: monthly salary: salary / 12
```

## employee-supervisor

Locator: `database_description/employee.csv#row=12`

```text
column: supervisor
description: the employee id of the employee's supervisor
data format: integer
```

## establishment-license-no

Locator: `database_description/establishment.csv#row=2`

```text
column: license_no
expanded name: license number
description: the license number of the facility
data format: integer
```

## establishment-dba-name

Locator: `database_description/establishment.csv#row=3`

```text
column: dba_name
expanded name: doing business as name
description: the dba name of the facility
data format: text
value description: commonsense evidence: DBA stands for “doing business as.” It's also referred to as your business's assumed, trade or fictitious name.
```

## establishment-aka-name

Locator: `database_description/establishment.csv#row=4`

```text
column: aka_name
expanded name: as know as name
description: the aka name of the facility
data format: text
value description: commonsense evidence: the aka name is used to indicate another name that a person or thing has or uses
```

## establishment-facility-type

Locator: `database_description/establishment.csv#row=5`

```text
column: facility_type
expanded name: facility type
description: the facility type
data format: text
value description: commonsense evidence: can ask some questions about its categories, for i.e.:  
• "Restaurant" and "Cafeteria" refers to restaurants 
• ”PASTRY school“ and "CULINARY ARTS SCHOOL" belongs to "Education" or "School". Please design this and mention your evidence in the commonsense part of questions, thanks
```

## establishment-risk-level

Locator: `database_description/establishment.csv#row=6`

```text
column: risk_level
expanded name: risk level
description: the risk level of the facility
data format: integer
value description: commonsense evidence: Facilities with higher risk level have more serious food safety issues
```

## establishment-address

Locator: `database_description/establishment.csv#row=7`

```text
column: address
description: physical street address of the facility
data format: text
```

## establishment-city

Locator: `database_description/establishment.csv#row=8`

```text
column: city
description: city of the facility's address
data format: text
```

## establishment-state

Locator: `database_description/establishment.csv#row=9`

```text
column: state
description: state of the facility's address
data format: text
```

## establishment-zip

Locator: `database_description/establishment.csv#row=10`

```text
column: zip
description: postal code of the facility's address
data format: integer
```

## establishment-latitude

Locator: `database_description/establishment.csv#row=11`

```text
column: latitude
description: the latitude of the facility
data format: real
```

## establishment-longitude

Locator: `database_description/establishment.csv#row=12`

```text
column: longitude
description: the longitude of the facility
data format: real
value description: commonsense evidence: location = POINT(latitude, longitude)
```

## establishment-ward

Locator: `database_description/establishment.csv#row=13`

```text
column: ward
description: the ward number of the facility
data format: integer
value description: commonsense evidence: Ward number is the number assigned by the local authorities to identify the population count in each town, village and district usually for electoral purposes or to extract property and locality details
```

## inspection-inspection-id

Locator: `database_description/inspection.csv#row=2`

```text
column: inspection_id
expanded name: inspection id
description: the unique id for the inspection
data format: integer
```

## inspection-inspection-date

Locator: `database_description/inspection.csv#row=3`

```text
column: inspection_date
expanded name: inspection date
description: the date of the inspection
data format: date
value description: yyyy-mm-dd
```

## inspection-inspection-type

Locator: `database_description/inspection.csv#row=4`

```text
column: inspection_type
expanded name: inspection type
description: the type of the inspection
data format: text  s
```

## inspection-results

Locator: `database_description/inspection.csv#row=5`

```text
column: results
description: the inspection results
data format: text
value description: • Pass 
• Pass w/ Conditions 
• Fail 
• Out of Business 
• Business Not Located 
• No Entry 
• Not Ready 
commonsense evidence: the quality is verified: Pass + Pass w/ Conditions
```

## inspection-employee-id

Locator: `database_description/inspection.csv#row=6`

```text
column: employee_id
expanded name: employee id
description: the id of the employee who is responsible for the inspection
data format: integer
```

## inspection-license-no

Locator: `database_description/inspection.csv#row=7`

```text
column: license_no
expanded name: license number
description: the license number of the facility that is inspected
data format: integer
```

## inspection-followup-to

Locator: `database_description/inspection.csv#row=8`

```text
column: followup_to
expanded name: followup to
description: the id of inspections that this inspection is following up
data format: integer
value description: commonsense evidence: 'No data' means the inspection has no followup.
if followup_to has value: 
• it's the parent inspection id, and this value represents child inspection id  
• the entire inspection: followup_to + inspection_id
```

## inspection-point-point-id

Locator: `database_description/inspection_point.csv#row=2`

```text
column: point_id
expanded name: point id
description: the unique id for the inspection point
data format: integer
```

## inspection-point-description

Locator: `database_description/inspection_point.csv#row=3`

```text
column: Description
description: the specific description of the inspection results
data format: text
```

## inspection-point-category

Locator: `database_description/inspection_point.csv#row=4`

```text
column: category
description: the inspection category
data format: text
```

## inspection-point-code

Locator: `database_description/inspection_point.csv#row=5`

```text
column: code
description: the sanitary operating requirement code
data format: text
value description: commonsense evidence: Each code stands for an operating requirement
```

## inspection-point-fine

Locator: `database_description/inspection_point.csv#row=6`

```text
column: fine
description: the fines for food safety problems
data format: integer
value description: commonsense evidence: The fine of more serious food safety problems will be higher. 
• Minor: 100 
• Serious: 250 
• Critical: 500
```

## inspection-point-point-level

Locator: `database_description/inspection_point.csv#row=7`

```text
column: point_level
description: point level
data format: text
value description: Critical / Serious/ Minor
```

## violation-inspection-id

Locator: `database_description/violation.csv#row=2`

```text
column: inspection_id
expanded name: inspection id
description: the unique id for the inspection
data format: integer
```

## violation-point-id

Locator: `database_description/violation.csv#row=3`

```text
column: point_id
expanded name: point id
description: the inspection point id
data format: integer
```

## violation-fine

Locator: `database_description/violation.csv#row=4`

```text
column: fine
description: the fine of the violation
data format: integer
value description: commonsense evidence: The fine of more serious food safety problems will be higher. 
• Minor: 100 
• Serious: 250 
• Critical: 500
```

## violation-inspector-comment

Locator: `database_description/violation.csv#row=5`

```text
column: inspector_comment
description: the comment of the inspector
data format: text
```
