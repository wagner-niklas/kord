---
type: reference
title: Database description files
description: The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/regional-sales/
'@id': references/database-description
'@type': Reference
isPartOf: ./
page: references/database-description.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: benchmark-database-description
lifecycle: accepted
passage:
- '@id': references/database-description#customers-customerid
  '@type': Passage
  locator: database_description/Customers.csv#row=2
  text: 'column: CustomerID

    expanded name: customer id

    description: unique id number indicating which customer

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 5e0f0a38deca8b2160e83d11a6bdc89d849a06aa04ec676cd220b2192102fbc4
  passageSha256: 181ef05b72b75399bb681749d93fc74d6cd98d8b19718fb85132a1477076d3a7
  label: 'Database description files: customers-customerid'
- '@id': references/database-description#customers-customer-names
  '@type': Passage
  locator: database_description/Customers.csv#row=3
  text: 'column: Customer Names

    expanded name: customer names

    description: the name of the customer

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 5e0f0a38deca8b2160e83d11a6bdc89d849a06aa04ec676cd220b2192102fbc4
  passageSha256: 10fb8170818eb8f7d3b2bcbe6ec483c805d1aabd67f3a9f3e5259aef4af91c4e
  label: 'Database description files: customers-customer-names'
- '@id': references/database-description#products-productid
  '@type': Passage
  locator: database_description/Products.csv#row=2
  text: 'column: ProductID

    expanded name: product id

    description: unique id number representing each product

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 377d2f203665fc51d530b71eb0db86b35d80e7940b0fcbe93b7f3b17f6636249
  passageSha256: c1a892cbfcb0649cac54bb7b4b496c37e9fbb6be7fbcbf7a59a055132995c812
  label: 'Database description files: products-productid'
- '@id': references/database-description#products-product-name
  '@type': Passage
  locator: database_description/Products.csv#row=3
  text: 'column: Product Name

    expanded name: product name

    description: name of the product

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 377d2f203665fc51d530b71eb0db86b35d80e7940b0fcbe93b7f3b17f6636249
  passageSha256: e5a68dd8ec153f2ed00d97b4b550506b3b320abd12a7e4618f66cbf8a3553476
  label: 'Database description files: products-product-name'
- '@id': references/database-description#regions-statecode
  '@type': Passage
  locator: database_description/Regions.csv#row=2
  text: 'column: StateCode

    expanded name: state code

    description: the unique code identifying the state

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 91d0d37504ce1dc6fe6148756476898ca18c6b0a21c63bc6114f4e1df5b4bae1
  passageSha256: 60eab67a7a7e5d232a847c8c3fef12af14143492b810c7549afb917ce18a53fa
  label: 'Database description files: regions-statecode'
- '@id': references/database-description#regions-state
  '@type': Passage
  locator: database_description/Regions.csv#row=3
  text: 'column: State

    description: full state name

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 91d0d37504ce1dc6fe6148756476898ca18c6b0a21c63bc6114f4e1df5b4bae1
  passageSha256: d1ceb5468b44babf67f5893ec617eefa297e8ec8a962e0f2d671b0baa1dfff32
  label: 'Database description files: regions-state'
- '@id': references/database-description#regions-region
  '@type': Passage
  locator: database_description/Regions.csv#row=4
  text: 'column: Region

    description: the region where the state is located in

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 91d0d37504ce1dc6fe6148756476898ca18c6b0a21c63bc6114f4e1df5b4bae1
  passageSha256: e6c8e22cb5d827a5fce50722666755b1a2ca846a81e9940a7f48f49dfc92e332
  label: 'Database description files: regions-region'
- '@id': references/database-description#sales-orders-ordernumber
  '@type': Passage
  locator: database_description/Sales Orders.csv#row=2
  text: 'column: OrderNumber

    expanded name: Order Number

    description: the unique number identifying the order

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 8cefd71e87dc3682d6498876d68062f29364f3a44c12a34bafdd4f2698b97858
  passageSha256: 0d3b5b08bbc5605db1757343a786ab7895f5179677166968f888db2f717f8640
  label: 'Database description files: sales-orders-ordernumber'
- '@id': references/database-description#sales-orders-sales-channel
  '@type': Passage
  locator: database_description/Sales Orders.csv#row=3
  text: 'column: Sales Channel

    description: Sales Channel

    data format: text

    value description: • In-Store

    • Online

    • Distributor

    • Wholesale'
  textKind: csv-row-fields
  sourceVersion: 8cefd71e87dc3682d6498876d68062f29364f3a44c12a34bafdd4f2698b97858
  passageSha256: 49915a08591f0c75ebb38d32a4a506add8389a4a96c1abbaa2310c0aa2083702
  label: 'Database description files: sales-orders-sales-channel'
- '@id': references/database-description#sales-orders-warehousecode
  '@type': Passage
  locator: database_description/Sales Orders.csv#row=4
  text: 'column: WarehouseCode

    expanded name: Warehouse Code

    description: Warehouse Code

    data format: text

    value description: commonsense evidence:

    if the warehouse code is the same, it means this product is shipped from the same ware house'
  textKind: csv-row-fields
  sourceVersion: 8cefd71e87dc3682d6498876d68062f29364f3a44c12a34bafdd4f2698b97858
  passageSha256: 6aeab03f1f7640fdd2bc52b0683f6ba60f8be4fb4b3a63aef4fae4905fc160cd
  label: 'Database description files: sales-orders-warehousecode'
- '@id': references/database-description#sales-orders-procureddate
  '@type': Passage
  locator: database_description/Sales Orders.csv#row=5
  text: 'column: ProcuredDate

    expanded name: Procured Date

    description: Procured Date

    data format: text

    value description: commonsense evidence:

    date: month/date/year, 17--> 2017'
  textKind: csv-row-fields
  sourceVersion: 8cefd71e87dc3682d6498876d68062f29364f3a44c12a34bafdd4f2698b97858
  passageSha256: 4c5bb7a4ea85ca853072f218b314299b6ffa9ed135ce6992be42ef1e1aea3fe9
  label: 'Database description files: sales-orders-procureddate'
- '@id': references/database-description#sales-orders-orderdate
  '@type': Passage
  locator: database_description/Sales Orders.csv#row=6
  text: 'column: OrderDate

    expanded name: Order Date

    description: Order Date

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 8cefd71e87dc3682d6498876d68062f29364f3a44c12a34bafdd4f2698b97858
  passageSha256: d8e76572e112bb500c1acf60c4d89a515452b99aa696c7957e8910819f4cc39e
  label: 'Database description files: sales-orders-orderdate'
- '@id': references/database-description#sales-orders-shipdate
  '@type': Passage
  locator: database_description/Sales Orders.csv#row=7
  text: 'column: ShipDate

    expanded name: Ship Date

    description: Ship Date

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 8cefd71e87dc3682d6498876d68062f29364f3a44c12a34bafdd4f2698b97858
  passageSha256: 2bffbbd2a1d7f6f3ee18574f3771308e1d53343638c4d2bc61ac7625fff9c377
  label: 'Database description files: sales-orders-shipdate'
- '@id': references/database-description#sales-orders-deliverydate
  '@type': Passage
  locator: database_description/Sales Orders.csv#row=8
  text: 'column: DeliveryDate

    expanded name: Delivery Date

    description: Delivery Date

    data format: text

    value description: commonsense evidence:

    the difference "DeliveryDate - OrderDate" is smaller, it means faster delivery'
  textKind: csv-row-fields
  sourceVersion: 8cefd71e87dc3682d6498876d68062f29364f3a44c12a34bafdd4f2698b97858
  passageSha256: 2f98899e6db8f40f221b074383e22ac109fea92b3d4b810f1f3bedcdcd0ca128
  label: 'Database description files: sales-orders-deliverydate'
- '@id': references/database-description#sales-orders-currencycode
  '@type': Passage
  locator: database_description/Sales Orders.csv#row=9
  text: 'column: CurrencyCode

    expanded name: Currency Code

    description: Currency Code

    data format: text

    value description: USD'
  textKind: csv-row-fields
  sourceVersion: 8cefd71e87dc3682d6498876d68062f29364f3a44c12a34bafdd4f2698b97858
  passageSha256: 2ba91141ff22bef178616765801391ab3c45d5e9f8fc3f5e0377b052795b210a
  label: 'Database description files: sales-orders-currencycode'
- '@id': references/database-description#sales-orders-salesteamid
  '@type': Passage
  locator: database_description/Sales Orders.csv#row=10
  text: 'column: _SalesTeamID

    expanded name: _Sales Team ID

    description: Sales Team ID

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 8cefd71e87dc3682d6498876d68062f29364f3a44c12a34bafdd4f2698b97858
  passageSha256: d564a0d5f606060528d28daacd9833c7852a7f731a56e66b7ae9d15cbeb9ab22
  label: 'Database description files: sales-orders-salesteamid'
- '@id': references/database-description#sales-orders-customerid
  '@type': Passage
  locator: database_description/Sales Orders.csv#row=11
  text: 'column: _CustomerID

    expanded name: _Customer ID

    description: _Customer ID

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 8cefd71e87dc3682d6498876d68062f29364f3a44c12a34bafdd4f2698b97858
  passageSha256: 688d49b96a65f60de35b53a72b2f24b24c12cc1547f9ce29f145d4519c72d7d3
  label: 'Database description files: sales-orders-customerid'
- '@id': references/database-description#sales-orders-storeid
  '@type': Passage
  locator: database_description/Sales Orders.csv#row=12
  text: 'column: _StoreID

    expanded name: _Store ID

    description: _Store ID

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 8cefd71e87dc3682d6498876d68062f29364f3a44c12a34bafdd4f2698b97858
  passageSha256: dfaf09bd30e42a7799fbc6a8f358e238754e2264296ade4d9b769f7d01b66264
  label: 'Database description files: sales-orders-storeid'
- '@id': references/database-description#sales-orders-productid
  '@type': Passage
  locator: database_description/Sales Orders.csv#row=13
  text: 'column: _ProductID

    expanded name: _Product ID

    description: _Product ID

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 8cefd71e87dc3682d6498876d68062f29364f3a44c12a34bafdd4f2698b97858
  passageSha256: 95b46f5f728ad97a5df630089f4fc6679e2fb630b6e09b1db5019b38aafd203e
  label: 'Database description files: sales-orders-productid'
- '@id': references/database-description#sales-orders-order-quantity
  '@type': Passage
  locator: database_description/Sales Orders.csv#row=14
  text: 'column: Order Quantity

    description: Order Quantity

    data format: integer

    value description: commonsense evidence:

    1 - 8:

    higher means order quantity is higher or customer needs more'
  textKind: csv-row-fields
  sourceVersion: 8cefd71e87dc3682d6498876d68062f29364f3a44c12a34bafdd4f2698b97858
  passageSha256: 61acc52e43c6368b9121af3070219bb730a311dc6aefe6d3b019670ccdf82ccb
  label: 'Database description files: sales-orders-order-quantity'
- '@id': references/database-description#sales-orders-discount-applied
  '@type': Passage
  locator: database_description/Sales Orders.csv#row=15
  text: 'column: Discount Applied

    description: Discount Applied

    data format: real

    value description: commonsense evidence:

    0.2: 20% discount'
  textKind: csv-row-fields
  sourceVersion: 8cefd71e87dc3682d6498876d68062f29364f3a44c12a34bafdd4f2698b97858
  passageSha256: daeec3cc18d2c3919bd0b13fd0838b923073654e307ab82752c820f3e45182c5
  label: 'Database description files: sales-orders-discount-applied'
- '@id': references/database-description#sales-orders-unit-price
  '@type': Passage
  locator: database_description/Sales Orders.csv#row=16
  text: 'column: Unit Price

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 8cefd71e87dc3682d6498876d68062f29364f3a44c12a34bafdd4f2698b97858
  passageSha256: ceff83741d53b463d1ee87b8821bfcaa193c74f5baf2104b9a06fb0e6d332da1
  label: 'Database description files: sales-orders-unit-price'
- '@id': references/database-description#sales-orders-unit-cost
  '@type': Passage
  locator: database_description/Sales Orders.csv#row=17
  text: 'column: Unit Cost

    data format: text

    value description: commonsense evidence:

    net profit = Unit Price - Unit Cost'
  textKind: csv-row-fields
  sourceVersion: 8cefd71e87dc3682d6498876d68062f29364f3a44c12a34bafdd4f2698b97858
  passageSha256: 6ded15ab1f4f866df9a8aa902c69af8e6322bb399adec0cf9fe2dd45b9407d05
  label: 'Database description files: sales-orders-unit-cost'
- '@id': references/database-description#sales-team-salesteamid
  '@type': Passage
  locator: database_description/Sales Team.csv#row=2
  text: 'column: SalesTeamID

    expanded name: SalesTeam ID

    description: unique sales team id

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 46ff3b3eb6ef5de1204809ec8fca04a130cd1c6ee9b15dcba0e6e0b14472fa50
  passageSha256: d5aeae16aa607a9df9be90d6f031408a7a6eb794df5f2553b30065bd82019fd8
  label: 'Database description files: sales-team-salesteamid'
- '@id': references/database-description#sales-team-sales-team
  '@type': Passage
  locator: database_description/Sales Team.csv#row=3
  text: 'column: Sales Team

    description: sales team names

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 46ff3b3eb6ef5de1204809ec8fca04a130cd1c6ee9b15dcba0e6e0b14472fa50
  passageSha256: 5855a8d8859243158587e285a252f54d2448cdd24c77d7411d2d04fee8bb50ce
  label: 'Database description files: sales-team-sales-team'
- '@id': references/database-description#sales-team-region
  '@type': Passage
  locator: database_description/Sales Team.csv#row=4
  text: 'column: Region

    description: the region where the state is located in

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 46ff3b3eb6ef5de1204809ec8fca04a130cd1c6ee9b15dcba0e6e0b14472fa50
  passageSha256: e6c8e22cb5d827a5fce50722666755b1a2ca846a81e9940a7f48f49dfc92e332
  label: 'Database description files: sales-team-region'
- '@id': references/database-description#store-locations-storeid
  '@type': Passage
  locator: database_description/Store Locations.csv#row=2
  text: 'column: StoreID

    expanded name: Store ID

    description: unique store id

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: ba615dab14c0e16d19d7543527dd679e6b92163c0b6646332723c03ae533d491
  passageSha256: 67e4489d8411d8674a6a312d46033ff6c78e29adbd6d81ea2f022696686f0892
  label: 'Database description files: store-locations-storeid'
- '@id': references/database-description#store-locations-city-name
  '@type': Passage
  locator: database_description/Store Locations.csv#row=3
  text: 'column: City Name

    expanded name: City Name

    description: City Name

    data format: text'
  textKind: csv-row-fields
  sourceVersion: ba615dab14c0e16d19d7543527dd679e6b92163c0b6646332723c03ae533d491
  passageSha256: 9fd19fad2bd8d019d0c1b03792121dddc76ec8faa42c69098651d3a9fc25fe97
  label: 'Database description files: store-locations-city-name'
- '@id': references/database-description#store-locations-county
  '@type': Passage
  locator: database_description/Store Locations.csv#row=4
  text: 'column: County

    description: full county name

    data format: text'
  textKind: csv-row-fields
  sourceVersion: ba615dab14c0e16d19d7543527dd679e6b92163c0b6646332723c03ae533d491
  passageSha256: 62ffa0bf25ec293133aa8ade3d737519a95d1bc7f2fc7141a5875472973be225
  label: 'Database description files: store-locations-county'
- '@id': references/database-description#store-locations-statecode
  '@type': Passage
  locator: database_description/Store Locations.csv#row=5
  text: 'column: StateCode

    expanded name: State Code

    description: state code

    data format: text'
  textKind: csv-row-fields
  sourceVersion: ba615dab14c0e16d19d7543527dd679e6b92163c0b6646332723c03ae533d491
  passageSha256: c2605614afcf82f151480160cf2d09c7948930ac9bf7440410f6d51b25d0ba5f
  label: 'Database description files: store-locations-statecode'
- '@id': references/database-description#store-locations-state
  '@type': Passage
  locator: database_description/Store Locations.csv#row=6
  text: 'column: State

    description: full state name

    data format: text'
  textKind: csv-row-fields
  sourceVersion: ba615dab14c0e16d19d7543527dd679e6b92163c0b6646332723c03ae533d491
  passageSha256: d1ceb5468b44babf67f5893ec617eefa297e8ec8a962e0f2d671b0baa1dfff32
  label: 'Database description files: store-locations-state'
- '@id': references/database-description#store-locations-type
  '@type': Passage
  locator: database_description/Store Locations.csv#row=7
  text: "column: Type\ndescription: type of the store\ndata format: text\nvalue description: City\nTown\nCDP (customer data platform)\nUnified Government\nConsolidated Government\nOther\nTownship\nUrban County \nBorough\nMetropolitan Government"
  textKind: csv-row-fields
  sourceVersion: ba615dab14c0e16d19d7543527dd679e6b92163c0b6646332723c03ae533d491
  passageSha256: 0fa1f93359984c2194e0734e95b8ad12e2c7c1fc07301d4bce756f2972a07037
  label: 'Database description files: store-locations-type'
- '@id': references/database-description#store-locations-latitude
  '@type': Passage
  locator: database_description/Store Locations.csv#row=8
  text: 'column: Latitude

    description: Latitude

    data format: real'
  textKind: csv-row-fields
  sourceVersion: ba615dab14c0e16d19d7543527dd679e6b92163c0b6646332723c03ae533d491
  passageSha256: 85cec0a3d5703b50b25641e9214dbfa46fd6108d7c69ea11c93d15c76b40a26c
  label: 'Database description files: store-locations-latitude'
- '@id': references/database-description#store-locations-longitude
  '@type': Passage
  locator: database_description/Store Locations.csv#row=9
  text: 'column: Longitude

    description: Longitude

    data format: real

    value description: commonsense evidence:

    coordinates or detailed position: (Latitude, Longitude)'
  textKind: csv-row-fields
  sourceVersion: ba615dab14c0e16d19d7543527dd679e6b92163c0b6646332723c03ae533d491
  passageSha256: c150603fc49b2a50ae25ad5b6d7a57e4153d3572cffbfc64183ac9892ceb3c54
  label: 'Database description files: store-locations-longitude'
- '@id': references/database-description#store-locations-areacode
  '@type': Passage
  locator: database_description/Store Locations.csv#row=10
  text: 'column: AreaCode

    expanded name: Area Code

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: ba615dab14c0e16d19d7543527dd679e6b92163c0b6646332723c03ae533d491
  passageSha256: 80a1964c16fb7cf92350e74e847b01899f58d181355adee3a1c9b24634988e20
  label: 'Database description files: store-locations-areacode'
- '@id': references/database-description#store-locations-population
  '@type': Passage
  locator: database_description/Store Locations.csv#row=11
  text: 'column: Population

    description: Population

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: ba615dab14c0e16d19d7543527dd679e6b92163c0b6646332723c03ae533d491
  passageSha256: 57f55b071b99fbe50c65cff85539830f004d7231413b69c11b53e606b3a743bd
  label: 'Database description files: store-locations-population'
- '@id': references/database-description#store-locations-household-income
  '@type': Passage
  locator: database_description/Store Locations.csv#row=12
  text: 'column: Household Income

    description: Household Income

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: ba615dab14c0e16d19d7543527dd679e6b92163c0b6646332723c03ae533d491
  passageSha256: 42fce37b4d43d41c4d8f1dc335d93e1cd561f86fecbd04b2c2df86db65ad55e4
  label: 'Database description files: store-locations-household-income'
- '@id': references/database-description#store-locations-median-income
  '@type': Passage
  locator: database_description/Store Locations.csv#row=13
  text: 'column: Median Income

    description: Median Income

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: ba615dab14c0e16d19d7543527dd679e6b92163c0b6646332723c03ae533d491
  passageSha256: 595fc4f43632adc07245028eec0b63df0faaf1f1e7695e7ce2e671a28a3f94ee
  label: 'Database description files: store-locations-median-income'
- '@id': references/database-description#store-locations-land-area
  '@type': Passage
  locator: database_description/Store Locations.csv#row=14
  text: 'column: Land Area

    description: Land Area

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: ba615dab14c0e16d19d7543527dd679e6b92163c0b6646332723c03ae533d491
  passageSha256: 229ffc67b9cbffd11834f758915b046d8d4fa547dd1704b734efb74faf4b48eb
  label: 'Database description files: store-locations-land-area'
- '@id': references/database-description#store-locations-water-area
  '@type': Passage
  locator: database_description/Store Locations.csv#row=15
  text: 'column: Water Area

    description: Water Area

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: ba615dab14c0e16d19d7543527dd679e6b92163c0b6646332723c03ae533d491
  passageSha256: 2398be65c7bd2c802f25b7be59e0b614915880b44b7c03a4094193e2dccc9490
  label: 'Database description files: store-locations-water-area'
- '@id': references/database-description#store-locations-time-zone
  '@type': Passage
  locator: database_description/Store Locations.csv#row=16
  text: 'column: Time Zone

    description: Time Zone

    data format: text'
  textKind: csv-row-fields
  sourceVersion: ba615dab14c0e16d19d7543527dd679e6b92163c0b6646332723c03ae533d491
  passageSha256: e0f27e19673eca0f2bb08176feaf40c66e29f4f33e1645b4891f9df35dbceaf0
  label: 'Database description files: store-locations-time-zone'
---

# Database description files

## customers-customerid

Locator: `database_description/Customers.csv#row=2`

```text
column: CustomerID
expanded name: customer id
description: unique id number indicating which customer
data format: integer
```

## customers-customer-names

Locator: `database_description/Customers.csv#row=3`

```text
column: Customer Names
expanded name: customer names
description: the name of the customer
data format: text
```

## products-productid

Locator: `database_description/Products.csv#row=2`

```text
column: ProductID
expanded name: product id
description: unique id number representing each product
data format: integer
```

## products-product-name

Locator: `database_description/Products.csv#row=3`

```text
column: Product Name
expanded name: product name
description: name of the product
data format: text
```

## regions-statecode

Locator: `database_description/Regions.csv#row=2`

```text
column: StateCode
expanded name: state code
description: the unique code identifying the state
data format: text
```

## regions-state

Locator: `database_description/Regions.csv#row=3`

```text
column: State
description: full state name
data format: text
```

## regions-region

Locator: `database_description/Regions.csv#row=4`

```text
column: Region
description: the region where the state is located in
data format: text
```

## sales-orders-ordernumber

Locator: `database_description/Sales Orders.csv#row=2`

```text
column: OrderNumber
expanded name: Order Number
description: the unique number identifying the order
data format: text
```

## sales-orders-sales-channel

Locator: `database_description/Sales Orders.csv#row=3`

```text
column: Sales Channel
description: Sales Channel
data format: text
value description: • In-Store
• Online
• Distributor
• Wholesale
```

## sales-orders-warehousecode

Locator: `database_description/Sales Orders.csv#row=4`

```text
column: WarehouseCode
expanded name: Warehouse Code
description: Warehouse Code
data format: text
value description: commonsense evidence:
if the warehouse code is the same, it means this product is shipped from the same ware house
```

## sales-orders-procureddate

Locator: `database_description/Sales Orders.csv#row=5`

```text
column: ProcuredDate
expanded name: Procured Date
description: Procured Date
data format: text
value description: commonsense evidence:
date: month/date/year, 17--> 2017
```

## sales-orders-orderdate

Locator: `database_description/Sales Orders.csv#row=6`

```text
column: OrderDate
expanded name: Order Date
description: Order Date
data format: text
```

## sales-orders-shipdate

Locator: `database_description/Sales Orders.csv#row=7`

```text
column: ShipDate
expanded name: Ship Date
description: Ship Date
data format: text
```

## sales-orders-deliverydate

Locator: `database_description/Sales Orders.csv#row=8`

```text
column: DeliveryDate
expanded name: Delivery Date
description: Delivery Date
data format: text
value description: commonsense evidence:
the difference "DeliveryDate - OrderDate" is smaller, it means faster delivery
```

## sales-orders-currencycode

Locator: `database_description/Sales Orders.csv#row=9`

```text
column: CurrencyCode
expanded name: Currency Code
description: Currency Code
data format: text
value description: USD
```

## sales-orders-salesteamid

Locator: `database_description/Sales Orders.csv#row=10`

```text
column: _SalesTeamID
expanded name: _Sales Team ID
description: Sales Team ID
data format: integer
```

## sales-orders-customerid

Locator: `database_description/Sales Orders.csv#row=11`

```text
column: _CustomerID
expanded name: _Customer ID
description: _Customer ID
data format: integer
```

## sales-orders-storeid

Locator: `database_description/Sales Orders.csv#row=12`

```text
column: _StoreID
expanded name: _Store ID
description: _Store ID
data format: integer
```

## sales-orders-productid

Locator: `database_description/Sales Orders.csv#row=13`

```text
column: _ProductID
expanded name: _Product ID
description: _Product ID
data format: integer
```

## sales-orders-order-quantity

Locator: `database_description/Sales Orders.csv#row=14`

```text
column: Order Quantity
description: Order Quantity
data format: integer
value description: commonsense evidence:
1 - 8:
higher means order quantity is higher or customer needs more
```

## sales-orders-discount-applied

Locator: `database_description/Sales Orders.csv#row=15`

```text
column: Discount Applied
description: Discount Applied
data format: real
value description: commonsense evidence:
0.2: 20% discount
```

## sales-orders-unit-price

Locator: `database_description/Sales Orders.csv#row=16`

```text
column: Unit Price
data format: text
```

## sales-orders-unit-cost

Locator: `database_description/Sales Orders.csv#row=17`

```text
column: Unit Cost
data format: text
value description: commonsense evidence:
net profit = Unit Price - Unit Cost
```

## sales-team-salesteamid

Locator: `database_description/Sales Team.csv#row=2`

```text
column: SalesTeamID
expanded name: SalesTeam ID
description: unique sales team id
data format: integer
```

## sales-team-sales-team

Locator: `database_description/Sales Team.csv#row=3`

```text
column: Sales Team
description: sales team names
data format: text
```

## sales-team-region

Locator: `database_description/Sales Team.csv#row=4`

```text
column: Region
description: the region where the state is located in
data format: text
```

## store-locations-storeid

Locator: `database_description/Store Locations.csv#row=2`

```text
column: StoreID
expanded name: Store ID
description: unique store id
data format: integer
```

## store-locations-city-name

Locator: `database_description/Store Locations.csv#row=3`

```text
column: City Name
expanded name: City Name
description: City Name
data format: text
```

## store-locations-county

Locator: `database_description/Store Locations.csv#row=4`

```text
column: County
description: full county name
data format: text
```

## store-locations-statecode

Locator: `database_description/Store Locations.csv#row=5`

```text
column: StateCode
expanded name: State Code
description: state code
data format: text
```

## store-locations-state

Locator: `database_description/Store Locations.csv#row=6`

```text
column: State
description: full state name
data format: text
```

## store-locations-type

Locator: `database_description/Store Locations.csv#row=7`

```text
column: Type
description: type of the store
data format: text
value description: City
Town
CDP (customer data platform)
Unified Government
Consolidated Government
Other
Township
Urban County 
Borough
Metropolitan Government
```

## store-locations-latitude

Locator: `database_description/Store Locations.csv#row=8`

```text
column: Latitude
description: Latitude
data format: real
```

## store-locations-longitude

Locator: `database_description/Store Locations.csv#row=9`

```text
column: Longitude
description: Longitude
data format: real
value description: commonsense evidence:
coordinates or detailed position: (Latitude, Longitude)
```

## store-locations-areacode

Locator: `database_description/Store Locations.csv#row=10`

```text
column: AreaCode
expanded name: Area Code
data format: integer
```

## store-locations-population

Locator: `database_description/Store Locations.csv#row=11`

```text
column: Population
description: Population
data format: integer
```

## store-locations-household-income

Locator: `database_description/Store Locations.csv#row=12`

```text
column: Household Income
description: Household Income
data format: integer
```

## store-locations-median-income

Locator: `database_description/Store Locations.csv#row=13`

```text
column: Median Income
description: Median Income
data format: integer
```

## store-locations-land-area

Locator: `database_description/Store Locations.csv#row=14`

```text
column: Land Area
description: Land Area
data format: integer
```

## store-locations-water-area

Locator: `database_description/Store Locations.csv#row=15`

```text
column: Water Area
description: Water Area
data format: integer
```

## store-locations-time-zone

Locator: `database_description/Store Locations.csv#row=16`

```text
column: Time Zone
description: Time Zone
data format: text
```
