---
type: reference
title: Database description files
description: The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': references/database-description
'@type': Reference
isPartOf: ./
page: references/database-description.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: benchmark-database-description
lifecycle: accepted
passage:
- '@id': references/database-description#examination-id
  '@type': Passage
  locator: database_description/Examination.csv#row=2
  text: 'column: ID

    description: identification of the patient

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: b563c9030159bf169236e4582b653386bd34706e309227bf5eceb63b91eb0a89
  passageSha256: 6d95c9db78a228691f4c0cab6e94f3315178e27bb393c1a2a082647fe4c2656f
  label: 'Database description files: examination-id'
- '@id': references/database-description#examination-examination-date
  '@type': Passage
  locator: database_description/Examination.csv#row=3
  text: 'column: Examination Date

    description: Examination Date

    data format: date'
  textKind: csv-row-fields
  sourceVersion: b563c9030159bf169236e4582b653386bd34706e309227bf5eceb63b91eb0a89
  passageSha256: 2c8a6f181c5d644f7923e61050e6d3412b0c38cb11b92babdfe8f8a89b2faf43
  label: 'Database description files: examination-examination-date'
- '@id': references/database-description#examination-acl-igg
  '@type': Passage
  locator: database_description/Examination.csv#row=4
  text: 'column: aCL IgG

    expanded name: anti-Cardiolipin antibody (IgG)

    description: anti-Cardiolipin antibody (IgG) concentration

    data format: real'
  textKind: csv-row-fields
  sourceVersion: b563c9030159bf169236e4582b653386bd34706e309227bf5eceb63b91eb0a89
  passageSha256: 6e80d45bd3e98519feaadb600a6e51dac0c6446d8b79e40870c0c197a59e9ded
  label: 'Database description files: examination-acl-igg'
- '@id': references/database-description#examination-acl-igm
  '@type': Passage
  locator: database_description/Examination.csv#row=5
  text: 'column: aCL IgM

    expanded name: anti-Cardiolipin antibody (IgM)

    description: anti-Cardiolipin antibody (IgM) concentration

    data format: real'
  textKind: csv-row-fields
  sourceVersion: b563c9030159bf169236e4582b653386bd34706e309227bf5eceb63b91eb0a89
  passageSha256: 74349b4f9f1f1ff5c94a19bc7b9e33db15df2a593928716ac5a32590142264f2
  label: 'Database description files: examination-acl-igm'
- '@id': references/database-description#examination-ana
  '@type': Passage
  locator: database_description/Examination.csv#row=6
  text: 'column: ANA

    expanded name: anti-nucleus antibody

    description: anti-nucleus antibody concentration

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: b563c9030159bf169236e4582b653386bd34706e309227bf5eceb63b91eb0a89
  passageSha256: 83b84750e05f1d43595d6514e11777a37d4df31bc45f37b1d1b3171a83c51bb4
  label: 'Database description files: examination-ana'
- '@id': references/database-description#examination-ana-pattern
  '@type': Passage
  locator: database_description/Examination.csv#row=7
  text: 'column: ANA Pattern

    expanded name: pattern observed in the sheet of ANA examination

    description: pattern observed in the sheet of ANA examination

    data format: text'
  textKind: csv-row-fields
  sourceVersion: b563c9030159bf169236e4582b653386bd34706e309227bf5eceb63b91eb0a89
  passageSha256: f63077d59d153e6707cf75788eda9e2f154a26fa375c6ebbb519526ff6cf1572
  label: 'Database description files: examination-ana-pattern'
- '@id': references/database-description#examination-acl-iga
  '@type': Passage
  locator: database_description/Examination.csv#row=8
  text: 'column: aCL IgA

    expanded name: anti-Cardiolipin antibody (IgA) concentration

    description: anti-Cardiolipin antibody (IgA) concentration

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: b563c9030159bf169236e4582b653386bd34706e309227bf5eceb63b91eb0a89
  passageSha256: b690846c7e6b03944579cc340e17965838573b0a8777739625737e9288ec394a
  label: 'Database description files: examination-acl-iga'
- '@id': references/database-description#examination-diagnosis
  '@type': Passage
  locator: database_description/Examination.csv#row=9
  text: 'column: Diagnosis

    description: disease names

    data format: text'
  textKind: csv-row-fields
  sourceVersion: b563c9030159bf169236e4582b653386bd34706e309227bf5eceb63b91eb0a89
  passageSha256: a940fab3ee98af4a1f57f6237d95c5091bcb05f2c3e488c964ff38fcb3b0b0c0
  label: 'Database description files: examination-diagnosis'
- '@id': references/database-description#examination-kct
  '@type': Passage
  locator: database_description/Examination.csv#row=10
  text: 'column: KCT

    expanded name: measure of degree of coagulation

    description: measure of degree of coagulation

    data format: text

    value description: +: positive


    -: negative'
  textKind: csv-row-fields
  sourceVersion: b563c9030159bf169236e4582b653386bd34706e309227bf5eceb63b91eb0a89
  passageSha256: 9aa8664115b9e3551834cc6c0acfc59535a66e9b58def2e9ef7c4cab52f438a7
  label: 'Database description files: examination-kct'
- '@id': references/database-description#examination-rvvt
  '@type': Passage
  locator: database_description/Examination.csv#row=11
  text: 'column: RVVT

    expanded name: measure of degree of coagulation

    description: measure of degree of coagulation

    data format: text

    value description: +: positive


    -: negative'
  textKind: csv-row-fields
  sourceVersion: b563c9030159bf169236e4582b653386bd34706e309227bf5eceb63b91eb0a89
  passageSha256: 8339ade653a5d70497b9319d570f26c616ba6d0c7336b81688227c4d00bb91d6
  label: 'Database description files: examination-rvvt'
- '@id': references/database-description#examination-lac
  '@type': Passage
  locator: database_description/Examination.csv#row=12
  text: 'column: LAC

    expanded name: measure of degree of coagulation

    description: measure of degree of coagulation

    data format: text

    value description: +: positive


    -: negative'
  textKind: csv-row-fields
  sourceVersion: b563c9030159bf169236e4582b653386bd34706e309227bf5eceb63b91eb0a89
  passageSha256: 3ebf7f8d551b1dea21301ef24b144768c6e9fb8ec394a7ac505ab8fa5afe3399
  label: 'Database description files: examination-lac'
- '@id': references/database-description#examination-symptoms
  '@type': Passage
  locator: database_description/Examination.csv#row=13
  text: 'column: Symptoms

    description: other symptoms observed

    data format: text'
  textKind: csv-row-fields
  sourceVersion: b563c9030159bf169236e4582b653386bd34706e309227bf5eceb63b91eb0a89
  passageSha256: fb3d353b0c3a0924c4e647a225fd17e33a4dbd61844d73fed15376a2a84fe5fa
  label: 'Database description files: examination-symptoms'
- '@id': references/database-description#examination-thrombosis
  '@type': Passage
  locator: database_description/Examination.csv#row=14
  text: 'column: Thrombosis

    description: degree of thrombosis

    data format: integer

    value description: 0: negative (no thrombosis)

    1: positive (the most severe one)

    2: positive (severe)3: positive (mild)'
  textKind: csv-row-fields
  sourceVersion: b563c9030159bf169236e4582b653386bd34706e309227bf5eceb63b91eb0a89
  passageSha256: 4aae9bf3632520af930773e02395a2a6bb1708d64a0e5a42b8a40f29ae6467a2
  label: 'Database description files: examination-thrombosis'
- '@id': references/database-description#laboratory-id
  '@type': Passage
  locator: database_description/Laboratory.csv#row=2
  text: 'column: ID

    description: identification of the patient

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: 6d95c9db78a228691f4c0cab6e94f3315178e27bb393c1a2a082647fe4c2656f
  label: 'Database description files: laboratory-id'
- '@id': references/database-description#laboratory-date
  '@type': Passage
  locator: database_description/Laboratory.csv#row=3
  text: 'column: Date

    description: Date of the laboratory tests (YYMMDD)

    data format: date'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: fcca4469f12415a834fac09e9bf90f43224e9f7d65cb7c307e29d959c3d503cc
  label: 'Database description files: laboratory-date'
- '@id': references/database-description#laboratory-got
  '@type': Passage
  locator: database_description/Laboratory.csv#row=4
  text: 'column: GOT

    expanded name: AST glutamic oxaloacetic transaminase

    description: AST glutamic oxaloacetic transaminase

    data format: integer

    value description: Commonsense evidence:


    Normal range: N < 60'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: 945b1a457ebc5cbe425a3f7bcae95859170287f29477aac29d3d687f746a7d86
  label: 'Database description files: laboratory-got'
- '@id': references/database-description#laboratory-gpt
  '@type': Passage
  locator: database_description/Laboratory.csv#row=5
  text: 'column: GPT

    expanded name: ALT glutamic pyruvic transaminase

    description: ALT glutamic pyruvic transaminase

    data format: integer

    value description: Commonsense evidence:


    Normal range: N < 60'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: 1bf26b39bdaa1655fdeb4dc8270abb611c5c9d7cbe65d48c43a1ad07f1c8e153
  label: 'Database description files: laboratory-gpt'
- '@id': references/database-description#laboratory-ldh
  '@type': Passage
  locator: database_description/Laboratory.csv#row=6
  text: 'column: LDH

    expanded name: lactate dehydrogenase

    description: lactate dehydrogenase

    data format: integer

    value description: Commonsense evidence:


    Normal range: N < 500'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: d41dca975707f558c2c2b3059130c70d5f6ed8ff012e20441c5fa022a4b7625e
  label: 'Database description files: laboratory-ldh'
- '@id': references/database-description#laboratory-alp
  '@type': Passage
  locator: database_description/Laboratory.csv#row=7
  text: 'column: ALP

    expanded name: alkaliphophatase

    description: alkaliphophatase

    data format: integer

    value description: Commonsense evidence:


    Normal range: N < 300'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: 866727f49f2a2cf1e5aeca04be2725ad5bfc4c7e89d68d3d6b0fd1e0dfec9d60
  label: 'Database description files: laboratory-alp'
- '@id': references/database-description#laboratory-tp
  '@type': Passage
  locator: database_description/Laboratory.csv#row=8
  text: 'column: TP

    expanded name: total protein

    description: total protein

    data format: real

    value description: Commonsense evidence:


    Normal range: 6.0 < N < 8.5'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: c23e60bdd56d47a901f200b4c74d9e065ce8f6b484617a7ce00f4fe91a5ef024
  label: 'Database description files: laboratory-tp'
- '@id': references/database-description#laboratory-alb
  '@type': Passage
  locator: database_description/Laboratory.csv#row=9
  text: 'column: ALB

    expanded name: albumin

    description: albumin

    data format: real

    value description: Commonsense evidence:


    Normal range: 3.5 < N < 5.5'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: cd7ff0e7f7813870498164ee7aeae570d5ee863cb4c0ed8ff548325e4602cd04
  label: 'Database description files: laboratory-alb'
- '@id': references/database-description#laboratory-ua
  '@type': Passage
  locator: database_description/Laboratory.csv#row=10
  text: 'column: UA

    expanded name: uric acid

    description: uric acid

    data format: real

    value description: Commonsense evidence:


    Normal range: N > 8.0 (Male)N > 6.5 (Female)'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: 79e4d15a3c9b5406514c9bfd405ed41154229d4d9950a6caa12503bfa73d98b5
  label: 'Database description files: laboratory-ua'
- '@id': references/database-description#laboratory-un
  '@type': Passage
  locator: database_description/Laboratory.csv#row=11
  text: 'column: UN

    expanded name: urea nitrogen

    description: urea nitrogen

    data format: integer

    value description: Commonsense evidence:


    Normal range: N < 30'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: 7666fd2b68415b80a9b0a8a50bdf5feaaec8459eb666c72bbebb9ec6ede78f1c
  label: 'Database description files: laboratory-un'
- '@id': references/database-description#laboratory-cre
  '@type': Passage
  locator: database_description/Laboratory.csv#row=12
  text: 'column: CRE

    expanded name: creatinine

    description: creatinine

    data format: real

    value description: Commonsense evidence:


    Normal range: N < 1.5'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: 82c172d3c9f4dea03c0adeb6e6af9aa6c5586a01252e342d2c07abb0bf4282d5
  label: 'Database description files: laboratory-cre'
- '@id': references/database-description#laboratory-t-bil
  '@type': Passage
  locator: database_description/Laboratory.csv#row=13
  text: 'column: T-BIL

    expanded name: total bilirubin

    description: total bilirubin

    data format: real

    value description: Commonsense evidence:


    Normal range: N < 2.0'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: 418fae66da099281ef09a14cc096e580f94d0d0cabd6a626506242e4d67d582d
  label: 'Database description files: laboratory-t-bil'
- '@id': references/database-description#laboratory-t-cho
  '@type': Passage
  locator: database_description/Laboratory.csv#row=14
  text: 'column: T-CHO

    expanded name: total cholesterol

    description: total cholesterol

    data format: integer

    value description: Commonsense evidence:

    Normal range: N < 250'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: 5cf1d7cb70d93a505979810ed5f34587d22898563e643248299c7be98e4889ac
  label: 'Database description files: laboratory-t-cho'
- '@id': references/database-description#laboratory-tg
  '@type': Passage
  locator: database_description/Laboratory.csv#row=15
  text: 'column: TG

    expanded name: triglyceride

    description: triglyceride

    data format: integer

    value description: Commonsense evidence:


    Normal range: N < 200'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: dd864c57b18b8fbf6ac5dbf9055de4dc94e591b2ca4f99c0264a7d831979fe02
  label: 'Database description files: laboratory-tg'
- '@id': references/database-description#laboratory-cpk
  '@type': Passage
  locator: database_description/Laboratory.csv#row=16
  text: 'column: CPK

    expanded name: creatinine phosphokinase

    description: creatinine phosphokinase

    data format: integer

    value description: Commonsense evidence:

    Normal range: N < 250'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: 27541bab76688b464304072c24b23965cd79d0d89fa53626c0cb90b2fd850980
  label: 'Database description files: laboratory-cpk'
- '@id': references/database-description#laboratory-glu
  '@type': Passage
  locator: database_description/Laboratory.csv#row=17
  text: 'column: GLU

    expanded name: blood glucose

    description: blood glucose

    data format: integer

    value description: Commonsense evidence:

    Normal range: N < 180'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: 5053f754f32c770b4d7c2d2961251468431672529765e883fa3705bd761abc57
  label: 'Database description files: laboratory-glu'
- '@id': references/database-description#laboratory-wbc
  '@type': Passage
  locator: database_description/Laboratory.csv#row=18
  text: 'column: WBC

    expanded name: White blood cell

    description: White blood cell

    data format: real

    value description: Commonsense evidence:

    Normal range: 3.5 < N < 9.0'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: 20bc203ff053a7e08c1e6df2b1a874b5cb9e308282d483ca72ee36907d72d851
  label: 'Database description files: laboratory-wbc'
- '@id': references/database-description#laboratory-rbc
  '@type': Passage
  locator: database_description/Laboratory.csv#row=19
  text: 'column: RBC

    expanded name: Red blood cell

    description: Red blood cell

    data format: real

    value description: Commonsense evidence:


    Normal range: 3.5 < N < 6.0'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: 54081bc4885f56f642fbbc70cec26461a8b81997d53aa4a507b1c5baa2db1fe9
  label: 'Database description files: laboratory-rbc'
- '@id': references/database-description#laboratory-hgb
  '@type': Passage
  locator: database_description/Laboratory.csv#row=20
  text: 'column: HGB

    expanded name: Hemoglobin

    description: Hemoglobin

    data format: real

    value description: Commonsense evidence:


    Normal range: 10 < N < 17'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: e3f04d19da8a39af8aa2b5dd2330334c86737ed6e69416fe981660b1dbf59116
  label: 'Database description files: laboratory-hgb'
- '@id': references/database-description#laboratory-hct
  '@type': Passage
  locator: database_description/Laboratory.csv#row=21
  text: 'column: HCT

    expanded name: Hematoclit

    description: Hematoclit

    data format: real

    value description: Commonsense evidence:

    Normal range: 29 < N < 52'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: c02d09db7ab6440cc9ea8f7a1adc0a540593d328e0aa03aca062cccf80fc6f31
  label: 'Database description files: laboratory-hct'
- '@id': references/database-description#laboratory-plt
  '@type': Passage
  locator: database_description/Laboratory.csv#row=22
  text: 'column: PLT

    expanded name: platelet

    description: platelet

    data format: integer

    value description: Commonsense evidence:


    Normal range: 100 < N < 400'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: 4f0cc6f760a763665f1b53cad1ea08e100f8dbc0a0c5760b94d2e519d526b4d7
  label: 'Database description files: laboratory-plt'
- '@id': references/database-description#laboratory-pt
  '@type': Passage
  locator: database_description/Laboratory.csv#row=23
  text: 'column: PT

    expanded name: prothrombin time

    description: prothrombin time

    data format: real

    value description: Commonsense evidence:


    Normal range: N < 14'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: 7a779329619b2a85082ad9085a36869dbf18921f00b976b8898e1b5f3b82145b
  label: 'Database description files: laboratory-pt'
- '@id': references/database-description#laboratory-aptt
  '@type': Passage
  locator: database_description/Laboratory.csv#row=24
  text: 'column: APTT

    expanded name: activated partial prothrombin time

    description: activated partial prothrombin time

    data format: integer

    value description: Commonsense evidence:


    Normal range: N < 45'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: ec62a7ae4f34fe607dd4b53b611352c5075fe35af4f78035fc3c42174522fa59
  label: 'Database description files: laboratory-aptt'
- '@id': references/database-description#laboratory-fg
  '@type': Passage
  locator: database_description/Laboratory.csv#row=25
  text: 'column: FG

    expanded name: fibrinogen

    description: fibrinogen

    data format: real

    value description: Commonsense evidence:


    Normal range: 150 < N < 450'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: ac0af36ffd58049f979958104c3176c02dc8877d3193be2d0c3bb11694b3b0b2
  label: 'Database description files: laboratory-fg'
- '@id': references/database-description#laboratory-pic
  '@type': Passage
  locator: database_description/Laboratory.csv#row=26
  text: 'column: PIC'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: f3bcaa07aa017ffe6e2a3e7482e5e6860bd5071c2d44d51839d3723c8d649ea6
  label: 'Database description files: laboratory-pic'
- '@id': references/database-description#laboratory-tat
  '@type': Passage
  locator: database_description/Laboratory.csv#row=27
  text: 'column: TAT'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: 5ebf9bd0fb420fe73d80665fb5eaf8280f9e83e42e5f326e42aa0fdf5eaeb7d8
  label: 'Database description files: laboratory-tat'
- '@id': references/database-description#laboratory-tat2
  '@type': Passage
  locator: database_description/Laboratory.csv#row=28
  text: 'column: TAT2'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: d1f1bb970eac3b2cfc2a04ed3a5c3ff25f22ea372bde520bb160a2c863666858
  label: 'Database description files: laboratory-tat2'
- '@id': references/database-description#laboratory-u-pro
  '@type': Passage
  locator: database_description/Laboratory.csv#row=29
  text: 'column: U-PRO

    expanded name: proteinuria

    description: proteinuria

    data format: text

    value description: Commonsense evidence:


    Normal range: 0 < N < 30'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: 3d2d7f6e9265142bba7c80f4414250c6b350b2656b88b907bcdc317a549580ec
  label: 'Database description files: laboratory-u-pro'
- '@id': references/database-description#laboratory-igg
  '@type': Passage
  locator: database_description/Laboratory.csv#row=30
  text: 'column: IGG

    expanded name: Ig G

    description: Ig G

    data format: integer

    value description: Commonsense evidence:


    Normal range: 900 < N < 2000'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: 3e57d8923030c6ec268cb6dae0c22c0857e4d9772902ceb523d40c2e6f6f7148
  label: 'Database description files: laboratory-igg'
- '@id': references/database-description#laboratory-iga
  '@type': Passage
  locator: database_description/Laboratory.csv#row=31
  text: 'column: IGA

    expanded name: Ig A

    description: Ig A

    data format: integer

    value description: Commonsense evidence:


    Normal range: 80 < N < 500'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: c534df064f59423ad5d32542d7cde55fd88d7dc29bfdda235cf76b3a48cc293a
  label: 'Database description files: laboratory-iga'
- '@id': references/database-description#laboratory-igm
  '@type': Passage
  locator: database_description/Laboratory.csv#row=32
  text: 'column: IGM

    expanded name: Ig M

    description: Ig M

    data format: integer

    value description: Commonsense evidence:


    Normal range: 40 < N < 400'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: 8b1afd18cc32112c94472c5f0e8569c95d48541da43ec6adbee541f25758c6f0
  label: 'Database description files: laboratory-igm'
- '@id': references/database-description#laboratory-crp
  '@type': Passage
  locator: database_description/Laboratory.csv#row=33
  text: 'column: CRP

    expanded name: C-reactive protein

    description: C-reactive protein

    data format: text

    value description: Commonsense evidence:


    Normal range: N= -, +-, or N < 1.0'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: 55a602bb803c59a885f05942b3af078b7b542a5fdf6d7836ef3361a91c7fbca5
  label: 'Database description files: laboratory-crp'
- '@id': references/database-description#laboratory-ra
  '@type': Passage
  locator: database_description/Laboratory.csv#row=34
  text: 'column: RA

    expanded name: Rhuematoid Factor

    description: Rhuematoid Factor

    data format: text

    value description: Commonsense evidence:


    Normal range: N= -, +-'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: 4b058b607715d3ee370f42e9332b9024579cc68f3baab372c383f779f79b689d
  label: 'Database description files: laboratory-ra'
- '@id': references/database-description#laboratory-rf
  '@type': Passage
  locator: database_description/Laboratory.csv#row=35
  text: 'column: RF

    expanded name: RAHA

    description: RAHA

    data format: text

    value description: Commonsense evidence:


    Normal range: N < 20'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: 20236bd0ce1fef4fa612f4c5859858ddeecfaab7d513c513d4d54b31e4fd5782
  label: 'Database description files: laboratory-rf'
- '@id': references/database-description#laboratory-c3
  '@type': Passage
  locator: database_description/Laboratory.csv#row=36
  text: 'column: C3

    expanded name: complement 3

    description: complement 3

    data format: integer

    value description: Commonsense evidence:


    Normal range: N > 35'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: 3afce28e08bae5ca9ffe3bd1cd73bb168061de2513ad2674407d9dd4e9208160
  label: 'Database description files: laboratory-c3'
- '@id': references/database-description#laboratory-c4
  '@type': Passage
  locator: database_description/Laboratory.csv#row=37
  text: 'column: C4

    expanded name: complement 4

    description: complement 4

    data format: integer

    value description: Commonsense evidence:


    Normal range: N > 10'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: 755fbbefd2f3fb60533665038fc1ed954eea04779f27170cc0f37308924ea221
  label: 'Database description files: laboratory-c4'
- '@id': references/database-description#laboratory-rnp
  '@type': Passage
  locator: database_description/Laboratory.csv#row=38
  text: 'column: RNP

    expanded name: anti-ribonuclear protein

    description: anti-ribonuclear protein

    data format: text

    value description: Commonsense evidence:


    Normal range: N= -, +-'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: 8219560b77419cb5a3022b4ed682b5fad468d5c6304f91d808bb86de58bd16b9
  label: 'Database description files: laboratory-rnp'
- '@id': references/database-description#laboratory-sm
  '@type': Passage
  locator: database_description/Laboratory.csv#row=39
  text: 'column: SM

    expanded name: anti-SM

    description: anti-SM

    data format: text

    value description: Commonsense evidence:


    Normal range: N= -, +-'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: 2013b77a91146a00882122b8c3dee51641c9e7847a12e8b803cbe7dc7e975003
  label: 'Database description files: laboratory-sm'
- '@id': references/database-description#laboratory-sc170
  '@type': Passage
  locator: database_description/Laboratory.csv#row=40
  text: 'column: SC170

    expanded name: anti-scl70

    description: anti-scl70

    data format: text

    value description: Commonsense evidence:


    Normal range: N= -, +-'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: 70c1e144302d88cf91b38504f770a55c72a3d83ea71aa145662036bb89e5e6a3
  label: 'Database description files: laboratory-sc170'
- '@id': references/database-description#laboratory-ssa
  '@type': Passage
  locator: database_description/Laboratory.csv#row=41
  text: 'column: SSA

    expanded name: anti-SSA

    description: anti-SSA

    data format: text

    value description: Commonsense evidence:


    Normal range: N= -, +-'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: cbf2406f6fd0e803e4ab8b87e40e2112b95ee57b5baf5a2bf72dc01889a0b84c
  label: 'Database description files: laboratory-ssa'
- '@id': references/database-description#laboratory-ssb
  '@type': Passage
  locator: database_description/Laboratory.csv#row=42
  text: 'column: SSB

    expanded name: anti-SSB

    description: anti-SSB

    data format: text

    value description: Commonsense evidence:


    Normal range: N= -, +-'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: 4ae10f99f721745b0b5185d31d7fb35ab584deb960cc0e92e2e7dcf59a2da80b
  label: 'Database description files: laboratory-ssb'
- '@id': references/database-description#laboratory-centromea
  '@type': Passage
  locator: database_description/Laboratory.csv#row=43
  text: 'column: CENTROMEA

    expanded name: anti-centromere

    description: anti-centromere

    data format: text

    value description: Commonsense evidence:


    Normal range: N= -, +-'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: 474a8937c2fb82ff6601ab4fc719a48f65f537f042eeb141b8778158121dd723
  label: 'Database description files: laboratory-centromea'
- '@id': references/database-description#laboratory-dna
  '@type': Passage
  locator: database_description/Laboratory.csv#row=44
  text: 'column: DNA

    expanded name: anti-DNA

    description: anti-DNA

    data format: text

    value description: Commonsense evidence:


    Normal range: N < 8'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: 120cf951c2e90ee2e5940359b29ec6ee6e6ac4e3b8dcc69b47cdbea46ddcb474
  label: 'Database description files: laboratory-dna'
- '@id': references/database-description#laboratory-dna-ii
  '@type': Passage
  locator: database_description/Laboratory.csv#row=45
  text: 'column: DNA-II

    expanded name: anti-DNA

    description: anti-DNA

    data format: integer

    value description: Commonsense evidence:


    Normal range: N < 8'
  textKind: csv-row-fields
  sourceVersion: cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f
  passageSha256: f35ba76daa97a35fd54eb3cfbbb83345c747544dc8477ecd4fd14d01e5ad2fc6
  label: 'Database description files: laboratory-dna-ii'
- '@id': references/database-description#patient-id
  '@type': Passage
  locator: database_description/Patient.csv#row=2
  text: 'column: ID

    description: identification of the patient

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 519838a9f2592760bb26d1fb4f074bc304eee4e7aeaf46d03f652c370230e175
  passageSha256: 6d95c9db78a228691f4c0cab6e94f3315178e27bb393c1a2a082647fe4c2656f
  label: 'Database description files: patient-id'
- '@id': references/database-description#patient-sex
  '@type': Passage
  locator: database_description/Patient.csv#row=3
  text: 'column: SEX

    description: Sex

    data format: text

    value description: F: female; M: male'
  textKind: csv-row-fields
  sourceVersion: 519838a9f2592760bb26d1fb4f074bc304eee4e7aeaf46d03f652c370230e175
  passageSha256: a8b25268017350892776f578351b28234182c55e9f877d6f595ec8b7207d3a4a
  label: 'Database description files: patient-sex'
- '@id': references/database-description#patient-birthday
  '@type': Passage
  locator: database_description/Patient.csv#row=4
  text: 'column: Birthday

    description: Birthday

    data format: date'
  textKind: csv-row-fields
  sourceVersion: 519838a9f2592760bb26d1fb4f074bc304eee4e7aeaf46d03f652c370230e175
  passageSha256: aedea856af1d75a3372f266fcf130a27f1610c938ed9ce1d3ee4a70d45897f6c
  label: 'Database description files: patient-birthday'
- '@id': references/database-description#patient-description
  '@type': Passage
  locator: database_description/Patient.csv#row=5
  text: 'column: Description

    description: the first date when a patient data was recorded

    data format: date

    value description: null or empty: not recorded'
  textKind: csv-row-fields
  sourceVersion: 519838a9f2592760bb26d1fb4f074bc304eee4e7aeaf46d03f652c370230e175
  passageSha256: 241101d735714a79e1a5e57b02265afcf95c5be0ff24c5efe09b85aa57a33e52
  label: 'Database description files: patient-description'
- '@id': references/database-description#patient-first-date
  '@type': Passage
  locator: database_description/Patient.csv#row=6
  text: 'column: First Date

    description: the date when a patient came to the hospital

    data format: date'
  textKind: csv-row-fields
  sourceVersion: 519838a9f2592760bb26d1fb4f074bc304eee4e7aeaf46d03f652c370230e175
  passageSha256: ce892f7301d9bfad2b658b47da189080ab4974a391824123172f154f8e7fc07e
  label: 'Database description files: patient-first-date'
- '@id': references/database-description#patient-admission
  '@type': Passage
  locator: database_description/Patient.csv#row=7
  text: 'column: Admission

    description: patient was admitted to the hospital (+) or followed at the outpatient clinic (-)

    data format: text

    value description: patient was admitted to the hospital (+) or followed at the outpatient clinic (-)'
  textKind: csv-row-fields
  sourceVersion: 519838a9f2592760bb26d1fb4f074bc304eee4e7aeaf46d03f652c370230e175
  passageSha256: 4169bd29fddde997a2e800a54991c7b23583f1c35608c7788c0142dfaff679b7
  label: 'Database description files: patient-admission'
- '@id': references/database-description#patient-diagnosis
  '@type': Passage
  locator: database_description/Patient.csv#row=8
  text: 'column: Diagnosis

    description: disease names

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 519838a9f2592760bb26d1fb4f074bc304eee4e7aeaf46d03f652c370230e175
  passageSha256: a940fab3ee98af4a1f57f6237d95c5091bcb05f2c3e488c964ff38fcb3b0b0c0
  label: 'Database description files: patient-diagnosis'
prov:wasDerivedFrom:
  '@id': https://drive.google.com/file/d/13VLWIwpw5E3d5DUkMvzw7hvHE67a4XkG/view
  label: BIRD Mini-Dev complete package minidev_0703.zip (2025-07-03)
  sourceFileSha256: aeb211c0e39010bbdae3838bb5e8bd27dc446ed77495b1709f85ccc9bf67f2be
  resource: minidev/MINIDEV/dev_databases/thrombosis_prediction/database_description
snapshot: references/database-snapshot
scopeNote: Description files taken unchanged from BIRD Mini-Dev complete package minidev_0703.zip (2025-07-03) (minidev/MINIDEV/dev_databases/thrombosis_prediction/database_description, archive SHA-256 aeb211c0e39010bbdae3838bb5e8bd27dc446ed77495b1709f85ccc9bf67f2be) and used with BIRD Mini-Dev 2026 SQLite snapshot (Mini-Dev 1024) (snapshot SHA-256 87583183c3dc472fba04de702965560a9d7c0a548836613f242317e0eeb83f00).
---

# Database description files

## Provenance

Description files taken unchanged from BIRD Mini-Dev complete package minidev_0703.zip (2025-07-03) (minidev/MINIDEV/dev_databases/thrombosis_prediction/database_description, archive SHA-256 aeb211c0e39010bbdae3838bb5e8bd27dc446ed77495b1709f85ccc9bf67f2be) and used with BIRD Mini-Dev 2026 SQLite snapshot (Mini-Dev 1024) (snapshot SHA-256 87583183c3dc472fba04de702965560a9d7c0a548836613f242317e0eeb83f00). Source: <https://drive.google.com/file/d/13VLWIwpw5E3d5DUkMvzw7hvHE67a4XkG/view>.

| File | SHA-256 |
|---|---|
| `Examination.csv` | `b563c9030159bf169236e4582b653386bd34706e309227bf5eceb63b91eb0a89` |
| `Laboratory.csv` | `cf9704e56cf3aca75e38de09277c307a7f0f726301b472254ce66ff4a352ff9f` |
| `Patient.csv` | `519838a9f2592760bb26d1fb4f074bc304eee4e7aeaf46d03f652c370230e175` |

## examination-id

Locator: `database_description/Examination.csv#row=2`

```text
column: ID
description: identification of the patient
data format: integer
```

## examination-examination-date

Locator: `database_description/Examination.csv#row=3`

```text
column: Examination Date
description: Examination Date
data format: date
```

## examination-acl-igg

Locator: `database_description/Examination.csv#row=4`

```text
column: aCL IgG
expanded name: anti-Cardiolipin antibody (IgG)
description: anti-Cardiolipin antibody (IgG) concentration
data format: real
```

## examination-acl-igm

Locator: `database_description/Examination.csv#row=5`

```text
column: aCL IgM
expanded name: anti-Cardiolipin antibody (IgM)
description: anti-Cardiolipin antibody (IgM) concentration
data format: real
```

## examination-ana

Locator: `database_description/Examination.csv#row=6`

```text
column: ANA
expanded name: anti-nucleus antibody
description: anti-nucleus antibody concentration
data format: integer
```

## examination-ana-pattern

Locator: `database_description/Examination.csv#row=7`

```text
column: ANA Pattern
expanded name: pattern observed in the sheet of ANA examination
description: pattern observed in the sheet of ANA examination
data format: text
```

## examination-acl-iga

Locator: `database_description/Examination.csv#row=8`

```text
column: aCL IgA
expanded name: anti-Cardiolipin antibody (IgA) concentration
description: anti-Cardiolipin antibody (IgA) concentration
data format: integer
```

## examination-diagnosis

Locator: `database_description/Examination.csv#row=9`

```text
column: Diagnosis
description: disease names
data format: text
```

## examination-kct

Locator: `database_description/Examination.csv#row=10`

```text
column: KCT
expanded name: measure of degree of coagulation
description: measure of degree of coagulation
data format: text
value description: +: positive

-: negative
```

## examination-rvvt

Locator: `database_description/Examination.csv#row=11`

```text
column: RVVT
expanded name: measure of degree of coagulation
description: measure of degree of coagulation
data format: text
value description: +: positive

-: negative
```

## examination-lac

Locator: `database_description/Examination.csv#row=12`

```text
column: LAC
expanded name: measure of degree of coagulation
description: measure of degree of coagulation
data format: text
value description: +: positive

-: negative
```

## examination-symptoms

Locator: `database_description/Examination.csv#row=13`

```text
column: Symptoms
description: other symptoms observed
data format: text
```

## examination-thrombosis

Locator: `database_description/Examination.csv#row=14`

```text
column: Thrombosis
description: degree of thrombosis
data format: integer
value description: 0: negative (no thrombosis)
1: positive (the most severe one)
2: positive (severe)3: positive (mild)
```

## laboratory-id

Locator: `database_description/Laboratory.csv#row=2`

```text
column: ID
description: identification of the patient
data format: integer
```

## laboratory-date

Locator: `database_description/Laboratory.csv#row=3`

```text
column: Date
description: Date of the laboratory tests (YYMMDD)
data format: date
```

## laboratory-got

Locator: `database_description/Laboratory.csv#row=4`

```text
column: GOT
expanded name: AST glutamic oxaloacetic transaminase
description: AST glutamic oxaloacetic transaminase
data format: integer
value description: Commonsense evidence:

Normal range: N < 60
```

## laboratory-gpt

Locator: `database_description/Laboratory.csv#row=5`

```text
column: GPT
expanded name: ALT glutamic pyruvic transaminase
description: ALT glutamic pyruvic transaminase
data format: integer
value description: Commonsense evidence:

Normal range: N < 60
```

## laboratory-ldh

Locator: `database_description/Laboratory.csv#row=6`

```text
column: LDH
expanded name: lactate dehydrogenase
description: lactate dehydrogenase
data format: integer
value description: Commonsense evidence:

Normal range: N < 500
```

## laboratory-alp

Locator: `database_description/Laboratory.csv#row=7`

```text
column: ALP
expanded name: alkaliphophatase
description: alkaliphophatase
data format: integer
value description: Commonsense evidence:

Normal range: N < 300
```

## laboratory-tp

Locator: `database_description/Laboratory.csv#row=8`

```text
column: TP
expanded name: total protein
description: total protein
data format: real
value description: Commonsense evidence:

Normal range: 6.0 < N < 8.5
```

## laboratory-alb

Locator: `database_description/Laboratory.csv#row=9`

```text
column: ALB
expanded name: albumin
description: albumin
data format: real
value description: Commonsense evidence:

Normal range: 3.5 < N < 5.5
```

## laboratory-ua

Locator: `database_description/Laboratory.csv#row=10`

```text
column: UA
expanded name: uric acid
description: uric acid
data format: real
value description: Commonsense evidence:

Normal range: N > 8.0 (Male)N > 6.5 (Female)
```

## laboratory-un

Locator: `database_description/Laboratory.csv#row=11`

```text
column: UN
expanded name: urea nitrogen
description: urea nitrogen
data format: integer
value description: Commonsense evidence:

Normal range: N < 30
```

## laboratory-cre

Locator: `database_description/Laboratory.csv#row=12`

```text
column: CRE
expanded name: creatinine
description: creatinine
data format: real
value description: Commonsense evidence:

Normal range: N < 1.5
```

## laboratory-t-bil

Locator: `database_description/Laboratory.csv#row=13`

```text
column: T-BIL
expanded name: total bilirubin
description: total bilirubin
data format: real
value description: Commonsense evidence:

Normal range: N < 2.0
```

## laboratory-t-cho

Locator: `database_description/Laboratory.csv#row=14`

```text
column: T-CHO
expanded name: total cholesterol
description: total cholesterol
data format: integer
value description: Commonsense evidence:
Normal range: N < 250
```

## laboratory-tg

Locator: `database_description/Laboratory.csv#row=15`

```text
column: TG
expanded name: triglyceride
description: triglyceride
data format: integer
value description: Commonsense evidence:

Normal range: N < 200
```

## laboratory-cpk

Locator: `database_description/Laboratory.csv#row=16`

```text
column: CPK
expanded name: creatinine phosphokinase
description: creatinine phosphokinase
data format: integer
value description: Commonsense evidence:
Normal range: N < 250
```

## laboratory-glu

Locator: `database_description/Laboratory.csv#row=17`

```text
column: GLU
expanded name: blood glucose
description: blood glucose
data format: integer
value description: Commonsense evidence:
Normal range: N < 180
```

## laboratory-wbc

Locator: `database_description/Laboratory.csv#row=18`

```text
column: WBC
expanded name: White blood cell
description: White blood cell
data format: real
value description: Commonsense evidence:
Normal range: 3.5 < N < 9.0
```

## laboratory-rbc

Locator: `database_description/Laboratory.csv#row=19`

```text
column: RBC
expanded name: Red blood cell
description: Red blood cell
data format: real
value description: Commonsense evidence:

Normal range: 3.5 < N < 6.0
```

## laboratory-hgb

Locator: `database_description/Laboratory.csv#row=20`

```text
column: HGB
expanded name: Hemoglobin
description: Hemoglobin
data format: real
value description: Commonsense evidence:

Normal range: 10 < N < 17
```

## laboratory-hct

Locator: `database_description/Laboratory.csv#row=21`

```text
column: HCT
expanded name: Hematoclit
description: Hematoclit
data format: real
value description: Commonsense evidence:
Normal range: 29 < N < 52
```

## laboratory-plt

Locator: `database_description/Laboratory.csv#row=22`

```text
column: PLT
expanded name: platelet
description: platelet
data format: integer
value description: Commonsense evidence:

Normal range: 100 < N < 400
```

## laboratory-pt

Locator: `database_description/Laboratory.csv#row=23`

```text
column: PT
expanded name: prothrombin time
description: prothrombin time
data format: real
value description: Commonsense evidence:

Normal range: N < 14
```

## laboratory-aptt

Locator: `database_description/Laboratory.csv#row=24`

```text
column: APTT
expanded name: activated partial prothrombin time
description: activated partial prothrombin time
data format: integer
value description: Commonsense evidence:

Normal range: N < 45
```

## laboratory-fg

Locator: `database_description/Laboratory.csv#row=25`

```text
column: FG
expanded name: fibrinogen
description: fibrinogen
data format: real
value description: Commonsense evidence:

Normal range: 150 < N < 450
```

## laboratory-pic

Locator: `database_description/Laboratory.csv#row=26`

```text
column: PIC
```

## laboratory-tat

Locator: `database_description/Laboratory.csv#row=27`

```text
column: TAT
```

## laboratory-tat2

Locator: `database_description/Laboratory.csv#row=28`

```text
column: TAT2
```

## laboratory-u-pro

Locator: `database_description/Laboratory.csv#row=29`

```text
column: U-PRO
expanded name: proteinuria
description: proteinuria
data format: text
value description: Commonsense evidence:

Normal range: 0 < N < 30
```

## laboratory-igg

Locator: `database_description/Laboratory.csv#row=30`

```text
column: IGG
expanded name: Ig G
description: Ig G
data format: integer
value description: Commonsense evidence:

Normal range: 900 < N < 2000
```

## laboratory-iga

Locator: `database_description/Laboratory.csv#row=31`

```text
column: IGA
expanded name: Ig A
description: Ig A
data format: integer
value description: Commonsense evidence:

Normal range: 80 < N < 500
```

## laboratory-igm

Locator: `database_description/Laboratory.csv#row=32`

```text
column: IGM
expanded name: Ig M
description: Ig M
data format: integer
value description: Commonsense evidence:

Normal range: 40 < N < 400
```

## laboratory-crp

Locator: `database_description/Laboratory.csv#row=33`

```text
column: CRP
expanded name: C-reactive protein
description: C-reactive protein
data format: text
value description: Commonsense evidence:

Normal range: N= -, +-, or N < 1.0
```

## laboratory-ra

Locator: `database_description/Laboratory.csv#row=34`

```text
column: RA
expanded name: Rhuematoid Factor
description: Rhuematoid Factor
data format: text
value description: Commonsense evidence:

Normal range: N= -, +-
```

## laboratory-rf

Locator: `database_description/Laboratory.csv#row=35`

```text
column: RF
expanded name: RAHA
description: RAHA
data format: text
value description: Commonsense evidence:

Normal range: N < 20
```

## laboratory-c3

Locator: `database_description/Laboratory.csv#row=36`

```text
column: C3
expanded name: complement 3
description: complement 3
data format: integer
value description: Commonsense evidence:

Normal range: N > 35
```

## laboratory-c4

Locator: `database_description/Laboratory.csv#row=37`

```text
column: C4
expanded name: complement 4
description: complement 4
data format: integer
value description: Commonsense evidence:

Normal range: N > 10
```

## laboratory-rnp

Locator: `database_description/Laboratory.csv#row=38`

```text
column: RNP
expanded name: anti-ribonuclear protein
description: anti-ribonuclear protein
data format: text
value description: Commonsense evidence:

Normal range: N= -, +-
```

## laboratory-sm

Locator: `database_description/Laboratory.csv#row=39`

```text
column: SM
expanded name: anti-SM
description: anti-SM
data format: text
value description: Commonsense evidence:

Normal range: N= -, +-
```

## laboratory-sc170

Locator: `database_description/Laboratory.csv#row=40`

```text
column: SC170
expanded name: anti-scl70
description: anti-scl70
data format: text
value description: Commonsense evidence:

Normal range: N= -, +-
```

## laboratory-ssa

Locator: `database_description/Laboratory.csv#row=41`

```text
column: SSA
expanded name: anti-SSA
description: anti-SSA
data format: text
value description: Commonsense evidence:

Normal range: N= -, +-
```

## laboratory-ssb

Locator: `database_description/Laboratory.csv#row=42`

```text
column: SSB
expanded name: anti-SSB
description: anti-SSB
data format: text
value description: Commonsense evidence:

Normal range: N= -, +-
```

## laboratory-centromea

Locator: `database_description/Laboratory.csv#row=43`

```text
column: CENTROMEA
expanded name: anti-centromere
description: anti-centromere
data format: text
value description: Commonsense evidence:

Normal range: N= -, +-
```

## laboratory-dna

Locator: `database_description/Laboratory.csv#row=44`

```text
column: DNA
expanded name: anti-DNA
description: anti-DNA
data format: text
value description: Commonsense evidence:

Normal range: N < 8
```

## laboratory-dna-ii

Locator: `database_description/Laboratory.csv#row=45`

```text
column: DNA-II
expanded name: anti-DNA
description: anti-DNA
data format: integer
value description: Commonsense evidence:

Normal range: N < 8
```

## patient-id

Locator: `database_description/Patient.csv#row=2`

```text
column: ID
description: identification of the patient
data format: integer
```

## patient-sex

Locator: `database_description/Patient.csv#row=3`

```text
column: SEX
description: Sex
data format: text
value description: F: female; M: male
```

## patient-birthday

Locator: `database_description/Patient.csv#row=4`

```text
column: Birthday
description: Birthday
data format: date
```

## patient-description

Locator: `database_description/Patient.csv#row=5`

```text
column: Description
description: the first date when a patient data was recorded
data format: date
value description: null or empty: not recorded
```

## patient-first-date

Locator: `database_description/Patient.csv#row=6`

```text
column: First Date
description: the date when a patient came to the hospital
data format: date
```

## patient-admission

Locator: `database_description/Patient.csv#row=7`

```text
column: Admission
description: patient was admitted to the hospital (+) or followed at the outpatient clinic (-)
data format: text
value description: patient was admitted to the hospital (+) or followed at the outpatient clinic (-)
```

## patient-diagnosis

Locator: `database_description/Patient.csv#row=8`

```text
column: Diagnosis
description: disease names
data format: text
```
