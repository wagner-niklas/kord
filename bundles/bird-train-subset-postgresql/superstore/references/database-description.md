---
type: reference
title: Database description files
description: The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/superstore/
'@id': references/database-description
'@type': Reference
isPartOf: ./
page: references/database-description.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: benchmark-database-description
lifecycle: accepted
passage:
- '@id': references/database-description#central-superstore-row-id
  '@type': Passage
  locator: database_description/central_superstore.csv#row=2
  text: 'column: Row ID

    expanded name: row id

    description: the unique id for rows

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 18a71f6e3884eb1b2713bc9efb7af86a128d5b8a83ff9278adcbbfffadf3327e
  passageSha256: cd1086083ca2aa352fa2e0ff79c99cb9d535c3dd66f8e66529a54f508db62192
  label: 'Database description files: central-superstore-row-id'
- '@id': references/database-description#central-superstore-order-id
  '@type': Passage
  locator: database_description/central_superstore.csv#row=3
  text: 'column: Order ID

    expanded name: order id

    description: the unique identifier for the order

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 18a71f6e3884eb1b2713bc9efb7af86a128d5b8a83ff9278adcbbfffadf3327e
  passageSha256: 320f4ac2fede24492dd23d70c148ab170a06e0d851fa8ff37d9ae4aa46ac8469
  label: 'Database description files: central-superstore-order-id'
- '@id': references/database-description#central-superstore-order-date
  '@type': Passage
  locator: database_description/central_superstore.csv#row=4
  text: 'column: Order Date

    expanded name: order date

    description: the date of the order

    data format: date

    value description: yyyy-mm-dd'
  textKind: csv-row-fields
  sourceVersion: 18a71f6e3884eb1b2713bc9efb7af86a128d5b8a83ff9278adcbbfffadf3327e
  passageSha256: 9267bbc979077c822955ec2637d6730041dba604bcb245915224c9ba46eb9053
  label: 'Database description files: central-superstore-order-date'
- '@id': references/database-description#central-superstore-ship-date
  '@type': Passage
  locator: database_description/central_superstore.csv#row=5
  text: "column: Ship Date\nexpanded name: ship date\ndescription: the date of the shipment\ndata format: date\nvalue description: yyyy-mm-dd\ncommonsense evidence: \n'shipment time' refers to the time interval between order_date and ship_date."
  textKind: csv-row-fields
  sourceVersion: 18a71f6e3884eb1b2713bc9efb7af86a128d5b8a83ff9278adcbbfffadf3327e
  passageSha256: 4f9a7dabf2780eada75ccdd09c38b5096890dcf36e390448af14e9766bd13bb9
  label: 'Database description files: central-superstore-ship-date'
- '@id': references/database-description#central-superstore-ship-mode
  '@type': Passage
  locator: database_description/central_superstore.csv#row=6
  text: 'column: Ship Mode

    expanded name: ship mode

    description: the ship mode of the order

    data format: text

    value description: First Class / Second Class / Standard Class

    commonsense evidence: Among three ship modes, First Class has the fastest delivery speed, followed by Second Class and the speed of the Standard Class is the slowest.'
  textKind: csv-row-fields
  sourceVersion: 18a71f6e3884eb1b2713bc9efb7af86a128d5b8a83ff9278adcbbfffadf3327e
  passageSha256: 314ed5b0d823da0ad73ed0426e65b7b2d0ef4fd0c069983fb4747afafffb586b
  label: 'Database description files: central-superstore-ship-mode'
- '@id': references/database-description#central-superstore-customer-id
  '@type': Passage
  locator: database_description/central_superstore.csv#row=7
  text: 'column: Customer ID

    expanded name: customer id

    description: the id of the customer

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 18a71f6e3884eb1b2713bc9efb7af86a128d5b8a83ff9278adcbbfffadf3327e
  passageSha256: c535ad79e9a452324f9ae29d55a6e5bfe33ca159f4d618be6ffbd9815aafa8e3
  label: 'Database description files: central-superstore-customer-id'
- '@id': references/database-description#central-superstore-region
  '@type': Passage
  locator: database_description/central_superstore.csv#row=8
  text: 'column: Region

    description: region of the customer''s address

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 18a71f6e3884eb1b2713bc9efb7af86a128d5b8a83ff9278adcbbfffadf3327e
  passageSha256: cca054fc1dd47a05b1dd9e90f2bfa8cdc736811941552dec8f9b03998bbd00d0
  label: 'Database description files: central-superstore-region'
- '@id': references/database-description#central-superstore-product-id
  '@type': Passage
  locator: database_description/central_superstore.csv#row=9
  text: 'column: Product ID

    expanded name: product id

    description: the id of the product

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 18a71f6e3884eb1b2713bc9efb7af86a128d5b8a83ff9278adcbbfffadf3327e
  passageSha256: f158d927605e32e49c9a54fc3e222d327fd19b51e93fe47c5d5c764828b999f2
  label: 'Database description files: central-superstore-product-id'
- '@id': references/database-description#central-superstore-sales
  '@type': Passage
  locator: database_description/central_superstore.csv#row=10
  text: 'column: Sales

    description: the sales of the product

    data format: real'
  textKind: csv-row-fields
  sourceVersion: 18a71f6e3884eb1b2713bc9efb7af86a128d5b8a83ff9278adcbbfffadf3327e
  passageSha256: a3919684e054444ffbabfe04f25e167b69fa7c69971cf74723b688489407f99c
  label: 'Database description files: central-superstore-sales'
- '@id': references/database-description#central-superstore-quantity
  '@type': Passage
  locator: database_description/central_superstore.csv#row=11
  text: 'column: Quantity

    description: the quantity of the product

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 18a71f6e3884eb1b2713bc9efb7af86a128d5b8a83ff9278adcbbfffadf3327e
  passageSha256: 5f81fa04faebd5aeb1b5927c75681e4418f70a4377693d2350c610cc20c7c5c0
  label: 'Database description files: central-superstore-quantity'
- '@id': references/database-description#central-superstore-discount
  '@type': Passage
  locator: database_description/central_superstore.csv#row=12
  text: 'column: Discount

    description: the discount of the product

    data format: real

    value description: commonsense evidence: original price = sales / (1- discount)'
  textKind: csv-row-fields
  sourceVersion: 18a71f6e3884eb1b2713bc9efb7af86a128d5b8a83ff9278adcbbfffadf3327e
  passageSha256: 4d26fac153164e65444e1cf82569756a072fd6b0024ec43983d93cfcd323c8ea
  label: 'Database description files: central-superstore-discount'
- '@id': references/database-description#central-superstore-profit
  '@type': Passage
  locator: database_description/central_superstore.csv#row=13
  text: 'column: Profit

    description: the profit that the company got by selling the product

    data format: real

    value description: commonsense evidence:

    total cost of products =  sales / (1- discount) * quantity - profit

    deficiency: if the value is negative'
  textKind: csv-row-fields
  sourceVersion: 18a71f6e3884eb1b2713bc9efb7af86a128d5b8a83ff9278adcbbfffadf3327e
  passageSha256: 3e7cbc60691e11bdbef495353373d256bc05b0631adb0adec220b48de7c3393c
  label: 'Database description files: central-superstore-profit'
- '@id': references/database-description#east-superstore-row-id
  '@type': Passage
  locator: database_description/east_superstore.csv#row=2
  text: 'column: Row ID

    expanded name: row id

    description: the unique id for rows

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 825f0d3b76d5e26859d477b34fc40cf0f758c29d70eafa39581900e70460998b
  passageSha256: cd1086083ca2aa352fa2e0ff79c99cb9d535c3dd66f8e66529a54f508db62192
  label: 'Database description files: east-superstore-row-id'
- '@id': references/database-description#east-superstore-order-id
  '@type': Passage
  locator: database_description/east_superstore.csv#row=3
  text: 'column: Order ID

    expanded name: order id

    description: the unique identifier for the order

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 825f0d3b76d5e26859d477b34fc40cf0f758c29d70eafa39581900e70460998b
  passageSha256: 320f4ac2fede24492dd23d70c148ab170a06e0d851fa8ff37d9ae4aa46ac8469
  label: 'Database description files: east-superstore-order-id'
- '@id': references/database-description#east-superstore-order-date
  '@type': Passage
  locator: database_description/east_superstore.csv#row=4
  text: 'column: Order Date

    expanded name: order date

    description: the date of the order

    data format: date

    value description: yyyy-mm-dd'
  textKind: csv-row-fields
  sourceVersion: 825f0d3b76d5e26859d477b34fc40cf0f758c29d70eafa39581900e70460998b
  passageSha256: 9267bbc979077c822955ec2637d6730041dba604bcb245915224c9ba46eb9053
  label: 'Database description files: east-superstore-order-date'
- '@id': references/database-description#east-superstore-ship-date
  '@type': Passage
  locator: database_description/east_superstore.csv#row=5
  text: 'column: Ship Date

    expanded name: ship date

    description: the date of the shipment

    data format: date

    value description: yyyy-mm-dd

    commonsense evidence: ''shipment time'' refers to the time interval between order_date and ship_date.'
  textKind: csv-row-fields
  sourceVersion: 825f0d3b76d5e26859d477b34fc40cf0f758c29d70eafa39581900e70460998b
  passageSha256: 98ba6e3d5b477c44543ac2afe47aefdedf4e0fe172b7327bbf90fabd6e9c3ea8
  label: 'Database description files: east-superstore-ship-date'
- '@id': references/database-description#east-superstore-ship-mode
  '@type': Passage
  locator: database_description/east_superstore.csv#row=6
  text: 'column: Ship Mode

    expanded name: ship mode

    description: the ship mode of the order

    data format: text

    value description: First Class / Second Class / Standard Class

    commonsense evidence: Among three ship modes, First Class has the fastest delivery speed, followed by Second Class and the speed of the Standard Class is the slowest.'
  textKind: csv-row-fields
  sourceVersion: 825f0d3b76d5e26859d477b34fc40cf0f758c29d70eafa39581900e70460998b
  passageSha256: 314ed5b0d823da0ad73ed0426e65b7b2d0ef4fd0c069983fb4747afafffb586b
  label: 'Database description files: east-superstore-ship-mode'
- '@id': references/database-description#east-superstore-customer-id
  '@type': Passage
  locator: database_description/east_superstore.csv#row=7
  text: 'column: Customer ID

    expanded name: customer id

    description: the id of the customer

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 825f0d3b76d5e26859d477b34fc40cf0f758c29d70eafa39581900e70460998b
  passageSha256: c535ad79e9a452324f9ae29d55a6e5bfe33ca159f4d618be6ffbd9815aafa8e3
  label: 'Database description files: east-superstore-customer-id'
- '@id': references/database-description#east-superstore-region
  '@type': Passage
  locator: database_description/east_superstore.csv#row=8
  text: 'column: Region

    description: region of the customer''s address

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 825f0d3b76d5e26859d477b34fc40cf0f758c29d70eafa39581900e70460998b
  passageSha256: cca054fc1dd47a05b1dd9e90f2bfa8cdc736811941552dec8f9b03998bbd00d0
  label: 'Database description files: east-superstore-region'
- '@id': references/database-description#east-superstore-product-id
  '@type': Passage
  locator: database_description/east_superstore.csv#row=9
  text: 'column: Product ID

    expanded name: product id

    description: the id of the product

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 825f0d3b76d5e26859d477b34fc40cf0f758c29d70eafa39581900e70460998b
  passageSha256: f158d927605e32e49c9a54fc3e222d327fd19b51e93fe47c5d5c764828b999f2
  label: 'Database description files: east-superstore-product-id'
- '@id': references/database-description#east-superstore-sales
  '@type': Passage
  locator: database_description/east_superstore.csv#row=10
  text: 'column: Sales

    description: the sales of the product

    data format: real'
  textKind: csv-row-fields
  sourceVersion: 825f0d3b76d5e26859d477b34fc40cf0f758c29d70eafa39581900e70460998b
  passageSha256: a3919684e054444ffbabfe04f25e167b69fa7c69971cf74723b688489407f99c
  label: 'Database description files: east-superstore-sales'
- '@id': references/database-description#east-superstore-quantity
  '@type': Passage
  locator: database_description/east_superstore.csv#row=11
  text: 'column: Quantity

    description: the quantity of the product

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 825f0d3b76d5e26859d477b34fc40cf0f758c29d70eafa39581900e70460998b
  passageSha256: 5f81fa04faebd5aeb1b5927c75681e4418f70a4377693d2350c610cc20c7c5c0
  label: 'Database description files: east-superstore-quantity'
- '@id': references/database-description#east-superstore-discount
  '@type': Passage
  locator: database_description/east_superstore.csv#row=12
  text: 'column: Discount

    description: the discount of the product

    data format: real

    value description: commonsense evidence: original price = sales / (1- discount)'
  textKind: csv-row-fields
  sourceVersion: 825f0d3b76d5e26859d477b34fc40cf0f758c29d70eafa39581900e70460998b
  passageSha256: 4d26fac153164e65444e1cf82569756a072fd6b0024ec43983d93cfcd323c8ea
  label: 'Database description files: east-superstore-discount'
- '@id': references/database-description#east-superstore-profit
  '@type': Passage
  locator: database_description/east_superstore.csv#row=13
  text: 'column: Profit

    description: the profit that the company got by selling the product

    data format: real

    value description: commonsense evidence: total cost of products =  sales / (1- discount) * quantity - profit

    deficiency: if the value is negative'
  textKind: csv-row-fields
  sourceVersion: 825f0d3b76d5e26859d477b34fc40cf0f758c29d70eafa39581900e70460998b
  passageSha256: 700448b596aa429a02bcdbce0924bdd565f27cc5c10c18ec0e14f57d34c7d339
  label: 'Database description files: east-superstore-profit'
- '@id': references/database-description#people-customer-id
  '@type': Passage
  locator: database_description/people.csv#row=2
  text: 'column: Customer ID

    description: the id of the customers

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 4fabc0f026ee739e378bfc218863784a07b229feab808460cedadad1cbe03ee9
  passageSha256: 718986a78bbb26408c805c6ef55c151fb6069ee25b1061e221a78a0513401f53
  label: 'Database description files: people-customer-id'
- '@id': references/database-description#people-customer-name
  '@type': Passage
  locator: database_description/people.csv#row=3
  text: 'column: Customer Name

    description: the name of the customers

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 4fabc0f026ee739e378bfc218863784a07b229feab808460cedadad1cbe03ee9
  passageSha256: cf23857749f8411a613b9fe341838d861777985e517b85bd6d8cea9663f455f1
  label: 'Database description files: people-customer-name'
- '@id': references/database-description#people-segment
  '@type': Passage
  locator: database_description/people.csv#row=4
  text: "column: Segment\ndescription: the segment that the customers belong to\ndata format: text\nvalue description: commonsense evidence: \n• consumer \n• home office: synonym: headquarter. \n• corporate"
  textKind: csv-row-fields
  sourceVersion: 4fabc0f026ee739e378bfc218863784a07b229feab808460cedadad1cbe03ee9
  passageSha256: 4ce310cc4740067b3c23624216ea4d5bb7778d16f83df475722787859ec91a0b
  label: 'Database description files: people-segment'
- '@id': references/database-description#people-country
  '@type': Passage
  locator: database_description/people.csv#row=5
  text: 'column: Country

    description: the country of people

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 4fabc0f026ee739e378bfc218863784a07b229feab808460cedadad1cbe03ee9
  passageSha256: 224435c83a58285e316c49aec2e3f2ab377c6231029702668d1a5d473f91ac48
  label: 'Database description files: people-country'
- '@id': references/database-description#people-city
  '@type': Passage
  locator: database_description/people.csv#row=6
  text: 'column: City

    description: the city of people

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 4fabc0f026ee739e378bfc218863784a07b229feab808460cedadad1cbe03ee9
  passageSha256: 8069b6b2ccf362bd0a1bf79c734006d342d5f838f93cc2385bbb06864a9e6186
  label: 'Database description files: people-city'
- '@id': references/database-description#people-state
  '@type': Passage
  locator: database_description/people.csv#row=7
  text: "column: State\ndescription: the state of people\ndata format: text\nvalue description: commonsense evidence: please mention its full name in the question, by referring to \nhttps://www23.statcan.gc.ca/imdb/p3VD.pl?Function=getVD&TVD=53971\ne.g., New York --> NY"
  textKind: csv-row-fields
  sourceVersion: 4fabc0f026ee739e378bfc218863784a07b229feab808460cedadad1cbe03ee9
  passageSha256: cdc0ba76272c77b2ca9fc2c4e3ea44d70ddd84cf899527391eec7230e24a32a6
  label: 'Database description files: people-state'
- '@id': references/database-description#people-postal-code
  '@type': Passage
  locator: database_description/people.csv#row=8
  text: 'column: Postal Code

    description: the postal code

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 4fabc0f026ee739e378bfc218863784a07b229feab808460cedadad1cbe03ee9
  passageSha256: b9acbb8516631851268504a1e7832f0d66de4e4a3ff8fa40c0ca03e2f8a7bd2a
  label: 'Database description files: people-postal-code'
- '@id': references/database-description#people-region
  '@type': Passage
  locator: database_description/people.csv#row=9
  text: "column: Region\ndescription: the region of people\ndata format: text\nvalue description: • Central: \n• East: \n• West: \n• South:"
  textKind: csv-row-fields
  sourceVersion: 4fabc0f026ee739e378bfc218863784a07b229feab808460cedadad1cbe03ee9
  passageSha256: 012d4955ef1c44efb9204acd20db215451b30c3ef5818a10b2b0244c32e1b710
  label: 'Database description files: people-region'
- '@id': references/database-description#product-product-id
  '@type': Passage
  locator: database_description/product.csv#row=2
  text: 'column: Product ID

    description: the id of products

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 3115e30f9458da59c6f82dad1786cba1da651949e917d368c4b38a7a001dfcde
  passageSha256: aa04b3031035696927484f8068f33025e39452f6f6126e1383b1d1a06cf89ec6
  label: 'Database description files: product-product-id'
- '@id': references/database-description#product-product-name
  '@type': Passage
  locator: database_description/product.csv#row=3
  text: 'column: Product Name

    description: the name of products

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 3115e30f9458da59c6f82dad1786cba1da651949e917d368c4b38a7a001dfcde
  passageSha256: e3e76304a6711b7a9c7e7ac7f46bc9ce81d3985fd6bdbd9181dbbdc1af8a53a7
  label: 'Database description files: product-product-name'
- '@id': references/database-description#product-category
  '@type': Passage
  locator: database_description/product.csv#row=4
  text: "column: Category\ndescription: the categories of products\ndata format: text\nvalue description: • Furniture \n• Office Supplies \n• Technology"
  textKind: csv-row-fields
  sourceVersion: 3115e30f9458da59c6f82dad1786cba1da651949e917d368c4b38a7a001dfcde
  passageSha256: bb5ecfa3e21e09faa0ad159ed89b33b1cd168c0c67f77666779358e4777d8967
  label: 'Database description files: product-category'
- '@id': references/database-description#product-sub-category
  '@type': Passage
  locator: database_description/product.csv#row=5
  text: "column: Sub-Category\ndescription: the sub-categories of products\ndata format: text\nvalue description: • Bookcases \n• Chairs \n• Furnishings \n• Tables \n• Appliances \n• Art \n• Binders \n• Envelopes \n• Fasteners \n• Labels \n• Paper \n• Storage \n• Supplies \n• Accessories \n• Copiers \n• Machines \n• Phones"
  textKind: csv-row-fields
  sourceVersion: 3115e30f9458da59c6f82dad1786cba1da651949e917d368c4b38a7a001dfcde
  passageSha256: e4459c2651612c51e90ea82335ed32e776a269e06d6c4b0c3b6d7651b478e5ec
  label: 'Database description files: product-sub-category'
- '@id': references/database-description#product-region
  '@type': Passage
  locator: database_description/product.csv#row=6
  text: "column: Region\ndescription: the region of products\ndata format: text\nvalue description: • Central: \n• East: \n• West: \n• South:"
  textKind: csv-row-fields
  sourceVersion: 3115e30f9458da59c6f82dad1786cba1da651949e917d368c4b38a7a001dfcde
  passageSha256: c1b34791f36a358a2fc2b34adafb703ab51662cc61dd3fd30faf6e6e7f13bc69
  label: 'Database description files: product-region'
- '@id': references/database-description#south-superstore-row-id
  '@type': Passage
  locator: database_description/south_superstore.csv#row=2
  text: 'column: Row ID

    expanded name: row id

    description: the unique id for rows

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 54d2036ff7d7137e12630d3d4015c38e7351a6c1c5ee6dd79305ba88457b3b8a
  passageSha256: cd1086083ca2aa352fa2e0ff79c99cb9d535c3dd66f8e66529a54f508db62192
  label: 'Database description files: south-superstore-row-id'
- '@id': references/database-description#south-superstore-order-id
  '@type': Passage
  locator: database_description/south_superstore.csv#row=3
  text: 'column: Order ID

    expanded name: order id

    description: the unique identifier for the order

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 54d2036ff7d7137e12630d3d4015c38e7351a6c1c5ee6dd79305ba88457b3b8a
  passageSha256: 320f4ac2fede24492dd23d70c148ab170a06e0d851fa8ff37d9ae4aa46ac8469
  label: 'Database description files: south-superstore-order-id'
- '@id': references/database-description#south-superstore-order-date
  '@type': Passage
  locator: database_description/south_superstore.csv#row=4
  text: 'column: Order Date

    expanded name: order date

    description: the date of the order

    data format: date

    value description: yyyy-mm-dd'
  textKind: csv-row-fields
  sourceVersion: 54d2036ff7d7137e12630d3d4015c38e7351a6c1c5ee6dd79305ba88457b3b8a
  passageSha256: 9267bbc979077c822955ec2637d6730041dba604bcb245915224c9ba46eb9053
  label: 'Database description files: south-superstore-order-date'
- '@id': references/database-description#south-superstore-ship-date
  '@type': Passage
  locator: database_description/south_superstore.csv#row=5
  text: "column: Ship Date\nexpanded name: ship date\ndescription: the date of the shipment\ndata format: date\nvalue description: yyyy-mm-dd \ncommonsense evidence: 'shipment time' refers to the time interval between order_date and ship_date."
  textKind: csv-row-fields
  sourceVersion: 54d2036ff7d7137e12630d3d4015c38e7351a6c1c5ee6dd79305ba88457b3b8a
  passageSha256: 51f65d7f8122a4657f40388d0dadd93a612a551ea9f67e0379897e6a5a3f9f6c
  label: 'Database description files: south-superstore-ship-date'
- '@id': references/database-description#south-superstore-ship-mode
  '@type': Passage
  locator: database_description/south_superstore.csv#row=6
  text: 'column: Ship Mode

    expanded name: ship mode

    description: the ship mode of the order

    data format: text

    value description: First Class / Second Class / Standard Class

    commonsense evidence: Among three ship modes, First Class has the fastest delivery speed, followed by Second Class and the speed of the Standard Class is the slowest.'
  textKind: csv-row-fields
  sourceVersion: 54d2036ff7d7137e12630d3d4015c38e7351a6c1c5ee6dd79305ba88457b3b8a
  passageSha256: 314ed5b0d823da0ad73ed0426e65b7b2d0ef4fd0c069983fb4747afafffb586b
  label: 'Database description files: south-superstore-ship-mode'
- '@id': references/database-description#south-superstore-customer-id
  '@type': Passage
  locator: database_description/south_superstore.csv#row=7
  text: 'column: Customer ID

    expanded name: customer id

    description: the id of the customer

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 54d2036ff7d7137e12630d3d4015c38e7351a6c1c5ee6dd79305ba88457b3b8a
  passageSha256: c535ad79e9a452324f9ae29d55a6e5bfe33ca159f4d618be6ffbd9815aafa8e3
  label: 'Database description files: south-superstore-customer-id'
- '@id': references/database-description#south-superstore-region
  '@type': Passage
  locator: database_description/south_superstore.csv#row=8
  text: 'column: Region

    description: region of the customer''s address

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 54d2036ff7d7137e12630d3d4015c38e7351a6c1c5ee6dd79305ba88457b3b8a
  passageSha256: cca054fc1dd47a05b1dd9e90f2bfa8cdc736811941552dec8f9b03998bbd00d0
  label: 'Database description files: south-superstore-region'
- '@id': references/database-description#south-superstore-product-id
  '@type': Passage
  locator: database_description/south_superstore.csv#row=9
  text: 'column: Product ID

    expanded name: product id

    description: the id of the product

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 54d2036ff7d7137e12630d3d4015c38e7351a6c1c5ee6dd79305ba88457b3b8a
  passageSha256: f158d927605e32e49c9a54fc3e222d327fd19b51e93fe47c5d5c764828b999f2
  label: 'Database description files: south-superstore-product-id'
- '@id': references/database-description#south-superstore-sales
  '@type': Passage
  locator: database_description/south_superstore.csv#row=10
  text: 'column: Sales

    description: the sales of the product

    data format: real'
  textKind: csv-row-fields
  sourceVersion: 54d2036ff7d7137e12630d3d4015c38e7351a6c1c5ee6dd79305ba88457b3b8a
  passageSha256: a3919684e054444ffbabfe04f25e167b69fa7c69971cf74723b688489407f99c
  label: 'Database description files: south-superstore-sales'
- '@id': references/database-description#south-superstore-quantity
  '@type': Passage
  locator: database_description/south_superstore.csv#row=11
  text: 'column: Quantity

    description: the quantity of the product

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 54d2036ff7d7137e12630d3d4015c38e7351a6c1c5ee6dd79305ba88457b3b8a
  passageSha256: 5f81fa04faebd5aeb1b5927c75681e4418f70a4377693d2350c610cc20c7c5c0
  label: 'Database description files: south-superstore-quantity'
- '@id': references/database-description#south-superstore-discount
  '@type': Passage
  locator: database_description/south_superstore.csv#row=12
  text: 'column: Discount

    description: the discount of the product

    data format: real

    value description: commonsense evidence: original price = sales / (1- discount)'
  textKind: csv-row-fields
  sourceVersion: 54d2036ff7d7137e12630d3d4015c38e7351a6c1c5ee6dd79305ba88457b3b8a
  passageSha256: 4d26fac153164e65444e1cf82569756a072fd6b0024ec43983d93cfcd323c8ea
  label: 'Database description files: south-superstore-discount'
- '@id': references/database-description#south-superstore-profit
  '@type': Passage
  locator: database_description/south_superstore.csv#row=13
  text: 'column: Profit

    description: the profit that the company got by selling the product

    data format: real

    value description: commonsense evidence: total cost of products =  sales / (1- discount) * quantity - profit

    deficiency: if the value is negative'
  textKind: csv-row-fields
  sourceVersion: 54d2036ff7d7137e12630d3d4015c38e7351a6c1c5ee6dd79305ba88457b3b8a
  passageSha256: 700448b596aa429a02bcdbce0924bdd565f27cc5c10c18ec0e14f57d34c7d339
  label: 'Database description files: south-superstore-profit'
- '@id': references/database-description#west-superstore-row-id
  '@type': Passage
  locator: database_description/west_superstore.csv#row=2
  text: 'column: Row ID

    expanded name: row id

    description: the unique id for rows

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 7a5257c683bf1e3fe6d69fef97e25dbf6f0451ba3def67e4eb01ec0b31985bad
  passageSha256: cd1086083ca2aa352fa2e0ff79c99cb9d535c3dd66f8e66529a54f508db62192
  label: 'Database description files: west-superstore-row-id'
- '@id': references/database-description#west-superstore-order-id
  '@type': Passage
  locator: database_description/west_superstore.csv#row=3
  text: 'column: Order ID

    expanded name: order id

    description: the unique identifier for the order

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 7a5257c683bf1e3fe6d69fef97e25dbf6f0451ba3def67e4eb01ec0b31985bad
  passageSha256: 320f4ac2fede24492dd23d70c148ab170a06e0d851fa8ff37d9ae4aa46ac8469
  label: 'Database description files: west-superstore-order-id'
- '@id': references/database-description#west-superstore-order-date
  '@type': Passage
  locator: database_description/west_superstore.csv#row=4
  text: 'column: Order Date

    expanded name: order date

    description: the date of the order

    data format: date

    value description: yyyy-mm-dd'
  textKind: csv-row-fields
  sourceVersion: 7a5257c683bf1e3fe6d69fef97e25dbf6f0451ba3def67e4eb01ec0b31985bad
  passageSha256: 9267bbc979077c822955ec2637d6730041dba604bcb245915224c9ba46eb9053
  label: 'Database description files: west-superstore-order-date'
- '@id': references/database-description#west-superstore-ship-date
  '@type': Passage
  locator: database_description/west_superstore.csv#row=5
  text: 'column: Ship Date

    expanded name: ship date

    description: the date of the shipment

    data format: date

    value description: yyyy-mm-dd

    commonsense evidence: ''shipment time'' refers to the time interval between order_date and ship_date.'
  textKind: csv-row-fields
  sourceVersion: 7a5257c683bf1e3fe6d69fef97e25dbf6f0451ba3def67e4eb01ec0b31985bad
  passageSha256: 98ba6e3d5b477c44543ac2afe47aefdedf4e0fe172b7327bbf90fabd6e9c3ea8
  label: 'Database description files: west-superstore-ship-date'
- '@id': references/database-description#west-superstore-ship-mode
  '@type': Passage
  locator: database_description/west_superstore.csv#row=6
  text: 'column: Ship Mode

    expanded name: ship mode

    description: the ship mode of the order

    data format: text

    value description: First Class / Second Class / Standard Class

    commonsense evidence: Among three ship modes, First Class has the fastest delivery speed, followed by Second Class and the speed of the Standard Class is the slowest.'
  textKind: csv-row-fields
  sourceVersion: 7a5257c683bf1e3fe6d69fef97e25dbf6f0451ba3def67e4eb01ec0b31985bad
  passageSha256: 314ed5b0d823da0ad73ed0426e65b7b2d0ef4fd0c069983fb4747afafffb586b
  label: 'Database description files: west-superstore-ship-mode'
- '@id': references/database-description#west-superstore-customer-id
  '@type': Passage
  locator: database_description/west_superstore.csv#row=7
  text: 'column: Customer ID

    expanded name: customer id

    description: the id of the customer

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 7a5257c683bf1e3fe6d69fef97e25dbf6f0451ba3def67e4eb01ec0b31985bad
  passageSha256: c535ad79e9a452324f9ae29d55a6e5bfe33ca159f4d618be6ffbd9815aafa8e3
  label: 'Database description files: west-superstore-customer-id'
- '@id': references/database-description#west-superstore-region
  '@type': Passage
  locator: database_description/west_superstore.csv#row=8
  text: 'column: Region

    description: region of the customer''s address

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 7a5257c683bf1e3fe6d69fef97e25dbf6f0451ba3def67e4eb01ec0b31985bad
  passageSha256: cca054fc1dd47a05b1dd9e90f2bfa8cdc736811941552dec8f9b03998bbd00d0
  label: 'Database description files: west-superstore-region'
- '@id': references/database-description#west-superstore-product-id
  '@type': Passage
  locator: database_description/west_superstore.csv#row=9
  text: 'column: Product ID

    expanded name: product id

    description: the id of the product

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 7a5257c683bf1e3fe6d69fef97e25dbf6f0451ba3def67e4eb01ec0b31985bad
  passageSha256: f158d927605e32e49c9a54fc3e222d327fd19b51e93fe47c5d5c764828b999f2
  label: 'Database description files: west-superstore-product-id'
- '@id': references/database-description#west-superstore-sales
  '@type': Passage
  locator: database_description/west_superstore.csv#row=10
  text: 'column: Sales

    description: the sales of the product

    data format: real'
  textKind: csv-row-fields
  sourceVersion: 7a5257c683bf1e3fe6d69fef97e25dbf6f0451ba3def67e4eb01ec0b31985bad
  passageSha256: a3919684e054444ffbabfe04f25e167b69fa7c69971cf74723b688489407f99c
  label: 'Database description files: west-superstore-sales'
- '@id': references/database-description#west-superstore-quantity
  '@type': Passage
  locator: database_description/west_superstore.csv#row=11
  text: 'column: Quantity

    description: the quantity of the product

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 7a5257c683bf1e3fe6d69fef97e25dbf6f0451ba3def67e4eb01ec0b31985bad
  passageSha256: 5f81fa04faebd5aeb1b5927c75681e4418f70a4377693d2350c610cc20c7c5c0
  label: 'Database description files: west-superstore-quantity'
- '@id': references/database-description#west-superstore-discount
  '@type': Passage
  locator: database_description/west_superstore.csv#row=12
  text: 'column: Discount

    description: the discount of the product

    data format: real

    value description: commonsense evidence: original price = sales / (1- discount)'
  textKind: csv-row-fields
  sourceVersion: 7a5257c683bf1e3fe6d69fef97e25dbf6f0451ba3def67e4eb01ec0b31985bad
  passageSha256: 4d26fac153164e65444e1cf82569756a072fd6b0024ec43983d93cfcd323c8ea
  label: 'Database description files: west-superstore-discount'
- '@id': references/database-description#west-superstore-profit
  '@type': Passage
  locator: database_description/west_superstore.csv#row=13
  text: 'column: Profit

    description: the profit that the company got by selling the product

    data format: real

    value description: commonsense evidence: total cost of products =  sales / (1- discount) * quantity - profit

    deficiency: if the value is negative'
  textKind: csv-row-fields
  sourceVersion: 7a5257c683bf1e3fe6d69fef97e25dbf6f0451ba3def67e4eb01ec0b31985bad
  passageSha256: 700448b596aa429a02bcdbce0924bdd565f27cc5c10c18ec0e14f57d34c7d339
  label: 'Database description files: west-superstore-profit'
---

# Database description files

## central-superstore-row-id

Locator: `database_description/central_superstore.csv#row=2`

```text
column: Row ID
expanded name: row id
description: the unique id for rows
data format: integer
```

## central-superstore-order-id

Locator: `database_description/central_superstore.csv#row=3`

```text
column: Order ID
expanded name: order id
description: the unique identifier for the order
data format: text
```

## central-superstore-order-date

Locator: `database_description/central_superstore.csv#row=4`

```text
column: Order Date
expanded name: order date
description: the date of the order
data format: date
value description: yyyy-mm-dd
```

## central-superstore-ship-date

Locator: `database_description/central_superstore.csv#row=5`

```text
column: Ship Date
expanded name: ship date
description: the date of the shipment
data format: date
value description: yyyy-mm-dd
commonsense evidence: 
'shipment time' refers to the time interval between order_date and ship_date.
```

## central-superstore-ship-mode

Locator: `database_description/central_superstore.csv#row=6`

```text
column: Ship Mode
expanded name: ship mode
description: the ship mode of the order
data format: text
value description: First Class / Second Class / Standard Class
commonsense evidence: Among three ship modes, First Class has the fastest delivery speed, followed by Second Class and the speed of the Standard Class is the slowest.
```

## central-superstore-customer-id

Locator: `database_description/central_superstore.csv#row=7`

```text
column: Customer ID
expanded name: customer id
description: the id of the customer
data format: text
```

## central-superstore-region

Locator: `database_description/central_superstore.csv#row=8`

```text
column: Region
description: region of the customer's address
data format: text
```

## central-superstore-product-id

Locator: `database_description/central_superstore.csv#row=9`

```text
column: Product ID
expanded name: product id
description: the id of the product
data format: text
```

## central-superstore-sales

Locator: `database_description/central_superstore.csv#row=10`

```text
column: Sales
description: the sales of the product
data format: real
```

## central-superstore-quantity

Locator: `database_description/central_superstore.csv#row=11`

```text
column: Quantity
description: the quantity of the product
data format: integer
```

## central-superstore-discount

Locator: `database_description/central_superstore.csv#row=12`

```text
column: Discount
description: the discount of the product
data format: real
value description: commonsense evidence: original price = sales / (1- discount)
```

## central-superstore-profit

Locator: `database_description/central_superstore.csv#row=13`

```text
column: Profit
description: the profit that the company got by selling the product
data format: real
value description: commonsense evidence:
total cost of products =  sales / (1- discount) * quantity - profit
deficiency: if the value is negative
```

## east-superstore-row-id

Locator: `database_description/east_superstore.csv#row=2`

```text
column: Row ID
expanded name: row id
description: the unique id for rows
data format: integer
```

## east-superstore-order-id

Locator: `database_description/east_superstore.csv#row=3`

```text
column: Order ID
expanded name: order id
description: the unique identifier for the order
data format: text
```

## east-superstore-order-date

Locator: `database_description/east_superstore.csv#row=4`

```text
column: Order Date
expanded name: order date
description: the date of the order
data format: date
value description: yyyy-mm-dd
```

## east-superstore-ship-date

Locator: `database_description/east_superstore.csv#row=5`

```text
column: Ship Date
expanded name: ship date
description: the date of the shipment
data format: date
value description: yyyy-mm-dd
commonsense evidence: 'shipment time' refers to the time interval between order_date and ship_date.
```

## east-superstore-ship-mode

Locator: `database_description/east_superstore.csv#row=6`

```text
column: Ship Mode
expanded name: ship mode
description: the ship mode of the order
data format: text
value description: First Class / Second Class / Standard Class
commonsense evidence: Among three ship modes, First Class has the fastest delivery speed, followed by Second Class and the speed of the Standard Class is the slowest.
```

## east-superstore-customer-id

Locator: `database_description/east_superstore.csv#row=7`

```text
column: Customer ID
expanded name: customer id
description: the id of the customer
data format: text
```

## east-superstore-region

Locator: `database_description/east_superstore.csv#row=8`

```text
column: Region
description: region of the customer's address
data format: text
```

## east-superstore-product-id

Locator: `database_description/east_superstore.csv#row=9`

```text
column: Product ID
expanded name: product id
description: the id of the product
data format: text
```

## east-superstore-sales

Locator: `database_description/east_superstore.csv#row=10`

```text
column: Sales
description: the sales of the product
data format: real
```

## east-superstore-quantity

Locator: `database_description/east_superstore.csv#row=11`

```text
column: Quantity
description: the quantity of the product
data format: integer
```

## east-superstore-discount

Locator: `database_description/east_superstore.csv#row=12`

```text
column: Discount
description: the discount of the product
data format: real
value description: commonsense evidence: original price = sales / (1- discount)
```

## east-superstore-profit

Locator: `database_description/east_superstore.csv#row=13`

```text
column: Profit
description: the profit that the company got by selling the product
data format: real
value description: commonsense evidence: total cost of products =  sales / (1- discount) * quantity - profit
deficiency: if the value is negative
```

## people-customer-id

Locator: `database_description/people.csv#row=2`

```text
column: Customer ID
description: the id of the customers
data format: text
```

## people-customer-name

Locator: `database_description/people.csv#row=3`

```text
column: Customer Name
description: the name of the customers
data format: text
```

## people-segment

Locator: `database_description/people.csv#row=4`

```text
column: Segment
description: the segment that the customers belong to
data format: text
value description: commonsense evidence: 
• consumer 
• home office: synonym: headquarter. 
• corporate
```

## people-country

Locator: `database_description/people.csv#row=5`

```text
column: Country
description: the country of people
data format: text
```

## people-city

Locator: `database_description/people.csv#row=6`

```text
column: City
description: the city of people
data format: text
```

## people-state

Locator: `database_description/people.csv#row=7`

```text
column: State
description: the state of people
data format: text
value description: commonsense evidence: please mention its full name in the question, by referring to 
https://www23.statcan.gc.ca/imdb/p3VD.pl?Function=getVD&TVD=53971
e.g., New York --> NY
```

## people-postal-code

Locator: `database_description/people.csv#row=8`

```text
column: Postal Code
description: the postal code
data format: integer
```

## people-region

Locator: `database_description/people.csv#row=9`

```text
column: Region
description: the region of people
data format: text
value description: • Central: 
• East: 
• West: 
• South:
```

## product-product-id

Locator: `database_description/product.csv#row=2`

```text
column: Product ID
description: the id of products
data format: text
```

## product-product-name

Locator: `database_description/product.csv#row=3`

```text
column: Product Name
description: the name of products
data format: text
```

## product-category

Locator: `database_description/product.csv#row=4`

```text
column: Category
description: the categories of products
data format: text
value description: • Furniture 
• Office Supplies 
• Technology
```

## product-sub-category

Locator: `database_description/product.csv#row=5`

```text
column: Sub-Category
description: the sub-categories of products
data format: text
value description: • Bookcases 
• Chairs 
• Furnishings 
• Tables 
• Appliances 
• Art 
• Binders 
• Envelopes 
• Fasteners 
• Labels 
• Paper 
• Storage 
• Supplies 
• Accessories 
• Copiers 
• Machines 
• Phones
```

## product-region

Locator: `database_description/product.csv#row=6`

```text
column: Region
description: the region of products
data format: text
value description: • Central: 
• East: 
• West: 
• South:
```

## south-superstore-row-id

Locator: `database_description/south_superstore.csv#row=2`

```text
column: Row ID
expanded name: row id
description: the unique id for rows
data format: integer
```

## south-superstore-order-id

Locator: `database_description/south_superstore.csv#row=3`

```text
column: Order ID
expanded name: order id
description: the unique identifier for the order
data format: text
```

## south-superstore-order-date

Locator: `database_description/south_superstore.csv#row=4`

```text
column: Order Date
expanded name: order date
description: the date of the order
data format: date
value description: yyyy-mm-dd
```

## south-superstore-ship-date

Locator: `database_description/south_superstore.csv#row=5`

```text
column: Ship Date
expanded name: ship date
description: the date of the shipment
data format: date
value description: yyyy-mm-dd 
commonsense evidence: 'shipment time' refers to the time interval between order_date and ship_date.
```

## south-superstore-ship-mode

Locator: `database_description/south_superstore.csv#row=6`

```text
column: Ship Mode
expanded name: ship mode
description: the ship mode of the order
data format: text
value description: First Class / Second Class / Standard Class
commonsense evidence: Among three ship modes, First Class has the fastest delivery speed, followed by Second Class and the speed of the Standard Class is the slowest.
```

## south-superstore-customer-id

Locator: `database_description/south_superstore.csv#row=7`

```text
column: Customer ID
expanded name: customer id
description: the id of the customer
data format: text
```

## south-superstore-region

Locator: `database_description/south_superstore.csv#row=8`

```text
column: Region
description: region of the customer's address
data format: text
```

## south-superstore-product-id

Locator: `database_description/south_superstore.csv#row=9`

```text
column: Product ID
expanded name: product id
description: the id of the product
data format: text
```

## south-superstore-sales

Locator: `database_description/south_superstore.csv#row=10`

```text
column: Sales
description: the sales of the product
data format: real
```

## south-superstore-quantity

Locator: `database_description/south_superstore.csv#row=11`

```text
column: Quantity
description: the quantity of the product
data format: integer
```

## south-superstore-discount

Locator: `database_description/south_superstore.csv#row=12`

```text
column: Discount
description: the discount of the product
data format: real
value description: commonsense evidence: original price = sales / (1- discount)
```

## south-superstore-profit

Locator: `database_description/south_superstore.csv#row=13`

```text
column: Profit
description: the profit that the company got by selling the product
data format: real
value description: commonsense evidence: total cost of products =  sales / (1- discount) * quantity - profit
deficiency: if the value is negative
```

## west-superstore-row-id

Locator: `database_description/west_superstore.csv#row=2`

```text
column: Row ID
expanded name: row id
description: the unique id for rows
data format: integer
```

## west-superstore-order-id

Locator: `database_description/west_superstore.csv#row=3`

```text
column: Order ID
expanded name: order id
description: the unique identifier for the order
data format: text
```

## west-superstore-order-date

Locator: `database_description/west_superstore.csv#row=4`

```text
column: Order Date
expanded name: order date
description: the date of the order
data format: date
value description: yyyy-mm-dd
```

## west-superstore-ship-date

Locator: `database_description/west_superstore.csv#row=5`

```text
column: Ship Date
expanded name: ship date
description: the date of the shipment
data format: date
value description: yyyy-mm-dd
commonsense evidence: 'shipment time' refers to the time interval between order_date and ship_date.
```

## west-superstore-ship-mode

Locator: `database_description/west_superstore.csv#row=6`

```text
column: Ship Mode
expanded name: ship mode
description: the ship mode of the order
data format: text
value description: First Class / Second Class / Standard Class
commonsense evidence: Among three ship modes, First Class has the fastest delivery speed, followed by Second Class and the speed of the Standard Class is the slowest.
```

## west-superstore-customer-id

Locator: `database_description/west_superstore.csv#row=7`

```text
column: Customer ID
expanded name: customer id
description: the id of the customer
data format: text
```

## west-superstore-region

Locator: `database_description/west_superstore.csv#row=8`

```text
column: Region
description: region of the customer's address
data format: text
```

## west-superstore-product-id

Locator: `database_description/west_superstore.csv#row=9`

```text
column: Product ID
expanded name: product id
description: the id of the product
data format: text
```

## west-superstore-sales

Locator: `database_description/west_superstore.csv#row=10`

```text
column: Sales
description: the sales of the product
data format: real
```

## west-superstore-quantity

Locator: `database_description/west_superstore.csv#row=11`

```text
column: Quantity
description: the quantity of the product
data format: integer
```

## west-superstore-discount

Locator: `database_description/west_superstore.csv#row=12`

```text
column: Discount
description: the discount of the product
data format: real
value description: commonsense evidence: original price = sales / (1- discount)
```

## west-superstore-profit

Locator: `database_description/west_superstore.csv#row=13`

```text
column: Profit
description: the profit that the company got by selling the product
data format: real
value description: commonsense evidence: total cost of products =  sales / (1- discount) * quantity - profit
deficiency: if the value is negative
```
