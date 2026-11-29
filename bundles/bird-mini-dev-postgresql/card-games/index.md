---
okf_version: '0.3'
title: bird-mini-dev-postgresql card_games
description: Knowledge bundle for writing SQL against the PostgreSQL database card_games (bird-mini-dev-postgresql), built automatically from its schema, data and documentation.
license: CC-BY-SA-4.0
---

# card_games

Automatically built bundle for `card_games` (bird-mini-dev-postgresql). SQL dialect: PostgreSQL. Model proposals are published as candidates with their status; there was no independent human review. The same records are an RDF graph (`graph/context.ttl`, written once the bundle is validated) and, as a conceptual model in RDF/OWL terms, with a class per table and a property per relationship and column ([graph/conceptual-model.ttl](graph/conceptual-model.ttl)).

## Tables

| Table | Rows | One row is |
|---|---|---|
| [`cards`](tables/cards.md) | 56822 | Each row represents a single printing of a Magic: The Gathering card, identified by a unique UUID and including its attributes, rules text, and identifiers across various platforms. (candidate) |
| [`foreign_data`](tables/foreign-data.md) | 229186 | A single row represents the localized (foreign-language) version of a card, including its translated name, type, rules text, flavor text, and a multiverse identifier for that language printing. (candidate) |
| [`legalities`](tables/legalities.md) | 427907 | A row represents the legal status of a specific card (identified by uuid) in a particular format of play. (candidate) |
| [`rulings`](tables/rulings.md) | 87769 | Each row represents one official ruling or clarification about a specific card, identified by the card's UUID. (candidate) |
| [`set_translations`](tables/set-translations.md) | 1210 | A row represents the translation of a card set's name into a specific language. (candidate) |
| [`sets`](tables/sets.md) | 551 | A single row represents a card set (such as an expansion, core set, or promo) in the card game database, identified by a unique code and described by its size, release date, and various flags. (candidate) |

## Mappings

Relationships between tables: which column refers to which.

- [cards.setcode → sets.code](mappings/cards-setcode-to-sets.md) (candidate, data-proposal)
- [foreign_data.uuid → cards.uuid](mappings/foreign-data-uuid-to-cards.md) (accepted, original-schema)
- [legalities.uuid → cards.uuid](mappings/legalities-uuid-to-cards.md) (accepted, original-schema)
- [rulings.uuid → cards.uuid](mappings/rulings-uuid-to-cards.md) (accepted, declared)
- [set_translations.setcode → sets.code](mappings/set-translations-setcode-to-sets.md) (accepted, declared)

## Concepts

- [card](concepts/card.md) (candidate): A single printing of a Magic: The Gathering card, identified by a unique UUID, with its attributes, rules text, and identifiers across various platforms.
- [card flavor text](concepts/card-flavor-text.md) (candidate): The flavor text of a card, as recorded in the cards table and in foreign-language versions.
- [card legality](concepts/card-legality.md) (candidate): A card legality is the legal status of a specific card in a particular format of play.
- [card name](concepts/card-name.md) (candidate): The name of a card, as recorded in the cards table and in foreign-language versions.
- [card rules text](concepts/card-rules-text.md) (candidate): The rules text of a card, as recorded in the cards table and in foreign-language versions.
- [card ruling](concepts/card-ruling.md) (candidate): A card ruling is an official ruling or clarification about a specific card, recorded with a date and text.
- [card type](concepts/card-type.md) (candidate): The type line of a card, including supertypes and subtypes, as recorded in the cards table and in foreign-language versions.
- [localized card version](concepts/localized-card-version.md) (candidate): A localized card version is the translated name, type, rules text, flavor text, and multiverse identifier of a card in a specific language.
- [multiverse identifier](concepts/multiverse-identifier.md) (candidate): An identifier for a card in the Gatherer database, as recorded in the cards table and in foreign-language versions.
- [set](concepts/set.md) (candidate): A card set (such as an expansion, core set, or promo) in the card game database, identified by a unique code and described by its size, release date, and various flags.
- [set name translation](concepts/set-name-translation.md) (candidate): A set name translation is the translated name of a card set into a specific language.

## Values

Documented codes of a column and their meaning.

- [`cards.availability`](values/cards-col-availability.md): `arena`, `dreamcast`, `mtgo`, `paper`, `shandalar`
- [`cards.bordercolor`](values/cards-col-bordercolor.md): `black`, `borderless`, `gold`, `silver`, `white`
- [`cards.frameeffects`](values/cards-col-frameeffects.md): `colorshifted`, `companion`, `compasslanddfc`, `devoid`, `draft`, `etched`, `extendedart`, `fullart`, `inverted`, `legendary` and 11 more
- [`cards.frameversion`](values/cards-col-frameversion.md): `1993`, `1997`, `2003`, `2015`, `future`
- [`cards.hasalternativedecklimit`](values/cards-col-hasalternativedecklimit.md): `0`, `1`
- [`cards.hascontentwarning`](values/cards-col-hascontentwarning.md): `0`, `1`
- [`cards.hasfoil`](values/cards-col-hasfoil.md): `0`, `1`
- [`cards.hasnonfoil`](values/cards-col-hasnonfoil.md): `0`, `1`
- [`cards.isalternative`](values/cards-col-isalternative.md): `0`, `1`
- [`cards.isfullart`](values/cards-col-isfullart.md): `0`, `1`
- [`cards.isonlineonly`](values/cards-col-isonlineonly.md): `0`, `1`
- [`cards.isoversized`](values/cards-col-isoversized.md): `0`, `1`
- [`cards.ispromo`](values/cards-col-ispromo.md): `0`, `1`
- [`cards.isreprint`](values/cards-col-isreprint.md): `0`, `1`
- [`cards.isstarter`](values/cards-col-isstarter.md): `0`, `1`
- [`cards.isstoryspotlight`](values/cards-col-isstoryspotlight.md): `0`, `1`
- [`cards.istextless`](values/cards-col-istextless.md): `0`, `1`
- [`cards.power`](values/cards-col-power.md): `∞`, `*`
- [`cards.promotypes`](values/cards-col-promotypes.md): `arenaleague`, `boosterfun`, `boxtopper`, `brawldeck`, `bundle`, `buyabox`, `convention`, `datestamped`, `draculaseries`, `draftweekend` and 30 more
- [`cards.type`](values/cards-col-type.md): `Artifact`, `Card`, `Conspiracy`, `Creature`, `Dragon`, `Dungeon`, `Eaturecray`, `Elemental`, `Elite`, `Emblem` and 23 more
- [`legalities.status`](values/legalities-col-status.md): `Legal`, `Banned`, `Restricted`
- [`sets.type`](values/sets-col-type.md): `alchemy`, `archenemy`, `arsenal`, `box`, `commander`, `core`, `draft_innovation`, `duel_deck`, `expansion`, `from_the_vault` and 12 more

## Rules

Documented calculations, categories and thresholds.

- [list of all types is union of subtypes and supertypes](rules/list-of-all-types-is-union-of-subtypes-and-supertypes.md) (candidate): list of all types should be the union of subtypes and supertypes

## References

- [Database description files](references/database-description.md): The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
- [Declared PostgreSQL schema](references/database-schema.md): The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
- [Database snapshot](references/database-snapshot.md): Read-only PostgreSQL database public as inspected by this build.
- [Original SQLite schema](references/original-schema.md): The CREATE TABLE statements of the database's original SQLite file card_games.sqlite, from which the PostgreSQL database was made, one passage per table; it declares foreign keys that the PostgreSQL catalog leaves out.

## Policies

A lookup policy is a measurable test of whether a column pair works as a lookup: each referring row finds exactly one row of the referenced table. A relationship page states for each policy whether its measured counts pass it. Passing means the counts fit; it does not show that the relationship is meant.

- [Pipeline optional lookup policy](policies/pipeline-optional-lookup-v1.md): passing means that a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
- [Pipeline required lookup policy](policies/pipeline-required-lookup-v1.md): passing means that every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.

