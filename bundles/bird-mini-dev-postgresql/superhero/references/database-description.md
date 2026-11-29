---
type: reference
title: Database description files
description: The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/superhero/
'@id': references/database-description
'@type': Reference
isPartOf: ./
page: references/database-description.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: benchmark-database-description
lifecycle: accepted
passage:
- '@id': references/database-description#alignment-id
  '@type': Passage
  locator: database_description/alignment.csv#row=2
  text: 'column: id

    description: the unique identifier of the alignment

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: ebff59e5832b2870c298d2bbc85607e0f6b93c4921ff4d3265803d02a8796dce
  passageSha256: bb9d849e67ce323099a3be22a4a51e2e86f8167286ba56a73e73425b16d3efd8
  label: 'Database description files: alignment-id'
- '@id': references/database-description#alignment-alignment
  '@type': Passage
  locator: database_description/alignment.csv#row=3
  text: "column: alignment\ndescription: the alignment of the superhero\ndata format: text\nvalue description: commonsense evidence:\nAlignment refers to a character's moral and ethical stance and can be used to describe the overall attitude or behavior of a superhero. Some common alignments for superheroes include:\nGood: These superheroes are typically kind, selfless, and dedicated to protecting others and upholding justice. Examples of good alignments include Superman, Wonder Woman, and Spider-Man.\nNeutral: These superheroes may not always prioritize the greater good, but they are not necessarily evil either. They may act in their own self-interest or make decisions based on their own moral code. Examples of neutral alignments include the Hulk and Deadpool.\n•\tBad: These superheroes are typically selfish, manipulative, and willing to harm others in pursuit of their own goals. Examples of evil alignments include Lex Luthor and the Joker."
  textKind: csv-row-fields
  sourceVersion: ebff59e5832b2870c298d2bbc85607e0f6b93c4921ff4d3265803d02a8796dce
  passageSha256: 9f1a813df966192bde829414decee71cd1aa998e3aacfe0ec3c23717a144786a
  label: 'Database description files: alignment-alignment'
- '@id': references/database-description#attribute-id
  '@type': Passage
  locator: database_description/attribute.csv#row=2
  text: 'column: id

    description: the unique identifier of the attribute

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 3c6bac9176d61e05ba059e8be6a3d5c5aa6eb743f526f07a1570f172cdbf6c72
  passageSha256: fe55d96c6288a758d5418da30d5c7ea105a36d6c3182d703c17b5a8d768f6285
  label: 'Database description files: attribute-id'
- '@id': references/database-description#attribute-attribute-name
  '@type': Passage
  locator: database_description/attribute.csv#row=3
  text: 'column: attribute_name

    expanded name: attribute name

    description: the attribute

    data format: text

    value description: commonsense evidence:

    A superhero''s attribute is a characteristic or quality that defines who they are and what they are capable of. This could be a physical trait, such as superhuman strength or the ability to fly, or a personal trait, such as extraordinary intelligence or exceptional bravery.'
  textKind: csv-row-fields
  sourceVersion: 3c6bac9176d61e05ba059e8be6a3d5c5aa6eb743f526f07a1570f172cdbf6c72
  passageSha256: 6392f9544099b4c8efd2e2dd008fc92a093bb66117f3014bc2b47acfcbea3808
  label: 'Database description files: attribute-attribute-name'
- '@id': references/database-description#colour-id
  '@type': Passage
  locator: database_description/colour.csv#row=2
  text: 'column: id

    description: the unique identifier of the color

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: ba732eddb938dc077cbc3f038057f566f9f12ccb53cc131168a5da538514b9cf
  passageSha256: 37267b8c5530e02b15c408efa49b179bd6feba70459dec6cf12a1f77fd0b8819
  label: 'Database description files: colour-id'
- '@id': references/database-description#colour-colour
  '@type': Passage
  locator: database_description/colour.csv#row=3
  text: 'column: colour

    description: the color of the superhero''s skin/eye/hair/etc

    data format: text'
  textKind: csv-row-fields
  sourceVersion: ba732eddb938dc077cbc3f038057f566f9f12ccb53cc131168a5da538514b9cf
  passageSha256: c5ace3dfa67d78200cf491a6fb40d4cf44a09400979ee1986c0ff969071721b9
  label: 'Database description files: colour-colour'
- '@id': references/database-description#gender-id
  '@type': Passage
  locator: database_description/gender.csv#row=2
  text: 'column: id

    description: the unique identifier of the gender

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 7311f964c77b6319184bbfc9ce8cc0ef87a103106bb1d6967461a5c681a3fe08
  passageSha256: 1bfb1f0747f5f4cccac47af951ae9836a505a8a2156ca4699a59271a0e678745
  label: 'Database description files: gender-id'
- '@id': references/database-description#gender-gender
  '@type': Passage
  locator: database_description/gender.csv#row=3
  text: 'column: gender

    description: the gender of the superhero

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 7311f964c77b6319184bbfc9ce8cc0ef87a103106bb1d6967461a5c681a3fe08
  passageSha256: 7c2790d7ec048ceaf842160b017855188083d5f43a6265bd2e5e8d2b4da8c67f
  label: 'Database description files: gender-gender'
- '@id': references/database-description#hero-attribute-hero-id
  '@type': Passage
  locator: database_description/hero_attribute.csv#row=2
  text: 'column: hero_id

    expanded name: hero id

    description: the id of the hero

    Maps to superhero(id)'
  textKind: csv-row-fields
  sourceVersion: 65af1dfdb96e4ddaba6262f3dffe9f61ea240c31d0ea2122e974d769827f039b
  passageSha256: 4bde84e5271abd24488d0635bec593b66c7cc0ad045daac22a58341328d6b11f
  label: 'Database description files: hero-attribute-hero-id'
- '@id': references/database-description#hero-attribute-attribute-id
  '@type': Passage
  locator: database_description/hero_attribute.csv#row=3
  text: 'column: attribute_id

    expanded name: attribute id

    description: the id of the attribute

    Maps to attribute(id)'
  textKind: csv-row-fields
  sourceVersion: 65af1dfdb96e4ddaba6262f3dffe9f61ea240c31d0ea2122e974d769827f039b
  passageSha256: d0d08ee4fbb5ea0e0475c02e5dcf89a2e74e223a9cd7e493c95aa6ca246a18f7
  label: 'Database description files: hero-attribute-attribute-id'
- '@id': references/database-description#hero-attribute-attribute-value
  '@type': Passage
  locator: database_description/hero_attribute.csv#row=4
  text: 'column: attribute_value

    expanded name: attribute value

    description: the attribute value

    value description: commonsense evidence:

    If a superhero has a higher attribute value on a particular attribute, it means that they are more skilled or powerful in that area compared to other superheroes. For example, if a superhero has a higher attribute value for strength, they may be able to lift heavier objects or deliver more powerful punches than other superheroes.'
  textKind: csv-row-fields
  sourceVersion: 65af1dfdb96e4ddaba6262f3dffe9f61ea240c31d0ea2122e974d769827f039b
  passageSha256: c6d4f0c731664bc1b6faee8acdce93067dd6e411ee34e45d0b8d4125cace2118
  label: 'Database description files: hero-attribute-attribute-value'
- '@id': references/database-description#hero-power-hero-id
  '@type': Passage
  locator: database_description/hero_power.csv#row=2
  text: 'column: hero_id

    expanded name: hero id

    description: the id of the hero

    Maps to superhero(id)

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 54eb40baa6b5b726bff28c872478caa8da8500f195239f8c6c3c552797c3794f
  passageSha256: eaae8ab4eb97e12bc9536a0ba7bdcd7a0d44d9d5b2f3e741dc2338b9c950ccb8
  label: 'Database description files: hero-power-hero-id'
- '@id': references/database-description#hero-power-power-id
  '@type': Passage
  locator: database_description/hero_power.csv#row=3
  text: 'column: power_id

    expanded name: power id

    description: the id of the power

    Maps to superpower(id)

    data format: integer

    value description: commonsense evidence:

    In general, a superhero''s attributes provide the foundation for their abilities and help to define who they are, while their powers are the specific abilities that they use to fight crime and protect others.'
  textKind: csv-row-fields
  sourceVersion: 54eb40baa6b5b726bff28c872478caa8da8500f195239f8c6c3c552797c3794f
  passageSha256: ec562e7c51254a2113e3e1b265cbf57ea1e631b5edf6d852c72d4d91a54b0438
  label: 'Database description files: hero-power-power-id'
- '@id': references/database-description#publisher-id
  '@type': Passage
  locator: database_description/publisher.csv#row=2
  text: 'column: id

    description: the unique identifier of the publisher

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 232e8656107f426beb3c7a25f1833afb295dbfa2ae3981b2a200f08ed4f1f000
  passageSha256: c8c65acc0e1dc4f5ea0ecc0eae46d36720a29a46a47f3331f0999983983f6265
  label: 'Database description files: publisher-id'
- '@id': references/database-description#publisher-publisher-name
  '@type': Passage
  locator: database_description/publisher.csv#row=3
  text: 'column: publisher_name

    description: the name of the publisher

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 232e8656107f426beb3c7a25f1833afb295dbfa2ae3981b2a200f08ed4f1f000
  passageSha256: ad6f71020be3660753ce77bcd7806c3db737b28d917f0afb585c404e9b84df43
  label: 'Database description files: publisher-publisher-name'
- '@id': references/database-description#race-id
  '@type': Passage
  locator: database_description/race.csv#row=2
  text: 'column: id

    description: the unique identifier of the race

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 8eb79fe0d1fc7d5641eff43d34e0e10b89fa726360d913bbee31dd55191064c7
  passageSha256: 92ef38aed4c18e4c76d04b3bef90bd23f9267688da798449313089497f343088
  label: 'Database description files: race-id'
- '@id': references/database-description#race-race
  '@type': Passage
  locator: database_description/race.csv#row=3
  text: 'column: race

    description: the race of the superhero

    data format: text

    value description: commonsense evidence:

    In the context of superheroes, a superhero''s race would refer to the particular group of people that the superhero belongs to base on these physical characteristics'
  textKind: csv-row-fields
  sourceVersion: 8eb79fe0d1fc7d5641eff43d34e0e10b89fa726360d913bbee31dd55191064c7
  passageSha256: 7be1d7e8b58395421ad2cc689bc334cc65a05f3675eceed15019ea398ca30033
  label: 'Database description files: race-race'
- '@id': references/database-description#superhero-id
  '@type': Passage
  locator: database_description/superhero.csv#row=2
  text: 'column: id

    description: the unique identifier of the superhero

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 503f0a71acd1766923c571865277f81accbf79b2c9d8df4a18439dfe01ec6f44
  passageSha256: 11cd974df578d0191284417a92afaa59a61aac188c12503d2952a6b8735c4ab1
  label: 'Database description files: superhero-id'
- '@id': references/database-description#superhero-superhero-name
  '@type': Passage
  locator: database_description/superhero.csv#row=3
  text: 'column: superhero_name

    expanded name: superhero name

    description: the name of the superhero

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 503f0a71acd1766923c571865277f81accbf79b2c9d8df4a18439dfe01ec6f44
  passageSha256: 8012a503c8919fa046ecf30f42fe5369a141a2001eaaea2cc577ccf0039238ff
  label: 'Database description files: superhero-superhero-name'
- '@id': references/database-description#superhero-full-name
  '@type': Passage
  locator: database_description/superhero.csv#row=4
  text: 'column: full_name

    expanded name: full name

    description: the full name of the superhero

    data format: text

    value description: commonsense evidence:

    The full name of a person typically consists of their given name, also known as their first name or personal name, and their surname, also known as their last name or family name. For example, if someone''s given name is "John" and their surname is "Smith," their full name would be "John Smith."'
  textKind: csv-row-fields
  sourceVersion: 503f0a71acd1766923c571865277f81accbf79b2c9d8df4a18439dfe01ec6f44
  passageSha256: f3ac443c5392b9235c853c5314c211be8de3e8cac3d682f6f4503c3167389b47
  label: 'Database description files: superhero-full-name'
- '@id': references/database-description#superhero-gender-id
  '@type': Passage
  locator: database_description/superhero.csv#row=5
  text: 'column: gender_id

    expanded name: gender id

    description: the id of the superhero''s gender

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 503f0a71acd1766923c571865277f81accbf79b2c9d8df4a18439dfe01ec6f44
  passageSha256: 577083044419b298ffb043689866a2c693820833897176cb22a3eebac20b209e
  label: 'Database description files: superhero-gender-id'
- '@id': references/database-description#superhero-eye-colour-id
  '@type': Passage
  locator: database_description/superhero.csv#row=6
  text: 'column: eye_colour_id

    expanded name: eye colour id

    description: the id of the superhero''s eye color

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 503f0a71acd1766923c571865277f81accbf79b2c9d8df4a18439dfe01ec6f44
  passageSha256: 5d5f745654d5400c469cb525450c633f0eec86fc48425d4a58d7f86feaa89e61
  label: 'Database description files: superhero-eye-colour-id'
- '@id': references/database-description#superhero-hair-colour-id
  '@type': Passage
  locator: database_description/superhero.csv#row=7
  text: 'column: hair_colour_id

    expanded name: hair colour id

    description: the id of the superhero''s hair color

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 503f0a71acd1766923c571865277f81accbf79b2c9d8df4a18439dfe01ec6f44
  passageSha256: f6f96a7153b299c5f65fae63b1e22a09f3cf4f23d03bc09f941f39d7a8feabcf
  label: 'Database description files: superhero-hair-colour-id'
- '@id': references/database-description#superhero-skin-colour-id
  '@type': Passage
  locator: database_description/superhero.csv#row=8
  text: 'column: skin_colour_id

    expanded name: skin colour id

    description: the id of the superhero''s skin color

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 503f0a71acd1766923c571865277f81accbf79b2c9d8df4a18439dfe01ec6f44
  passageSha256: 5cd982df11f0bd569fd6ca0535e2e006f81c8fffdb9440776db14c283e9b0d3f
  label: 'Database description files: superhero-skin-colour-id'
- '@id': references/database-description#superhero-race-id
  '@type': Passage
  locator: database_description/superhero.csv#row=9
  text: 'column: race_id

    expanded name: race id

    description: the id of the superhero''s race

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 503f0a71acd1766923c571865277f81accbf79b2c9d8df4a18439dfe01ec6f44
  passageSha256: 9fe8d0c0d6fa4f0cff288a41f0f944cca7dfc017f3298569a90745da8e9629e7
  label: 'Database description files: superhero-race-id'
- '@id': references/database-description#superhero-publisher-id
  '@type': Passage
  locator: database_description/superhero.csv#row=10
  text: 'column: publisher_id

    expanded name: publisher id

    description: the id of the publisher

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 503f0a71acd1766923c571865277f81accbf79b2c9d8df4a18439dfe01ec6f44
  passageSha256: c912814edfbc9f703b01a4c90cd42b83abaa8ea7734fba1e99ee7bf2b726c094
  label: 'Database description files: superhero-publisher-id'
- '@id': references/database-description#superhero-alignment-id
  '@type': Passage
  locator: database_description/superhero.csv#row=11
  text: 'column: alignment_id

    expanded name: alignment id

    description: the id of the superhero''s alignment

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 503f0a71acd1766923c571865277f81accbf79b2c9d8df4a18439dfe01ec6f44
  passageSha256: fbe260fdfa9943ea8a4b71325d49c97a5660e25327a625dc6200f3378e36b4ba
  label: 'Database description files: superhero-alignment-id'
- '@id': references/database-description#superhero-height-cm
  '@type': Passage
  locator: database_description/superhero.csv#row=12
  text: 'column: height_cm

    expanded name: height cm

    description: the height of the superhero

    data format: integer

    value description: commonsense evidence:

    The unit of height is centimeter. If the height_cm is NULL or 0, it means the height of the superhero is missing.'
  textKind: csv-row-fields
  sourceVersion: 503f0a71acd1766923c571865277f81accbf79b2c9d8df4a18439dfe01ec6f44
  passageSha256: 7bd56bc1697598fa8b4e99105fb65c889c6d3800ea6a8fd1a0449c2ae4f3f3d2
  label: 'Database description files: superhero-height-cm'
- '@id': references/database-description#superhero-weight-kg
  '@type': Passage
  locator: database_description/superhero.csv#row=13
  text: 'column: weight_kg

    expanded name: weight kg

    description: the weight of the superhero

    data format: integer

    value description: commonsense evidence:

    The unit of weight is kilogram. If the weight_kg is NULL or 0, it means the weight of the superhero is missing.'
  textKind: csv-row-fields
  sourceVersion: 503f0a71acd1766923c571865277f81accbf79b2c9d8df4a18439dfe01ec6f44
  passageSha256: 9ad1ded8228807c680328b1d1e6f066f5f50e2720cc15b0064424e2235023956
  label: 'Database description files: superhero-weight-kg'
- '@id': references/database-description#superpower-id
  '@type': Passage
  locator: database_description/superpower.csv#row=2
  text: 'column: id

    description: the unique identifier of the superpower

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 4edef8900f158238382843e348ff9842991c83f1d384c53bef5dd8cb1e613ee2
  passageSha256: 703b8bdc102ed6b741f0785de88675de6971cdc2c53baf390cb24b8e36816f3a
  label: 'Database description files: superpower-id'
- '@id': references/database-description#superpower-power-name
  '@type': Passage
  locator: database_description/superpower.csv#row=3
  text: 'column: power_name

    expanded name: power name

    description: the superpower name

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 4edef8900f158238382843e348ff9842991c83f1d384c53bef5dd8cb1e613ee2
  passageSha256: 3dc0ba6834ed5f5d45a44f36974e07997231c491bbf2c243b76a0e2bff627df1
  label: 'Database description files: superpower-power-name'
prov:wasDerivedFrom:
  '@id': https://drive.google.com/file/d/13VLWIwpw5E3d5DUkMvzw7hvHE67a4XkG/view
  label: BIRD Mini-Dev complete package minidev_0703.zip (2025-07-03)
  sourceFileSha256: aeb211c0e39010bbdae3838bb5e8bd27dc446ed77495b1709f85ccc9bf67f2be
  resource: minidev/MINIDEV/dev_databases/superhero/database_description
snapshot: references/database-snapshot
scopeNote: Description files taken unchanged from BIRD Mini-Dev complete package minidev_0703.zip (2025-07-03) (minidev/MINIDEV/dev_databases/superhero/database_description, archive SHA-256 aeb211c0e39010bbdae3838bb5e8bd27dc446ed77495b1709f85ccc9bf67f2be) and used with BIRD Mini-Dev 2026 SQLite snapshot (Mini-Dev 1024) (snapshot SHA-256 75e94a2c3236ee3bb2c01fb97a1c4b4c1c269bcefd4eab1d04be323d2d0825b1).
---

# Database description files

## Provenance

Description files taken unchanged from BIRD Mini-Dev complete package minidev_0703.zip (2025-07-03) (minidev/MINIDEV/dev_databases/superhero/database_description, archive SHA-256 aeb211c0e39010bbdae3838bb5e8bd27dc446ed77495b1709f85ccc9bf67f2be) and used with BIRD Mini-Dev 2026 SQLite snapshot (Mini-Dev 1024) (snapshot SHA-256 75e94a2c3236ee3bb2c01fb97a1c4b4c1c269bcefd4eab1d04be323d2d0825b1). Source: <https://drive.google.com/file/d/13VLWIwpw5E3d5DUkMvzw7hvHE67a4XkG/view>.

| File | SHA-256 |
|---|---|
| `alignment.csv` | `ebff59e5832b2870c298d2bbc85607e0f6b93c4921ff4d3265803d02a8796dce` |
| `attribute.csv` | `3c6bac9176d61e05ba059e8be6a3d5c5aa6eb743f526f07a1570f172cdbf6c72` |
| `colour.csv` | `ba732eddb938dc077cbc3f038057f566f9f12ccb53cc131168a5da538514b9cf` |
| `gender.csv` | `7311f964c77b6319184bbfc9ce8cc0ef87a103106bb1d6967461a5c681a3fe08` |
| `hero_attribute.csv` | `65af1dfdb96e4ddaba6262f3dffe9f61ea240c31d0ea2122e974d769827f039b` |
| `hero_power.csv` | `54eb40baa6b5b726bff28c872478caa8da8500f195239f8c6c3c552797c3794f` |
| `publisher.csv` | `232e8656107f426beb3c7a25f1833afb295dbfa2ae3981b2a200f08ed4f1f000` |
| `race.csv` | `8eb79fe0d1fc7d5641eff43d34e0e10b89fa726360d913bbee31dd55191064c7` |
| `superhero.csv` | `503f0a71acd1766923c571865277f81accbf79b2c9d8df4a18439dfe01ec6f44` |
| `superpower.csv` | `4edef8900f158238382843e348ff9842991c83f1d384c53bef5dd8cb1e613ee2` |

## alignment-id

Locator: `database_description/alignment.csv#row=2`

```text
column: id
description: the unique identifier of the alignment
data format: integer
```

## alignment-alignment

Locator: `database_description/alignment.csv#row=3`

```text
column: alignment
description: the alignment of the superhero
data format: text
value description: commonsense evidence:
Alignment refers to a character's moral and ethical stance and can be used to describe the overall attitude or behavior of a superhero. Some common alignments for superheroes include:
Good: These superheroes are typically kind, selfless, and dedicated to protecting others and upholding justice. Examples of good alignments include Superman, Wonder Woman, and Spider-Man.
Neutral: These superheroes may not always prioritize the greater good, but they are not necessarily evil either. They may act in their own self-interest or make decisions based on their own moral code. Examples of neutral alignments include the Hulk and Deadpool.
•	Bad: These superheroes are typically selfish, manipulative, and willing to harm others in pursuit of their own goals. Examples of evil alignments include Lex Luthor and the Joker.
```

## attribute-id

Locator: `database_description/attribute.csv#row=2`

```text
column: id
description: the unique identifier of the attribute
data format: integer
```

## attribute-attribute-name

Locator: `database_description/attribute.csv#row=3`

```text
column: attribute_name
expanded name: attribute name
description: the attribute
data format: text
value description: commonsense evidence:
A superhero's attribute is a characteristic or quality that defines who they are and what they are capable of. This could be a physical trait, such as superhuman strength or the ability to fly, or a personal trait, such as extraordinary intelligence or exceptional bravery.
```

## colour-id

Locator: `database_description/colour.csv#row=2`

```text
column: id
description: the unique identifier of the color
data format: integer
```

## colour-colour

Locator: `database_description/colour.csv#row=3`

```text
column: colour
description: the color of the superhero's skin/eye/hair/etc
data format: text
```

## gender-id

Locator: `database_description/gender.csv#row=2`

```text
column: id
description: the unique identifier of the gender
data format: integer
```

## gender-gender

Locator: `database_description/gender.csv#row=3`

```text
column: gender
description: the gender of the superhero
data format: text
```

## hero-attribute-hero-id

Locator: `database_description/hero_attribute.csv#row=2`

```text
column: hero_id
expanded name: hero id
description: the id of the hero
Maps to superhero(id)
```

## hero-attribute-attribute-id

Locator: `database_description/hero_attribute.csv#row=3`

```text
column: attribute_id
expanded name: attribute id
description: the id of the attribute
Maps to attribute(id)
```

## hero-attribute-attribute-value

Locator: `database_description/hero_attribute.csv#row=4`

```text
column: attribute_value
expanded name: attribute value
description: the attribute value
value description: commonsense evidence:
If a superhero has a higher attribute value on a particular attribute, it means that they are more skilled or powerful in that area compared to other superheroes. For example, if a superhero has a higher attribute value for strength, they may be able to lift heavier objects or deliver more powerful punches than other superheroes.
```

## hero-power-hero-id

Locator: `database_description/hero_power.csv#row=2`

```text
column: hero_id
expanded name: hero id
description: the id of the hero
Maps to superhero(id)
data format: integer
```

## hero-power-power-id

Locator: `database_description/hero_power.csv#row=3`

```text
column: power_id
expanded name: power id
description: the id of the power
Maps to superpower(id)
data format: integer
value description: commonsense evidence:
In general, a superhero's attributes provide the foundation for their abilities and help to define who they are, while their powers are the specific abilities that they use to fight crime and protect others.
```

## publisher-id

Locator: `database_description/publisher.csv#row=2`

```text
column: id
description: the unique identifier of the publisher
data format: integer
```

## publisher-publisher-name

Locator: `database_description/publisher.csv#row=3`

```text
column: publisher_name
description: the name of the publisher
data format: text
```

## race-id

Locator: `database_description/race.csv#row=2`

```text
column: id
description: the unique identifier of the race
data format: integer
```

## race-race

Locator: `database_description/race.csv#row=3`

```text
column: race
description: the race of the superhero
data format: text
value description: commonsense evidence:
In the context of superheroes, a superhero's race would refer to the particular group of people that the superhero belongs to base on these physical characteristics
```

## superhero-id

Locator: `database_description/superhero.csv#row=2`

```text
column: id
description: the unique identifier of the superhero
data format: integer
```

## superhero-superhero-name

Locator: `database_description/superhero.csv#row=3`

```text
column: superhero_name
expanded name: superhero name
description: the name of the superhero
data format: text
```

## superhero-full-name

Locator: `database_description/superhero.csv#row=4`

```text
column: full_name
expanded name: full name
description: the full name of the superhero
data format: text
value description: commonsense evidence:
The full name of a person typically consists of their given name, also known as their first name or personal name, and their surname, also known as their last name or family name. For example, if someone's given name is "John" and their surname is "Smith," their full name would be "John Smith."
```

## superhero-gender-id

Locator: `database_description/superhero.csv#row=5`

```text
column: gender_id
expanded name: gender id
description: the id of the superhero's gender
data format: integer
```

## superhero-eye-colour-id

Locator: `database_description/superhero.csv#row=6`

```text
column: eye_colour_id
expanded name: eye colour id
description: the id of the superhero's eye color
data format: integer
```

## superhero-hair-colour-id

Locator: `database_description/superhero.csv#row=7`

```text
column: hair_colour_id
expanded name: hair colour id
description: the id of the superhero's hair color
data format: integer
```

## superhero-skin-colour-id

Locator: `database_description/superhero.csv#row=8`

```text
column: skin_colour_id
expanded name: skin colour id
description: the id of the superhero's skin color
data format: integer
```

## superhero-race-id

Locator: `database_description/superhero.csv#row=9`

```text
column: race_id
expanded name: race id
description: the id of the superhero's race
data format: integer
```

## superhero-publisher-id

Locator: `database_description/superhero.csv#row=10`

```text
column: publisher_id
expanded name: publisher id
description: the id of the publisher
data format: integer
```

## superhero-alignment-id

Locator: `database_description/superhero.csv#row=11`

```text
column: alignment_id
expanded name: alignment id
description: the id of the superhero's alignment
data format: integer
```

## superhero-height-cm

Locator: `database_description/superhero.csv#row=12`

```text
column: height_cm
expanded name: height cm
description: the height of the superhero
data format: integer
value description: commonsense evidence:
The unit of height is centimeter. If the height_cm is NULL or 0, it means the height of the superhero is missing.
```

## superhero-weight-kg

Locator: `database_description/superhero.csv#row=13`

```text
column: weight_kg
expanded name: weight kg
description: the weight of the superhero
data format: integer
value description: commonsense evidence:
The unit of weight is kilogram. If the weight_kg is NULL or 0, it means the weight of the superhero is missing.
```

## superpower-id

Locator: `database_description/superpower.csv#row=2`

```text
column: id
description: the unique identifier of the superpower
data format: integer
```

## superpower-power-name

Locator: `database_description/superpower.csv#row=3`

```text
column: power_name
expanded name: power name
description: the superpower name
data format: text
```
