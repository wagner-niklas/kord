---
type: table
title: productlines
description: PostgreSQL table productlines with 4 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/car-retails/
'@id': tables/productlines
'@type': Table
isPartOf: ./
page: tables/productlines.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://car-retails/productlines
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/productlines#col-productline
    '@type': Column
    name: productline
    belongsToTable: tables/productlines
    sqlType: text
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: productlines.productline
    evidence: [references/database-schema#productlines]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7
      nullCount: 0
      distinctCount: 7
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Classic Cars
      maxValue: Vintage Cars
      frequentValue:
      - {'@type': ValueCount, storedValue: Classic Cars, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Motorcycles, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Planes, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Ships, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Trains, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Trucks and Buses, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Vintage Cars, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/productlines#col-productline-description
      '@type': Claim
      statement: unique product line name
      about: tables/productlines#col-productline
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#productlines-productline]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/productlines#col-textdescription
    '@type': Column
    name: textdescription
    belongsToTable: tables/productlines
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: productlines.textdescription
    evidence: [references/database-schema#productlines]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7
      nullCount: 0
      distinctCount: 7
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 'Attention car enthusiasts: Make your wildest car ownership dreams come true. Whether you are looking for classic muscle cars, dream sports cars or movie-inspired miniatures, you will find great choices in this category. These replicas feature superb atten'
      maxValue: Unique, diecast airplane and helicopter replicas suitable for collections, as well as home, office or classroom decorations. Models contain stunning details such as official logos and insignias, rotating jet engines and propellers, retractable wheels, and
    claim:
    - '@id': tables/productlines#col-textdescription-description
      '@type': Claim
      statement: A textual description of the product line, providing details about the types of models in that category.
      about: tables/productlines#col-textdescription
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#productlines, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/productlines#col-htmldescription
    '@type': Column
    name: htmldescription
    belongsToTable: tables/productlines
    sqlType: text
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: productlines.htmldescription
    evidence: [references/database-schema#productlines]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7
      nullCount: 7
      distinctCount: 0
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
    claim:
    - '@id': tables/productlines#col-htmldescription-description
      '@type': Claim
      statement: An HTML-formatted version of the product line description, which is currently unused as all values are null.
      about: tables/productlines#col-htmldescription
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#productlines, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/productlines#col-image
    '@type': Column
    name: image
    belongsToTable: tables/productlines
    sqlType: bytea
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:base64Binary
    label: productlines.image
    evidence: [references/database-schema#productlines]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7
      nullCount: 7
      distinctCount: 0
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
    claim:
    - '@id': tables/productlines#col-image-description
      '@type': Claim
      statement: A binary image associated with the product line, which is currently unused as all values are null.
      about: tables/productlines#col-image
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#productlines, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [productline]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 7
claim:
- '@id': tables/productlines#row-meaning
  '@type': Claim
  statement: A single row represents one product line category, identified by its unique product line name.
  about: tables/productlines
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#productlines, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/productlines#table-description
  '@type': Claim
  statement: The table lists product line categories for the car retail database, each with a unique name and a text description. It appears to contain seven distinct product lines, such as Classic Cars, Motorcycles, Planes, Ships, and Trains. The htmlDescription and image columns are present in the schema but are entirely null in the current data.
  about: tables/productlines
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#productlines, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `productlines`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one product line category, identified by its unique product line name.
- **table description** (candidate, hypothesized, model-proposal): The table lists product line categories for the car retail database, each with a unique name and a text description. It appears to contain seven distinct product lines, such as Classic Cars, Motorcycles, Planes, Ships, and Trains. The htmlDescription and image columns are present in the schema but are entirely null in the current data.

Each row is one [product line](../concepts/product-line.md) (candidate): A product line category, identified by its unique product line name.

Rows: 7.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `productline` | text | PK | 0 | 7 | Classic Cars | Vintage Cars | all 7 values: `Classic Cars` (1), `Motorcycles` (1), `Planes` (1), `Ships` (1), `Trains` (1), `Trucks and Buses` (1), `Vintage Cars` (1) | unique product line name (accepted, documented, verbatim) |
| `textdescription` | text |  | 0 | 7 | Attention car enthusiasts: Make your wil… | Unique, diecast airplane and helicopter… |  | A textual description of the product line, providing details about the types of models in that category. (candidate, hypothesized, model-proposal) |
| `htmldescription` | text |  | 7 | 0 |  |  |  | An HTML-formatted version of the product line description, which is currently unused as all values are null. (candidate, hypothesized, model-proposal) |
| `image` | bytea |  | 7 | 0 |  |  |  | A binary image associated with the product line, which is currently unused as all values are null. (candidate, hypothesized, model-proposal) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [products.productline → productlines.productline](../mappings/products-productline-to-productlines.md) (accepted, declared): *product line* (inverse *products*), the `productlines` row is the product line to which the product belongs ([product line](../concepts/product-line.md))
