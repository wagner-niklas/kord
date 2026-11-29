---
type: table
title: product
description: MySQL table product with 5 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-mysql/superstore/
'@id': tables/product
'@type': Table
isPartOf: ./
page: tables/product.md
generated: {'@id': activities/build-bird-train-subset-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: mysql://superstore/product
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/product#col-product-id
    '@type': Column
    name: Product ID
    belongsToTable: tables/product
    sqlType: varchar(256)
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: product.Product ID
    evidence: [references/database-schema#product]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5298
      nullCount: 0
      distinctCount: 1862
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: FUR-BO-10000112
      maxValue: TEC-PH-10004977
    claim:
    - '@id': tables/product#col-product-id-description
      '@type': Claim
      statement: the id of products
      about: tables/product#col-product-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#product-product-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/product#col-product-name
    '@type': Column
    name: Product Name
    belongsToTable: tables/product
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: product.Product Name
    evidence: [references/database-schema#product]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5298
      nullCount: 0
      distinctCount: 1844
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: '"While you Were Out" Message Book, One Form per Page'
      maxValue: netTALK DUO VoIP Telephone Service
      frequentValue:
      - {'@type': ValueCount, storedValue: Staples, valueRowCount: 31}
      - {'@type': ValueCount, storedValue: Staple envelope, valueRowCount: 28}
      - {'@type': ValueCount, storedValue: Easy-staple paper, valueRowCount: 23}
      frequentValuesComplete: false
    claim:
    - '@id': tables/product#col-product-name-description
      '@type': Claim
      statement: the name of products
      about: tables/product#col-product-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#product-product-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/product#col-category
    '@type': Column
    name: Category
    belongsToTable: tables/product
    sqlType: text
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: product.Category
    evidence: [references/database-schema#product]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5298
      nullCount: 0
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: Furniture
      maxValue: Technology
      frequentValue:
      - {'@type': ValueCount, storedValue: Office Supplies, valueRowCount: 3156}
      - {'@type': ValueCount, storedValue: Furniture, valueRowCount: 1099}
      - {'@type': ValueCount, storedValue: Technology, valueRowCount: 1043}
      frequentValuesComplete: true
    claim:
    - '@id': tables/product#col-category-description
      '@type': Claim
      statement: the categories of products
      about: tables/product#col-category
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#product-category]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/product#col-sub-category
    '@type': Column
    name: Sub-Category
    belongsToTable: tables/product
    sqlType: text
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: product.Sub-Category
    evidence: [references/database-schema#product]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5298
      nullCount: 0
      distinctCount: 17
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: Accessories
      maxValue: Tables
      frequentValue:
      - {'@type': ValueCount, storedValue: Paper, valueRowCount: 769}
      - {'@type': ValueCount, storedValue: Binders, valueRowCount: 683}
      - {'@type': ValueCount, storedValue: Furnishings, valueRowCount: 523}
      - {'@type': ValueCount, storedValue: Phones, valueRowCount: 505}
      - {'@type': ValueCount, storedValue: Art, valueRowCount: 458}
      - {'@type': ValueCount, storedValue: Accessories, valueRowCount: 408}
      - {'@type': ValueCount, storedValue: Storage, valueRowCount: 405}
      - {'@type': ValueCount, storedValue: Chairs, valueRowCount: 277}
      - {'@type': ValueCount, storedValue: Appliances, valueRowCount: 262}
      - {'@type': ValueCount, storedValue: Labels, valueRowCount: 200}
      frequentValuesComplete: false
    claim:
    - '@id': tables/product#col-sub-category-description
      '@type': Claim
      statement: the sub-categories of products
      about: tables/product#col-sub-category
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#product-sub-category]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/product#col-region
    '@type': Column
    name: Region
    belongsToTable: tables/product
    sqlType: varchar(256)
    position: 5
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: product.Region
    evidence: [references/database-schema#product]
    primaryKeyPosition: 2
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5298
      nullCount: 0
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: Central
      maxValue: West
      frequentValue:
      - {'@type': ValueCount, storedValue: West, valueRowCount: 1509}
      - {'@type': ValueCount, storedValue: East, valueRowCount: 1422}
      - {'@type': ValueCount, storedValue: Central, valueRowCount: 1310}
      - {'@type': ValueCount, storedValue: South, valueRowCount: 1057}
      frequentValuesComplete: true
    claim:
    - '@id': tables/product#col-region-description
      '@type': Claim
      statement: the region of products
      about: tables/product#col-region
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#product-region]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [Product ID, Region]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 5298
claim:
- '@id': tables/product#row-meaning
  '@type': Claim
  statement: A row represents a product available in a specific region, identified by the combination of Product ID and Region.
  about: tables/product
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#product, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/product#table-description
  '@type': Claim
  statement: The table lists products with their names, categories, sub-categories, and the regions where they are available. Each product can appear in multiple regions, as the primary key is the pair of Product ID and Region.
  about: tables/product
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#product, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `product`

- **row meaning** (candidate, hypothesized, model-proposal): A row represents a product available in a specific region, identified by the combination of Product ID and Region.
- **table description** (candidate, hypothesized, model-proposal): The table lists products with their names, categories, sub-categories, and the regions where they are available. Each product can appear in multiple regions, as the primary key is the pair of Product ID and Region.

Each row is one [product](../concepts/product.md) (candidate): A product available in a specific region, identified by the combination of Product ID and Region, with name, category, and sub-category. Named by `Product Name`.

Rows: 5298.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `Product ID` | varchar(256) | PK | 0 | 1862 | FUR-BO-10000112 | TEC-PH-10004977 |  | the id of products (accepted, documented, verbatim) |
| `Product Name` | text |  | 0 | 1844 | "While you Were Out" Message Book, One F… | netTALK DUO VoIP Telephone Service | 3 most frequent of 1844 values, 1% of the non-NULL rows: `Staples` (31), `Staple envelope` (28), `Easy-staple paper` (23) | the name of products (accepted, documented, verbatim) <br> names concept [product](../concepts/product.md): the name of the product (candidate) |
| `Category` | text |  | 0 | 3 | Furniture | Technology | all 3 values: `Office Supplies` (3156), `Furniture` (1099), `Technology` (1043) | the categories of products (accepted, documented, verbatim) <br> documented codes: `Furniture`; `Office Supplies`; `Technology` ([codes with quotes](../values/product-col-category.md)) |
| `Sub-Category` | text |  | 0 | 17 | Accessories | Tables | 10 most frequent of 17 values, 84% of the non-NULL rows: `Paper` (769), `Binders` (683), `Furnishings` (523), `Phones` (505), `Art` (458), `Accessories` (408), `Storage` (405), `Chairs` (277), `Appliances` (262), `Labels` (200) | the sub-categories of products (accepted, documented, verbatim) <br> documented codes: `Bookcases`; `Chairs`; `Furnishings`; `Tables`; `Appliances`; `Art`; `Binders`; `Envelopes`; `Fasteners`; `Labels`; `Paper`; `Storage`; … 5 more ([all 17 codes](../values/product-col-sub-category.md)) |
| `Region` | varchar(256) | PK | 0 | 4 | Central | West | all 4 values: `West` (1509), `East` (1422), `Central` (1310), `South` (1057) | the region of products (accepted, documented, verbatim) <br> documented codes: `Central`; `East`; `West`; `South` ([codes with quotes](../values/product-col-region.md)) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [central_superstore (Product ID, Region) → product (Product ID, Region)](../mappings/central-superstore-product-id-region-to-product.md) (accepted, declared)
- [east_superstore (Product ID, Region) → product (Product ID, Region)](../mappings/east-superstore-product-id-region-to-product.md) (accepted, declared)
- [south_superstore (Product ID, Region) → product (Product ID, Region)](../mappings/south-superstore-product-id-region-to-product.md) (accepted, declared)
- [west_superstore (Product ID, Region) → product (Product ID, Region)](../mappings/west-superstore-product-id-region-to-product.md) (accepted, declared)

## Values and rules

- Values: [Codes of product.Category](../values/product-col-category.md)
- Values: [Codes of product.Region](../values/product-col-region.md)
- Values: [Codes of product.Sub-Category](../values/product-col-sub-category.md)
