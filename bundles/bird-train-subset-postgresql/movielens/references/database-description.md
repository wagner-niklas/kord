---
type: reference
title: Database description files
description: The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/movielens/
'@id': references/database-description
'@type': Reference
isPartOf: ./
page: references/database-description.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: benchmark-database-description
lifecycle: accepted
passage:
- '@id': references/database-description#actors-actorid
  '@type': Passage
  locator: database_description/actors.csv#row=2
  text: 'column: actorid

    expanded name: actor id

    description: unique identificator number of actors

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 9e9b44fe224a39c5c3190bb62eaf82115e95ac1e75560fa5924b4287c092d309
  passageSha256: 4a2121f8d1709992bcce1f337d0c4bc5a5cf94c5144c99be3296ec05a9b0628b
  label: 'Database description files: actors-actorid'
- '@id': references/database-description#actors-a-gender
  '@type': Passage
  locator: database_description/actors.csv#row=3
  text: 'column: a_gender

    expanded name: actor gender

    description: actor gender

    data format: text

    value description: M: male;

    F: female'
  textKind: csv-row-fields
  sourceVersion: 9e9b44fe224a39c5c3190bb62eaf82115e95ac1e75560fa5924b4287c092d309
  passageSha256: 0dab65de75eed52f92626293dead94245ee3e87eea8a6f13e57abbc8f088d52a
  label: 'Database description files: actors-a-gender'
- '@id': references/database-description#actors-a-quality
  '@type': Passage
  locator: database_description/actors.csv#row=4
  text: 'column: a_quality

    expanded name: actor quality

    description: actor quality

    data format: integer

    value description: higher is better, lower is the worse'
  textKind: csv-row-fields
  sourceVersion: 9e9b44fe224a39c5c3190bb62eaf82115e95ac1e75560fa5924b4287c092d309
  passageSha256: a3ebbba6035ef70ac29faeacc4d066d61f7573796b2cb9c38ed9146430ba0357
  label: 'Database description files: actors-a-quality'
- '@id': references/database-description#directors-directorid
  '@type': Passage
  locator: database_description/directors.csv#row=2
  text: 'column: directorid

    expanded name: director id

    description: unique identification number of actors directors

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: fe4877f25885ce445be26cf48923dfb3f1b4618e3fbae40a1d226f816675a194
  passageSha256: 2ae4c584086c2d9aba0e0b0f71bca9e254c42c73d270beba9e77f3586b6132c7
  label: 'Database description files: directors-directorid'
- '@id': references/database-description#directors-d-quality
  '@type': Passage
  locator: database_description/directors.csv#row=3
  text: 'column: d_quality

    expanded name: director quality

    description: director quality

    data format: integer

    value description: higher value is better, lower is the worse'
  textKind: csv-row-fields
  sourceVersion: fe4877f25885ce445be26cf48923dfb3f1b4618e3fbae40a1d226f816675a194
  passageSha256: c5d78c37055414af644cd291ee85cd7a4530ecf3195810727393c639818f28f8
  label: 'Database description files: directors-d-quality'
- '@id': references/database-description#directors-avg-revenue
  '@type': Passage
  locator: database_description/directors.csv#row=4
  text: 'column: avg_revenue

    expanded name: average revenue

    description: average revenue

    data format: integer

    value description: higher value is the higher, lower is the lower'
  textKind: csv-row-fields
  sourceVersion: fe4877f25885ce445be26cf48923dfb3f1b4618e3fbae40a1d226f816675a194
  passageSha256: 09a65ad1302833182578f9f70c24b711dee264e76e4fd47f01f1d8ba7694eec1
  label: 'Database description files: directors-avg-revenue'
- '@id': references/database-description#movies-movieid
  '@type': Passage
  locator: database_description/movies.csv#row=2
  text: 'column: movieid

    expanded name: movie id

    description: unique identifier number of movies

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: b8f793d259746c20a3428c9566455992a143cb6249e2149d300dd546b92e2595
  passageSha256: 92f4fa6b5d6d5e06934d81e1e2a4a56dfac6d52873ded6926aa87e88c29fecad
  label: 'Database description files: movies-movieid'
- '@id': references/database-description#movies-year
  '@type': Passage
  locator: database_description/movies.csv#row=3
  text: 'column: year

    expanded name: year

    description: year

    data format: integer

    value description: 4: newest;


    1: oldest


    higher value means newer published date'
  textKind: csv-row-fields
  sourceVersion: b8f793d259746c20a3428c9566455992a143cb6249e2149d300dd546b92e2595
  passageSha256: 465f539d9e1061a2064b3b6860dbc6778e83d9368780645fe7c6fb53b33e64dc
  label: 'Database description files: movies-year'
- '@id': references/database-description#movies-isenglish
  '@type': Passage
  locator: database_description/movies.csv#row=4
  text: 'column: isEnglish

    expanded name: is English

    description: is English

    data format: text'
  textKind: csv-row-fields
  sourceVersion: b8f793d259746c20a3428c9566455992a143cb6249e2149d300dd546b92e2595
  passageSha256: 962486db8e2b5e7352835bbde09222195010181c84aac134175261bca9002559
  label: 'Database description files: movies-isenglish'
- '@id': references/database-description#movies-country
  '@type': Passage
  locator: database_description/movies.csv#row=5
  text: 'column: country

    description: country

    data format: text'
  textKind: csv-row-fields
  sourceVersion: b8f793d259746c20a3428c9566455992a143cb6249e2149d300dd546b92e2595
  passageSha256: 6d4de8d0d99fc25b862bf70667364aae6a78163cccd2c98f222b0b101e8b6b87
  label: 'Database description files: movies-country'
- '@id': references/database-description#movies-runningtime
  '@type': Passage
  locator: database_description/movies.csv#row=6
  text: 'column: runningtime

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: b8f793d259746c20a3428c9566455992a143cb6249e2149d300dd546b92e2595
  passageSha256: 05a77027b019703dbfe1fe554c95118997bf53361f88a2859e93f4dce388e4cb
  label: 'Database description files: movies-runningtime'
- '@id': references/database-description#movies2actors-movieid
  '@type': Passage
  locator: database_description/movies2actors.csv#row=2
  text: 'column: movieid

    expanded name: movie id

    description: identifier number of movies

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 146e2d63f9d4694c3ced302edfbc3dc4650bfe2391396e3a485c7d3c0c49faec
  passageSha256: 03053cd289bb70846c73693e954b473d0e108df7a987b2c25e3968b4592e5a05
  label: 'Database description files: movies2actors-movieid'
- '@id': references/database-description#movies2actors-actorid
  '@type': Passage
  locator: database_description/movies2actors.csv#row=4
  text: 'column: actorid

    expanded name: actor id

    description: identifier number of actors

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 146e2d63f9d4694c3ced302edfbc3dc4650bfe2391396e3a485c7d3c0c49faec
  passageSha256: b07df71855053e2b9c2bbb1515aefd62ef0b4da6f066ab47ff14bc22c8f98b12
  label: 'Database description files: movies2actors-actorid'
- '@id': references/database-description#movies2actors-cast-num
  '@type': Passage
  locator: database_description/movies2actors.csv#row=6
  text: 'column: cast_num

    expanded name: cast number

    description: cast number

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 146e2d63f9d4694c3ced302edfbc3dc4650bfe2391396e3a485c7d3c0c49faec
  passageSha256: 931cf193a327193f0f31cb1253a24a720d6e79cafe10b93b7ce2e89a6bebdfc0
  label: 'Database description files: movies2actors-cast-num'
- '@id': references/database-description#movies2directors-movieid
  '@type': Passage
  locator: database_description/movies2directors.csv#row=2
  text: 'column: movieid

    expanded name: movie id

    description: identifier number of movies

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: fa491e951be0304ffd36b74a65fc637fea5965230b8b5ea478c51340a1a2c488
  passageSha256: 03053cd289bb70846c73693e954b473d0e108df7a987b2c25e3968b4592e5a05
  label: 'Database description files: movies2directors-movieid'
- '@id': references/database-description#movies2directors-directorid
  '@type': Passage
  locator: database_description/movies2directors.csv#row=3
  text: 'column: directorid

    expanded name: director id

    description: identifier number of directors

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: fa491e951be0304ffd36b74a65fc637fea5965230b8b5ea478c51340a1a2c488
  passageSha256: cae816096726ef00736079f50257bd9c6e2edd74ca91e61d1cf4c18d99dd936d
  label: 'Database description files: movies2directors-directorid'
- '@id': references/database-description#movies2directors-genre
  '@type': Passage
  locator: database_description/movies2directors.csv#row=4
  text: 'column: genre

    expanded name: genre

    description: genre of movies

    data format: text'
  textKind: csv-row-fields
  sourceVersion: fa491e951be0304ffd36b74a65fc637fea5965230b8b5ea478c51340a1a2c488
  passageSha256: a071a7bf00fa4bb58f71f1ce877d76671b49a534c45638340347813a25f190c8
  label: 'Database description files: movies2directors-genre'
- '@id': references/database-description#u2base-userid
  '@type': Passage
  locator: database_description/u2base.csv#row=2
  text: 'column: userid

    expanded name: user id

    description: identifier number of users

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 825d0f79f6568611714ec0f312966398a2d0153b0a71fab3187606676c253460
  passageSha256: 31d2dbac21a145ad74a3ae134af48eaf7cd72977d32b821d16b117a19a868ff2
  label: 'Database description files: u2base-userid'
- '@id': references/database-description#u2base-movieid
  '@type': Passage
  locator: database_description/u2base.csv#row=3
  text: 'column: movieid

    expanded name: movie id

    description: identifier number of movie

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 825d0f79f6568611714ec0f312966398a2d0153b0a71fab3187606676c253460
  passageSha256: 9b615d1d66a630957042a73ac3e9977e79b6f362cd821c567082e66953a89ee1
  label: 'Database description files: u2base-movieid'
- '@id': references/database-description#u2base-rating
  '@type': Passage
  locator: database_description/u2base.csv#row=4
  text: 'column: rating

    expanded name: rating

    description: ratings of movies

    data format: text

    value description: higher value refers to higher satisfactory, each value is the rating of movies left by users.'
  textKind: csv-row-fields
  sourceVersion: 825d0f79f6568611714ec0f312966398a2d0153b0a71fab3187606676c253460
  passageSha256: f8937618a64a95f8462a36ee525424a01fb9f3be83b368cf386153925a798836
  label: 'Database description files: u2base-rating'
- '@id': references/database-description#users-userid
  '@type': Passage
  locator: database_description/users.csv#row=2
  text: 'column: userid

    expanded name: user id

    description: unique identifier number of users

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 15b0ddd93bdb55a6f0bd314cfcc961188a2f7261c66fa346bc7eb7a1bba145d7
  passageSha256: e8fa705ea777ab823f2806bf78d87c8fa905b8d02750831b831b3f12179e9efb
  label: 'Database description files: users-userid'
- '@id': references/database-description#users-age
  '@type': Passage
  locator: database_description/users.csv#row=3
  text: "column: age\nexpanded name: age\ndescription: age\ndata format: text\nvalue description: 1: 1-18 years old; \n18: 18-25 years old; \n25: 25-35 years old; \n35: 35-45 years old; \n45: 45-50 years old; \n50: 50-56 years old; \n56: over 56 years old"
  textKind: csv-row-fields
  sourceVersion: 15b0ddd93bdb55a6f0bd314cfcc961188a2f7261c66fa346bc7eb7a1bba145d7
  passageSha256: a33e1c9dff474fa6460f710fdfbe5cae383174e53536eaae3c1c69fe8423f7ee
  label: 'Database description files: users-age'
- '@id': references/database-description#users-u-gender
  '@type': Passage
  locator: database_description/users.csv#row=4
  text: 'column: u_gender

    expanded name: user gender

    description: user gender

    data format: text

    value description: M / F: Male / Female'
  textKind: csv-row-fields
  sourceVersion: 15b0ddd93bdb55a6f0bd314cfcc961188a2f7261c66fa346bc7eb7a1bba145d7
  passageSha256: deb6abbd0af35456a593f0d612481afba983d039d216bd501973d505648d0014
  label: 'Database description files: users-u-gender'
- '@id': references/database-description#users-occupation
  '@type': Passage
  locator: database_description/users.csv#row=5
  text: 'column: occupation

    description: occupation

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 15b0ddd93bdb55a6f0bd314cfcc961188a2f7261c66fa346bc7eb7a1bba145d7
  passageSha256: 61e949916ce3bc2733580f442f65ea8277e6b4ea6c40598102153f9b9a28bd60
  label: 'Database description files: users-occupation'
---

# Database description files

## actors-actorid

Locator: `database_description/actors.csv#row=2`

```text
column: actorid
expanded name: actor id
description: unique identificator number of actors
data format: integer
```

## actors-a-gender

Locator: `database_description/actors.csv#row=3`

```text
column: a_gender
expanded name: actor gender
description: actor gender
data format: text
value description: M: male;
F: female
```

## actors-a-quality

Locator: `database_description/actors.csv#row=4`

```text
column: a_quality
expanded name: actor quality
description: actor quality
data format: integer
value description: higher is better, lower is the worse
```

## directors-directorid

Locator: `database_description/directors.csv#row=2`

```text
column: directorid
expanded name: director id
description: unique identification number of actors directors
data format: integer
```

## directors-d-quality

Locator: `database_description/directors.csv#row=3`

```text
column: d_quality
expanded name: director quality
description: director quality
data format: integer
value description: higher value is better, lower is the worse
```

## directors-avg-revenue

Locator: `database_description/directors.csv#row=4`

```text
column: avg_revenue
expanded name: average revenue
description: average revenue
data format: integer
value description: higher value is the higher, lower is the lower
```

## movies-movieid

Locator: `database_description/movies.csv#row=2`

```text
column: movieid
expanded name: movie id
description: unique identifier number of movies
data format: integer
```

## movies-year

Locator: `database_description/movies.csv#row=3`

```text
column: year
expanded name: year
description: year
data format: integer
value description: 4: newest;

1: oldest

higher value means newer published date
```

## movies-isenglish

Locator: `database_description/movies.csv#row=4`

```text
column: isEnglish
expanded name: is English
description: is English
data format: text
```

## movies-country

Locator: `database_description/movies.csv#row=5`

```text
column: country
description: country
data format: text
```

## movies-runningtime

Locator: `database_description/movies.csv#row=6`

```text
column: runningtime
data format: integer
```

## movies2actors-movieid

Locator: `database_description/movies2actors.csv#row=2`

```text
column: movieid
expanded name: movie id
description: identifier number of movies
data format: integer
```

## movies2actors-actorid

Locator: `database_description/movies2actors.csv#row=4`

```text
column: actorid
expanded name: actor id
description: identifier number of actors
data format: integer
```

## movies2actors-cast-num

Locator: `database_description/movies2actors.csv#row=6`

```text
column: cast_num
expanded name: cast number
description: cast number
data format: integer
```

## movies2directors-movieid

Locator: `database_description/movies2directors.csv#row=2`

```text
column: movieid
expanded name: movie id
description: identifier number of movies
data format: integer
```

## movies2directors-directorid

Locator: `database_description/movies2directors.csv#row=3`

```text
column: directorid
expanded name: director id
description: identifier number of directors
data format: integer
```

## movies2directors-genre

Locator: `database_description/movies2directors.csv#row=4`

```text
column: genre
expanded name: genre
description: genre of movies
data format: text
```

## u2base-userid

Locator: `database_description/u2base.csv#row=2`

```text
column: userid
expanded name: user id
description: identifier number of users
data format: integer
```

## u2base-movieid

Locator: `database_description/u2base.csv#row=3`

```text
column: movieid
expanded name: movie id
description: identifier number of movie
data format: integer
```

## u2base-rating

Locator: `database_description/u2base.csv#row=4`

```text
column: rating
expanded name: rating
description: ratings of movies
data format: text
value description: higher value refers to higher satisfactory, each value is the rating of movies left by users.
```

## users-userid

Locator: `database_description/users.csv#row=2`

```text
column: userid
expanded name: user id
description: unique identifier number of users
data format: integer
```

## users-age

Locator: `database_description/users.csv#row=3`

```text
column: age
expanded name: age
description: age
data format: text
value description: 1: 1-18 years old; 
18: 18-25 years old; 
25: 25-35 years old; 
35: 35-45 years old; 
45: 45-50 years old; 
50: 50-56 years old; 
56: over 56 years old
```

## users-u-gender

Locator: `database_description/users.csv#row=4`

```text
column: u_gender
expanded name: user gender
description: user gender
data format: text
value description: M / F: Male / Female
```

## users-occupation

Locator: `database_description/users.csv#row=5`

```text
column: occupation
description: occupation
data format: text
```
