---
type: reference
title: Database description files
description: The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/car-retails/
'@id': references/database-description
'@type': Reference
isPartOf: ./
page: references/database-description.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: benchmark-database-description
lifecycle: accepted
passage:
- '@id': references/database-description#customers-customernumber
  '@type': Passage
  locator: database_description/customers.csv#row=2
  text: 'column: customerNumber

    expanded name: customer number

    description: unique id number of customer

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: dead660bdfd752baa4ffa662f1bb146b4ad2e8864aabf400188ed6d7e98b45de
  passageSha256: d5a3c4264ef1e418063516e00e96abf1f13cf6406aab322ea467df64c2140a8b
  label: 'Database description files: customers-customernumber'
- '@id': references/database-description#customers-customername
  '@type': Passage
  locator: database_description/customers.csv#row=3
  text: 'column: customerName

    expanded name: customer name

    description: the name when the customer registered

    data format: text'
  textKind: csv-row-fields
  sourceVersion: dead660bdfd752baa4ffa662f1bb146b4ad2e8864aabf400188ed6d7e98b45de
  passageSha256: 89aad2b08e7bd9582aac69de2777f029199fae12e79578a713eb2242182cb056
  label: 'Database description files: customers-customername'
- '@id': references/database-description#customers-contactlastname
  '@type': Passage
  locator: database_description/customers.csv#row=4
  text: 'column: contactLastName

    expanded name: contact last name

    description: contact last name

    data format: text'
  textKind: csv-row-fields
  sourceVersion: dead660bdfd752baa4ffa662f1bb146b4ad2e8864aabf400188ed6d7e98b45de
  passageSha256: 7945634badd9c51b0fba55fc7b62cd52d14296cd6b9c7b5b4b4de224b25c1594
  label: 'Database description files: customers-contactlastname'
- '@id': references/database-description#customers-contactfirstname
  '@type': Passage
  locator: database_description/customers.csv#row=5
  text: 'column: contactFirstName

    expanded name: contact first name

    description: contact first name

    data format: text'
  textKind: csv-row-fields
  sourceVersion: dead660bdfd752baa4ffa662f1bb146b4ad2e8864aabf400188ed6d7e98b45de
  passageSha256: d86cc59d7c7124f363e8d4d44ac175a8943bbe0d9c5bac5c3b81913d602af89c
  label: 'Database description files: customers-contactfirstname'
- '@id': references/database-description#customers-phone
  '@type': Passage
  locator: database_description/customers.csv#row=6
  text: 'column: phone

    description: phone

    data format: text'
  textKind: csv-row-fields
  sourceVersion: dead660bdfd752baa4ffa662f1bb146b4ad2e8864aabf400188ed6d7e98b45de
  passageSha256: 86cd06af07887ea54515b9d10a10fa570fc945ba7d70f826b500f3465d6cfd70
  label: 'Database description files: customers-phone'
- '@id': references/database-description#customers-addressline1
  '@type': Passage
  locator: database_description/customers.csv#row=7
  text: 'column: addressLine1

    description: addressLine1

    data format: text'
  textKind: csv-row-fields
  sourceVersion: dead660bdfd752baa4ffa662f1bb146b4ad2e8864aabf400188ed6d7e98b45de
  passageSha256: 697c7b8b55359a113ff33143cb28c030607a9db66174bc724d6fe673b00b01ea
  label: 'Database description files: customers-addressline1'
- '@id': references/database-description#customers-addressline2
  '@type': Passage
  locator: database_description/customers.csv#row=8
  text: "column: addressLine2\ndescription: addressLine2\ndata format: text\nvalue description: commonsense evidence: \naddressLine1 + addressLine2 = entire address"
  textKind: csv-row-fields
  sourceVersion: dead660bdfd752baa4ffa662f1bb146b4ad2e8864aabf400188ed6d7e98b45de
  passageSha256: fd2d6cd54354ca128dc2baa70ba3cd9f7205354d7113e22289a116d35326e9bd
  label: 'Database description files: customers-addressline2'
- '@id': references/database-description#customers-city
  '@type': Passage
  locator: database_description/customers.csv#row=9
  text: 'column: city

    description: city

    data format: text'
  textKind: csv-row-fields
  sourceVersion: dead660bdfd752baa4ffa662f1bb146b4ad2e8864aabf400188ed6d7e98b45de
  passageSha256: ab2be5d5d87fce0f0d22529d291de80030685130eede6ee0036f117e00396e68
  label: 'Database description files: customers-city'
- '@id': references/database-description#customers-state
  '@type': Passage
  locator: database_description/customers.csv#row=10
  text: 'column: state

    description: state

    data format: text'
  textKind: csv-row-fields
  sourceVersion: dead660bdfd752baa4ffa662f1bb146b4ad2e8864aabf400188ed6d7e98b45de
  passageSha256: e4286857c6b8872797bcdbfb15195a792399822033c959ec225a9465fe269559
  label: 'Database description files: customers-state'
- '@id': references/database-description#customers-postalcode
  '@type': Passage
  locator: database_description/customers.csv#row=11
  text: 'column: postalCode

    description: postalCode

    data format: text'
  textKind: csv-row-fields
  sourceVersion: dead660bdfd752baa4ffa662f1bb146b4ad2e8864aabf400188ed6d7e98b45de
  passageSha256: 2615bba9ed3018b084c281410d3868d6de89284557301614cd8abdceb59dff32
  label: 'Database description files: customers-postalcode'
- '@id': references/database-description#customers-country
  '@type': Passage
  locator: database_description/customers.csv#row=12
  text: 'column: country

    description: country

    data format: text'
  textKind: csv-row-fields
  sourceVersion: dead660bdfd752baa4ffa662f1bb146b4ad2e8864aabf400188ed6d7e98b45de
  passageSha256: 6d4de8d0d99fc25b862bf70667364aae6a78163cccd2c98f222b0b101e8b6b87
  label: 'Database description files: customers-country'
- '@id': references/database-description#customers-salesrepemployeenumber
  '@type': Passage
  locator: database_description/customers.csv#row=13
  text: 'column: salesRepEmployeeNumber

    expanded name: sales representative employee number

    description: sales representative employee number

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: dead660bdfd752baa4ffa662f1bb146b4ad2e8864aabf400188ed6d7e98b45de
  passageSha256: b262e30947fbc485e5f5914fe4ba3890a84c851e53b99d6ae19f86493ee2413e
  label: 'Database description files: customers-salesrepemployeenumber'
- '@id': references/database-description#customers-creditlimit
  '@type': Passage
  locator: database_description/customers.csv#row=14
  text: 'column: creditLimit

    expanded name: credit limit

    description: credit limit

    data format: real'
  textKind: csv-row-fields
  sourceVersion: dead660bdfd752baa4ffa662f1bb146b4ad2e8864aabf400188ed6d7e98b45de
  passageSha256: 21d05340a2530a84132e1898858f6125a0006cf4ad4facb4481f575b4704e676
  label: 'Database description files: customers-creditlimit'
- '@id': references/database-description#employees-employeenumber
  '@type': Passage
  locator: database_description/employees.csv#row=2
  text: 'column: employeeNumber

    expanded name: Employee Number

    description: unique string ID of the employees

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 036d83bc94171d5fc97067e794de548abff238bc354e7b993d985de19ca6c749
  passageSha256: 6b52fb60523f418abaab2fe2685c60b816efa9914e94a78c9921c8f65f337580
  label: 'Database description files: employees-employeenumber'
- '@id': references/database-description#employees-lastname
  '@type': Passage
  locator: database_description/employees.csv#row=3
  text: 'column: lastName

    expanded name: last name

    description: last name of employees

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 036d83bc94171d5fc97067e794de548abff238bc354e7b993d985de19ca6c749
  passageSha256: aca6cd37701705370e1ad57dace7134fda91d4ff4cdbe8e0bc241a06da5d3a53
  label: 'Database description files: employees-lastname'
- '@id': references/database-description#employees-firstname
  '@type': Passage
  locator: database_description/employees.csv#row=4
  text: 'column: firstName

    expanded name: first name

    description: first name of employees

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 036d83bc94171d5fc97067e794de548abff238bc354e7b993d985de19ca6c749
  passageSha256: 9c19f6bbd5c0349781609780e841918eea23bae111efea17d02343c7edb12e96
  label: 'Database description files: employees-firstname'
- '@id': references/database-description#employees-extension
  '@type': Passage
  locator: database_description/employees.csv#row=5
  text: 'column: extension

    description: extension number

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 036d83bc94171d5fc97067e794de548abff238bc354e7b993d985de19ca6c749
  passageSha256: 457e5761cac595ae59fe5727e3c3e4ea2cde39126f7a01634ef6fe59a56c112d
  label: 'Database description files: employees-extension'
- '@id': references/database-description#employees-email
  '@type': Passage
  locator: database_description/employees.csv#row=6
  text: 'column: email

    description: email

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 036d83bc94171d5fc97067e794de548abff238bc354e7b993d985de19ca6c749
  passageSha256: 601d36b8c7b0c5a7528c015cfc4a13df61f0e7c69313313c235c24347027cf1c
  label: 'Database description files: employees-email'
- '@id': references/database-description#employees-officecode
  '@type': Passage
  locator: database_description/employees.csv#row=7
  text: 'column: officeCode

    expanded name: office code

    description: office code of the employees

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 036d83bc94171d5fc97067e794de548abff238bc354e7b993d985de19ca6c749
  passageSha256: 35cb34582576ff51f2b140490ce8c3c9c48fbbc69cc4d811c36bd3375a04e93c
  label: 'Database description files: employees-officecode'
- '@id': references/database-description#employees-reportsto
  '@type': Passage
  locator: database_description/employees.csv#row=8
  text: "column: reportsTo\nexpanded name: reports to\ndescription: represents for organization structure such as who reports to whom\ndata format: integer\nvalue description: commonsense evidence: \n\"reportsTO\" is the leader of the \"employeeNumber\""
  textKind: csv-row-fields
  sourceVersion: 036d83bc94171d5fc97067e794de548abff238bc354e7b993d985de19ca6c749
  passageSha256: 87d6aced15a4d37d52745f7336c80a7a94159141db73b05daed57837b537447e
  label: 'Database description files: employees-reportsto'
- '@id': references/database-description#employees-jobtitle
  '@type': Passage
  locator: database_description/employees.csv#row=9
  text: 'column: jobTitle

    expanded name: job title

    description: job title

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 036d83bc94171d5fc97067e794de548abff238bc354e7b993d985de19ca6c749
  passageSha256: ccf14e674dcd061c89540fbcccde18a9a7bdeb20c232eab2284fdfcaf99346bc
  label: 'Database description files: employees-jobtitle'
- '@id': references/database-description#offices-officecode
  '@type': Passage
  locator: database_description/offices.csv#row=2
  text: 'column: officeCode

    expanded name: office code

    description: unique ID of the office

    data format: text

    value description: unique ID of the office'
  textKind: csv-row-fields
  sourceVersion: 9765153642db95204f19cad3aabca3287e14b93a9b5ec4e493ec877d1c02cbb7
  passageSha256: ea9a7b4d78fe4636756fad268eb1187d7cf4d113a9dcca413cb8bc9989632e7e
  label: 'Database description files: offices-officecode'
- '@id': references/database-description#offices-city
  '@type': Passage
  locator: database_description/offices.csv#row=3
  text: 'column: city

    expanded name: city

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 9765153642db95204f19cad3aabca3287e14b93a9b5ec4e493ec877d1c02cbb7
  passageSha256: aeae079a2646b076f44725c3f9029c36e7b4a12035223bc4d97d14b187dbed3d
  label: 'Database description files: offices-city'
- '@id': references/database-description#offices-phone
  '@type': Passage
  locator: database_description/offices.csv#row=4
  text: 'column: phone

    description: phone number

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 9765153642db95204f19cad3aabca3287e14b93a9b5ec4e493ec877d1c02cbb7
  passageSha256: 4b1d78d73b627b9ab8ac67d8b87ffa6b0a0940d7923ca6769650ce378de8661b
  label: 'Database description files: offices-phone'
- '@id': references/database-description#offices-addressline1
  '@type': Passage
  locator: database_description/offices.csv#row=5
  text: 'column: addressLine1

    description: addressLine1

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 9765153642db95204f19cad3aabca3287e14b93a9b5ec4e493ec877d1c02cbb7
  passageSha256: 697c7b8b55359a113ff33143cb28c030607a9db66174bc724d6fe673b00b01ea
  label: 'Database description files: offices-addressline1'
- '@id': references/database-description#offices-addressline2
  '@type': Passage
  locator: database_description/offices.csv#row=6
  text: "column: addressLine2\ndescription: addressLine2\ndata format: text\nvalue description: commonsense evidence: \naddressLine1 + addressLine2 = entire address"
  textKind: csv-row-fields
  sourceVersion: 9765153642db95204f19cad3aabca3287e14b93a9b5ec4e493ec877d1c02cbb7
  passageSha256: fd2d6cd54354ca128dc2baa70ba3cd9f7205354d7113e22289a116d35326e9bd
  label: 'Database description files: offices-addressline2'
- '@id': references/database-description#offices-state
  '@type': Passage
  locator: database_description/offices.csv#row=7
  text: 'column: state

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 9765153642db95204f19cad3aabca3287e14b93a9b5ec4e493ec877d1c02cbb7
  passageSha256: b2a45c699f5868753e90e2418c33f1155add199f273a28d313d4bc771cf1c9f6
  label: 'Database description files: offices-state'
- '@id': references/database-description#offices-country
  '@type': Passage
  locator: database_description/offices.csv#row=8
  text: 'column: country

    description: country

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 9765153642db95204f19cad3aabca3287e14b93a9b5ec4e493ec877d1c02cbb7
  passageSha256: 6d4de8d0d99fc25b862bf70667364aae6a78163cccd2c98f222b0b101e8b6b87
  label: 'Database description files: offices-country'
- '@id': references/database-description#offices-postalcode
  '@type': Passage
  locator: database_description/offices.csv#row=9
  text: 'column: postalCode

    description: postalCode

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 9765153642db95204f19cad3aabca3287e14b93a9b5ec4e493ec877d1c02cbb7
  passageSha256: 2615bba9ed3018b084c281410d3868d6de89284557301614cd8abdceb59dff32
  label: 'Database description files: offices-postalcode'
- '@id': references/database-description#offices-territory
  '@type': Passage
  locator: database_description/offices.csv#row=10
  text: 'column: territory

    description: territory

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 9765153642db95204f19cad3aabca3287e14b93a9b5ec4e493ec877d1c02cbb7
  passageSha256: 4bc9e365bb2c8ee5370f4ce644f8f46ec2ae3f6cd9d57e167072c5c07e8ba271
  label: 'Database description files: offices-territory'
- '@id': references/database-description#orderdetails-ordernumber
  '@type': Passage
  locator: database_description/orderdetails.csv#row=2
  text: 'column: orderNumber

    expanded name: order number

    description: order number

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 8edde78d6d1f690239b7640b2069eb88c23ed0163767ca7a58b7c82793ab83bf
  passageSha256: a503b667f0ab16defd3627114a3658056b97e776d2f9c27bb1d557eecf29e91f
  label: 'Database description files: orderdetails-ordernumber'
- '@id': references/database-description#orderdetails-productcode
  '@type': Passage
  locator: database_description/orderdetails.csv#row=3
  text: 'column: productCode

    expanded name: product code

    description: product code

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 8edde78d6d1f690239b7640b2069eb88c23ed0163767ca7a58b7c82793ab83bf
  passageSha256: 3a65bf6ee2f4f25b960bc19f65e278b889163dbfb611d34ff999828baf8f6d93
  label: 'Database description files: orderdetails-productcode'
- '@id': references/database-description#orderdetails-quantityordered
  '@type': Passage
  locator: database_description/orderdetails.csv#row=4
  text: 'column: quantityOrdered

    expanded name: quantity ordered

    description: quantity ordered

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 8edde78d6d1f690239b7640b2069eb88c23ed0163767ca7a58b7c82793ab83bf
  passageSha256: 328b99ad61a309484e7ac76df4dc54fa27afc882db500ebd594811a8b5c7aa12
  label: 'Database description files: orderdetails-quantityordered'
- '@id': references/database-description#orderdetails-priceeach
  '@type': Passage
  locator: database_description/orderdetails.csv#row=5
  text: "column: priceEach\nexpanded name: price for each\ndescription: price for each\ndata format: real\nvalue description: commonsense evidence: \ntotal price = quantityOrdered x priceEach"
  textKind: csv-row-fields
  sourceVersion: 8edde78d6d1f690239b7640b2069eb88c23ed0163767ca7a58b7c82793ab83bf
  passageSha256: 8a5fd649707de59633bdbd173d0f5bb2391ccf1c5b09a999960ae2cf59d9bcc5
  label: 'Database description files: orderdetails-priceeach'
- '@id': references/database-description#orderdetails-orderlinenumber
  '@type': Passage
  locator: database_description/orderdetails.csv#row=6
  text: 'column: orderLineNumber

    expanded name: order Line Number

    description: order Line Number

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 8edde78d6d1f690239b7640b2069eb88c23ed0163767ca7a58b7c82793ab83bf
  passageSha256: 87ecba72b74fa9c6c6d012e4c24b810cc02b4dcb0c4ab538be1c58396ec4238f
  label: 'Database description files: orderdetails-orderlinenumber'
- '@id': references/database-description#orders-ordernumber
  '@type': Passage
  locator: database_description/orders.csv#row=2
  text: 'column: orderNumber

    expanded name: order number

    description: unique order number

    data format: integer

    value description: unique order number'
  textKind: csv-row-fields
  sourceVersion: 4e179dcb4b72ab9815ddc6d307e6ba24b150cf3387d27a162e19123488b9262f
  passageSha256: b7432546730c06b2229cb9f6505924cbfa1a68c8336b7f6dc30611fa655b37b1
  label: 'Database description files: orders-ordernumber'
- '@id': references/database-description#orders-orderdate
  '@type': Passage
  locator: database_description/orders.csv#row=3
  text: 'column: orderDate

    expanded name: order date

    description: order date

    data format: date'
  textKind: csv-row-fields
  sourceVersion: 4e179dcb4b72ab9815ddc6d307e6ba24b150cf3387d27a162e19123488b9262f
  passageSha256: 6b7f5b487f8d4469d91b7654f330e8bb5e8576c90e6bd88ba53b744bc5faf0df
  label: 'Database description files: orders-orderdate'
- '@id': references/database-description#orders-requireddate
  '@type': Passage
  locator: database_description/orders.csv#row=4
  text: 'column: requiredDate

    expanded name: required Date

    description: required Date

    data format: date'
  textKind: csv-row-fields
  sourceVersion: 4e179dcb4b72ab9815ddc6d307e6ba24b150cf3387d27a162e19123488b9262f
  passageSha256: 412dba4550485e6a34e35094a0378ae4099485095985f3a8fa18000704587049
  label: 'Database description files: orders-requireddate'
- '@id': references/database-description#orders-shippeddate
  '@type': Passage
  locator: database_description/orders.csv#row=5
  text: 'column: shippedDate

    expanded name: shipped date

    description: shipped Date

    data format: date'
  textKind: csv-row-fields
  sourceVersion: 4e179dcb4b72ab9815ddc6d307e6ba24b150cf3387d27a162e19123488b9262f
  passageSha256: 384f6a3602f7d50813b503dfbc202a226c453309d7f2cbe3f78d68fa9f79d120
  label: 'Database description files: orders-shippeddate'
- '@id': references/database-description#orders-status
  '@type': Passage
  locator: database_description/orders.csv#row=6
  text: 'column: status

    description: status

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 4e179dcb4b72ab9815ddc6d307e6ba24b150cf3387d27a162e19123488b9262f
  passageSha256: a1b0a0d82977bd241a4643dc0cbe9fb3660d11e9f209149a0da26b5bea9d6186
  label: 'Database description files: orders-status'
- '@id': references/database-description#orders-comments
  '@type': Passage
  locator: database_description/orders.csv#row=7
  text: 'column: comments

    description: comments

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 4e179dcb4b72ab9815ddc6d307e6ba24b150cf3387d27a162e19123488b9262f
  passageSha256: 0183d3f5a950e97a5f8c917db9270828462c5e94207d2b6bce2cf8f486874a4c
  label: 'Database description files: orders-comments'
- '@id': references/database-description#orders-customernumber
  '@type': Passage
  locator: database_description/orders.csv#row=8
  text: 'column: customerNumber

    expanded name: customer number

    description: customer number

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 4e179dcb4b72ab9815ddc6d307e6ba24b150cf3387d27a162e19123488b9262f
  passageSha256: 6c78bdd39ecb04de513d4940d48fedd3385b5e6ed7327ed630a1ea72ce0c6ffa
  label: 'Database description files: orders-customernumber'
- '@id': references/database-description#payments-customernumber
  '@type': Passage
  locator: database_description/payments.csv#row=2
  text: 'column: customerNumber

    expanded name: customer number

    description: customer number

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 1c995caba3f21862e9bf5244b244ea67210b1041d0f5bee5a9b70fc688496f76
  passageSha256: 6c78bdd39ecb04de513d4940d48fedd3385b5e6ed7327ed630a1ea72ce0c6ffa
  label: 'Database description files: payments-customernumber'
- '@id': references/database-description#payments-checknumber
  '@type': Passage
  locator: database_description/payments.csv#row=3
  text: 'column: checkNumber

    expanded name: check Number

    description: check Number

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 1c995caba3f21862e9bf5244b244ea67210b1041d0f5bee5a9b70fc688496f76
  passageSha256: ee2ce7651ae7ff85d41d1ff91e81d7e91d3534ce4c653703431c84fdc0387f19
  label: 'Database description files: payments-checknumber'
- '@id': references/database-description#payments-paymentdate
  '@type': Passage
  locator: database_description/payments.csv#row=4
  text: 'column: paymentDate

    expanded name: payment Date

    description: payment Date

    data format: date'
  textKind: csv-row-fields
  sourceVersion: 1c995caba3f21862e9bf5244b244ea67210b1041d0f5bee5a9b70fc688496f76
  passageSha256: d396015a8b8d3720e6b0895f4afcdc32a6116dea7d47f12419b85bfdc9dcc51a
  label: 'Database description files: payments-paymentdate'
- '@id': references/database-description#payments-amount
  '@type': Passage
  locator: database_description/payments.csv#row=5
  text: 'column: amount

    description: amount

    data format: real'
  textKind: csv-row-fields
  sourceVersion: 1c995caba3f21862e9bf5244b244ea67210b1041d0f5bee5a9b70fc688496f76
  passageSha256: a5c6da37c9206192fbe97ab2102984cd07ac338c287b836b0e1487cd13a2f4b9
  label: 'Database description files: payments-amount'
- '@id': references/database-description#productlines-productline
  '@type': Passage
  locator: database_description/productlines.csv#row=2
  text: 'column: productLine

    expanded name: product line

    description: unique product line name

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 42d16ae2ac13e74b361d5c48f44acdaad7bdd8928a8fa1daabf1fd26f58fe713
  passageSha256: 29460a717ef44606d0f6ffddef7545597090444ad3268ec81eab1671a0d4769f
  label: 'Database description files: productlines-productline'
- '@id': references/database-description#productlines-textdescription
  '@type': Passage
  locator: database_description/productlines.csv#row=3
  text: 'column: textDescription

    expanded name: text description

    description: text description

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 42d16ae2ac13e74b361d5c48f44acdaad7bdd8928a8fa1daabf1fd26f58fe713
  passageSha256: 9b76c53bd0eab24350a09083cdf5679846994e96d1a91bafc53fd6de27bcf6d0
  label: 'Database description files: productlines-textdescription'
- '@id': references/database-description#productlines-htmldescription
  '@type': Passage
  locator: database_description/productlines.csv#row=4
  text: 'column: htmlDescription

    expanded name: html description

    description: html description

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 42d16ae2ac13e74b361d5c48f44acdaad7bdd8928a8fa1daabf1fd26f58fe713
  passageSha256: 3c3a70ecf08e19beb96f8c41881820cdaa5af21c7653439d869c57254242660f
  label: 'Database description files: productlines-htmldescription'
- '@id': references/database-description#productlines-image
  '@type': Passage
  locator: database_description/productlines.csv#row=5
  text: 'column: image

    description: image

    data format: blob'
  textKind: csv-row-fields
  sourceVersion: 42d16ae2ac13e74b361d5c48f44acdaad7bdd8928a8fa1daabf1fd26f58fe713
  passageSha256: f6dbcdfb84e945e9d18211f56be48181fb60d8c9d000ff10a88e49bd29f48edc
  label: 'Database description files: productlines-image'
- '@id': references/database-description#products-productcode
  '@type': Passage
  locator: database_description/products.csv#row=2
  text: 'column: productCode

    expanded name: product code

    description: unique product code

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 74f2094d2ab000271296873bcdf919f3cdbe070e21bb8e348987de8e2462afc5
  passageSha256: afebeca3298738e199e1570248980daadbfc11ca5775626843e5e6f5b068c3dc
  label: 'Database description files: products-productcode'
- '@id': references/database-description#products-productname
  '@type': Passage
  locator: database_description/products.csv#row=3
  text: 'column: productName

    expanded name: product name

    description: product name

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 74f2094d2ab000271296873bcdf919f3cdbe070e21bb8e348987de8e2462afc5
  passageSha256: 38958e1d25d358b36b263c75aab21415dd4d81cf8911031f050382a8fce44137
  label: 'Database description files: products-productname'
- '@id': references/database-description#products-productline
  '@type': Passage
  locator: database_description/products.csv#row=4
  text: 'column: productLine

    expanded name: product line

    description: product line name

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 74f2094d2ab000271296873bcdf919f3cdbe070e21bb8e348987de8e2462afc5
  passageSha256: 80a6fd4126f1a7f080d3e397047d0421d644832a47f05f0ab9c84c3cfc75e889
  label: 'Database description files: products-productline'
- '@id': references/database-description#products-productscale
  '@type': Passage
  locator: database_description/products.csv#row=5
  text: 'column: productScale

    expanded name: product scale

    description: product scale

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 74f2094d2ab000271296873bcdf919f3cdbe070e21bb8e348987de8e2462afc5
  passageSha256: 667a2d30e6fea7b764ebf330c64a16753cf5e87dadcf92bd91679e5b8f411da4
  label: 'Database description files: products-productscale'
- '@id': references/database-description#products-productvendor
  '@type': Passage
  locator: database_description/products.csv#row=6
  text: 'column: productVendor

    expanded name: product vendor

    description: product vendor

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 74f2094d2ab000271296873bcdf919f3cdbe070e21bb8e348987de8e2462afc5
  passageSha256: e33c1a420f0875d103f21bb3a74deb041e91bef4619a3b6668499cea1d233fba
  label: 'Database description files: products-productvendor'
- '@id': references/database-description#products-productdescription
  '@type': Passage
  locator: database_description/products.csv#row=7
  text: 'column: productDescription

    expanded name: product description

    description: product description

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 74f2094d2ab000271296873bcdf919f3cdbe070e21bb8e348987de8e2462afc5
  passageSha256: ac38730e595a0928efe5e9ba83fcb44db82c78dcbcc14f259882403ceed81bb5
  label: 'Database description files: products-productdescription'
- '@id': references/database-description#products-quantityinstock
  '@type': Passage
  locator: database_description/products.csv#row=8
  text: 'column: quantityInStock

    expanded name: quantity in stock

    description: quantity in stock

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 74f2094d2ab000271296873bcdf919f3cdbe070e21bb8e348987de8e2462afc5
  passageSha256: 1d9b8427cfa97d2a253e33d8d79e429b13842452666d9d4100f64cf0162f9f39
  label: 'Database description files: products-quantityinstock'
- '@id': references/database-description#products-buyprice
  '@type': Passage
  locator: database_description/products.csv#row=9
  text: 'column: buyPrice

    expanded name: buy price

    description: buy price from vendors

    data format: real'
  textKind: csv-row-fields
  sourceVersion: 74f2094d2ab000271296873bcdf919f3cdbe070e21bb8e348987de8e2462afc5
  passageSha256: 8d2299e95687d9f3c6d4a9fa59c9315155895458f39574f98db598c3efc4991d
  label: 'Database description files: products-buyprice'
- '@id': references/database-description#products-msrp
  '@type': Passage
  locator: database_description/products.csv#row=10
  text: "column: MSRP\nexpanded name: Manufacturer Suggested Retail Price\ndescription: Manufacturer Suggested Retail Price\ndata format: real\nvalue description: commonsense evidence: \nexpected profits: msrp - buyPrice"
  textKind: csv-row-fields
  sourceVersion: 74f2094d2ab000271296873bcdf919f3cdbe070e21bb8e348987de8e2462afc5
  passageSha256: 47f20004affae002af1f3016dcfc3d3bcfd8b4c4e1bc8ebb3d1feeb9062de6cd
  label: 'Database description files: products-msrp'
---

# Database description files

## customers-customernumber

Locator: `database_description/customers.csv#row=2`

```text
column: customerNumber
expanded name: customer number
description: unique id number of customer
data format: integer
```

## customers-customername

Locator: `database_description/customers.csv#row=3`

```text
column: customerName
expanded name: customer name
description: the name when the customer registered
data format: text
```

## customers-contactlastname

Locator: `database_description/customers.csv#row=4`

```text
column: contactLastName
expanded name: contact last name
description: contact last name
data format: text
```

## customers-contactfirstname

Locator: `database_description/customers.csv#row=5`

```text
column: contactFirstName
expanded name: contact first name
description: contact first name
data format: text
```

## customers-phone

Locator: `database_description/customers.csv#row=6`

```text
column: phone
description: phone
data format: text
```

## customers-addressline1

Locator: `database_description/customers.csv#row=7`

```text
column: addressLine1
description: addressLine1
data format: text
```

## customers-addressline2

Locator: `database_description/customers.csv#row=8`

```text
column: addressLine2
description: addressLine2
data format: text
value description: commonsense evidence: 
addressLine1 + addressLine2 = entire address
```

## customers-city

Locator: `database_description/customers.csv#row=9`

```text
column: city
description: city
data format: text
```

## customers-state

Locator: `database_description/customers.csv#row=10`

```text
column: state
description: state
data format: text
```

## customers-postalcode

Locator: `database_description/customers.csv#row=11`

```text
column: postalCode
description: postalCode
data format: text
```

## customers-country

Locator: `database_description/customers.csv#row=12`

```text
column: country
description: country
data format: text
```

## customers-salesrepemployeenumber

Locator: `database_description/customers.csv#row=13`

```text
column: salesRepEmployeeNumber
expanded name: sales representative employee number
description: sales representative employee number
data format: integer
```

## customers-creditlimit

Locator: `database_description/customers.csv#row=14`

```text
column: creditLimit
expanded name: credit limit
description: credit limit
data format: real
```

## employees-employeenumber

Locator: `database_description/employees.csv#row=2`

```text
column: employeeNumber
expanded name: Employee Number
description: unique string ID of the employees
data format: integer
```

## employees-lastname

Locator: `database_description/employees.csv#row=3`

```text
column: lastName
expanded name: last name
description: last name of employees
data format: text
```

## employees-firstname

Locator: `database_description/employees.csv#row=4`

```text
column: firstName
expanded name: first name
description: first name of employees
data format: text
```

## employees-extension

Locator: `database_description/employees.csv#row=5`

```text
column: extension
description: extension number
data format: text
```

## employees-email

Locator: `database_description/employees.csv#row=6`

```text
column: email
description: email
data format: text
```

## employees-officecode

Locator: `database_description/employees.csv#row=7`

```text
column: officeCode
expanded name: office code
description: office code of the employees
data format: text
```

## employees-reportsto

Locator: `database_description/employees.csv#row=8`

```text
column: reportsTo
expanded name: reports to
description: represents for organization structure such as who reports to whom
data format: integer
value description: commonsense evidence: 
"reportsTO" is the leader of the "employeeNumber"
```

## employees-jobtitle

Locator: `database_description/employees.csv#row=9`

```text
column: jobTitle
expanded name: job title
description: job title
data format: text
```

## offices-officecode

Locator: `database_description/offices.csv#row=2`

```text
column: officeCode
expanded name: office code
description: unique ID of the office
data format: text
value description: unique ID of the office
```

## offices-city

Locator: `database_description/offices.csv#row=3`

```text
column: city
expanded name: city
data format: text
```

## offices-phone

Locator: `database_description/offices.csv#row=4`

```text
column: phone
description: phone number
data format: text
```

## offices-addressline1

Locator: `database_description/offices.csv#row=5`

```text
column: addressLine1
description: addressLine1
data format: text
```

## offices-addressline2

Locator: `database_description/offices.csv#row=6`

```text
column: addressLine2
description: addressLine2
data format: text
value description: commonsense evidence: 
addressLine1 + addressLine2 = entire address
```

## offices-state

Locator: `database_description/offices.csv#row=7`

```text
column: state
data format: text
```

## offices-country

Locator: `database_description/offices.csv#row=8`

```text
column: country
description: country
data format: text
```

## offices-postalcode

Locator: `database_description/offices.csv#row=9`

```text
column: postalCode
description: postalCode
data format: text
```

## offices-territory

Locator: `database_description/offices.csv#row=10`

```text
column: territory
description: territory
data format: text
```

## orderdetails-ordernumber

Locator: `database_description/orderdetails.csv#row=2`

```text
column: orderNumber
expanded name: order number
description: order number
data format: integer
```

## orderdetails-productcode

Locator: `database_description/orderdetails.csv#row=3`

```text
column: productCode
expanded name: product code
description: product code
data format: text
```

## orderdetails-quantityordered

Locator: `database_description/orderdetails.csv#row=4`

```text
column: quantityOrdered
expanded name: quantity ordered
description: quantity ordered
data format: integer
```

## orderdetails-priceeach

Locator: `database_description/orderdetails.csv#row=5`

```text
column: priceEach
expanded name: price for each
description: price for each
data format: real
value description: commonsense evidence: 
total price = quantityOrdered x priceEach
```

## orderdetails-orderlinenumber

Locator: `database_description/orderdetails.csv#row=6`

```text
column: orderLineNumber
expanded name: order Line Number
description: order Line Number
data format: integer
```

## orders-ordernumber

Locator: `database_description/orders.csv#row=2`

```text
column: orderNumber
expanded name: order number
description: unique order number
data format: integer
value description: unique order number
```

## orders-orderdate

Locator: `database_description/orders.csv#row=3`

```text
column: orderDate
expanded name: order date
description: order date
data format: date
```

## orders-requireddate

Locator: `database_description/orders.csv#row=4`

```text
column: requiredDate
expanded name: required Date
description: required Date
data format: date
```

## orders-shippeddate

Locator: `database_description/orders.csv#row=5`

```text
column: shippedDate
expanded name: shipped date
description: shipped Date
data format: date
```

## orders-status

Locator: `database_description/orders.csv#row=6`

```text
column: status
description: status
data format: text
```

## orders-comments

Locator: `database_description/orders.csv#row=7`

```text
column: comments
description: comments
data format: text
```

## orders-customernumber

Locator: `database_description/orders.csv#row=8`

```text
column: customerNumber
expanded name: customer number
description: customer number
data format: integer
```

## payments-customernumber

Locator: `database_description/payments.csv#row=2`

```text
column: customerNumber
expanded name: customer number
description: customer number
data format: integer
```

## payments-checknumber

Locator: `database_description/payments.csv#row=3`

```text
column: checkNumber
expanded name: check Number
description: check Number
data format: text
```

## payments-paymentdate

Locator: `database_description/payments.csv#row=4`

```text
column: paymentDate
expanded name: payment Date
description: payment Date
data format: date
```

## payments-amount

Locator: `database_description/payments.csv#row=5`

```text
column: amount
description: amount
data format: real
```

## productlines-productline

Locator: `database_description/productlines.csv#row=2`

```text
column: productLine
expanded name: product line
description: unique product line name
data format: text
```

## productlines-textdescription

Locator: `database_description/productlines.csv#row=3`

```text
column: textDescription
expanded name: text description
description: text description
data format: text
```

## productlines-htmldescription

Locator: `database_description/productlines.csv#row=4`

```text
column: htmlDescription
expanded name: html description
description: html description
data format: text
```

## productlines-image

Locator: `database_description/productlines.csv#row=5`

```text
column: image
description: image
data format: blob
```

## products-productcode

Locator: `database_description/products.csv#row=2`

```text
column: productCode
expanded name: product code
description: unique product code
data format: text
```

## products-productname

Locator: `database_description/products.csv#row=3`

```text
column: productName
expanded name: product name
description: product name
data format: text
```

## products-productline

Locator: `database_description/products.csv#row=4`

```text
column: productLine
expanded name: product line
description: product line name
data format: text
```

## products-productscale

Locator: `database_description/products.csv#row=5`

```text
column: productScale
expanded name: product scale
description: product scale
data format: text
```

## products-productvendor

Locator: `database_description/products.csv#row=6`

```text
column: productVendor
expanded name: product vendor
description: product vendor
data format: text
```

## products-productdescription

Locator: `database_description/products.csv#row=7`

```text
column: productDescription
expanded name: product description
description: product description
data format: text
```

## products-quantityinstock

Locator: `database_description/products.csv#row=8`

```text
column: quantityInStock
expanded name: quantity in stock
description: quantity in stock
data format: integer
```

## products-buyprice

Locator: `database_description/products.csv#row=9`

```text
column: buyPrice
expanded name: buy price
description: buy price from vendors
data format: real
```

## products-msrp

Locator: `database_description/products.csv#row=10`

```text
column: MSRP
expanded name: Manufacturer Suggested Retail Price
description: Manufacturer Suggested Retail Price
data format: real
value description: commonsense evidence: 
expected profits: msrp - buyPrice
```
