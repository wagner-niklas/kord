---
okf_version: '0.3'
title: bird-dev card_games
description: Knowledge bundle for writing SQL against the SQLite database card_games (bird-dev), built automatically from its schema, data and documentation.
license: CC-BY-SA-4.0
---

# card_games

Automatically built bundle for `card_games` (bird-dev). SQL dialect: SQLite. Model proposals are published as candidates with their status; there was no independent human review. The same records are an RDF graph (`graph/context.ttl`, written once the bundle is validated) and, as a conceptual model in RDF/OWL terms, with a class per table and a property per relationship and column ([graph/conceptual-model.ttl](graph/conceptual-model.ttl)).

## Tables

| Table | Rows | One row is |
|---|---|---|
| [`cards`](tables/cards.md) | 56822 | Each row represents a single printing of a Magic: The Gathering card, including its game attributes, identifiers, and availability. (candidate) |
| [`foreign_data`](tables/foreign-data.md) | 229186 | Each row represents a translated version of a Magic: The Gathering card in a specific foreign language, identified by a unique id and linked to the original card via uuid. (candidate) |
| [`legalities`](tables/legalities.md) | 427907 | A row records the legal status of a specific card (identified by uuid) in a particular format of play. (candidate) |
| [`rulings`](tables/rulings.md) | 87769 | A single row represents one ruling text associated with a specific card, identified by a unique id and dated. (candidate) |
| [`set_translations`](tables/set-translations.md) | 1210 | A row represents the translation of a card set's name into a specific language. (candidate) |
| [`sets`](tables/sets.md) | 551 | A single row represents a Magic: The Gathering card set, identified by a unique code and described by its size, release date, type, and various platform identifiers. (candidate) |

## Mappings

Relationships between tables: which column refers to which.

- [cards.setCode → sets.code](mappings/cards-setcode-to-sets.md) (candidate, data-proposal)
- [foreign_data.uuid → cards.uuid](mappings/foreign-data-uuid-to-cards.md) (accepted, declared)
- [legalities.uuid → cards.uuid](mappings/legalities-uuid-to-cards.md) (accepted, declared)
- [rulings.uuid → cards.uuid](mappings/rulings-uuid-to-cards.md) (accepted, declared)
- [set_translations.setCode → sets.code](mappings/set-translations-setcode-to-sets.md) (accepted, declared)

## Concepts

- [card](concepts/card.md) (candidate): A single printing of a Magic: The Gathering card, identified by its uuid, with translations, legalities, and rulings in other tables referring to it.
- [card flavor text](concepts/card-flavor-text.md) (candidate): The italicized flavor text of a card, as recorded in the card's own table and in its foreign-language translations.
- [card legality](concepts/card-legality.md) (candidate): A card legality is the legal status of a specific card in a particular format of play.
- [card name](concepts/card-name.md) (candidate): The name of a card, as recorded in the card's own table and in its foreign-language translations.
- [card rules text](concepts/card-rules-text.md) (candidate): The rules text of a card, as recorded in the card's own table and in its foreign-language translations.
- [card ruling](concepts/card-ruling.md) (candidate): A card ruling is a dated ruling text associated with a specific card.
- [card set](concepts/card-set.md) (candidate): A Magic: The Gathering card set, identified by its code, with cards and set translations referring to it.
- [card type](concepts/card-type.md) (candidate): The type line of a card, as recorded in the card's own table and in its foreign-language translations.
- [foreign card version](concepts/foreign-card-version.md) (candidate): A foreign card version is a translated version of a Magic: The Gathering card in a specific foreign language, identified by a unique id and linked to the original card via uuid.
- [set name](concepts/set-name.md) (candidate): The name of a card set, as recorded in the set's own table and in its translations.
- [set name translation](concepts/set-name-translation.md) (candidate): A set name translation is the translation of a card set's name into a specific language.

## Values

Documented codes of a column and their meaning.

- [`cards.availability`](values/cards-col-availability.md): `arena`, `dreamcast`, `mtgo`, `paper`, `shandalar`
- [`cards.borderColor`](values/cards-col-bordercolor.md): `black`, `borderless`, `gold`, `silver`, `white`
- [`cards.frameEffects`](values/cards-col-frameeffects.md): `colorshifted`, `companion`, `compasslanddfc`, `devoid`, `draft`, `etched`, `extendedart`, `fullart`, `inverted`, `legendary` and 11 more
- [`cards.frameVersion`](values/cards-col-frameversion.md): `1993`, `1997`, `2003`, `2015`, `future`
- [`cards.hasAlternativeDeckLimit`](values/cards-col-hasalternativedecklimit.md): `0`, `1`
- [`cards.hasContentWarning`](values/cards-col-hascontentwarning.md): `0`, `1`
- [`cards.hasFoil`](values/cards-col-hasfoil.md): `0`, `1`
- [`cards.hasNonFoil`](values/cards-col-hasnonfoil.md): `0`, `1`
- [`cards.isAlternative`](values/cards-col-isalternative.md): `0`, `1`
- [`cards.isFullArt`](values/cards-col-isfullart.md): `0`, `1`
- [`cards.isOnlineOnly`](values/cards-col-isonlineonly.md): `0`, `1`
- [`cards.isOversized`](values/cards-col-isoversized.md): `0`, `1`
- [`cards.isPromo`](values/cards-col-ispromo.md): `0`, `1`
- [`cards.isReprint`](values/cards-col-isreprint.md): `0`, `1`
- [`cards.isStarter`](values/cards-col-isstarter.md): `0`, `1`
- [`cards.isStorySpotlight`](values/cards-col-isstoryspotlight.md): `0`, `1`
- [`cards.isTextless`](values/cards-col-istextless.md): `0`, `1`
- [`cards.power`](values/cards-col-power.md): `∞`, `*`
- [`cards.promoTypes`](values/cards-col-promotypes.md): `arenaleague`, `boosterfun`, `boxtopper`, `brawldeck`, `bundle`, `buyabox`, `convention`, `datestamped`, `draculaseries`, `draftweekend` and 30 more
- [`cards.type`](values/cards-col-type.md): `Artifact`, `Card`, `Conspiracy`, `Creature`, `Dragon`, `Dungeon`, `Eaturecray`, `Elemental`, `Elite`, `Emblem` and 23 more
- [`legalities.status`](values/legalities-col-status.md): `Legal`, `Banned`, `Restricted`
- [`sets.type`](values/sets-col-type.md): `alchemy`, `archenemy`, `arsenal`, `box`, `commander`, `core`, `draft_innovation`, `duel_deck`, `expansion`, `from_the_vault` and 12 more

## Rules

Documented calculations, categories and thresholds.

- [hand value format](rules/hand-value-format.md) (candidate): A + or - character precedes an integer.

## References

- [Database description files](references/database-description.md): The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
- [Declared SQLite schema](references/database-schema.md): The CREATE statements of the database as stored in its SQLite catalog, one passage per table.
- [Database snapshot](references/database-snapshot.md): Read-only SQLite file card_games.sqlite as inspected by this build.

## Policies

A lookup policy is a measurable test of whether a column pair works as a lookup: each referring row finds exactly one row of the referenced table. A relationship page states for each policy whether its measured counts pass it. Passing means the counts fit; it does not show that the relationship is meant.

- [Pipeline optional lookup policy](policies/pipeline-optional-lookup-v1.md): passing means that a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
- [Pipeline required lookup policy](policies/pipeline-required-lookup-v1.md): passing means that every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.

