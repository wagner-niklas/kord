---
type: reference
title: Database description files
description: The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/debit-card-specializing/
'@id': references/database-description
'@type': Reference
isPartOf: ./
page: references/database-description.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: benchmark-database-description
lifecycle: accepted
passage:
- '@id': references/database-description#customers-customerid
  '@type': Passage
  locator: database_description/customers.csv#row=2
  text: 'column: CustomerID

    description: identification of the customer

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: fd1ff06796da13f6331801dba2a24536fd0aed887cde2a8d08cd03530de88f2d
  passageSha256: e5dd67f443d9a045677cb4ccdafcf6ec915208c2d459c4d7224ac7f2fcc3b74e
  label: 'Database description files: customers-customerid'
- '@id': references/database-description#customers-segment
  '@type': Passage
  locator: database_description/customers.csv#row=3
  text: 'column: Segment

    expanded name: client segment

    description: client segment

    data format: text'
  textKind: csv-row-fields
  sourceVersion: fd1ff06796da13f6331801dba2a24536fd0aed887cde2a8d08cd03530de88f2d
  passageSha256: 0977dac2b8410910a0f36c4daf49db06d63fe09ef711538f4dc612c800b938ae
  label: 'Database description files: customers-segment'
- '@id': references/database-description#customers-currency
  '@type': Passage
  locator: database_description/customers.csv#row=4
  text: 'column: Currency

    description: Currency

    data format: text'
  textKind: csv-row-fields
  sourceVersion: fd1ff06796da13f6331801dba2a24536fd0aed887cde2a8d08cd03530de88f2d
  passageSha256: c5c73b09caa0fbab6337eb685e67af2fca6523f51a53accc29a48ac7c0ab087f
  label: 'Database description files: customers-currency'
- '@id': references/database-description#gasstations-gasstationid
  '@type': Passage
  locator: database_description/gasstations.csv#row=2
  text: 'column: GasStationID

    expanded name: Gas Station ID

    description: Gas Station ID

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 4e44804b860c9fe412dd8872a4f53fc0e1094035ecc027fac4d9477d05766199
  passageSha256: a95014c23781f97b19022d5be522bcf5d2c1fd03ca4bc0c4e39e44763fb72081
  label: 'Database description files: gasstations-gasstationid'
- '@id': references/database-description#gasstations-chainid
  '@type': Passage
  locator: database_description/gasstations.csv#row=3
  text: 'column: ChainID

    expanded name: Chain ID

    description: Chain ID

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 4e44804b860c9fe412dd8872a4f53fc0e1094035ecc027fac4d9477d05766199
  passageSha256: bafbb73b446efcc43031b0b6f98c600722e8a049b056a4f2e0964c6b4f5fdc37
  label: 'Database description files: gasstations-chainid'
- '@id': references/database-description#gasstations-country
  '@type': Passage
  locator: database_description/gasstations.csv#row=4
  text: 'column: Country

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 4e44804b860c9fe412dd8872a4f53fc0e1094035ecc027fac4d9477d05766199
  passageSha256: d264527e60aa1b1d4724738c7b77e61e9896e4c61c32bc67c58802135b676bc6
  label: 'Database description files: gasstations-country'
- '@id': references/database-description#gasstations-segment
  '@type': Passage
  locator: database_description/gasstations.csv#row=5
  text: 'column: Segment

    expanded name: chain segment

    description: chain segment

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 4e44804b860c9fe412dd8872a4f53fc0e1094035ecc027fac4d9477d05766199
  passageSha256: 9d3944743d097156571ee84e20aac2500cf99d76e539b473f09473093fac6846
  label: 'Database description files: gasstations-segment'
- '@id': references/database-description#products-productid
  '@type': Passage
  locator: database_description/products.csv#row=2
  text: 'column: ProductID

    expanded name: Product ID

    description: Product ID

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: b61419d9b6481b170230a302c313fd787b5f0291f9a1a15fb3a55eb6d4f5f538
  passageSha256: d7876638e85498b0bf226b235e73c501588c1e8eac4b79e5be89f4559cf59106
  label: 'Database description files: products-productid'
- '@id': references/database-description#products-description
  '@type': Passage
  locator: database_description/products.csv#row=3
  text: 'column: Description

    description: Description

    data format: text'
  textKind: csv-row-fields
  sourceVersion: b61419d9b6481b170230a302c313fd787b5f0291f9a1a15fb3a55eb6d4f5f538
  passageSha256: e98636a77975fb093797a49d38caeb2a8c0d838b7605204b4bde56315eccac6e
  label: 'Database description files: products-description'
- '@id': references/database-description#transactions-1k-transactionid
  '@type': Passage
  locator: database_description/transactions_1k.csv#row=2
  text: 'column: TransactionID

    expanded name: Transaction ID

    description: Transaction ID

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 08bed279bc784952f1e17c97b290cf869ede6f9ea0914641052546408626b0af
  passageSha256: 63fab8a74d5395841178e1acd369e12652d86e96dee88b512a32e7cfb9e60286
  label: 'Database description files: transactions-1k-transactionid'
- '@id': references/database-description#transactions-1k-date
  '@type': Passage
  locator: database_description/transactions_1k.csv#row=3
  text: 'column: Date

    description: Date

    data format: date'
  textKind: csv-row-fields
  sourceVersion: 08bed279bc784952f1e17c97b290cf869ede6f9ea0914641052546408626b0af
  passageSha256: 169dc6684ad5c50dc08f48b4aede8b31f5d97ee3f2c3323bd5e384a4c21eda99
  label: 'Database description files: transactions-1k-date'
- '@id': references/database-description#transactions-1k-time
  '@type': Passage
  locator: database_description/transactions_1k.csv#row=4
  text: 'column: Time

    description: Time

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 08bed279bc784952f1e17c97b290cf869ede6f9ea0914641052546408626b0af
  passageSha256: b2d4826d3a557876a446b7f484985ff3de12aa2f0b64e680e8dce22dc8d73a09
  label: 'Database description files: transactions-1k-time'
- '@id': references/database-description#transactions-1k-customerid
  '@type': Passage
  locator: database_description/transactions_1k.csv#row=5
  text: 'column: CustomerID

    expanded name: Customer ID

    description: Customer ID

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 08bed279bc784952f1e17c97b290cf869ede6f9ea0914641052546408626b0af
  passageSha256: f05e14b8ecffc45002f1c77effc5d2f438016825ef9d1a40f41ef5e0816037c3
  label: 'Database description files: transactions-1k-customerid'
- '@id': references/database-description#transactions-1k-cardid
  '@type': Passage
  locator: database_description/transactions_1k.csv#row=6
  text: 'column: CardID

    expanded name: Card ID

    description: Card ID

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 08bed279bc784952f1e17c97b290cf869ede6f9ea0914641052546408626b0af
  passageSha256: 65cce0cedfb3fe029abdac58a70a8aab7a9e144e00283de9abb4655886827b2f
  label: 'Database description files: transactions-1k-cardid'
- '@id': references/database-description#transactions-1k-gasstationid
  '@type': Passage
  locator: database_description/transactions_1k.csv#row=7
  text: 'column: GasStationID

    expanded name: Gas Station ID

    description: Gas Station ID

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 08bed279bc784952f1e17c97b290cf869ede6f9ea0914641052546408626b0af
  passageSha256: a95014c23781f97b19022d5be522bcf5d2c1fd03ca4bc0c4e39e44763fb72081
  label: 'Database description files: transactions-1k-gasstationid'
- '@id': references/database-description#transactions-1k-productid
  '@type': Passage
  locator: database_description/transactions_1k.csv#row=8
  text: 'column: ProductID

    expanded name: Product ID

    description: Product ID

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 08bed279bc784952f1e17c97b290cf869ede6f9ea0914641052546408626b0af
  passageSha256: d7876638e85498b0bf226b235e73c501588c1e8eac4b79e5be89f4559cf59106
  label: 'Database description files: transactions-1k-productid'
- '@id': references/database-description#transactions-1k-amount
  '@type': Passage
  locator: database_description/transactions_1k.csv#row=9
  text: 'column: Amount

    description: Amount

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 08bed279bc784952f1e17c97b290cf869ede6f9ea0914641052546408626b0af
  passageSha256: 1e394d1a9a59a0f1c6cf8feee69acc7322ea1dc7a0f191f18a8e282698aaac54
  label: 'Database description files: transactions-1k-amount'
- '@id': references/database-description#transactions-1k-price
  '@type': Passage
  locator: database_description/transactions_1k.csv#row=10
  text: 'column: Price

    description: Price

    data format: real

    value description: commonsense evidence:


    total price = Amount x Price'
  textKind: csv-row-fields
  sourceVersion: 08bed279bc784952f1e17c97b290cf869ede6f9ea0914641052546408626b0af
  passageSha256: 037de655646c86d43a79952580e050e36948d559a5c6ebb89b6439e06e382e61
  label: 'Database description files: transactions-1k-price'
- '@id': references/database-description#yearmonth-customerid
  '@type': Passage
  locator: database_description/yearmonth.csv#row=2
  text: 'column: CustomerID

    expanded name: Customer ID

    description: Customer ID

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 7faf48ff08295935610dc07b33596028483f8270dd1ace0c6a512ae65f8a2e16
  passageSha256: f05e14b8ecffc45002f1c77effc5d2f438016825ef9d1a40f41ef5e0816037c3
  label: 'Database description files: yearmonth-customerid'
- '@id': references/database-description#yearmonth-date
  '@type': Passage
  locator: database_description/yearmonth.csv#row=3
  text: 'column: Date

    description: Date

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 7faf48ff08295935610dc07b33596028483f8270dd1ace0c6a512ae65f8a2e16
  passageSha256: 38f50b5d6c2b86ce9d14a519be903e3b62aa97b85bd00943aec92f9148524fdd
  label: 'Database description files: yearmonth-date'
- '@id': references/database-description#yearmonth-consumption
  '@type': Passage
  locator: database_description/yearmonth.csv#row=4
  text: 'column: Consumption

    description: consumption

    data format: real'
  textKind: csv-row-fields
  sourceVersion: 7faf48ff08295935610dc07b33596028483f8270dd1ace0c6a512ae65f8a2e16
  passageSha256: b8e02dbfcc5eb48f3ffea71e5b1a85e733a0af0624fcbcb1f1c63329fd365f21
  label: 'Database description files: yearmonth-consumption'
prov:wasDerivedFrom:
  '@id': https://drive.google.com/file/d/13VLWIwpw5E3d5DUkMvzw7hvHE67a4XkG/view
  label: BIRD Mini-Dev complete package minidev_0703.zip (2025-07-03)
  sourceFileSha256: aeb211c0e39010bbdae3838bb5e8bd27dc446ed77495b1709f85ccc9bf67f2be
  resource: minidev/MINIDEV/dev_databases/debit_card_specializing/database_description
snapshot: references/database-snapshot
scopeNote: Description files taken unchanged from BIRD Mini-Dev complete package minidev_0703.zip (2025-07-03) (minidev/MINIDEV/dev_databases/debit_card_specializing/database_description, archive SHA-256 aeb211c0e39010bbdae3838bb5e8bd27dc446ed77495b1709f85ccc9bf67f2be) and used with BIRD Mini-Dev 2026 SQLite snapshot (Mini-Dev 1024) (snapshot SHA-256 b3d149ad05746dbbe5116e229e17e18f09c39db43cf117d9ef3441753608b691).
---

# Database description files

## Provenance

Description files taken unchanged from BIRD Mini-Dev complete package minidev_0703.zip (2025-07-03) (minidev/MINIDEV/dev_databases/debit_card_specializing/database_description, archive SHA-256 aeb211c0e39010bbdae3838bb5e8bd27dc446ed77495b1709f85ccc9bf67f2be) and used with BIRD Mini-Dev 2026 SQLite snapshot (Mini-Dev 1024) (snapshot SHA-256 b3d149ad05746dbbe5116e229e17e18f09c39db43cf117d9ef3441753608b691). Source: <https://drive.google.com/file/d/13VLWIwpw5E3d5DUkMvzw7hvHE67a4XkG/view>.

| File | SHA-256 |
|---|---|
| `customers.csv` | `fd1ff06796da13f6331801dba2a24536fd0aed887cde2a8d08cd03530de88f2d` |
| `gasstations.csv` | `4e44804b860c9fe412dd8872a4f53fc0e1094035ecc027fac4d9477d05766199` |
| `products.csv` | `b61419d9b6481b170230a302c313fd787b5f0291f9a1a15fb3a55eb6d4f5f538` |
| `transactions_1k.csv` | `08bed279bc784952f1e17c97b290cf869ede6f9ea0914641052546408626b0af` |
| `yearmonth.csv` | `7faf48ff08295935610dc07b33596028483f8270dd1ace0c6a512ae65f8a2e16` |

## customers-customerid

Locator: `database_description/customers.csv#row=2`

```text
column: CustomerID
description: identification of the customer
data format: integer
```

## customers-segment

Locator: `database_description/customers.csv#row=3`

```text
column: Segment
expanded name: client segment
description: client segment
data format: text
```

## customers-currency

Locator: `database_description/customers.csv#row=4`

```text
column: Currency
description: Currency
data format: text
```

## gasstations-gasstationid

Locator: `database_description/gasstations.csv#row=2`

```text
column: GasStationID
expanded name: Gas Station ID
description: Gas Station ID
data format: integer
```

## gasstations-chainid

Locator: `database_description/gasstations.csv#row=3`

```text
column: ChainID
expanded name: Chain ID
description: Chain ID
data format: integer
```

## gasstations-country

Locator: `database_description/gasstations.csv#row=4`

```text
column: Country
data format: text
```

## gasstations-segment

Locator: `database_description/gasstations.csv#row=5`

```text
column: Segment
expanded name: chain segment
description: chain segment
data format: text
```

## products-productid

Locator: `database_description/products.csv#row=2`

```text
column: ProductID
expanded name: Product ID
description: Product ID
data format: integer
```

## products-description

Locator: `database_description/products.csv#row=3`

```text
column: Description
description: Description
data format: text
```

## transactions-1k-transactionid

Locator: `database_description/transactions_1k.csv#row=2`

```text
column: TransactionID
expanded name: Transaction ID
description: Transaction ID
data format: integer
```

## transactions-1k-date

Locator: `database_description/transactions_1k.csv#row=3`

```text
column: Date
description: Date
data format: date
```

## transactions-1k-time

Locator: `database_description/transactions_1k.csv#row=4`

```text
column: Time
description: Time
data format: text
```

## transactions-1k-customerid

Locator: `database_description/transactions_1k.csv#row=5`

```text
column: CustomerID
expanded name: Customer ID
description: Customer ID
data format: integer
```

## transactions-1k-cardid

Locator: `database_description/transactions_1k.csv#row=6`

```text
column: CardID
expanded name: Card ID
description: Card ID
data format: integer
```

## transactions-1k-gasstationid

Locator: `database_description/transactions_1k.csv#row=7`

```text
column: GasStationID
expanded name: Gas Station ID
description: Gas Station ID
data format: integer
```

## transactions-1k-productid

Locator: `database_description/transactions_1k.csv#row=8`

```text
column: ProductID
expanded name: Product ID
description: Product ID
data format: integer
```

## transactions-1k-amount

Locator: `database_description/transactions_1k.csv#row=9`

```text
column: Amount
description: Amount
data format: integer
```

## transactions-1k-price

Locator: `database_description/transactions_1k.csv#row=10`

```text
column: Price
description: Price
data format: real
value description: commonsense evidence:

total price = Amount x Price
```

## yearmonth-customerid

Locator: `database_description/yearmonth.csv#row=2`

```text
column: CustomerID
expanded name: Customer ID
description: Customer ID
data format: integer
```

## yearmonth-date

Locator: `database_description/yearmonth.csv#row=3`

```text
column: Date
description: Date
data format: text
```

## yearmonth-consumption

Locator: `database_description/yearmonth.csv#row=4`

```text
column: Consumption
description: consumption
data format: real
```
