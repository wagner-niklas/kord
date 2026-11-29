---
type: table
title: customers
description: PostgreSQL table customers with 13 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/car-retails/
'@id': tables/customers
'@type': Table
isPartOf: ./
page: tables/customers.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://car-retails/customers
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/customers#col-customernumber
    '@type': Column
    name: customernumber
    belongsToTable: tables/customers
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: customers.customernumber
    evidence: [references/database-schema#customers]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 122
      nullCount: 0
      distinctCount: 122
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 103
      maxValue: 496
    claim:
    - '@id': tables/customers#col-customernumber-description
      '@type': Claim
      statement: unique id number of customer
      about: tables/customers#col-customernumber
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#customers-customernumber]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/customers#col-customername
    '@type': Column
    name: customername
    belongsToTable: tables/customers
    sqlType: text
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: customers.customername
    evidence: [references/database-schema#customers]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 122
      nullCount: 0
      distinctCount: 122
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Alpha Cognac
      maxValue: West Coast Collectables Co.
    claim:
    - '@id': tables/customers#col-customername-description
      '@type': Claim
      statement: the name when the customer registered
      about: tables/customers#col-customername
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#customers-customername]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/customers#col-contactlastname
    '@type': Column
    name: contactlastname
    belongsToTable: tables/customers
    sqlType: text
    position: 3
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: customers.contactlastname
    evidence: [references/database-schema#customers]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 122
      nullCount: 0
      distinctCount: 108
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Accorti
      maxValue: Young
    claim:
    - '@id': tables/customers#col-contactlastname-description
      '@type': Claim
      statement: The last name of the primary contact person for the customer.
      about: tables/customers#col-contactlastname
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#customers, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/customers#col-contactfirstname
    '@type': Column
    name: contactfirstname
    belongsToTable: tables/customers
    sqlType: text
    position: 4
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: customers.contactfirstname
    evidence: [references/database-schema#customers]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 122
      nullCount: 0
      distinctCount: 111
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Adrian
      maxValue: 'Zbyszek '
      foldedDistinctCount: 105
    claim:
    - '@id': tables/customers#col-contactfirstname-description
      '@type': Claim
      statement: The first name of the primary contact person for the customer.
      about: tables/customers#col-contactfirstname
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#customers, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/customers#col-phone
    '@type': Column
    name: phone
    belongsToTable: tables/customers
    sqlType: text
    position: 5
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: customers.phone
    evidence: [references/database-schema#customers]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 122
      nullCount: 0
      distinctCount: 121
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 011-4988555
      maxValue: 981-443655
    claim:
    - '@id': tables/customers#col-phone-description
      '@type': Claim
      statement: The phone number of the customer or their contact person.
      about: tables/customers#col-phone
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#customers, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/customers#col-addressline1
    '@type': Column
    name: addressline1
    belongsToTable: tables/customers
    sqlType: text
    position: 6
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: customers.addressline1
    evidence: [references/database-schema#customers]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 122
      nullCount: 0
      distinctCount: 122
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 101 Lambton Quay
      maxValue: Walserweg 21
    claim:
    - '@id': tables/customers#col-addressline1-description
      '@type': Claim
      statement: The first line of the customer's street address.
      about: tables/customers#col-addressline1
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#customers, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/customers#col-addressline2
    '@type': Column
    name: addressline2
    belongsToTable: tables/customers
    sqlType: text
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: customers.addressline2
    evidence: [references/database-schema#customers]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 122
      nullCount: 100
      distinctCount: 21
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1 Garden Road
      maxValue: Suite 750
    claim:
    - '@id': tables/customers#col-addressline2-description
      '@type': Claim
      statement: The second line of the customer's address, which together with addressLine1 forms the entire address.
      about: tables/customers#col-addressline2
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#customers-addressline2]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: addressLine1 + addressLine2 = entire address
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/customers#col-city
    '@type': Column
    name: city
    belongsToTable: tables/customers
    sqlType: text
    position: 8
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: customers.city
    evidence: [references/database-schema#customers]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 122
      nullCount: 0
      distinctCount: 96
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Aachen
      maxValue: White Plains
      foldedDistinctCount: 95
    claim:
    - '@id': tables/customers#col-city-description
      '@type': Claim
      statement: The city in which the customer is located.
      about: tables/customers#col-city
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#customers, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/customers#col-state
    '@type': Column
    name: state
    belongsToTable: tables/customers
    sqlType: text
    position: 9
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: customers.state
    evidence: [references/database-schema#customers]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 122
      nullCount: 73
      distinctCount: 18
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: BC
      maxValue: Victoria
      frequentValue:
      - {'@type': ValueCount, storedValue: CA, valueRowCount: 11}
      - {'@type': ValueCount, storedValue: MA, valueRowCount: 9}
      - {'@type': ValueCount, storedValue: NY, valueRowCount: 6}
      - {'@type': ValueCount, storedValue: CT, valueRowCount: 4}
      - {'@type': ValueCount, storedValue: PA, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: BC, valueRowCount: 2}
      - {'@type': ValueCount, storedValue: NSW, valueRowCount: 2}
      - {'@type': ValueCount, storedValue: Victoria, valueRowCount: 2}
      frequentValuesComplete: false
    claim:
    - '@id': tables/customers#col-state-description
      '@type': Claim
      statement: The state or province of the customer's address, when applicable.
      about: tables/customers#col-state
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#customers, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/customers#col-postalcode
    '@type': Column
    name: postalcode
    belongsToTable: tables/customers
    sqlType: text
    position: 10
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: customers.postalcode
    evidence: [references/database-schema#customers]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 122
      nullCount: 7
      distinctCount: 94
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '0028'
      maxValue: WX3 6FW
    claim:
    - '@id': tables/customers#col-postalcode-description
      '@type': Claim
      statement: The postal code of the customer's address.
      about: tables/customers#col-postalcode
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#customers, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/customers#col-country
    '@type': Column
    name: country
    belongsToTable: tables/customers
    sqlType: text
    position: 11
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: customers.country
    evidence: [references/database-schema#customers]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 122
      nullCount: 0
      distinctCount: 28
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Australia
      maxValue: USA
      frequentValue:
      - {'@type': ValueCount, storedValue: USA, valueRowCount: 36}
      - {'@type': ValueCount, storedValue: Germany, valueRowCount: 13}
      - {'@type': ValueCount, storedValue: France, valueRowCount: 12}
      - {'@type': ValueCount, storedValue: Spain, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: Australia, valueRowCount: 5}
      - {'@type': ValueCount, storedValue: UK, valueRowCount: 5}
      - {'@type': ValueCount, storedValue: Italy, valueRowCount: 4}
      - {'@type': ValueCount, storedValue: New Zealand, valueRowCount: 4}
      - {'@type': ValueCount, storedValue: Canada, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: Finland, valueRowCount: 3}
      frequentValuesComplete: false
      foldedDistinctCount: 27
    claim:
    - '@id': tables/customers#col-country-description
      '@type': Claim
      statement: The country in which the customer is located.
      about: tables/customers#col-country
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#customers, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/customers#col-salesrepemployeenumber
    '@type': Column
    name: salesrepemployeenumber
    belongsToTable: tables/customers
    sqlType: bigint
    position: 12
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: customers.salesrepemployeenumber
    evidence: [references/database-schema#customers]
    semanticRole: reference
    altLabel: sales representative employee number
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 122
      nullCount: 22
      distinctCount: 15
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1165
      maxValue: 1702
    claim:
    - '@id': tables/customers#col-salesrepemployeenumber-description
      '@type': Claim
      statement: The employee number of the sales representative assigned to the customer.
      about: tables/customers#col-salesrepemployeenumber
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#customers-salesrepemployeenumber]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: sales representative employee number
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/customers#col-creditlimit
    '@type': Column
    name: creditlimit
    belongsToTable: tables/customers
    sqlType: real
    position: 13
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: customers.creditlimit
    evidence: [references/database-schema#customers]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 122
      nullCount: 0
      distinctCount: 93
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '227600.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/customers#col-creditlimit-description
      '@type': Claim
      statement: The credit limit assigned to the customer, indicating the maximum amount of credit they are allowed.
      about: tables/customers#col-creditlimit
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#customers, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/customers#col-creditlimit-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The credit limit is a monetary amount assigned to each customer, and summing over customers gives the total credit extended, which is meaningful.'
      about: tables/customers#col-creditlimit
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#customers, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [customernumber]
foreignKey: [mappings/customers-salesrepemployeenumber-to-employees]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 122
claim:
- '@id': tables/customers#row-meaning
  '@type': Claim
  statement: A single row represents one customer of the car retail business, identified by a unique customer number and including contact, address, sales representative, and credit limit information.
  about: tables/customers
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#customers, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/customers#table-description
  '@type': Claim
  statement: The customers table stores information about the company's customers, including their names, contact details, addresses, assigned sales representative, and credit limit. Each customer is uniquely identified by customerNumber, and the table includes both required and optional address fields. The table also links each customer to an employee who serves as their sales representative.
  about: tables/customers
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#customers, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/customers#gap-1
  '@type': KnowledgeGap
  label: Units of monetary columns
  description: Which currency and unit do the monetary columns `customers.creditlimit`, `orderdetails.priceeach`, `payments.amount`, `products.buyprice`, and `products.msrp` use?
  scope: scopes/snapshot-v1
  about: [tables/customers#col-creditlimit, tables/orderdetails#col-priceeach, tables/payments#col-amount, tables/products#col-buyprice, tables/products#col-msrp]
- '@id': tables/customers#gap-2
  '@type': KnowledgeGap
  label: Meaning of state codes
  description: What do the values in `customers.state` and `offices.state` represent? Are they state abbreviations, province codes, or other administrative region codes?
  scope: scopes/snapshot-v1
  about: [tables/customers#col-state, tables/offices#col-state]
---

# Table `customers`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one customer of the car retail business, identified by a unique customer number and including contact, address, sales representative, and credit limit information.
- **table description** (candidate, hypothesized, model-proposal): The customers table stores information about the company's customers, including their names, contact details, addresses, assigned sales representative, and credit limit. Each customer is uniquely identified by customerNumber, and the table includes both required and optional address fields. The table also links each customer to an employee who serves as their sales representative.

Each row is one [customer](../concepts/customer.md) (candidate): A customer of the car retail business, identified by a unique customer number. Named by `customername`.

Rows: 122.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `customernumber` | bigint | PK | 0 | 122 | 103 | 496 |  | unique id number of customer (accepted, documented, verbatim) |
| `customername` | text |  | 0 | 122 | Alpha Cognac | West Coast Collectables Co. |  | the name when the customer registered (accepted, documented, verbatim) <br> names concept [customer](../concepts/customer.md): the name when the customer registered (candidate) |
| `contactlastname` | text |  | 0 | 108 | Accorti | Young |  | The last name of the primary contact person for the customer. (candidate, hypothesized, model-proposal) |
| `contactfirstname` | text |  | 0 | 111 | Adrian | Zbyszek  |  | The first name of the primary contact person for the customer. (candidate, hypothesized, model-proposal) |
| `phone` | text |  | 0 | 121 | 011-4988555 | 981-443655 |  | The phone number of the customer or their contact person. (candidate, hypothesized, model-proposal) |
| `addressline1` | text |  | 0 | 122 | 101 Lambton Quay | Walserweg 21 |  | The first line of the customer's street address. (candidate, hypothesized, model-proposal) |
| `addressline2` | text |  | 100 | 21 | 1 Garden Road | Suite 750 |  | The second line of the customer's address, which together with addressLine1 forms the entire address. (candidate, documented, model-extraction, data check not-possible) Quote: “addressLine1 + addressLine2 = entire address” |
| `city` | text |  | 0 | 96 | Aachen | White Plains |  | The city in which the customer is located. (candidate, hypothesized, model-proposal) |
| `state` | text |  | 73 | 18 | BC | Victoria | 8 most frequent of 18 values, 79% of the non-NULL rows: `CA` (11), `MA` (9), `NY` (6), `CT` (4), `PA` (3), `BC` (2), `NSW` (2), `Victoria` (2) | The state or province of the customer's address, when applicable. (candidate, hypothesized, model-proposal) |
| `postalcode` | text |  | 7 | 94 | 0028 | WX3 6FW |  | The postal code of the customer's address. (candidate, hypothesized, model-proposal) |
| `country` | text |  | 0 | 28 | Australia | USA | 10 most frequent of 28 values, 75% of the non-NULL rows: `USA` (36), `Germany` (13), `France` (12), `Spain` (7), `Australia` (5), `UK` (5), `Italy` (4), `New Zealand` (4), `Canada` (3), `Finland` (3) | The country in which the customer is located. (candidate, hypothesized, model-proposal) |
| `salesrepemployeenumber` | bigint | FK | 22 | 15 | 1165 | 1702 |  | The employee number of the sales representative assigned to the customer. (candidate, documented, model-extraction, data check not-possible) Quote: “sales representative employee number” <br> refers to concept [employee](../concepts/employee.md): sales representative assigned to the customer (candidate); a employee is named by `employees.lastname`, `employees.firstname` |
| `creditlimit` | real |  | 0 | 93 | 0.0 | 227600.0 |  | The credit limit assigned to the customer, indicating the maximum amount of credit they are allowed. (candidate, hypothesized, model-proposal) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The credit limit is a monetary amount assigned to each customer, and summing over customers gives the total credit extended, which is meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Documented alternative names: `salesrepemployeenumber`: sales representative employee number

Values that differ only in case or surrounding spaces: `contactfirstname` has 111 distinct values, 105 when case and surrounding spaces are ignored; `city` has 96 distinct values, 95 when case and surrounding spaces are ignored; `country` has 28 distinct values, 27 when case and surrounding spaces are ignored. SQL compares the stored strings, so a filter or GROUP BY treats them as different values; that they mean the same is not documented.

## Relationships

- [customers.salesrepemployeenumber → employees.employeenumber](../mappings/customers-salesrepemployeenumber-to-employees.md) (accepted, declared): *sales representative* (inverse *customers*), the `employees` row is the sales representative assigned to the customer ([employee](../concepts/employee.md))
- [orders.customernumber → customers.customernumber](../mappings/orders-customernumber-to-customers.md) (accepted, declared): *customer* (inverse *orders*), the `customers` row is the customer who placed the order ([customer](../concepts/customer.md))
- [payments.customernumber → customers.customernumber](../mappings/payments-customernumber-to-customers.md) (accepted, declared): *customer* (inverse *payments*), the `customers` row is the customer who made the payment ([customer](../concepts/customer.md))

## Open questions

Raised by the builder model; the documentation does not answer them.

- Which currency and unit do the monetary columns `customers.creditlimit`, `orderdetails.priceeach`, `payments.amount`, `products.buyprice`, and `products.msrp` use? Affects: customers.creditlimit, orderdetails.priceeach, payments.amount, products.buyprice, products.msrp.
- What do the values in `customers.state` and `offices.state` represent? Are they state abbreviations, province codes, or other administrative region codes? Affects: customers.state, offices.state.
