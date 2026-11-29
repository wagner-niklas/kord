---
type: reference
title: Database description files
description: The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/student-club/
'@id': references/database-description
'@type': Reference
isPartOf: ./
page: references/database-description.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: benchmark-database-description
lifecycle: accepted
passage:
- '@id': references/database-description#attendance-link-to-event
  '@type': Passage
  locator: database_description/Attendance.csv#row=2
  text: 'column: link_to_event

    expanded name: link to event

    description: The unique identifier of the event which was attended

    data format: text

    value description: References the Event table'
  textKind: csv-row-fields
  sourceVersion: 33a5d912e8fea231ecd73d1ee3847433ced7d1768b91866bd1403fb7fd88ea22
  passageSha256: ba1c3faa0a6399e2cb8b4e6c761d619083e64ce0a14cd9c5ba4b6f6091b13a7b
  label: 'Database description files: attendance-link-to-event'
- '@id': references/database-description#attendance-link-to-member
  '@type': Passage
  locator: database_description/Attendance.csv#row=3
  text: 'column: link_to_member

    expanded name: link to member

    description: The unique identifier of the member who attended the event

    data format: text

    value description: References the Member table'
  textKind: csv-row-fields
  sourceVersion: 33a5d912e8fea231ecd73d1ee3847433ced7d1768b91866bd1403fb7fd88ea22
  passageSha256: 1c66d0f02fa308a73a089ceb72e303bac9b2bae9bd3e386da1baba8f2c9be77e
  label: 'Database description files: attendance-link-to-member'
- '@id': references/database-description#budget-budget-id
  '@type': Passage
  locator: database_description/Budget.csv#row=2
  text: 'column: budget_id

    expanded name: budget id

    description: A unique identifier for the budget entry

    data format: text'
  textKind: csv-row-fields
  sourceVersion: b9000d8f18b4a1613ea3c1877a41823375c2405647756a694591722ba86e60cd
  passageSha256: 6a33104ba04bf2e10ae7a50ff02512a6e9bc36c35b415ba7363aa9715f176ab8
  label: 'Database description files: budget-budget-id'
- '@id': references/database-description#budget-category
  '@type': Passage
  locator: database_description/Budget.csv#row=3
  text: 'column: category

    description: The area for which the amount is budgeted, such as, advertisement, food, parking

    data format: text'
  textKind: csv-row-fields
  sourceVersion: b9000d8f18b4a1613ea3c1877a41823375c2405647756a694591722ba86e60cd
  passageSha256: 3d6d7720ff0a8d796c5cc4c003267b3b68a51551739deddcf8e6f3b3096d384e
  label: 'Database description files: budget-category'
- '@id': references/database-description#budget-spent
  '@type': Passage
  locator: database_description/Budget.csv#row=4
  text: 'column: spent

    description: The total amount spent in the budgeted category for an event.

    data format: real

    value description: the unit is dollar. This is summarized from the Expense table'
  textKind: csv-row-fields
  sourceVersion: b9000d8f18b4a1613ea3c1877a41823375c2405647756a694591722ba86e60cd
  passageSha256: 4fcf39cbabb6ce821f99872e1cf95b3ed85dff64c322e256f365c8c83409b3e3
  label: 'Database description files: budget-spent'
- '@id': references/database-description#budget-remaining
  '@type': Passage
  locator: database_description/Budget.csv#row=5
  text: "column: remaining\ndescription: A value calculated as the amount budgeted minus the amount spent\ndata format: real\nvalue description: the unit is dollar \ncommonsense evidence: If the remaining < 0, it means that the cost has exceeded the budget."
  textKind: csv-row-fields
  sourceVersion: b9000d8f18b4a1613ea3c1877a41823375c2405647756a694591722ba86e60cd
  passageSha256: bf63da02b4044407693ed936836a0730f1e67616ef669b016518c10691d2893c
  label: 'Database description files: budget-remaining'
- '@id': references/database-description#budget-amount
  '@type': Passage
  locator: database_description/Budget.csv#row=6
  text: "column: amount\ndescription: The amount budgeted for the specified category and event\ndata format: integer\nvalue description: the unit is dollar \ncommonsense evidence:\nsome computation like: amount = spent + remaining"
  textKind: csv-row-fields
  sourceVersion: b9000d8f18b4a1613ea3c1877a41823375c2405647756a694591722ba86e60cd
  passageSha256: 74dfdae4e66ac1f28c12b2419a847d0360b7511d5574d938df9318b64c20ecf2
  label: 'Database description files: budget-amount'
- '@id': references/database-description#budget-event-status
  '@type': Passage
  locator: database_description/Budget.csv#row=7
  text: "column: event_status\nexpanded name: event status\ndescription: the status of the event\ndata format: text\nvalue description: Closed / Open/ Planning \ncommonsense evidence: \n• Closed: It means that the event is closed. The spent and the remaining won't change anymore.\n• Open: It means that the event is already opened. The spent and the remaining will change with new expenses.\n• Planning: The event is not started yet but is planning. The spent and the remaining won't change at this stage."
  textKind: csv-row-fields
  sourceVersion: b9000d8f18b4a1613ea3c1877a41823375c2405647756a694591722ba86e60cd
  passageSha256: f4f18c169594f01a032dd5d9168cf1f5efc91eedbcec48c7d11afdf523ed5e35
  label: 'Database description files: budget-event-status'
- '@id': references/database-description#budget-link-to-event
  '@type': Passage
  locator: database_description/Budget.csv#row=8
  text: 'column: link_to_event

    expanded name: link to event

    description: The unique identifier of the event to which the budget line applies.

    data format: text

    value description: References the Event table'
  textKind: csv-row-fields
  sourceVersion: b9000d8f18b4a1613ea3c1877a41823375c2405647756a694591722ba86e60cd
  passageSha256: 79bedc80c646f18f10cc25c4a1adcddfecb2f87a3ad18591e38c8245a1ba9d1d
  label: 'Database description files: budget-link-to-event'
- '@id': references/database-description#event-event-id
  '@type': Passage
  locator: database_description/Event.csv#row=2
  text: 'column: event_id

    expanded name: event id

    description: A unique identifier for the event

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 1bf99aa2ce4ae79886eb0d4204e3edd1f0c8c0e44ed427c166f3a1a1af0aec04
  passageSha256: 6ae41a3d81eb6ec117119d0eb854fecbac53c4e16ffefeaa48de725d2b83f08b
  label: 'Database description files: event-event-id'
- '@id': references/database-description#event-event-name
  '@type': Passage
  locator: database_description/Event.csv#row=3
  text: 'column: event_name

    expanded name: event name

    description: event name

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 1bf99aa2ce4ae79886eb0d4204e3edd1f0c8c0e44ed427c166f3a1a1af0aec04
  passageSha256: 9a2f9bc850bed558c857520a955fc05f0f764eaa0bd32cc3edded43d8436a69c
  label: 'Database description files: event-event-name'
- '@id': references/database-description#event-event-date
  '@type': Passage
  locator: database_description/Event.csv#row=4
  text: 'column: event_date

    expanded name: event date

    description: The date the event took place or is scheduled to take place

    data format: text

    value description: e.g. 2020-03-10T12:00:00'
  textKind: csv-row-fields
  sourceVersion: 1bf99aa2ce4ae79886eb0d4204e3edd1f0c8c0e44ed427c166f3a1a1af0aec04
  passageSha256: 2e6d3a371a6bf7734d5907ae5200f56ce493646dc061101606ea6e414842740e
  label: 'Database description files: event-event-date'
- '@id': references/database-description#event-type
  '@type': Passage
  locator: database_description/Event.csv#row=5
  text: 'column: type

    description: The kind of event, such as game, social, election

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 1bf99aa2ce4ae79886eb0d4204e3edd1f0c8c0e44ed427c166f3a1a1af0aec04
  passageSha256: 1677908308fc7b8854168c9d46ec820795690786d5cc85ade8c66309bb6bf465
  label: 'Database description files: event-type'
- '@id': references/database-description#event-notes
  '@type': Passage
  locator: database_description/Event.csv#row=6
  text: 'column: notes

    description: A free text field for any notes about the event

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 1bf99aa2ce4ae79886eb0d4204e3edd1f0c8c0e44ed427c166f3a1a1af0aec04
  passageSha256: 241525cb5ca47909b59a3bd8da7539cbb693c75c9e1d666bb998a7987b0b9a22
  label: 'Database description files: event-notes'
- '@id': references/database-description#event-location
  '@type': Passage
  locator: database_description/Event.csv#row=7
  text: 'column: location

    description: Address where the event was held or is to be held or the name of such a location

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 1bf99aa2ce4ae79886eb0d4204e3edd1f0c8c0e44ed427c166f3a1a1af0aec04
  passageSha256: 6dbcb13a624c9ff9a9778b44b7bfa08fa318cc33a52ec85571f59e3e59677160
  label: 'Database description files: event-location'
- '@id': references/database-description#event-status
  '@type': Passage
  locator: database_description/Event.csv#row=8
  text: 'column: status

    description: One of three values indicating if the event is in planning, is opened, or is closed

    data format: text

    value description: Open/ Closed/ Planning'
  textKind: csv-row-fields
  sourceVersion: 1bf99aa2ce4ae79886eb0d4204e3edd1f0c8c0e44ed427c166f3a1a1af0aec04
  passageSha256: e778f4463db31eba794b33d4afcb17cd57a445f7c05c6901c34ba78d0a5832ed
  label: 'Database description files: event-status'
- '@id': references/database-description#expense-expense-id
  '@type': Passage
  locator: database_description/Expense.csv#row=2
  text: 'column: expense_id

    expanded name: expense id

    description: unique id of income

    data format: text'
  textKind: csv-row-fields
  sourceVersion: b323e60df3ebfa3ec64686a1d76bece0bb94d81cfe5b642a54b6763b67be302d
  passageSha256: 46ec2c994bb26324c39322b64a0c2814902cc9df120ce981941d3df008e6cc0c
  label: 'Database description files: expense-expense-id'
- '@id': references/database-description#expense-expense-description
  '@type': Passage
  locator: database_description/Expense.csv#row=3
  text: 'column: expense_description

    expanded name: expense description

    description: A textual description of what the money was spend for

    data format: text'
  textKind: csv-row-fields
  sourceVersion: b323e60df3ebfa3ec64686a1d76bece0bb94d81cfe5b642a54b6763b67be302d
  passageSha256: 795f145afe3e4b103b19721dba53b8081ca29a97b0ba85327836a0a5c0b2dc5b
  label: 'Database description files: expense-expense-description'
- '@id': references/database-description#expense-expense-date
  '@type': Passage
  locator: database_description/Expense.csv#row=4
  text: 'column: expense_date

    expanded name: expense date

    description: The date the expense was incurred

    data format: text

    value description: e.g. YYYY-MM-DD'
  textKind: csv-row-fields
  sourceVersion: b323e60df3ebfa3ec64686a1d76bece0bb94d81cfe5b642a54b6763b67be302d
  passageSha256: 7036c769f2a95fed86a03d36eba02ca94356e26af8cc69ab6c3cf72121143e98
  label: 'Database description files: expense-expense-date'
- '@id': references/database-description#expense-cost
  '@type': Passage
  locator: database_description/Expense.csv#row=5
  text: 'column: cost

    description: The dollar amount of the expense

    data format: real

    value description: the unit is dollar'
  textKind: csv-row-fields
  sourceVersion: b323e60df3ebfa3ec64686a1d76bece0bb94d81cfe5b642a54b6763b67be302d
  passageSha256: 3b77dce95a785143c255f0d51e5fafc4d740c1aca06356652dbc92aca6221354
  label: 'Database description files: expense-cost'
- '@id': references/database-description#expense-approved
  '@type': Passage
  locator: database_description/Expense.csv#row=6
  text: 'column: approved

    description: A true or false value indicating if the expense was approved

    data format: text

    value description: true/ false'
  textKind: csv-row-fields
  sourceVersion: b323e60df3ebfa3ec64686a1d76bece0bb94d81cfe5b642a54b6763b67be302d
  passageSha256: eb0d857a6445138a3e8c50001db8cb6e3f05a2f4ff76e3a9f2de0faf0cfda44d
  label: 'Database description files: expense-approved'
- '@id': references/database-description#expense-link-to-member
  '@type': Passage
  locator: database_description/Expense.csv#row=7
  text: 'column: link_to_member

    expanded name: link to member

    description: The member who incurred the expense

    data format: text'
  textKind: csv-row-fields
  sourceVersion: b323e60df3ebfa3ec64686a1d76bece0bb94d81cfe5b642a54b6763b67be302d
  passageSha256: f9e4855443de4a82da0c56426bf1e71ee02548904656574d9eafb5c78b62fc00
  label: 'Database description files: expense-link-to-member'
- '@id': references/database-description#expense-link-to-budget
  '@type': Passage
  locator: database_description/Expense.csv#row=8
  text: 'column: link_to_budget

    expanded name: link to budget

    description: The unique identifier of the record in the Budget table that indicates the expected total expenditure for a given category and event.

    data format: text

    value description: References the Budget table'
  textKind: csv-row-fields
  sourceVersion: b323e60df3ebfa3ec64686a1d76bece0bb94d81cfe5b642a54b6763b67be302d
  passageSha256: df0b96540995dbb68e49ea8869a61379d1b2f5d699bfb5faa719abdbadd4a203
  label: 'Database description files: expense-link-to-budget'
- '@id': references/database-description#income-income-id
  '@type': Passage
  locator: database_description/Income.csv#row=2
  text: 'column: income_id

    expanded name: income id

    description: A unique identifier for each record of income

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 573755cd0f41a5dce3a053eb877a52f101bf21af745aaf83170093aa5a4d0579
  passageSha256: 1ab07dcffea57b95aaad68d8c9a06e1e7670d7bb796ecad97120bcda8442a6b2
  label: 'Database description files: income-income-id'
- '@id': references/database-description#income-date-received
  '@type': Passage
  locator: database_description/Income.csv#row=3
  text: 'column: date_received

    expanded name: date received

    description: the date that the fund received

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 573755cd0f41a5dce3a053eb877a52f101bf21af745aaf83170093aa5a4d0579
  passageSha256: 0b82bd03daf07535b51cdadff0d8679b0ec5981ae685c3453b4e6b2863cabe5f
  label: 'Database description files: income-date-received'
- '@id': references/database-description#income-amount
  '@type': Passage
  locator: database_description/Income.csv#row=4
  text: 'column: amount

    description: amount of funds

    data format: integer

    value description: the unit is dollar'
  textKind: csv-row-fields
  sourceVersion: 573755cd0f41a5dce3a053eb877a52f101bf21af745aaf83170093aa5a4d0579
  passageSha256: 21eea8fed37dbff73b22f8d10fc99e8853414fa0fec0d747ae2cb0244679ee83
  label: 'Database description files: income-amount'
- '@id': references/database-description#income-source
  '@type': Passage
  locator: database_description/Income.csv#row=5
  text: 'column: source

    description: A value indicating where the funds come from such as dues, or the annual university allocation

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 573755cd0f41a5dce3a053eb877a52f101bf21af745aaf83170093aa5a4d0579
  passageSha256: edf602f2843f23a537915fb8aa309df08a6e2b1380c5324809f42047e549ec9d
  label: 'Database description files: income-source'
- '@id': references/database-description#income-notes
  '@type': Passage
  locator: database_description/Income.csv#row=6
  text: 'column: notes

    description: A free-text value giving any needed details about the receipt of funds

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 573755cd0f41a5dce3a053eb877a52f101bf21af745aaf83170093aa5a4d0579
  passageSha256: e0a260342671d5d3fef96c372efe0722c02117f88de93a9fa0768435f41d397c
  label: 'Database description files: income-notes'
- '@id': references/database-description#income-link-to-member
  '@type': Passage
  locator: database_description/Income.csv#row=7
  text: 'column: link_to_member

    expanded name: link to member

    description: link to member

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 573755cd0f41a5dce3a053eb877a52f101bf21af745aaf83170093aa5a4d0579
  passageSha256: f5c41faa76237550e5d22bd13ba9c916185fdfa9140304dcd50cf7b51e05a077
  label: 'Database description files: income-link-to-member'
- '@id': references/database-description#major-major-id
  '@type': Passage
  locator: database_description/Major.csv#row=2
  text: 'column: major_id

    expanded name: major id

    description: A unique identifier for each major

    data format: text'
  textKind: csv-row-fields
  sourceVersion: baca5c68fa1b1c9a427445bd60a1c8702cbdab9d27d5eb0a4304fb7f2ef32e0d
  passageSha256: d2197a9537208dadcd611e7e04d53481a21aa09612c05aa38a9c4c456a18d27e
  label: 'Database description files: major-major-id'
- '@id': references/database-description#major-major-name
  '@type': Passage
  locator: database_description/Major.csv#row=3
  text: 'column: major_name

    expanded name: major name

    description: major name

    data format: text'
  textKind: csv-row-fields
  sourceVersion: baca5c68fa1b1c9a427445bd60a1c8702cbdab9d27d5eb0a4304fb7f2ef32e0d
  passageSha256: 7f74fd7e11b0aa39dee967f77ad06db4bb9ddc9115e82a521abb020944e3f1e1
  label: 'Database description files: major-major-name'
- '@id': references/database-description#major-department
  '@type': Passage
  locator: database_description/Major.csv#row=4
  text: 'column: department

    description: The name of the department that offers the major

    data format: text'
  textKind: csv-row-fields
  sourceVersion: baca5c68fa1b1c9a427445bd60a1c8702cbdab9d27d5eb0a4304fb7f2ef32e0d
  passageSha256: 02a573d4974aabcc3fd6f54ddc5ebb4f6cba75f9de5c69f8278aa4b7005e3958
  label: 'Database description files: major-department'
- '@id': references/database-description#major-college
  '@type': Passage
  locator: database_description/Major.csv#row=5
  text: 'column: college

    description: The name college that houses the department that offers the major

    data format: text'
  textKind: csv-row-fields
  sourceVersion: baca5c68fa1b1c9a427445bd60a1c8702cbdab9d27d5eb0a4304fb7f2ef32e0d
  passageSha256: 22398e26f04397ae5d6727a4b6549fd14e7ff9643162df5ec95993e26bbd96a3
  label: 'Database description files: major-college'
- '@id': references/database-description#member-member-id
  '@type': Passage
  locator: database_description/Member.csv#row=2
  text: 'column: member_id

    expanded name: member id

    description: unique id of member

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 1b9dda90d5fdccc4f70f057bf594a6935975e55a9f81d333714d74d1f4d9674a
  passageSha256: c9571499c87defb21aed52d888eec41fe1c9f0b2d53dd34e319138840abaee12
  label: 'Database description files: member-member-id'
- '@id': references/database-description#member-first-name
  '@type': Passage
  locator: database_description/Member.csv#row=3
  text: 'column: first_name

    expanded name: first name

    description: member''s first name

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 1b9dda90d5fdccc4f70f057bf594a6935975e55a9f81d333714d74d1f4d9674a
  passageSha256: 3fe9d926824785e7a5ea4799333f7c4afaa677e42734e59c8bc76e4433f4d6e9
  label: 'Database description files: member-first-name'
- '@id': references/database-description#member-last-name
  '@type': Passage
  locator: database_description/Member.csv#row=4
  text: "column: last_name\nexpanded name: last name\ndescription: member's last name\ndata format: text\nvalue description: commonsense evidence: \nfull name is first_name + last_name. e.g. A member's first name is Angela and last name is Sanders. Thus, his/her full name is Angela Sanders."
  textKind: csv-row-fields
  sourceVersion: 1b9dda90d5fdccc4f70f057bf594a6935975e55a9f81d333714d74d1f4d9674a
  passageSha256: 32bcad10015f096beb96ddbbd0166442b04a7f433c1df92562936cb230003683
  label: 'Database description files: member-last-name'
- '@id': references/database-description#member-email
  '@type': Passage
  locator: database_description/Member.csv#row=5
  text: 'column: email

    description: member''s email

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 1b9dda90d5fdccc4f70f057bf594a6935975e55a9f81d333714d74d1f4d9674a
  passageSha256: fca899c1f60ffe78f139212d07b99d18082d6fc623d26ff13f359da6b7f66b41
  label: 'Database description files: member-email'
- '@id': references/database-description#member-position
  '@type': Passage
  locator: database_description/Member.csv#row=6
  text: 'column: position

    description: The position the member holds in the club

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 1b9dda90d5fdccc4f70f057bf594a6935975e55a9f81d333714d74d1f4d9674a
  passageSha256: b33bbc31d41002fd885386f92ae3bf20f86907542c77ff9605404976caded904
  label: 'Database description files: member-position'
- '@id': references/database-description#member-t-shirt-size
  '@type': Passage
  locator: database_description/Member.csv#row=7
  text: 'column: t_shirt_size

    description: The size of tee shirt that member wants when shirts are ordered

    data format: text

    value description: commonsense evidence: usually the student ordered t-shirt with lager size has bigger body shape'
  textKind: csv-row-fields
  sourceVersion: 1b9dda90d5fdccc4f70f057bf594a6935975e55a9f81d333714d74d1f4d9674a
  passageSha256: 8e4f94ccd1c43af0e54417bafb8458cb39e8894a33da4a77c2aa26b2dc9a63c3
  label: 'Database description files: member-t-shirt-size'
- '@id': references/database-description#member-phone
  '@type': Passage
  locator: database_description/Member.csv#row=8
  text: 'column: phone

    description: The best telephone at which to contact the member

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 1b9dda90d5fdccc4f70f057bf594a6935975e55a9f81d333714d74d1f4d9674a
  passageSha256: b78d13caf5b55f4930f52e3a661b7cc63b38070e04d498dc728581e275883638
  label: 'Database description files: member-phone'
- '@id': references/database-description#member-zip
  '@type': Passage
  locator: database_description/Member.csv#row=9
  text: 'column: zip

    description: the zip code of the member''s hometown

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 1b9dda90d5fdccc4f70f057bf594a6935975e55a9f81d333714d74d1f4d9674a
  passageSha256: e3414ae48eb78effa0f97bd1490622183c4d5468bc5c36e5a677f43f8508e4c0
  label: 'Database description files: member-zip'
- '@id': references/database-description#member-link-to-major
  '@type': Passage
  locator: database_description/Member.csv#row=10
  text: 'column: link_to_major

    expanded name: link to major

    description: The unique identifier of the major of the member. References the Major table

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 1b9dda90d5fdccc4f70f057bf594a6935975e55a9f81d333714d74d1f4d9674a
  passageSha256: e09f2fc35e6c122aaaad22a199f2d7b2c0b73467e56f895ce992f14d79eda4bf
  label: 'Database description files: member-link-to-major'
- '@id': references/database-description#zip-code-zip-code
  '@type': Passage
  locator: database_description/Zip_Code.csv#row=2
  text: 'column: zip_code

    expanded name: zip code

    description: The ZIP code itself. A five-digit number identifying a US post office.

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 1c903324ec3ff9decd6abb10ac96e3746e1c1b776a26d3a8d4bf5244c8620ecb
  passageSha256: 47b4091a507f6b89eb7c90c55a426be700ecea5ccb8464e71daa621d12f6caee
  label: 'Database description files: zip-code-zip-code'
- '@id': references/database-description#zip-code-type
  '@type': Passage
  locator: database_description/Zip_Code.csv#row=3
  text: "column: type\ndescription: The kind of ZIP code\ndata format: text\nvalue description: commonsense evidence: \n� Standard: the normal codes with which most people are familiar \n� PO Box: zip codes have post office boxes \n� Unique: zip codes that are assigned to individual organizations."
  textKind: csv-row-fields
  sourceVersion: 1c903324ec3ff9decd6abb10ac96e3746e1c1b776a26d3a8d4bf5244c8620ecb
  passageSha256: d55ee6ce56f9af931da38b5a400529cf9eca23fe6577318260d12817d9320d79
  label: 'Database description files: zip-code-type'
- '@id': references/database-description#zip-code-city
  '@type': Passage
  locator: database_description/Zip_Code.csv#row=4
  text: 'column: city

    description: The city to which the ZIP pertains

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 1c903324ec3ff9decd6abb10ac96e3746e1c1b776a26d3a8d4bf5244c8620ecb
  passageSha256: f13d71acefe1fc98fe889a4c3025c79b43397f1c50271f5e6517f74345e6a6bb
  label: 'Database description files: zip-code-city'
- '@id': references/database-description#zip-code-county
  '@type': Passage
  locator: database_description/Zip_Code.csv#row=5
  text: 'column: county

    description: The county to which the ZIP pertains

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 1c903324ec3ff9decd6abb10ac96e3746e1c1b776a26d3a8d4bf5244c8620ecb
  passageSha256: 11af558e86d9ec972a07b878616a29c48f9a34838dcaa133915827b8fef81566
  label: 'Database description files: zip-code-county'
- '@id': references/database-description#zip-code-state
  '@type': Passage
  locator: database_description/Zip_Code.csv#row=6
  text: 'column: state

    description: The name of the state to which the ZIP pertains

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 1c903324ec3ff9decd6abb10ac96e3746e1c1b776a26d3a8d4bf5244c8620ecb
  passageSha256: 596ca4a0eb42222d5d127c6e113b97053d3d036b8f6a4ed8faa210bc9bf6f61c
  label: 'Database description files: zip-code-state'
- '@id': references/database-description#zip-code-short-state
  '@type': Passage
  locator: database_description/Zip_Code.csv#row=7
  text: 'column: short_state

    expanded name: short state

    description: The abbreviation of the state to which the ZIP pertains

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 1c903324ec3ff9decd6abb10ac96e3746e1c1b776a26d3a8d4bf5244c8620ecb
  passageSha256: 00adb1f72d0e46f9ce71f355382d17df93856d1a5e86ae81a9a6ed4c2058cbce
  label: 'Database description files: zip-code-short-state'
prov:wasDerivedFrom:
  '@id': https://drive.google.com/file/d/13VLWIwpw5E3d5DUkMvzw7hvHE67a4XkG/view
  label: BIRD Mini-Dev complete package minidev_0703.zip (2025-07-03)
  sourceFileSha256: aeb211c0e39010bbdae3838bb5e8bd27dc446ed77495b1709f85ccc9bf67f2be
  resource: minidev/MINIDEV/dev_databases/student_club/database_description
snapshot: references/database-snapshot
scopeNote: Description files taken unchanged from BIRD Mini-Dev complete package minidev_0703.zip (2025-07-03) (minidev/MINIDEV/dev_databases/student_club/database_description, archive SHA-256 aeb211c0e39010bbdae3838bb5e8bd27dc446ed77495b1709f85ccc9bf67f2be) and used with BIRD Mini-Dev 2026 SQLite snapshot (Mini-Dev 1024) (snapshot SHA-256 eb89bcfe97eefa386a27904ec5aa15159811a7eac894ec659a36e48fa9f76b77).
---

# Database description files

## Provenance

Description files taken unchanged from BIRD Mini-Dev complete package minidev_0703.zip (2025-07-03) (minidev/MINIDEV/dev_databases/student_club/database_description, archive SHA-256 aeb211c0e39010bbdae3838bb5e8bd27dc446ed77495b1709f85ccc9bf67f2be) and used with BIRD Mini-Dev 2026 SQLite snapshot (Mini-Dev 1024) (snapshot SHA-256 eb89bcfe97eefa386a27904ec5aa15159811a7eac894ec659a36e48fa9f76b77). Source: <https://drive.google.com/file/d/13VLWIwpw5E3d5DUkMvzw7hvHE67a4XkG/view>.

| File | SHA-256 |
|---|---|
| `Attendance.csv` | `33a5d912e8fea231ecd73d1ee3847433ced7d1768b91866bd1403fb7fd88ea22` |
| `Budget.csv` | `b9000d8f18b4a1613ea3c1877a41823375c2405647756a694591722ba86e60cd` |
| `Event.csv` | `1bf99aa2ce4ae79886eb0d4204e3edd1f0c8c0e44ed427c166f3a1a1af0aec04` |
| `Expense.csv` | `b323e60df3ebfa3ec64686a1d76bece0bb94d81cfe5b642a54b6763b67be302d` |
| `Income.csv` | `573755cd0f41a5dce3a053eb877a52f101bf21af745aaf83170093aa5a4d0579` |
| `Major.csv` | `baca5c68fa1b1c9a427445bd60a1c8702cbdab9d27d5eb0a4304fb7f2ef32e0d` |
| `Member.csv` | `1b9dda90d5fdccc4f70f057bf594a6935975e55a9f81d333714d74d1f4d9674a` |
| `Zip_Code.csv` | `1c903324ec3ff9decd6abb10ac96e3746e1c1b776a26d3a8d4bf5244c8620ecb` |

## attendance-link-to-event

Locator: `database_description/Attendance.csv#row=2`

```text
column: link_to_event
expanded name: link to event
description: The unique identifier of the event which was attended
data format: text
value description: References the Event table
```

## attendance-link-to-member

Locator: `database_description/Attendance.csv#row=3`

```text
column: link_to_member
expanded name: link to member
description: The unique identifier of the member who attended the event
data format: text
value description: References the Member table
```

## budget-budget-id

Locator: `database_description/Budget.csv#row=2`

```text
column: budget_id
expanded name: budget id
description: A unique identifier for the budget entry
data format: text
```

## budget-category

Locator: `database_description/Budget.csv#row=3`

```text
column: category
description: The area for which the amount is budgeted, such as, advertisement, food, parking
data format: text
```

## budget-spent

Locator: `database_description/Budget.csv#row=4`

```text
column: spent
description: The total amount spent in the budgeted category for an event.
data format: real
value description: the unit is dollar. This is summarized from the Expense table
```

## budget-remaining

Locator: `database_description/Budget.csv#row=5`

```text
column: remaining
description: A value calculated as the amount budgeted minus the amount spent
data format: real
value description: the unit is dollar 
commonsense evidence: If the remaining < 0, it means that the cost has exceeded the budget.
```

## budget-amount

Locator: `database_description/Budget.csv#row=6`

```text
column: amount
description: The amount budgeted for the specified category and event
data format: integer
value description: the unit is dollar 
commonsense evidence:
some computation like: amount = spent + remaining
```

## budget-event-status

Locator: `database_description/Budget.csv#row=7`

```text
column: event_status
expanded name: event status
description: the status of the event
data format: text
value description: Closed / Open/ Planning 
commonsense evidence: 
• Closed: It means that the event is closed. The spent and the remaining won't change anymore.
• Open: It means that the event is already opened. The spent and the remaining will change with new expenses.
• Planning: The event is not started yet but is planning. The spent and the remaining won't change at this stage.
```

## budget-link-to-event

Locator: `database_description/Budget.csv#row=8`

```text
column: link_to_event
expanded name: link to event
description: The unique identifier of the event to which the budget line applies.
data format: text
value description: References the Event table
```

## event-event-id

Locator: `database_description/Event.csv#row=2`

```text
column: event_id
expanded name: event id
description: A unique identifier for the event
data format: text
```

## event-event-name

Locator: `database_description/Event.csv#row=3`

```text
column: event_name
expanded name: event name
description: event name
data format: text
```

## event-event-date

Locator: `database_description/Event.csv#row=4`

```text
column: event_date
expanded name: event date
description: The date the event took place or is scheduled to take place
data format: text
value description: e.g. 2020-03-10T12:00:00
```

## event-type

Locator: `database_description/Event.csv#row=5`

```text
column: type
description: The kind of event, such as game, social, election
data format: text
```

## event-notes

Locator: `database_description/Event.csv#row=6`

```text
column: notes
description: A free text field for any notes about the event
data format: text
```

## event-location

Locator: `database_description/Event.csv#row=7`

```text
column: location
description: Address where the event was held or is to be held or the name of such a location
data format: text
```

## event-status

Locator: `database_description/Event.csv#row=8`

```text
column: status
description: One of three values indicating if the event is in planning, is opened, or is closed
data format: text
value description: Open/ Closed/ Planning
```

## expense-expense-id

Locator: `database_description/Expense.csv#row=2`

```text
column: expense_id
expanded name: expense id
description: unique id of income
data format: text
```

## expense-expense-description

Locator: `database_description/Expense.csv#row=3`

```text
column: expense_description
expanded name: expense description
description: A textual description of what the money was spend for
data format: text
```

## expense-expense-date

Locator: `database_description/Expense.csv#row=4`

```text
column: expense_date
expanded name: expense date
description: The date the expense was incurred
data format: text
value description: e.g. YYYY-MM-DD
```

## expense-cost

Locator: `database_description/Expense.csv#row=5`

```text
column: cost
description: The dollar amount of the expense
data format: real
value description: the unit is dollar
```

## expense-approved

Locator: `database_description/Expense.csv#row=6`

```text
column: approved
description: A true or false value indicating if the expense was approved
data format: text
value description: true/ false
```

## expense-link-to-member

Locator: `database_description/Expense.csv#row=7`

```text
column: link_to_member
expanded name: link to member
description: The member who incurred the expense
data format: text
```

## expense-link-to-budget

Locator: `database_description/Expense.csv#row=8`

```text
column: link_to_budget
expanded name: link to budget
description: The unique identifier of the record in the Budget table that indicates the expected total expenditure for a given category and event.
data format: text
value description: References the Budget table
```

## income-income-id

Locator: `database_description/Income.csv#row=2`

```text
column: income_id
expanded name: income id
description: A unique identifier for each record of income
data format: text
```

## income-date-received

Locator: `database_description/Income.csv#row=3`

```text
column: date_received
expanded name: date received
description: the date that the fund received
data format: text
```

## income-amount

Locator: `database_description/Income.csv#row=4`

```text
column: amount
description: amount of funds
data format: integer
value description: the unit is dollar
```

## income-source

Locator: `database_description/Income.csv#row=5`

```text
column: source
description: A value indicating where the funds come from such as dues, or the annual university allocation
data format: text
```

## income-notes

Locator: `database_description/Income.csv#row=6`

```text
column: notes
description: A free-text value giving any needed details about the receipt of funds
data format: text
```

## income-link-to-member

Locator: `database_description/Income.csv#row=7`

```text
column: link_to_member
expanded name: link to member
description: link to member
data format: text
```

## major-major-id

Locator: `database_description/Major.csv#row=2`

```text
column: major_id
expanded name: major id
description: A unique identifier for each major
data format: text
```

## major-major-name

Locator: `database_description/Major.csv#row=3`

```text
column: major_name
expanded name: major name
description: major name
data format: text
```

## major-department

Locator: `database_description/Major.csv#row=4`

```text
column: department
description: The name of the department that offers the major
data format: text
```

## major-college

Locator: `database_description/Major.csv#row=5`

```text
column: college
description: The name college that houses the department that offers the major
data format: text
```

## member-member-id

Locator: `database_description/Member.csv#row=2`

```text
column: member_id
expanded name: member id
description: unique id of member
data format: text
```

## member-first-name

Locator: `database_description/Member.csv#row=3`

```text
column: first_name
expanded name: first name
description: member's first name
data format: text
```

## member-last-name

Locator: `database_description/Member.csv#row=4`

```text
column: last_name
expanded name: last name
description: member's last name
data format: text
value description: commonsense evidence: 
full name is first_name + last_name. e.g. A member's first name is Angela and last name is Sanders. Thus, his/her full name is Angela Sanders.
```

## member-email

Locator: `database_description/Member.csv#row=5`

```text
column: email
description: member's email
data format: text
```

## member-position

Locator: `database_description/Member.csv#row=6`

```text
column: position
description: The position the member holds in the club
data format: text
```

## member-t-shirt-size

Locator: `database_description/Member.csv#row=7`

```text
column: t_shirt_size
description: The size of tee shirt that member wants when shirts are ordered
data format: text
value description: commonsense evidence: usually the student ordered t-shirt with lager size has bigger body shape
```

## member-phone

Locator: `database_description/Member.csv#row=8`

```text
column: phone
description: The best telephone at which to contact the member
data format: text
```

## member-zip

Locator: `database_description/Member.csv#row=9`

```text
column: zip
description: the zip code of the member's hometown
data format: integer
```

## member-link-to-major

Locator: `database_description/Member.csv#row=10`

```text
column: link_to_major
expanded name: link to major
description: The unique identifier of the major of the member. References the Major table
data format: text
```

## zip-code-zip-code

Locator: `database_description/Zip_Code.csv#row=2`

```text
column: zip_code
expanded name: zip code
description: The ZIP code itself. A five-digit number identifying a US post office.
data format: integer
```

## zip-code-type

Locator: `database_description/Zip_Code.csv#row=3`

```text
column: type
description: The kind of ZIP code
data format: text
value description: commonsense evidence: 
� Standard: the normal codes with which most people are familiar 
� PO Box: zip codes have post office boxes 
� Unique: zip codes that are assigned to individual organizations.
```

## zip-code-city

Locator: `database_description/Zip_Code.csv#row=4`

```text
column: city
description: The city to which the ZIP pertains
data format: text
```

## zip-code-county

Locator: `database_description/Zip_Code.csv#row=5`

```text
column: county
description: The county to which the ZIP pertains
data format: text
```

## zip-code-state

Locator: `database_description/Zip_Code.csv#row=6`

```text
column: state
description: The name of the state to which the ZIP pertains
data format: text
```

## zip-code-short-state

Locator: `database_description/Zip_Code.csv#row=7`

```text
column: short_state
expanded name: short state
description: The abbreviation of the state to which the ZIP pertains
data format: text
```
