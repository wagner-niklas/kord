---
type: reference
title: Declared PostgreSQL schema
description: The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/card-games/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#cards
  '@type': Passage
  locator: information_schema.columns#cards
  text: "CREATE TABLE \"cards\" (\n    \"id\" bigint NOT NULL DEFAULT nextval('cards_id_seq'::regclass),\n    \"artist\" text,\n    \"asciiname\" text,\n    \"availability\" text,\n    \"bordercolor\" text,\n    \"cardkingdomfoilid\" text,\n    \"cardkingdomid\" text,\n    \"coloridentity\" text,\n    \"colorindicator\" text,\n    \"colors\" text,\n    \"convertedmanacost\" real,\n    \"dueldeck\" text,\n    \"edhrecrank\" bigint,\n    \"faceconvertedmanacost\" real,\n    \"facename\" text,\n    \"flavorname\" text,\n    \"flavortext\" text,\n    \"frameeffects\" text,\n    \"frameversion\" text,\n    \"hand\" text,\n    \"hasalternativedecklimit\" bigint DEFAULT '0'::bigint,\n    \"hascontentwarning\" bigint DEFAULT '0'::bigint,\n    \"hasfoil\" bigint DEFAULT '0'::bigint,\n    \"hasnonfoil\" bigint DEFAULT '0'::bigint,\n    \"isalternative\" bigint DEFAULT '0'::bigint,\n    \"isfullart\" bigint DEFAULT '0'::bigint,\n    \"isonlineonly\" bigint DEFAULT '0'::bigint,\n    \"isoversized\" bigint DEFAULT '0'::bigint,\n    \"ispromo\" bigint DEFAULT '0'::bigint,\n    \"isreprint\" bigint DEFAULT '0'::bigint,\n    \"isreserved\" bigint DEFAULT '0'::bigint,\n    \"isstarter\" bigint DEFAULT '0'::bigint,\n    \"isstoryspotlight\" bigint DEFAULT '0'::bigint,\n    \"istextless\" bigint DEFAULT '0'::bigint,\n    \"istimeshifted\" bigint DEFAULT '0'::bigint,\n    \"keywords\" text,\n    \"layout\" text,\n    \"leadershipskills\" text,\n    \"life\" text,\n    \"loyalty\" text,\n    \"manacost\" text,\n    \"mcmid\" text,\n    \"mcmmetaid\" text,\n    \"mtgarenaid\" text,\n    \"mtgjsonv4id\" text,\n    \"mtgofoilid\" text,\n    \"mtgoid\" text,\n    \"multiverseid\" text,\n    \"name\" text,\n    \"number\" text,\n    \"originalreleasedate\" text,\n    \"originaltext\" text,\n    \"originaltype\" text,\n    \"otherfaceids\" text,\n    \"power\" text,\n    \"printings\" text,\n    \"promotypes\" text,\n    \"purchaseurls\" text,\n    \"rarity\" text,\n    \"scryfallid\" text,\n    \"scryfallillustrationid\" text,\n    \"scryfalloracleid\" text,\n    \"setcode\" text,\n    \"side\" text,\n    \"subtypes\" text,\n    \"supertypes\" text,\n    \"tcgplayerproductid\" text,\n    \"text\" text,\n    \"toughness\" text,\n    \"type\" text,\n    \"types\" text,\n    \"uuid\" text,\n    \"variations\" text,\n    \"watermark\" text,\n    PRIMARY KEY (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 42bde1b34df6f80cd3c88ca424f014636637fe1837b54adfbe9a7c3018392955
  passageSha256: de4bdb1c61a797d103b95e693243f97a2195a98bb066cce1d1d38a49a1b725c4
  label: 'Declared PostgreSQL schema: cards'
- '@id': references/database-schema#foreign-data
  '@type': Passage
  locator: information_schema.columns#foreign_data
  text: "CREATE TABLE \"foreign_data\" (\n    \"id\" bigint NOT NULL DEFAULT nextval('foreign_data_id_seq'::regclass),\n    \"flavortext\" text,\n    \"language\" text,\n    \"multiverseid\" bigint,\n    \"name\" text,\n    \"text\" text,\n    \"type\" text,\n    \"uuid\" text,\n    PRIMARY KEY (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 42bde1b34df6f80cd3c88ca424f014636637fe1837b54adfbe9a7c3018392955
  passageSha256: 1f10abb0cebc0eab72346d2fa5e27bf4af55f9fbdeb933332239c93c309b1360
  label: 'Declared PostgreSQL schema: foreign-data'
- '@id': references/database-schema#legalities
  '@type': Passage
  locator: information_schema.columns#legalities
  text: "CREATE TABLE \"legalities\" (\n    \"id\" bigint NOT NULL DEFAULT nextval('legalities_id_seq'::regclass),\n    \"format\" text,\n    \"status\" text,\n    \"uuid\" text,\n    PRIMARY KEY (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 42bde1b34df6f80cd3c88ca424f014636637fe1837b54adfbe9a7c3018392955
  passageSha256: 4232e8ca3a6bcf6e76fafd167ea8bcf47fc81348ad84b6b53ad0c486e3ef716f
  label: 'Declared PostgreSQL schema: legalities'
- '@id': references/database-schema#rulings
  '@type': Passage
  locator: information_schema.columns#rulings
  text: "CREATE TABLE \"rulings\" (\n    \"id\" bigint NOT NULL DEFAULT nextval('rulings_id_seq'::regclass),\n    \"date\" date,\n    \"text\" text,\n    \"uuid\" text,\n    PRIMARY KEY (\"id\"),\n    FOREIGN KEY (\"uuid\") REFERENCES \"cards\" (\"uuid\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 42bde1b34df6f80cd3c88ca424f014636637fe1837b54adfbe9a7c3018392955
  passageSha256: 9928e25e55823c1a59eeb57c9068f9b253fba57becac4a0018ec14db608926fd
  label: 'Declared PostgreSQL schema: rulings'
- '@id': references/database-schema#set-translations
  '@type': Passage
  locator: information_schema.columns#set_translations
  text: "CREATE TABLE \"set_translations\" (\n    \"id\" bigint NOT NULL DEFAULT nextval('set_translations_id_seq'::regclass),\n    \"language\" text,\n    \"setcode\" text,\n    \"translation\" text,\n    PRIMARY KEY (\"id\"),\n    FOREIGN KEY (\"setcode\") REFERENCES \"sets\" (\"code\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 42bde1b34df6f80cd3c88ca424f014636637fe1837b54adfbe9a7c3018392955
  passageSha256: 10b8be231e24bc2912607b505a3ae784e3b6221341cdfb5456b072a922686d80
  label: 'Declared PostgreSQL schema: set-translations'
- '@id': references/database-schema#sets
  '@type': Passage
  locator: information_schema.columns#sets
  text: "CREATE TABLE \"sets\" (\n    \"id\" bigint NOT NULL DEFAULT nextval('sets_id_seq'::regclass),\n    \"basesetsize\" bigint,\n    \"block\" text,\n    \"booster\" text,\n    \"code\" text,\n    \"isfoilonly\" bigint DEFAULT '0'::bigint,\n    \"isforeignonly\" bigint DEFAULT '0'::bigint,\n    \"isnonfoilonly\" bigint DEFAULT '0'::bigint,\n    \"isonlineonly\" bigint DEFAULT '0'::bigint,\n    \"ispartialpreview\" bigint DEFAULT '0'::bigint,\n    \"keyrunecode\" text,\n    \"mcmid\" bigint,\n    \"mcmidextras\" bigint,\n    \"mcmname\" text,\n    \"mtgocode\" text,\n    \"name\" text,\n    \"parentcode\" text,\n    \"releasedate\" date,\n    \"tcgplayergroupid\" bigint,\n    \"totalsetsize\" bigint,\n    \"type\" text,\n    PRIMARY KEY (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 42bde1b34df6f80cd3c88ca424f014636637fe1837b54adfbe9a7c3018392955
  passageSha256: f846e9c10dd7d8d628456aecfd3f6a8df76f62a36f0a32b154807732e88c6ed0
  label: 'Declared PostgreSQL schema: sets'
---

# Declared PostgreSQL schema

## cards

Locator: `information_schema.columns#cards`

```text
CREATE TABLE "cards" (
    "id" bigint NOT NULL DEFAULT nextval('cards_id_seq'::regclass),
    "artist" text,
    "asciiname" text,
    "availability" text,
    "bordercolor" text,
    "cardkingdomfoilid" text,
    "cardkingdomid" text,
    "coloridentity" text,
    "colorindicator" text,
    "colors" text,
    "convertedmanacost" real,
    "dueldeck" text,
    "edhrecrank" bigint,
    "faceconvertedmanacost" real,
    "facename" text,
    "flavorname" text,
    "flavortext" text,
    "frameeffects" text,
    "frameversion" text,
    "hand" text,
    "hasalternativedecklimit" bigint DEFAULT '0'::bigint,
    "hascontentwarning" bigint DEFAULT '0'::bigint,
    "hasfoil" bigint DEFAULT '0'::bigint,
    "hasnonfoil" bigint DEFAULT '0'::bigint,
    "isalternative" bigint DEFAULT '0'::bigint,
    "isfullart" bigint DEFAULT '0'::bigint,
    "isonlineonly" bigint DEFAULT '0'::bigint,
    "isoversized" bigint DEFAULT '0'::bigint,
    "ispromo" bigint DEFAULT '0'::bigint,
    "isreprint" bigint DEFAULT '0'::bigint,
    "isreserved" bigint DEFAULT '0'::bigint,
    "isstarter" bigint DEFAULT '0'::bigint,
    "isstoryspotlight" bigint DEFAULT '0'::bigint,
    "istextless" bigint DEFAULT '0'::bigint,
    "istimeshifted" bigint DEFAULT '0'::bigint,
    "keywords" text,
    "layout" text,
    "leadershipskills" text,
    "life" text,
    "loyalty" text,
    "manacost" text,
    "mcmid" text,
    "mcmmetaid" text,
    "mtgarenaid" text,
    "mtgjsonv4id" text,
    "mtgofoilid" text,
    "mtgoid" text,
    "multiverseid" text,
    "name" text,
    "number" text,
    "originalreleasedate" text,
    "originaltext" text,
    "originaltype" text,
    "otherfaceids" text,
    "power" text,
    "printings" text,
    "promotypes" text,
    "purchaseurls" text,
    "rarity" text,
    "scryfallid" text,
    "scryfallillustrationid" text,
    "scryfalloracleid" text,
    "setcode" text,
    "side" text,
    "subtypes" text,
    "supertypes" text,
    "tcgplayerproductid" text,
    "text" text,
    "toughness" text,
    "type" text,
    "types" text,
    "uuid" text,
    "variations" text,
    "watermark" text,
    PRIMARY KEY ("id")
)
```

## foreign-data

Locator: `information_schema.columns#foreign_data`

```text
CREATE TABLE "foreign_data" (
    "id" bigint NOT NULL DEFAULT nextval('foreign_data_id_seq'::regclass),
    "flavortext" text,
    "language" text,
    "multiverseid" bigint,
    "name" text,
    "text" text,
    "type" text,
    "uuid" text,
    PRIMARY KEY ("id")
)
```

## legalities

Locator: `information_schema.columns#legalities`

```text
CREATE TABLE "legalities" (
    "id" bigint NOT NULL DEFAULT nextval('legalities_id_seq'::regclass),
    "format" text,
    "status" text,
    "uuid" text,
    PRIMARY KEY ("id")
)
```

## rulings

Locator: `information_schema.columns#rulings`

```text
CREATE TABLE "rulings" (
    "id" bigint NOT NULL DEFAULT nextval('rulings_id_seq'::regclass),
    "date" date,
    "text" text,
    "uuid" text,
    PRIMARY KEY ("id"),
    FOREIGN KEY ("uuid") REFERENCES "cards" ("uuid")
)
```

## set-translations

Locator: `information_schema.columns#set_translations`

```text
CREATE TABLE "set_translations" (
    "id" bigint NOT NULL DEFAULT nextval('set_translations_id_seq'::regclass),
    "language" text,
    "setcode" text,
    "translation" text,
    PRIMARY KEY ("id"),
    FOREIGN KEY ("setcode") REFERENCES "sets" ("code")
)
```

## sets

Locator: `information_schema.columns#sets`

```text
CREATE TABLE "sets" (
    "id" bigint NOT NULL DEFAULT nextval('sets_id_seq'::regclass),
    "basesetsize" bigint,
    "block" text,
    "booster" text,
    "code" text,
    "isfoilonly" bigint DEFAULT '0'::bigint,
    "isforeignonly" bigint DEFAULT '0'::bigint,
    "isnonfoilonly" bigint DEFAULT '0'::bigint,
    "isonlineonly" bigint DEFAULT '0'::bigint,
    "ispartialpreview" bigint DEFAULT '0'::bigint,
    "keyrunecode" text,
    "mcmid" bigint,
    "mcmidextras" bigint,
    "mcmname" text,
    "mtgocode" text,
    "name" text,
    "parentcode" text,
    "releasedate" date,
    "tcgplayergroupid" bigint,
    "totalsetsize" bigint,
    "type" text,
    PRIMARY KEY ("id")
)
```
