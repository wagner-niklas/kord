---
type: reference
title: Database description files
description: The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/financial/
'@id': references/database-description
'@type': Reference
isPartOf: ./
page: references/database-description.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: benchmark-database-description
lifecycle: accepted
passage:
- '@id': references/database-description#account-account-id
  '@type': Passage
  locator: database_description/account.csv#row=2
  text: 'column: account_id

    expanded name: account id

    description: the id of the account

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 98f9b72619c30593fadc013efc668d081193f34f2bda1353214c48c8013f03b3
  passageSha256: 06e272affeafd0e3c92659fddd2ac71782f5c3b421d3663f9f03c778a57f1d6f
  label: 'Database description files: account-account-id'
- '@id': references/database-description#account-district-id
  '@type': Passage
  locator: database_description/account.csv#row=3
  text: 'column: district_id

    expanded name: location of branch

    description: location of branch

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 98f9b72619c30593fadc013efc668d081193f34f2bda1353214c48c8013f03b3
  passageSha256: 4fb88bd8a9af5c1e1c8f145843bcb9d6d09ce188ff114b7fbb3f5359ff97ec09
  label: 'Database description files: account-district-id'
- '@id': references/database-description#account-frequency
  '@type': Passage
  locator: database_description/account.csv#row=4
  text: 'column: frequency

    expanded name: frequency

    description: frequency of the acount

    data format: text

    value description: "POPLATEK MESICNE" stands for monthly issuance

    "POPLATEK TYDNE" stands for weekly issuance

    "POPLATEK PO OBRATU" stands for issuance after transaction'
  textKind: csv-row-fields
  sourceVersion: 98f9b72619c30593fadc013efc668d081193f34f2bda1353214c48c8013f03b3
  passageSha256: 39ec1db6419cf87f123c43fc37f70bf787942c7e8ae47c2ce61943dbdf569b8c
  label: 'Database description files: account-frequency'
- '@id': references/database-description#account-date
  '@type': Passage
  locator: database_description/account.csv#row=5
  text: 'column: date

    expanded name: date

    description: the creation date of the account

    data format: date

    value description: in the form YYMMDD'
  textKind: csv-row-fields
  sourceVersion: 98f9b72619c30593fadc013efc668d081193f34f2bda1353214c48c8013f03b3
  passageSha256: b7fcc10f34024754d522c09a651cf5356ac4117784ab7c1e30beeb4280239c59
  label: 'Database description files: account-date'
- '@id': references/database-description#card-card-id
  '@type': Passage
  locator: database_description/card.csv#row=2
  text: 'column: card_id

    expanded name: credit card id

    description: id number of credit card

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 1dd79bf48c7696a5e6c3fc4835c9994b129f58307ad75c2f874f9cd1078fe300
  passageSha256: 9283faa1cbd3bf1226307da01c04cfeee266c0210182768e44ea37b0de5d55fd
  label: 'Database description files: card-card-id'
- '@id': references/database-description#card-disp-id
  '@type': Passage
  locator: database_description/card.csv#row=3
  text: 'column: disp_id

    expanded name: disposition id

    description: disposition id

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 1dd79bf48c7696a5e6c3fc4835c9994b129f58307ad75c2f874f9cd1078fe300
  passageSha256: 95557c92d5ddefec4e8d0aacdc9cedbceca86b8a2f3bab3c2afe9e480ea4f563
  label: 'Database description files: card-disp-id'
- '@id': references/database-description#card-type
  '@type': Passage
  locator: database_description/card.csv#row=4
  text: "column: type\ndescription: type of credit card\ndata format: text\nvalue description: \"junior\": junior class of credit card; \n\"classic\": standard class of credit card; \n\"gold\": high-level credit card"
  textKind: csv-row-fields
  sourceVersion: 1dd79bf48c7696a5e6c3fc4835c9994b129f58307ad75c2f874f9cd1078fe300
  passageSha256: 14caa9d859878e29c960f9a6157fc8637e19187b443fcb2d3b6c2ed66faf6bfa
  label: 'Database description files: card-type'
- '@id': references/database-description#card-issued
  '@type': Passage
  locator: database_description/card.csv#row=5
  text: 'column: issued

    description: the date when the credit card issued

    data format: date

    value description: in the form YYMMDD'
  textKind: csv-row-fields
  sourceVersion: 1dd79bf48c7696a5e6c3fc4835c9994b129f58307ad75c2f874f9cd1078fe300
  passageSha256: 5ec001584b1ee1769a76ab04cc9719167092b920118ad9ed3620088e22e3ebd7
  label: 'Database description files: card-issued'
- '@id': references/database-description#client-client-id
  '@type': Passage
  locator: database_description/client.csv#row=2
  text: 'column: client_id

    description: the unique number

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: d1ef6f74b4730737517307c2f3b219496af264d83fe3e34f435c078b368dd800
  passageSha256: 329fd443ddc0b44d27cc12355ea0d4dba3b0ab776bab3c63ab35e00613a82400
  label: 'Database description files: client-client-id'
- '@id': references/database-description#client-gender
  '@type': Passage
  locator: database_description/client.csv#row=3
  text: "column: gender\ndata format: text\nvalue description: F：female \nM：male"
  textKind: csv-row-fields
  sourceVersion: d1ef6f74b4730737517307c2f3b219496af264d83fe3e34f435c078b368dd800
  passageSha256: ef2c479bc25dae0eaf5257e8aaf2610ab932d20aea50fea0b0f52ac2209e2efe
  label: 'Database description files: client-gender'
- '@id': references/database-description#client-birth-date
  '@type': Passage
  locator: database_description/client.csv#row=4
  text: 'column: birth_date

    description: birth date

    data format: date'
  textKind: csv-row-fields
  sourceVersion: d1ef6f74b4730737517307c2f3b219496af264d83fe3e34f435c078b368dd800
  passageSha256: 0935b4781313dadbf87b9e3387dd373089d7727d17cb16b48780046e36babc26
  label: 'Database description files: client-birth-date'
- '@id': references/database-description#client-district-id
  '@type': Passage
  locator: database_description/client.csv#row=5
  text: 'column: district_id

    expanded name: location of branch

    description: location of branch

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: d1ef6f74b4730737517307c2f3b219496af264d83fe3e34f435c078b368dd800
  passageSha256: 4fb88bd8a9af5c1e1c8f145843bcb9d6d09ce188ff114b7fbb3f5359ff97ec09
  label: 'Database description files: client-district-id'
- '@id': references/database-description#disp-disp-id
  '@type': Passage
  locator: database_description/disp.csv#row=2
  text: 'column: disp_id

    expanded name: disposition id

    description: unique number of identifying this row of record

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 3b7ade14650a78e7122fdf4f423c4dae241e923d73039c65e5e85b7ac7919ffe
  passageSha256: 39da5d9ea82a702292d6c280a3c78acc6fb3a83813fdeed919ec4b32197eed35
  label: 'Database description files: disp-disp-id'
- '@id': references/database-description#disp-client-id
  '@type': Passage
  locator: database_description/disp.csv#row=3
  text: 'column: client_id

    description: id number of client

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 3b7ade14650a78e7122fdf4f423c4dae241e923d73039c65e5e85b7ac7919ffe
  passageSha256: eb0e11ba335e37b4b148725e359afb7036130efeadefb16c94bd44ae9f8e12a3
  label: 'Database description files: disp-client-id'
- '@id': references/database-description#disp-account-id
  '@type': Passage
  locator: database_description/disp.csv#row=4
  text: 'column: account_id

    description: id number of account

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 3b7ade14650a78e7122fdf4f423c4dae241e923d73039c65e5e85b7ac7919ffe
  passageSha256: 74e69638eedbe5e5e333ca5c473238792a47bf7d303c738782c6ab6a951dce22
  label: 'Database description files: disp-account-id'
- '@id': references/database-description#disp-type
  '@type': Passage
  locator: database_description/disp.csv#row=5
  text: 'column: type

    description: type of disposition

    data format: text

    value description: "OWNER" : "USER" : "DISPONENT"

    commonsense evidence:

    the account can only have the right to issue permanent orders or apply for loans'
  textKind: csv-row-fields
  sourceVersion: 3b7ade14650a78e7122fdf4f423c4dae241e923d73039c65e5e85b7ac7919ffe
  passageSha256: decdc6170c4a29d8c695e26578aff5d6b03fcaaf853f0bc30ac04ec9768b1660
  label: 'Database description files: disp-type'
- '@id': references/database-description#district-district-id
  '@type': Passage
  locator: database_description/district.csv#row=2
  text: 'column: district_id

    expanded name: location of branch

    description: location of branch

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 6da804294fe9e7f9f8285759b842e39e0c5c8cb10390a93d5e292c2cb28fdc48
  passageSha256: 4fb88bd8a9af5c1e1c8f145843bcb9d6d09ce188ff114b7fbb3f5359ff97ec09
  label: 'Database description files: district-district-id'
- '@id': references/database-description#district-a2
  '@type': Passage
  locator: database_description/district.csv#row=3
  text: 'column: A2

    expanded name: district_name

    description: district_name

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 6da804294fe9e7f9f8285759b842e39e0c5c8cb10390a93d5e292c2cb28fdc48
  passageSha256: c15a63f4fdd5dc8b9c546038a0a8d5610179b80f04de760637546d0600dfd40c
  label: 'Database description files: district-a2'
- '@id': references/database-description#district-a3
  '@type': Passage
  locator: database_description/district.csv#row=4
  text: 'column: A3

    expanded name: region

    description: region

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 6da804294fe9e7f9f8285759b842e39e0c5c8cb10390a93d5e292c2cb28fdc48
  passageSha256: 21bd7735f21902d7840f4b90d04e496ece43d68233ccb6e36cf814d582ed7c8a
  label: 'Database description files: district-a3'
- '@id': references/database-description#district-a4
  '@type': Passage
  locator: database_description/district.csv#row=5
  text: 'column: A4

    expanded name: number of inhabitants

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 6da804294fe9e7f9f8285759b842e39e0c5c8cb10390a93d5e292c2cb28fdc48
  passageSha256: e876d19e121b5795f8c8d5e1e73489a7f359588e2029183eb6b71b7b6c0ef021
  label: 'Database description files: district-a4'
- '@id': references/database-description#district-a5
  '@type': Passage
  locator: database_description/district.csv#row=6
  text: 'column: A5

    expanded name: no. of municipalities with inhabitants < 499

    description: municipality < district < region

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 6da804294fe9e7f9f8285759b842e39e0c5c8cb10390a93d5e292c2cb28fdc48
  passageSha256: 40c46ec383099b525c6aa4343d0d490e8597de9e6b23d5066cb0b0a18b3f9d87
  label: 'Database description files: district-a5'
- '@id': references/database-description#district-a6
  '@type': Passage
  locator: database_description/district.csv#row=7
  text: 'column: A6

    expanded name: no. of municipalities with inhabitants 500-1999

    description: municipality < district < region

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 6da804294fe9e7f9f8285759b842e39e0c5c8cb10390a93d5e292c2cb28fdc48
  passageSha256: d896b2028879416cd968e435dd4f610206d45cb454259db75fdffa0cabe4c9b3
  label: 'Database description files: district-a6'
- '@id': references/database-description#district-a7
  '@type': Passage
  locator: database_description/district.csv#row=8
  text: 'column: A7

    expanded name: no. of municipalities with inhabitants 2000-9999

    description: municipality < district < region

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 6da804294fe9e7f9f8285759b842e39e0c5c8cb10390a93d5e292c2cb28fdc48
  passageSha256: f5c316496776b10837c9c9439dc1e1faf9c44013290d9f2f52c1c272f077ef56
  label: 'Database description files: district-a7'
- '@id': references/database-description#district-a8
  '@type': Passage
  locator: database_description/district.csv#row=9
  text: 'column: A8

    expanded name: no. of municipalities with inhabitants > 10000

    description: municipality < district < region

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 6da804294fe9e7f9f8285759b842e39e0c5c8cb10390a93d5e292c2cb28fdc48
  passageSha256: 241a578bae1c4dc823fe467c87cf94075abfdb4f88c0b5d22dad93d229ef0535
  label: 'Database description files: district-a8'
- '@id': references/database-description#district-a9
  '@type': Passage
  locator: database_description/district.csv#row=10
  text: 'column: A9

    data format: integer

    value description: not useful'
  textKind: csv-row-fields
  sourceVersion: 6da804294fe9e7f9f8285759b842e39e0c5c8cb10390a93d5e292c2cb28fdc48
  passageSha256: 1577ec0202871528029936cee0bf559c6e112f2372a6ad9200cf8ace7784b01d
  label: 'Database description files: district-a9'
- '@id': references/database-description#district-a10
  '@type': Passage
  locator: database_description/district.csv#row=11
  text: 'column: A10

    expanded name: ratio of urban inhabitants

    description: ratio of urban inhabitants

    data format: real'
  textKind: csv-row-fields
  sourceVersion: 6da804294fe9e7f9f8285759b842e39e0c5c8cb10390a93d5e292c2cb28fdc48
  passageSha256: 29cf6ce030bae2e1184405b38bba24d0c7a259394c755bbdfcbc171c15d05c72
  label: 'Database description files: district-a10'
- '@id': references/database-description#district-a11
  '@type': Passage
  locator: database_description/district.csv#row=12
  text: 'column: A11

    expanded name: average salary

    description: average salary

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 6da804294fe9e7f9f8285759b842e39e0c5c8cb10390a93d5e292c2cb28fdc48
  passageSha256: 3c0614c5a15f2c48e29c9783a97f806d2ad7a4c7b4e94bfa43072475ff2dfc84
  label: 'Database description files: district-a11'
- '@id': references/database-description#district-a12
  '@type': Passage
  locator: database_description/district.csv#row=13
  text: 'column: A12

    expanded name: unemployment rate 1995

    description: unemployment rate 1995

    data format: real'
  textKind: csv-row-fields
  sourceVersion: 6da804294fe9e7f9f8285759b842e39e0c5c8cb10390a93d5e292c2cb28fdc48
  passageSha256: 3dfda6ab77740180161feb80bdd5c2de4c36f5caf867ba76ff038d8433947976
  label: 'Database description files: district-a12'
- '@id': references/database-description#district-a13
  '@type': Passage
  locator: database_description/district.csv#row=14
  text: 'column: A13

    expanded name: unemployment rate 1996

    description: unemployment rate 1996

    data format: real'
  textKind: csv-row-fields
  sourceVersion: 6da804294fe9e7f9f8285759b842e39e0c5c8cb10390a93d5e292c2cb28fdc48
  passageSha256: 2a3b0851773b3a8a1e9418f1c45b737f455eb43c07db228edafbec00964d3ff8
  label: 'Database description files: district-a13'
- '@id': references/database-description#district-a14
  '@type': Passage
  locator: database_description/district.csv#row=15
  text: 'column: A14

    expanded name: no. of entrepreneurs per 1000 inhabitants

    description: no. of entrepreneurs per 1000 inhabitants

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 6da804294fe9e7f9f8285759b842e39e0c5c8cb10390a93d5e292c2cb28fdc48
  passageSha256: 3a68f3a987b525d5bc0aa098c508c810c239bfa3aecc20bb2cfd33d96debe06a
  label: 'Database description files: district-a14'
- '@id': references/database-description#district-a15
  '@type': Passage
  locator: database_description/district.csv#row=16
  text: 'column: A15

    expanded name: no. of committed crimes 1995

    description: no. of committed crimes 1995

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 6da804294fe9e7f9f8285759b842e39e0c5c8cb10390a93d5e292c2cb28fdc48
  passageSha256: e9aa553e82d447a36bc8f1c99bc2621f257b37cc938930665739c7e6fcf5da64
  label: 'Database description files: district-a15'
- '@id': references/database-description#district-a16
  '@type': Passage
  locator: database_description/district.csv#row=17
  text: 'column: A16

    expanded name: no. of committed crimes 1996

    description: no. of committed crimes 1996

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 6da804294fe9e7f9f8285759b842e39e0c5c8cb10390a93d5e292c2cb28fdc48
  passageSha256: 39534cf6fff9aab9552551ab9a68f4cfcbe96b4ee311cb5d635a1122dab3620b
  label: 'Database description files: district-a16'
- '@id': references/database-description#loan-loan-id
  '@type': Passage
  locator: database_description/loan.csv#row=2
  text: 'column: loan_id

    description: the id number identifying the loan data

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: e6f4c7393d3973c9647913206ec4da2b9480bca4a8fb1ed45f4d42c433112756
  passageSha256: 525ec6c22ada3dc69857d93b444c59ba0fa4a1233d0ebcb042bf01f3e90c2472
  label: 'Database description files: loan-loan-id'
- '@id': references/database-description#loan-account-id
  '@type': Passage
  locator: database_description/loan.csv#row=3
  text: 'column: account_id

    description: the id number identifying the account

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: e6f4c7393d3973c9647913206ec4da2b9480bca4a8fb1ed45f4d42c433112756
  passageSha256: f47a5200d5d271b0a333affe1d3f93d7dd7d9ee32bf65419b6f1c8b564a6a049
  label: 'Database description files: loan-account-id'
- '@id': references/database-description#loan-date
  '@type': Passage
  locator: database_description/loan.csv#row=4
  text: 'column: date

    description: the date when the loan is approved

    data format: date'
  textKind: csv-row-fields
  sourceVersion: e6f4c7393d3973c9647913206ec4da2b9480bca4a8fb1ed45f4d42c433112756
  passageSha256: 7bcb80d31aef932ff9192a2e3a0c2d6f29b947ee6f61193aa2cd8ec28fec0159
  label: 'Database description files: loan-date'
- '@id': references/database-description#loan-amount
  '@type': Passage
  locator: database_description/loan.csv#row=5
  text: 'column: amount

    description: approved amount

    data format: integer

    value description: unit：US dollar'
  textKind: csv-row-fields
  sourceVersion: e6f4c7393d3973c9647913206ec4da2b9480bca4a8fb1ed45f4d42c433112756
  passageSha256: 7230d6918bbfd10377227d654c2fc01018b2b66873e6d1b13d5ca2e544fef9f8
  label: 'Database description files: loan-amount'
- '@id': references/database-description#loan-duration
  '@type': Passage
  locator: database_description/loan.csv#row=6
  text: 'column: duration

    description: loan duration

    data format: integer

    value description: unit：month'
  textKind: csv-row-fields
  sourceVersion: e6f4c7393d3973c9647913206ec4da2b9480bca4a8fb1ed45f4d42c433112756
  passageSha256: 546423ead456565e99f81bf129da80c464596c917ff479f08a44eba92c92bd96
  label: 'Database description files: loan-duration'
- '@id': references/database-description#loan-payments
  '@type': Passage
  locator: database_description/loan.csv#row=7
  text: 'column: payments

    expanded name: monthly payments

    description: monthly payments

    data format: real

    value description: unit：month'
  textKind: csv-row-fields
  sourceVersion: e6f4c7393d3973c9647913206ec4da2b9480bca4a8fb1ed45f4d42c433112756
  passageSha256: 36ba704559094988db7530c548f306548e115417d8630c400e6cec5ee8a3d28c
  label: 'Database description files: loan-payments'
- '@id': references/database-description#loan-status
  '@type': Passage
  locator: database_description/loan.csv#row=8
  text: 'column: status

    description: repayment status

    data format: text

    value description: ''A'' stands for contract finished, no problems;

    ''B'' stands for contract finished, loan not paid;

    ''C'' stands for running contract, OK so far;

    ''D'' stands for running contract, client in debt'
  textKind: csv-row-fields
  sourceVersion: e6f4c7393d3973c9647913206ec4da2b9480bca4a8fb1ed45f4d42c433112756
  passageSha256: 11dceeaa38ff4dfecaacd98c710e2a690331e8af3e0d141713ad38127860e350
  label: 'Database description files: loan-status'
- '@id': references/database-description#order-order-id
  '@type': Passage
  locator: database_description/order.csv#row=2
  text: 'column: order_id

    description: identifying the unique order

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: d01db89f3121b96a8c5876108d835ad0ab8d8bd5e132d9d823d384ae12706476
  passageSha256: a08004ef948c67cd93f558aad44d298d49382e94108523df2f613c4cdeb53779
  label: 'Database description files: order-order-id'
- '@id': references/database-description#order-account-id
  '@type': Passage
  locator: database_description/order.csv#row=3
  text: 'column: account_id

    description: id number of account

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: d01db89f3121b96a8c5876108d835ad0ab8d8bd5e132d9d823d384ae12706476
  passageSha256: 74e69638eedbe5e5e333ca5c473238792a47bf7d303c738782c6ab6a951dce22
  label: 'Database description files: order-account-id'
- '@id': references/database-description#order-bank-to
  '@type': Passage
  locator: database_description/order.csv#row=4
  text: 'column: bank_to

    expanded name: bank of the recipient

    description: bank of the recipient

    data format: text'
  textKind: csv-row-fields
  sourceVersion: d01db89f3121b96a8c5876108d835ad0ab8d8bd5e132d9d823d384ae12706476
  passageSha256: 94f3e65c4d10d22b0e89fc0370df62ce08d0daf8f555a46822dd43697e318b34
  label: 'Database description files: order-bank-to'
- '@id': references/database-description#order-account-to
  '@type': Passage
  locator: database_description/order.csv#row=5
  text: 'column: account_to

    expanded name: account of the recipient

    description: account of the recipient

    data format: integer

    value description: each bank has unique two-letter code'
  textKind: csv-row-fields
  sourceVersion: d01db89f3121b96a8c5876108d835ad0ab8d8bd5e132d9d823d384ae12706476
  passageSha256: 081ec2ff3bbcce942429223aecc6a09bef6f48180102b6b1ab1b78123a392c90
  label: 'Database description files: order-account-to'
- '@id': references/database-description#order-amount
  '@type': Passage
  locator: database_description/order.csv#row=6
  text: 'column: amount

    expanded name: debited amount

    description: debited amount

    data format: real'
  textKind: csv-row-fields
  sourceVersion: d01db89f3121b96a8c5876108d835ad0ab8d8bd5e132d9d823d384ae12706476
  passageSha256: d3b72f74df098afff68e6730068ce788423f29e6c5c6af39cef7ad6ee55ce62e
  label: 'Database description files: order-amount'
- '@id': references/database-description#order-k-symbol
  '@type': Passage
  locator: database_description/order.csv#row=7
  text: 'column: k_symbol

    expanded name: characterization of the payment

    description: purpose of the payment

    data format: text

    value description: "POJISTNE" stands for insurance payment

    "SIPO" stands for household payment

    "LEASING" stands for leasing

    "UVER" stands for loan payment'
  textKind: csv-row-fields
  sourceVersion: d01db89f3121b96a8c5876108d835ad0ab8d8bd5e132d9d823d384ae12706476
  passageSha256: 50e418aac1c34baa1c6a490317fa64f8dc57de6d309e5b13a62922af27c8c2f8
  label: 'Database description files: order-k-symbol'
- '@id': references/database-description#trans-trans-id
  '@type': Passage
  locator: database_description/trans.csv#row=2
  text: 'column: trans_id

    expanded name: transaction id

    description: transaction id

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 59efafabbb4347853f29ebfc14fdd18633f724a669e7e26cb7b2ecd628d6c4a2
  passageSha256: 2faca968fb7e41cb258c1b30316d21af224e8cbeb011bd477e9d67765185f445
  label: 'Database description files: trans-trans-id'
- '@id': references/database-description#trans-account-id
  '@type': Passage
  locator: database_description/trans.csv#row=3
  text: 'column: account_id

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 59efafabbb4347853f29ebfc14fdd18633f724a669e7e26cb7b2ecd628d6c4a2
  passageSha256: 90a4129406091776005c6043a61da419ba3d850b36b21aff40d9d9c94a096f09
  label: 'Database description files: trans-account-id'
- '@id': references/database-description#trans-date
  '@type': Passage
  locator: database_description/trans.csv#row=4
  text: 'column: date

    expanded name: date of transaction

    description: date of transaction

    data format: date'
  textKind: csv-row-fields
  sourceVersion: 59efafabbb4347853f29ebfc14fdd18633f724a669e7e26cb7b2ecd628d6c4a2
  passageSha256: 5f7f29bf0facb94c7862e3b30b51e24227e13d15b5a1deaac82967bc90638262
  label: 'Database description files: trans-date'
- '@id': references/database-description#trans-type
  '@type': Passage
  locator: database_description/trans.csv#row=5
  text: 'column: type

    expanded name: +/- transaction

    description: +/- transaction

    data format: text

    value description: "PRIJEM" stands for credit

    "VYDAJ" stands for withdrawal'
  textKind: csv-row-fields
  sourceVersion: 59efafabbb4347853f29ebfc14fdd18633f724a669e7e26cb7b2ecd628d6c4a2
  passageSha256: b2fffc3c249468640c237fc9bf06070122688fcfd8118ebc5cb9c401934b331f
  label: 'Database description files: trans-type'
- '@id': references/database-description#trans-operation
  '@type': Passage
  locator: database_description/trans.csv#row=6
  text: 'column: operation

    expanded name: mode of transaction

    description: mode of transaction

    data format: text

    value description: "VYBER KARTOU": credit card withdrawal

    "VKLAD": credit in cash

    "PREVOD Z UCTU" :collection from another bank

    "VYBER": withdrawal in cash

    "PREVOD NA UCET": remittance to another bank'
  textKind: csv-row-fields
  sourceVersion: 59efafabbb4347853f29ebfc14fdd18633f724a669e7e26cb7b2ecd628d6c4a2
  passageSha256: 1ff2c75b31698221f6c21bdcdef4644e7a627bd5235b6376bb1625a651cd1857
  label: 'Database description files: trans-operation'
- '@id': references/database-description#trans-amount
  '@type': Passage
  locator: database_description/trans.csv#row=7
  text: 'column: amount

    expanded name: amount of money

    description: amount of money

    data format: integer

    value description: Unit：USD'
  textKind: csv-row-fields
  sourceVersion: 59efafabbb4347853f29ebfc14fdd18633f724a669e7e26cb7b2ecd628d6c4a2
  passageSha256: 62d88036738f36cb8e362e82405d61416ef76abce85e776aacf0f99e02dcdcdc
  label: 'Database description files: trans-amount'
- '@id': references/database-description#trans-balance
  '@type': Passage
  locator: database_description/trans.csv#row=8
  text: 'column: balance

    expanded name: balance after transaction

    description: balance after transaction

    data format: integer

    value description: Unit：USD'
  textKind: csv-row-fields
  sourceVersion: 59efafabbb4347853f29ebfc14fdd18633f724a669e7e26cb7b2ecd628d6c4a2
  passageSha256: f76f121169f36e4b4620ff0b941fc94895c048ab56d133de791ad253f5c48bee
  label: 'Database description files: trans-balance'
- '@id': references/database-description#trans-k-symbol
  '@type': Passage
  locator: database_description/trans.csv#row=9
  text: 'column: k_symbol

    expanded name: characterization of the transaction

    data format: text

    value description: "POJISTNE": stands for insurrance payment

    "SLUZBY": stands for payment for statement

    "UROK": stands for interest credited

    "SANKC. UROK": sanction interest if negative balance

    "SIPO": stands for household

    "DUCHOD": stands for old-age pension

    "UVER": stands for loan payment'
  textKind: csv-row-fields
  sourceVersion: 59efafabbb4347853f29ebfc14fdd18633f724a669e7e26cb7b2ecd628d6c4a2
  passageSha256: 49711433d8e2c38bf06960bc0233bb0ba12d8f5e3614c53df23a4f3dc127eae4
  label: 'Database description files: trans-k-symbol'
- '@id': references/database-description#trans-bank
  '@type': Passage
  locator: database_description/trans.csv#row=10
  text: 'column: bank

    expanded name: bank of the partner

    data format: text

    value description: each bank has unique two-letter code'
  textKind: csv-row-fields
  sourceVersion: 59efafabbb4347853f29ebfc14fdd18633f724a669e7e26cb7b2ecd628d6c4a2
  passageSha256: 84fb2d3790a7df96764234e3ffc026e6a16425b8d12e23eda9268f0b8e878a22
  label: 'Database description files: trans-bank'
- '@id': references/database-description#trans-account
  '@type': Passage
  locator: database_description/trans.csv#row=11
  text: 'column: account

    expanded name: account of the partner

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 59efafabbb4347853f29ebfc14fdd18633f724a669e7e26cb7b2ecd628d6c4a2
  passageSha256: b8a6fb0ff1e2e5db49ff3ae2a76182fa422f09a26b9e2663b62c3e0ae7b53027
  label: 'Database description files: trans-account'
prov:wasDerivedFrom:
  '@id': https://drive.google.com/file/d/13VLWIwpw5E3d5DUkMvzw7hvHE67a4XkG/view
  label: BIRD Mini-Dev complete package minidev_0703.zip (2025-07-03)
  sourceFileSha256: aeb211c0e39010bbdae3838bb5e8bd27dc446ed77495b1709f85ccc9bf67f2be
  resource: minidev/MINIDEV/dev_databases/financial/database_description
snapshot: references/database-snapshot
scopeNote: Description files taken unchanged from BIRD Mini-Dev complete package minidev_0703.zip (2025-07-03) (minidev/MINIDEV/dev_databases/financial/database_description, archive SHA-256 aeb211c0e39010bbdae3838bb5e8bd27dc446ed77495b1709f85ccc9bf67f2be) and used with BIRD Mini-Dev 2026 SQLite snapshot (Mini-Dev 1024) (snapshot SHA-256 d15d89cdb068a202b6f2b99342af44dffc1d52545b39ceaf62efdc0ba570101e).
---

# Database description files

## Provenance

Description files taken unchanged from BIRD Mini-Dev complete package minidev_0703.zip (2025-07-03) (minidev/MINIDEV/dev_databases/financial/database_description, archive SHA-256 aeb211c0e39010bbdae3838bb5e8bd27dc446ed77495b1709f85ccc9bf67f2be) and used with BIRD Mini-Dev 2026 SQLite snapshot (Mini-Dev 1024) (snapshot SHA-256 d15d89cdb068a202b6f2b99342af44dffc1d52545b39ceaf62efdc0ba570101e). Source: <https://drive.google.com/file/d/13VLWIwpw5E3d5DUkMvzw7hvHE67a4XkG/view>.

| File | SHA-256 |
|---|---|
| `account.csv` | `98f9b72619c30593fadc013efc668d081193f34f2bda1353214c48c8013f03b3` |
| `card.csv` | `1dd79bf48c7696a5e6c3fc4835c9994b129f58307ad75c2f874f9cd1078fe300` |
| `client.csv` | `d1ef6f74b4730737517307c2f3b219496af264d83fe3e34f435c078b368dd800` |
| `disp.csv` | `3b7ade14650a78e7122fdf4f423c4dae241e923d73039c65e5e85b7ac7919ffe` |
| `district.csv` | `6da804294fe9e7f9f8285759b842e39e0c5c8cb10390a93d5e292c2cb28fdc48` |
| `loan.csv` | `e6f4c7393d3973c9647913206ec4da2b9480bca4a8fb1ed45f4d42c433112756` |
| `order.csv` | `d01db89f3121b96a8c5876108d835ad0ab8d8bd5e132d9d823d384ae12706476` |
| `trans.csv` | `59efafabbb4347853f29ebfc14fdd18633f724a669e7e26cb7b2ecd628d6c4a2` |

## account-account-id

Locator: `database_description/account.csv#row=2`

```text
column: account_id
expanded name: account id
description: the id of the account
data format: integer
```

## account-district-id

Locator: `database_description/account.csv#row=3`

```text
column: district_id
expanded name: location of branch
description: location of branch
data format: integer
```

## account-frequency

Locator: `database_description/account.csv#row=4`

```text
column: frequency
expanded name: frequency
description: frequency of the acount
data format: text
value description: "POPLATEK MESICNE" stands for monthly issuance
"POPLATEK TYDNE" stands for weekly issuance
"POPLATEK PO OBRATU" stands for issuance after transaction
```

## account-date

Locator: `database_description/account.csv#row=5`

```text
column: date
expanded name: date
description: the creation date of the account
data format: date
value description: in the form YYMMDD
```

## card-card-id

Locator: `database_description/card.csv#row=2`

```text
column: card_id
expanded name: credit card id
description: id number of credit card
data format: integer
```

## card-disp-id

Locator: `database_description/card.csv#row=3`

```text
column: disp_id
expanded name: disposition id
description: disposition id
data format: integer
```

## card-type

Locator: `database_description/card.csv#row=4`

```text
column: type
description: type of credit card
data format: text
value description: "junior": junior class of credit card; 
"classic": standard class of credit card; 
"gold": high-level credit card
```

## card-issued

Locator: `database_description/card.csv#row=5`

```text
column: issued
description: the date when the credit card issued
data format: date
value description: in the form YYMMDD
```

## client-client-id

Locator: `database_description/client.csv#row=2`

```text
column: client_id
description: the unique number
data format: integer
```

## client-gender

Locator: `database_description/client.csv#row=3`

```text
column: gender
data format: text
value description: F：female 
M：male
```

## client-birth-date

Locator: `database_description/client.csv#row=4`

```text
column: birth_date
description: birth date
data format: date
```

## client-district-id

Locator: `database_description/client.csv#row=5`

```text
column: district_id
expanded name: location of branch
description: location of branch
data format: integer
```

## disp-disp-id

Locator: `database_description/disp.csv#row=2`

```text
column: disp_id
expanded name: disposition id
description: unique number of identifying this row of record
data format: integer
```

## disp-client-id

Locator: `database_description/disp.csv#row=3`

```text
column: client_id
description: id number of client
data format: integer
```

## disp-account-id

Locator: `database_description/disp.csv#row=4`

```text
column: account_id
description: id number of account
data format: integer
```

## disp-type

Locator: `database_description/disp.csv#row=5`

```text
column: type
description: type of disposition
data format: text
value description: "OWNER" : "USER" : "DISPONENT"
commonsense evidence:
the account can only have the right to issue permanent orders or apply for loans
```

## district-district-id

Locator: `database_description/district.csv#row=2`

```text
column: district_id
expanded name: location of branch
description: location of branch
data format: integer
```

## district-a2

Locator: `database_description/district.csv#row=3`

```text
column: A2
expanded name: district_name
description: district_name
data format: text
```

## district-a3

Locator: `database_description/district.csv#row=4`

```text
column: A3
expanded name: region
description: region
data format: text
```

## district-a4

Locator: `database_description/district.csv#row=5`

```text
column: A4
expanded name: number of inhabitants
data format: text
```

## district-a5

Locator: `database_description/district.csv#row=6`

```text
column: A5
expanded name: no. of municipalities with inhabitants < 499
description: municipality < district < region
data format: text
```

## district-a6

Locator: `database_description/district.csv#row=7`

```text
column: A6
expanded name: no. of municipalities with inhabitants 500-1999
description: municipality < district < region
data format: text
```

## district-a7

Locator: `database_description/district.csv#row=8`

```text
column: A7
expanded name: no. of municipalities with inhabitants 2000-9999
description: municipality < district < region
data format: text
```

## district-a8

Locator: `database_description/district.csv#row=9`

```text
column: A8
expanded name: no. of municipalities with inhabitants > 10000
description: municipality < district < region
data format: integer
```

## district-a9

Locator: `database_description/district.csv#row=10`

```text
column: A9
data format: integer
value description: not useful
```

## district-a10

Locator: `database_description/district.csv#row=11`

```text
column: A10
expanded name: ratio of urban inhabitants
description: ratio of urban inhabitants
data format: real
```

## district-a11

Locator: `database_description/district.csv#row=12`

```text
column: A11
expanded name: average salary
description: average salary
data format: integer
```

## district-a12

Locator: `database_description/district.csv#row=13`

```text
column: A12
expanded name: unemployment rate 1995
description: unemployment rate 1995
data format: real
```

## district-a13

Locator: `database_description/district.csv#row=14`

```text
column: A13
expanded name: unemployment rate 1996
description: unemployment rate 1996
data format: real
```

## district-a14

Locator: `database_description/district.csv#row=15`

```text
column: A14
expanded name: no. of entrepreneurs per 1000 inhabitants
description: no. of entrepreneurs per 1000 inhabitants
data format: integer
```

## district-a15

Locator: `database_description/district.csv#row=16`

```text
column: A15
expanded name: no. of committed crimes 1995
description: no. of committed crimes 1995
data format: integer
```

## district-a16

Locator: `database_description/district.csv#row=17`

```text
column: A16
expanded name: no. of committed crimes 1996
description: no. of committed crimes 1996
data format: integer
```

## loan-loan-id

Locator: `database_description/loan.csv#row=2`

```text
column: loan_id
description: the id number identifying the loan data
data format: integer
```

## loan-account-id

Locator: `database_description/loan.csv#row=3`

```text
column: account_id
description: the id number identifying the account
data format: integer
```

## loan-date

Locator: `database_description/loan.csv#row=4`

```text
column: date
description: the date when the loan is approved
data format: date
```

## loan-amount

Locator: `database_description/loan.csv#row=5`

```text
column: amount
description: approved amount
data format: integer
value description: unit：US dollar
```

## loan-duration

Locator: `database_description/loan.csv#row=6`

```text
column: duration
description: loan duration
data format: integer
value description: unit：month
```

## loan-payments

Locator: `database_description/loan.csv#row=7`

```text
column: payments
expanded name: monthly payments
description: monthly payments
data format: real
value description: unit：month
```

## loan-status

Locator: `database_description/loan.csv#row=8`

```text
column: status
description: repayment status
data format: text
value description: 'A' stands for contract finished, no problems;
'B' stands for contract finished, loan not paid;
'C' stands for running contract, OK so far;
'D' stands for running contract, client in debt
```

## order-order-id

Locator: `database_description/order.csv#row=2`

```text
column: order_id
description: identifying the unique order
data format: integer
```

## order-account-id

Locator: `database_description/order.csv#row=3`

```text
column: account_id
description: id number of account
data format: integer
```

## order-bank-to

Locator: `database_description/order.csv#row=4`

```text
column: bank_to
expanded name: bank of the recipient
description: bank of the recipient
data format: text
```

## order-account-to

Locator: `database_description/order.csv#row=5`

```text
column: account_to
expanded name: account of the recipient
description: account of the recipient
data format: integer
value description: each bank has unique two-letter code
```

## order-amount

Locator: `database_description/order.csv#row=6`

```text
column: amount
expanded name: debited amount
description: debited amount
data format: real
```

## order-k-symbol

Locator: `database_description/order.csv#row=7`

```text
column: k_symbol
expanded name: characterization of the payment
description: purpose of the payment
data format: text
value description: "POJISTNE" stands for insurance payment
"SIPO" stands for household payment
"LEASING" stands for leasing
"UVER" stands for loan payment
```

## trans-trans-id

Locator: `database_description/trans.csv#row=2`

```text
column: trans_id
expanded name: transaction id
description: transaction id
data format: integer
```

## trans-account-id

Locator: `database_description/trans.csv#row=3`

```text
column: account_id
data format: integer
```

## trans-date

Locator: `database_description/trans.csv#row=4`

```text
column: date
expanded name: date of transaction
description: date of transaction
data format: date
```

## trans-type

Locator: `database_description/trans.csv#row=5`

```text
column: type
expanded name: +/- transaction
description: +/- transaction
data format: text
value description: "PRIJEM" stands for credit
"VYDAJ" stands for withdrawal
```

## trans-operation

Locator: `database_description/trans.csv#row=6`

```text
column: operation
expanded name: mode of transaction
description: mode of transaction
data format: text
value description: "VYBER KARTOU": credit card withdrawal
"VKLAD": credit in cash
"PREVOD Z UCTU" :collection from another bank
"VYBER": withdrawal in cash
"PREVOD NA UCET": remittance to another bank
```

## trans-amount

Locator: `database_description/trans.csv#row=7`

```text
column: amount
expanded name: amount of money
description: amount of money
data format: integer
value description: Unit：USD
```

## trans-balance

Locator: `database_description/trans.csv#row=8`

```text
column: balance
expanded name: balance after transaction
description: balance after transaction
data format: integer
value description: Unit：USD
```

## trans-k-symbol

Locator: `database_description/trans.csv#row=9`

```text
column: k_symbol
expanded name: characterization of the transaction
data format: text
value description: "POJISTNE": stands for insurrance payment
"SLUZBY": stands for payment for statement
"UROK": stands for interest credited
"SANKC. UROK": sanction interest if negative balance
"SIPO": stands for household
"DUCHOD": stands for old-age pension
"UVER": stands for loan payment
```

## trans-bank

Locator: `database_description/trans.csv#row=10`

```text
column: bank
expanded name: bank of the partner
data format: text
value description: each bank has unique two-letter code
```

## trans-account

Locator: `database_description/trans.csv#row=11`

```text
column: account
expanded name: account of the partner
data format: integer
```
