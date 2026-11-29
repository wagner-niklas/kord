---
type: reference
title: Database description files
description: The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/card-games/
'@id': references/database-description
'@type': Reference
isPartOf: ./
page: references/database-description.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: benchmark-database-description
lifecycle: accepted
passage:
- '@id': references/database-description#cards-id
  '@type': Passage
  locator: database_description/cards.csv#row=2
  text: 'column: id

    expanded name: unique id number identifying the cards

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 2528bcc100e2ef72209148bf537910bac975e454decddce2651b8523b101b66c
  label: 'Database description files: cards-id'
- '@id': references/database-description#cards-artist
  '@type': Passage
  locator: database_description/cards.csv#row=3
  text: 'column: artist

    description: The name of the artist that illustrated the card art.

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: e8f12c23aed9210fab22ddc1c6f0e00b25a1718fa1fe099d817b0fa7d6173c19
  label: 'Database description files: cards-artist'
- '@id': references/database-description#cards-asciiname
  '@type': Passage
  locator: database_description/cards.csv#row=4
  text: 'column: asciiName

    expanded name: ascii Name

    description: The ASCII(opens new window) (Basic/128) code formatted card name with no special unicode characters.

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 418a30263a7bf1ec864b6556a3d0f122e92a22b18e1862a5bf878be776be54ab
  label: 'Database description files: cards-asciiname'
- '@id': references/database-description#cards-availability
  '@type': Passage
  locator: database_description/cards.csv#row=5
  text: 'column: availability

    description: A list of the card''s available printing types.

    data format: text

    value description: "arena", "dreamcast", "mtgo", "paper", "shandalar"'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: f48b7c654dc7325253e57e3f09bebe0c3f9408b78eb771467d6cec2e567d6bd2
  label: 'Database description files: cards-availability'
- '@id': references/database-description#cards-bordercolor
  '@type': Passage
  locator: database_description/cards.csv#row=6
  text: 'column: borderColor

    expanded name: border Color

    description: The color of the card border.

    data format: text

    value description: "black", "borderless", "gold", "silver", "white"'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 9af74a08c65091ab964b496a0f97a2335d88196e1f503755498903f5160459cc
  label: 'Database description files: cards-bordercolor'
- '@id': references/database-description#cards-cardkingdomfoilid
  '@type': Passage
  locator: database_description/cards.csv#row=7
  text: 'column: cardKingdomFoilId

    expanded name: card Kingdom Foil Id

    description: card Kingdom Foil Id

    data format: text

    value description: commonsense evidence:

    cardKingdomFoilId, when paired with cardKingdomId that is not Null, is incredibly powerful.'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 56c64cd5dba56d568e86f8d260431f521490c3d416c84beb15498e6f2c847df4
  label: 'Database description files: cards-cardkingdomfoilid'
- '@id': references/database-description#cards-cardkingdomid
  '@type': Passage
  locator: database_description/cards.csv#row=8
  text: 'column: cardKingdomId

    expanded name: card Kingdom Id

    description: card Kingdom Id

    data format: text

    value description: A list of all the colors in the color indicator'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 1863ab4a5d53796a95aec8e43c8b6af98e8fa6fc081fb7eced88cd22a49af87e
  label: 'Database description files: cards-cardkingdomid'
- '@id': references/database-description#cards-coloridentity
  '@type': Passage
  locator: database_description/cards.csv#row=9
  text: 'column: colorIdentity

    expanded name: color Identity

    description: A list of all the colors found in manaCost, colorIndicator, and text

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 34cea2a066ced65d4b92e58d4f76a2fd1799ccf47449eee206be505f7bd25aee
  label: 'Database description files: cards-coloridentity'
- '@id': references/database-description#cards-colorindicator
  '@type': Passage
  locator: database_description/cards.csv#row=10
  text: 'column: colorIndicator

    expanded name: color Indicator

    description: A list of all the colors in the color indicator (The symbol prefixed to a card''s types).

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 17c3e83c80e4edb30d4c9901c2514bc6a28bb1a7ef9fdf1f58e2e65d0163ed0d
  label: 'Database description files: cards-colorindicator'
- '@id': references/database-description#cards-colors
  '@type': Passage
  locator: database_description/cards.csv#row=11
  text: 'column: colors

    description: A list of all the colors in manaCost and colorIndicator.

    data format: text

    value description: Some cards may not have values, such as cards with "Devoid" in its text.'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 01d2f92c0be795060e865f25404855d8bb3bb8abb79d8d76a4f6b6dcbb196b52
  label: 'Database description files: cards-colors'
- '@id': references/database-description#cards-convertedmanacost
  '@type': Passage
  locator: database_description/cards.csv#row=12
  text: 'column: convertedManaCost

    expanded name: converted Mana Cost

    description: The converted mana cost of the card. Use the manaValue property.

    data format: real

    value description: if value is higher, it means that this card cost more converted mana'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 1ef5ed8e0817bbe7737b93d9a56e7f313570ff8b6744dc2d6a27b4bab66f6371
  label: 'Database description files: cards-convertedmanacost'
- '@id': references/database-description#cards-dueldeck
  '@type': Passage
  locator: database_description/cards.csv#row=13
  text: 'column: duelDeck

    expanded name: duel Deck

    description: The indicator for which duel deck the card is in.

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: b986f9aca7e235addf16fd0f99f5feaf37bdf2e379c873f7ad174d6e069e24a3
  label: 'Database description files: cards-dueldeck'
- '@id': references/database-description#cards-edhrecrank
  '@type': Passage
  locator: database_description/cards.csv#row=14
  text: 'column: edhrecRank

    expanded name: rec Rank in edh

    description: The card rank on EDHRec

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 4dde32d5537bff136d0a22f5d1561efcf6520e5b4fcee73cf2a9534685be3f57
  label: 'Database description files: cards-edhrecrank'
- '@id': references/database-description#cards-faceconvertedmanacost
  '@type': Passage
  locator: database_description/cards.csv#row=15
  text: 'column: faceConvertedManaCost

    expanded name: face Converted Mana Cost

    description: The converted mana cost or mana value for the face for either half or part of the card.

    data format: real

    value description: if value is higher, it means that this card cost more converted mana for the face'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 185c7e9718f5b5e38f878e8b5793a696300caa4a0cb13e590a682b914927258f
  label: 'Database description files: cards-faceconvertedmanacost'
- '@id': references/database-description#cards-facename
  '@type': Passage
  locator: database_description/cards.csv#row=16
  text: 'column: faceName

    expanded name: face Name

    description: The name on the face of the card.

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 8a0e40f150e6edaea0638d4de3edeb5ba3635cecaedfb2ef78e9734074e120f4
  label: 'Database description files: cards-facename'
- '@id': references/database-description#cards-flavorname
  '@type': Passage
  locator: database_description/cards.csv#row=17
  text: 'column: flavorName

    expanded name: flavor Name

    description: The promotional card name printed above the true card name on special cards that has no game function.

    data format: text

    value description: The promotional card name printed above the true card name on special cards that has no game function.'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: a2ff35cbe66484e2261c79099a7335a1d1cadb38085bc0584aea084a8b1b9c3b
  label: 'Database description files: cards-flavorname'
- '@id': references/database-description#cards-flavortext
  '@type': Passage
  locator: database_description/cards.csv#row=18
  text: 'column: flavorText

    expanded name: flavor Text

    description: The italicized text found below the rules text that has no game function.

    data format: text

    value description: The italicized text found below the rules text that has no game function.'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 898663c5401f41d39dc6099399a3b7f35e67f2ded9e67300b50980cf4e14e521
  label: 'Database description files: cards-flavortext'
- '@id': references/database-description#cards-frameeffects
  '@type': Passage
  locator: database_description/cards.csv#row=19
  text: 'column: frameEffects

    expanded name: frame Effects

    description: The visual frame effects.

    data format: text

    value description: "colorshifted", "companion", "compasslanddfc", "devoid", "draft", "etched", "extendedart", "fullart", "inverted", "legendary", "lesson", "miracle", "mooneldrazidfc", "nyxtouched", "originpwdfc", "showcase", "snow", "sunmoondfc", "textless", "tombstone", "waxingandwaningmoondfc"'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: b89ed944ca14037ee376e1e9e8070ede379add213fbf342de12ad216302a1ea0
  label: 'Database description files: cards-frameeffects'
- '@id': references/database-description#cards-frameversion
  '@type': Passage
  locator: database_description/cards.csv#row=20
  text: 'column: frameVersion

    expanded name: frame Version

    description: The version of the card frame style.

    data format: text

    value description: "1993", "1997", "2003", "2015", "future"'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: d0544337c7d0096b8fb722fe1ae37d95624b9fadff564390dc74e8fe93204df0
  label: 'Database description files: cards-frameversion'
- '@id': references/database-description#cards-hand
  '@type': Passage
  locator: database_description/cards.csv#row=21
  text: "column: hand\ndescription: The starting maximum hand size total modifier.\ndata format: text\nvalue description: A + or - character precedes an integer. \ncommonsense evidence:\npositive maximum hand size: +1, +2, ....\nnegative maximum hand size: -1, ....\nneural maximum hand size: 0...."
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 4ba9a093d4869c2ad1acb0ab58b70460485fc5e06b0d9b2620c6c789c3ebaa40
  label: 'Database description files: cards-hand'
- '@id': references/database-description#cards-hasalternativedecklimit
  '@type': Passage
  locator: database_description/cards.csv#row=22
  text: 'column: hasAlternativeDeckLimit

    expanded name: has Alternative Deck Limit

    description: If the card allows a value other than 4 copies in a deck.

    data format: integer

    value description: 0: disallow 1: allow'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 3f0d4530dff383c20e0511bd369b0b8e169474efa9e87f6a5a5a15a76c7805a7
  label: 'Database description files: cards-hasalternativedecklimit'
- '@id': references/database-description#cards-hascontentwarning
  '@type': Passage
  locator: database_description/cards.csv#row=23
  text: 'column: hasContentWarning

    expanded name: has Content Warning

    description: If the card marked by Wizards of the Coast (opens new window) for having sensitive content. See this official article (opens new window) for more information.

    data format: integer

    value description: 0: doesn''t have 1: has sensitve content or Wizards of the Coast

    commonsense evidence:

    Cards with this property may have missing or degraded properties and values.'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: b937a9cbd21b3fbfdf2f64eca57055c7c9af494d91547216eb8713ed4d15b47c
  label: 'Database description files: cards-hascontentwarning'
- '@id': references/database-description#cards-hasfoil
  '@type': Passage
  locator: database_description/cards.csv#row=24
  text: 'column: hasFoil

    expanded name: has Foil

    description: If the card can be found in foil

    data format: integer

    value description: 0: cannot be found 1: can be found'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 32e05aa64f39e58cee34da06e2ee5ad5325d9dbeb43166ff48ee2c1231b43f8d
  label: 'Database description files: cards-hasfoil'
- '@id': references/database-description#cards-hasnonfoil
  '@type': Passage
  locator: database_description/cards.csv#row=25
  text: 'column: hasNonFoil

    expanded name: has Non Foil

    description: If the card can be found in non-foil

    data format: integer

    value description: 0: cannot be found 1: can be found'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 7a78a5882ff7d8df8cacde214f234e765c722c490ac3add005140d2f650170d4
  label: 'Database description files: cards-hasnonfoil'
- '@id': references/database-description#cards-isalternative
  '@type': Passage
  locator: database_description/cards.csv#row=26
  text: 'column: isAlternative

    expanded name: is Alternative

    description: If the card is an alternate variation to an original printing

    data format: integer

    value description: 0: is not 1: is'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 6acd1dca43942b6068eef5892737549a97c1063b5bf0ee1cfe4669f1f2ef87a1
  label: 'Database description files: cards-isalternative'
- '@id': references/database-description#cards-isfullart
  '@type': Passage
  locator: database_description/cards.csv#row=27
  text: 'column: isFullArt

    expanded name: is Full Art

    description: If the card has full artwork.

    data format: integer

    value description: 0: doesn''t have, 1: has full artwork'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: fa0c57167cde36ff71c49da4ec8de7ff02ecccedd488947b9e7aa498ddd3d1a2
  label: 'Database description files: cards-isfullart'
- '@id': references/database-description#cards-isonlineonly
  '@type': Passage
  locator: database_description/cards.csv#row=28
  text: 'column: isOnlineOnly

    expanded name: is Online Only

    description: If the card is only available in online game variations.

    data format: integer

    value description: 0: is not 1: is'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 0fb8bc8f5ce75ce0eb71f945875769f63509bcb8058595fa7cee7161a1b2555a
  label: 'Database description files: cards-isonlineonly'
- '@id': references/database-description#cards-isoversized
  '@type': Passage
  locator: database_description/cards.csv#row=29
  text: 'column: isOversized

    expanded name: is Oversized

    description: If the card is oversized.

    data format: integer

    value description: 0: is not 1: is'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 35446274027129cffdeda856e0fd0cb82174180673c9270c0a94bc41b4fe08c4
  label: 'Database description files: cards-isoversized'
- '@id': references/database-description#cards-ispromo
  '@type': Passage
  locator: database_description/cards.csv#row=30
  text: 'column: isPromo

    expanded name: is Promotion

    description: If the card is a promotional printing.

    data format: integer

    value description: 0: is not 1: is'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: af0a2fc03afda29598b695eb767cb32b3f29a127b827c5da59427e845e1cc1a3
  label: 'Database description files: cards-ispromo'
- '@id': references/database-description#cards-isreprint
  '@type': Passage
  locator: database_description/cards.csv#row=31
  text: 'column: isReprint

    expanded name: is Reprint

    description: If the card has been reprinted.

    data format: integer

    value description: 0: has not 1: has not been'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 63118a65353c25b0aa310a4fbf84f089475eefa7400e0120f6ab55acbf50f4f6
  label: 'Database description files: cards-isreprint'
- '@id': references/database-description#cards-isreserved
  '@type': Passage
  locator: database_description/cards.csv#row=32
  text: 'column: isReserved

    expanded name: is Reserved

    description: If the card is on the Magic: The Gathering Reserved List (opens new window)

    data format: integer

    value description: If the card is on the Magic, it will appear in The Gathering Reserved List'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: e13e78fb24a02e9eaee148da416e34b6a3c293bc808d9a9b1f8f893d527dd380
  label: 'Database description files: cards-isreserved'
- '@id': references/database-description#cards-isstarter
  '@type': Passage
  locator: database_description/cards.csv#row=33
  text: 'column: isStarter

    expanded name: is Starter

    description: If the card is found in a starter deck such as Planeswalker/Brawl decks.

    data format: integer

    value description: 0: is not 1: is'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 049cb329185842cc5d86efed78ed5c1abfced2b51743814bbf09b6d2a0c9bd44
  label: 'Database description files: cards-isstarter'
- '@id': references/database-description#cards-isstoryspotlight
  '@type': Passage
  locator: database_description/cards.csv#row=34
  text: 'column: isStorySpotlight

    expanded name: is Story Spotlight

    description: If the card is a Story Spotlight card.

    data format: integer

    value description: 0: is not 1: is'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: cbff907987f11c9053c43ee9829d3e1dc55be89d5f520ad03887124abece3f84
  label: 'Database description files: cards-isstoryspotlight'
- '@id': references/database-description#cards-istextless
  '@type': Passage
  locator: database_description/cards.csv#row=35
  text: 'column: isTextless

    expanded name: is Text less

    description: If the card does not have a text box.

    data format: integer

    value description: commonsense evidence:

    0: has a text box;

    1: doesn''t have a text box;'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: b6626c4a2af6a7ab5ebcff08ed8509e623f23e2741ae78d2cdd5bfb38917d3f6
  label: 'Database description files: cards-istextless'
- '@id': references/database-description#cards-istimeshifted
  '@type': Passage
  locator: database_description/cards.csv#row=36
  text: 'column: isTimeshifted

    expanded name: is Time shifted

    description: If the card is time shifted

    data format: integer

    value description: commonsense evidence:

    If the card is "timeshifted", a feature of certain sets where a card will have a different frameVersion.'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 5f230935073a6be66aa93dc8d9118adecdb0435fc2fb45636e227a9917fb3ee7
  label: 'Database description files: cards-istimeshifted'
- '@id': references/database-description#cards-keywords
  '@type': Passage
  locator: database_description/cards.csv#row=37
  text: 'column: keywords

    description: A list of keywords found on the card.

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 88957d68d3b0a97044e44537765d4811e64abb45a61260dd88450b84bf681ee9
  label: 'Database description files: cards-keywords'
- '@id': references/database-description#cards-layout
  '@type': Passage
  locator: database_description/cards.csv#row=38
  text: 'column: layout

    description: The type of card layout. For a token card, this will be "token"

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 8be76d6e1684e40ecb761ba77e1226a9bba4369636bbaad110972e3541910c45
  label: 'Database description files: cards-layout'
- '@id': references/database-description#cards-leadershipskills
  '@type': Passage
  locator: database_description/cards.csv#row=39
  text: 'column: leadershipSkills

    expanded name: leadership Skills

    description: A list of formats the card is legal to be a commander in

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: cb5f6ff46dcae30b3c1139da0a44da50fe1e2c5b646c1861088f75243a0c9718
  label: 'Database description files: cards-leadershipskills'
- '@id': references/database-description#cards-life
  '@type': Passage
  locator: database_description/cards.csv#row=40
  text: 'column: life

    description: The starting life total modifier. A plus or minus character precedes an integer.

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 2c0b39dc6dc2b64434b6019b7369da53aaecc4f2d4f5c3d90f9056fca163df34
  label: 'Database description files: cards-life'
- '@id': references/database-description#cards-loyalty
  '@type': Passage
  locator: database_description/cards.csv#row=41
  text: 'column: loyalty

    description: The starting loyalty value of the card.

    data format: text

    value description: Used only on cards with "Planeswalker" in its types. empty means unkown'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: f33281c1736cadcdb624026ce57d6662da15dfeefdb935d375a7de43d0bd723d
  label: 'Database description files: cards-loyalty'
- '@id': references/database-description#cards-manacost
  '@type': Passage
  locator: database_description/cards.csv#row=42
  text: 'column: manaCost

    expanded name: mana Cost

    description: The mana cost of the card wrapped in brackets for each value.

    data format: text

    value description: commonsense evidence:

    manaCost is unconverted mana cost'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 842a4f9ef4679b17c19cc2b9fdaaff9c8c0f2fd64db0ffad0c77bda290d03386
  label: 'Database description files: cards-manacost'
- '@id': references/database-description#cards-mcmid
  '@type': Passage
  locator: database_description/cards.csv#row=43
  text: 'column: mcmId

    data format: text

    value description: NOT USEFUL'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: a355b0e0c84aeab2c835bfd6d14caf622c0bcfa696cd30654f88c725b500b69d
  label: 'Database description files: cards-mcmid'
- '@id': references/database-description#cards-mcmmetaid
  '@type': Passage
  locator: database_description/cards.csv#row=44
  text: 'column: mcmMetaId

    data format: text

    value description: NOT USEFUL'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: fa6efcb24ad17dd40038e838bfa1f26c9332aac5bfe79fd03b02d8cb3ac934f8
  label: 'Database description files: cards-mcmmetaid'
- '@id': references/database-description#cards-mtgarenaid
  '@type': Passage
  locator: database_description/cards.csv#row=45
  text: 'column: mtgArenaId

    data format: text

    value description: NOT USEFUL'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 6a461dfe68888865cddb13318726053923c2b4742c28a0f03516b0532f814be1
  label: 'Database description files: cards-mtgarenaid'
- '@id': references/database-description#cards-mtgjsonv4id
  '@type': Passage
  locator: database_description/cards.csv#row=46
  text: 'column: mtgjsonV4Id

    data format: text

    value description: NOT USEFUL'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: efd662b4aafe2f068754b6f450ccd846bbf3f669fd906137a69b390edc63698b
  label: 'Database description files: cards-mtgjsonv4id'
- '@id': references/database-description#cards-mtgofoilid
  '@type': Passage
  locator: database_description/cards.csv#row=47
  text: 'column: mtgoFoilId

    data format: text

    value description: NOT USEFUL'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 1fb545cf5c8bd48b1942974414d4c5b0fab5059284c25efd1e9f802d772815b3
  label: 'Database description files: cards-mtgofoilid'
- '@id': references/database-description#cards-mtgoid
  '@type': Passage
  locator: database_description/cards.csv#row=48
  text: 'column: mtgoId

    data format: text

    value description: NOT USEFUL'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 12d0e3d931f95cad16d482e9f51dab4c5cab107d97c8b1af70e106d232df81d1
  label: 'Database description files: cards-mtgoid'
- '@id': references/database-description#cards-multiverseid
  '@type': Passage
  locator: database_description/cards.csv#row=49
  text: 'column: multiverseId

    data format: text

    value description: NOT USEFUL'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 3fa0919f97c5697903f1f1c1b96b87922512c9f85640632faaedcb582d5006b4
  label: 'Database description files: cards-multiverseid'
- '@id': references/database-description#cards-name
  '@type': Passage
  locator: database_description/cards.csv#row=50
  text: 'column: name

    description: The name of the card.

    data format: text

    value description: Cards with multiple faces, like "Split" and "Meld" cards are given a delimiter.'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: c347d455a35e32948124208ff8f20a99b611606afb218779efdf0cf4b344a13a
  label: 'Database description files: cards-name'
- '@id': references/database-description#cards-number
  '@type': Passage
  locator: database_description/cards.csv#row=51
  text: 'column: number

    description: The number of the card

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: dc8557141038ae5a30462004cd2a52a6293c906bf572416d4c5d4621999e1d30
  label: 'Database description files: cards-number'
- '@id': references/database-description#cards-originalreleasedate
  '@type': Passage
  locator: database_description/cards.csv#row=52
  text: 'column: originalReleaseDate

    description: original Release Date

    data format: text

    value description: The original release date in ISO 8601(opens new window) format for a promotional card printed outside of a cycle window, such as Secret Lair Drop promotions.'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 96e69b894ccf047a37cdcd86e073534ae123fcd9deedb319148d8ef9d4437467
  label: 'Database description files: cards-originalreleasedate'
- '@id': references/database-description#cards-originaltext
  '@type': Passage
  locator: database_description/cards.csv#row=53
  text: 'column: originalText

    description: original Text

    data format: text

    value description: The text on the card as originally printed.'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 3eb594edd6e22a401d590cc691e333a0f92f90952087199a9cd2f0594efa69fb
  label: 'Database description files: cards-originaltext'
- '@id': references/database-description#cards-originaltype
  '@type': Passage
  locator: database_description/cards.csv#row=54
  text: 'column: originalType

    description: original Type

    data format: text

    value description: The type of the card as originally printed. Includes any supertypes and subtypes.'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: e46eed554df761bf95cfcf77ba2124503df26a340ccfd838a86a37056a18bb65
  label: 'Database description files: cards-originaltype'
- '@id': references/database-description#cards-otherfaceids
  '@type': Passage
  locator: database_description/cards.csv#row=55
  text: 'column: otherFaceIds

    description: other Face Ids

    data format: text

    value description: A list of card UUID''s to this card''s counterparts, such as transformed or melded faces.'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 014d5e2c4fa2107b60eed89655256f2ec878f5eb3a6ff05a021c6bdf26197189
  label: 'Database description files: cards-otherfaceids'
- '@id': references/database-description#cards-power
  '@type': Passage
  locator: database_description/cards.csv#row=56
  text: 'column: power

    description: The power of the card.

    data format: text

    value description: commonsense evidence:

    ∞ means infinite power

    null or * refers to unknown power'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 3910c88c34f55536156710f753cdccac96142a25fa68545d8919e71929c56558
  label: 'Database description files: cards-power'
- '@id': references/database-description#cards-printings
  '@type': Passage
  locator: database_description/cards.csv#row=57
  text: 'column: printings

    description: A list of set printing codes the card was printed in, formatted in uppercase.

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 50dd012bf348fbabaf8545989c98e563bd0f0ad80b0d930fe25efeb7b3916715
  label: 'Database description files: cards-printings'
- '@id': references/database-description#cards-promotypes
  '@type': Passage
  locator: database_description/cards.csv#row=58
  text: 'column: promoTypes

    expanded name: promo Types

    description: A list of promotional types for a card.

    data format: text

    value description: "arenaleague", "boosterfun", "boxtopper", "brawldeck", "bundle", "buyabox", "convention", "datestamped", "draculaseries", "draftweekend", "duels", "event", "fnm", "gameday", "gateway", "giftbox", "gilded", "godzillaseries", "instore", "intropack", "jpwalker", "judgegift", "league", "mediainsert", "neonink", "openhouse", "planeswalkerstamped", "playerrewards", "playpromo", "premiereshop", "prerelease", "promopack", "release", "setpromo", "stamped", "textured", "themepack", "thick", "tourney", "wizardsplaynetwork"'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 02f04f67432d7192a36974d9625922db00cda75358f9e16fd0f3834fb012a56f
  label: 'Database description files: cards-promotypes'
- '@id': references/database-description#cards-purchaseurls
  '@type': Passage
  locator: database_description/cards.csv#row=59
  text: 'column: purchaseUrls

    expanded name: purchase Urls

    description: Links that navigate to websites where the card can be purchased.

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 7d5390a86cd8a58440e0791f4880f3ec457544c25359d6ceda4216bc923c9532
  label: 'Database description files: cards-purchaseurls'
- '@id': references/database-description#cards-rarity
  '@type': Passage
  locator: database_description/cards.csv#row=60
  text: 'column: rarity

    description: The card printing rarity.

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: c95ed1fd738cda2dd33169a9a11f9fcc7165fdc8867be25adf43cadbe3bdbf36
  label: 'Database description files: cards-rarity'
- '@id': references/database-description#cards-scryfallid
  '@type': Passage
  locator: database_description/cards.csv#row=61
  text: 'column: scryfallId

    data format: text

    value description: NOT USEFUL'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 428f89a39b855e6ae4be06570c071316c975ff6fb44dea203c9ca57808e0b01f
  label: 'Database description files: cards-scryfallid'
- '@id': references/database-description#cards-scryfallillustrationid
  '@type': Passage
  locator: database_description/cards.csv#row=62
  text: 'column: scryfallIllustrationId

    data format: text

    value description: NOT USEFUL'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: d97f05ae39bb5b564e775cb10ffffec6374ac15abc9c341814fe776e9471c9d4
  label: 'Database description files: cards-scryfallillustrationid'
- '@id': references/database-description#cards-scryfalloracleid
  '@type': Passage
  locator: database_description/cards.csv#row=63
  text: 'column: scryfallOracleId

    data format: text

    value description: NOT USEFUL'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 79b5e1e343fac923247273b72882c8ef8507a86b6333fee4ed95ac6758382dd4
  label: 'Database description files: cards-scryfalloracleid'
- '@id': references/database-description#cards-setcode
  '@type': Passage
  locator: database_description/cards.csv#row=64
  text: 'column: setCode

    expanded name: Set Code

    description: The set printing code that the card is from.

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 6f625d026dea6785e9cc3e4b8a830e37a12821c5fe7e02926665245e84a88894
  label: 'Database description files: cards-setcode'
- '@id': references/database-description#cards-side
  '@type': Passage
  locator: database_description/cards.csv#row=65
  text: 'column: side

    description: The identifier of the card side.

    data format: text

    value description: Used on cards with multiple faces on the same card.

    commonsense evidence:

    if this value is empty, then it means this card doesn''t have multiple faces on the same card.'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: d0606adb8bdde42665ff084c160f1f0de4f9b4d65c41e18020c072283176f8b2
  label: 'Database description files: cards-side'
- '@id': references/database-description#cards-subtypes
  '@type': Passage
  locator: database_description/cards.csv#row=66
  text: 'column: subtypes

    description: A list of card subtypes found after em-dash.

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: a3a4814199f7439aac8611cd14ce73889899698e2df2ca924fcb314824d04975
  label: 'Database description files: cards-subtypes'
- '@id': references/database-description#cards-supertypes
  '@type': Passage
  locator: database_description/cards.csv#row=67
  text: 'column: supertypes

    expanded name: super types

    description: A list of card supertypes found before em-dash.

    data format: text

    value description: commonsense evidence:

    list of all types should be the union of subtypes and supertypes'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 7216f35eb37f1acf2b1e18c412a0927cff6a32311865baddc4204e52bf39e8df
  label: 'Database description files: cards-supertypes'
- '@id': references/database-description#cards-tcgplayerproductid
  '@type': Passage
  locator: database_description/cards.csv#row=68
  text: 'column: tcgplayerProductId

    expanded name: tcg player ProductId

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 3e4ed8d8bc45da7df80a9fe28a7544a22eac6c0446fe7f128285d20e90c75b81
  label: 'Database description files: cards-tcgplayerproductid'
- '@id': references/database-description#cards-text
  '@type': Passage
  locator: database_description/cards.csv#row=69
  text: 'column: text

    description: The rules text of the card.

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: e18351c81e45f7d3eda37d463e65a6ae7b89d1707d471944a2557eece50d2bed
  label: 'Database description files: cards-text'
- '@id': references/database-description#cards-toughness
  '@type': Passage
  locator: database_description/cards.csv#row=70
  text: 'column: toughness

    description: The toughness of the card.

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 8300602041cbf28d99869285e6a0e90bbcc522f2c8112326c1ef37a84ffcdf02
  label: 'Database description files: cards-toughness'
- '@id': references/database-description#cards-type
  '@type': Passage
  locator: database_description/cards.csv#row=71
  text: 'column: type

    description: The type of the card as visible, including any supertypes and subtypes.

    data format: text

    value description: "Artifact", "Card", "Conspiracy", "Creature", "Dragon", "Dungeon", "Eaturecray", "Elemental", "Elite", "Emblem", "Enchantment", "Ever", "Goblin", "Hero", "Instant", "Jaguar", "Knights", "Land", "Phenomenon", "Plane", "Planeswalker", "Scariest", "Scheme", "See", "Sorcery", "Sticker", "Summon", "Token", "Tribal", "Vanguard", "Wolf", "You’ll", "instant"'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 66b1e6da9bc7b86002a20fd8c29b141a2110aeab3c501dc7f4f2e4283aee70b2
  label: 'Database description files: cards-type'
- '@id': references/database-description#cards-types
  '@type': Passage
  locator: database_description/cards.csv#row=72
  text: 'column: types

    description: A list of all card types of the card, including Un‑sets and gameplay variants.

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 19c9e2552769d2b7528e020070300652dd032c7fcfa327cbcd7893fcab440e07
  label: 'Database description files: cards-types'
- '@id': references/database-description#cards-uuid
  '@type': Passage
  locator: database_description/cards.csv#row=73
  text: 'column: uuid

    description: The universal unique identifier (v5) generated by MTGJSON. Each entry is unique.

    data format: text

    value description: NOT USEFUL'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 5d5ff1ff3d7faf05413b1704a62e1fafca3d8f09e94ca340eadf194f038ddc70
  label: 'Database description files: cards-uuid'
- '@id': references/database-description#cards-variations
  '@type': Passage
  locator: database_description/cards.csv#row=74
  text: 'column: variations

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: ae8a03dea08b0e1793dade595b634f52a4651b1102dd64c9d090952e845772d3
  label: 'Database description files: cards-variations'
- '@id': references/database-description#cards-watermark
  '@type': Passage
  locator: database_description/cards.csv#row=75
  text: 'column: watermark

    description: The name of the watermark on the card.

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23
  passageSha256: 3a2a4ed3521546a914e21689fef11d29edb96cff253f6ed799ea977144663116
  label: 'Database description files: cards-watermark'
- '@id': references/database-description#foreign-data-id
  '@type': Passage
  locator: database_description/foreign_data.csv#row=2
  text: 'column: id

    description: unique id number identifying this row of data

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: ac254726eeb2d0fd574ec64bac31617ac233842623f692469b7569febe9f3310
  passageSha256: 6a3e8d29de6f9930c566ba3a4a518fa1fd6625d5b396a895ae94630cb721fa76
  label: 'Database description files: foreign-data-id'
- '@id': references/database-description#foreign-data-flavortext
  '@type': Passage
  locator: database_description/foreign_data.csv#row=3
  text: 'column: flavorText

    expanded name: flavor Text

    description: The foreign flavor text of the card.

    data format: text'
  textKind: csv-row-fields
  sourceVersion: ac254726eeb2d0fd574ec64bac31617ac233842623f692469b7569febe9f3310
  passageSha256: f111d5e2cfe0105e2cb35637040141503e1825fcecb2d17fcc9046876a8485db
  label: 'Database description files: foreign-data-flavortext'
- '@id': references/database-description#foreign-data-language
  '@type': Passage
  locator: database_description/foreign_data.csv#row=4
  text: 'column: language

    description: The foreign language of card.

    data format: text'
  textKind: csv-row-fields
  sourceVersion: ac254726eeb2d0fd574ec64bac31617ac233842623f692469b7569febe9f3310
  passageSha256: de79981eb15d69d73e198d2b40a7016311de1d7abbfc5f5ba7fcde4c4ebba269
  label: 'Database description files: foreign-data-language'
- '@id': references/database-description#foreign-data-multiverseid
  '@type': Passage
  locator: database_description/foreign_data.csv#row=5
  text: 'column: multiverseid

    description: The foreign multiverse identifier of the card.

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: ac254726eeb2d0fd574ec64bac31617ac233842623f692469b7569febe9f3310
  passageSha256: f78a4e68d1a8677c676e21e5535a43d1a39e111f12a06ce5f50759aa88148106
  label: 'Database description files: foreign-data-multiverseid'
- '@id': references/database-description#foreign-data-name
  '@type': Passage
  locator: database_description/foreign_data.csv#row=6
  text: 'column: name

    description: The foreign name of the card.

    data format: text'
  textKind: csv-row-fields
  sourceVersion: ac254726eeb2d0fd574ec64bac31617ac233842623f692469b7569febe9f3310
  passageSha256: 6141ba296f926c851456d9f4bc93b28590d1cbe4028497c2deeaaa0861562d1e
  label: 'Database description files: foreign-data-name'
- '@id': references/database-description#foreign-data-text
  '@type': Passage
  locator: database_description/foreign_data.csv#row=7
  text: 'column: text

    description: The foreign text ruling of the card.

    data format: text'
  textKind: csv-row-fields
  sourceVersion: ac254726eeb2d0fd574ec64bac31617ac233842623f692469b7569febe9f3310
  passageSha256: 25132b1c9f22c7ad5662d04edbad1b2265d15dafb8a05eae5d4775a7e1d656df
  label: 'Database description files: foreign-data-text'
- '@id': references/database-description#foreign-data-type
  '@type': Passage
  locator: database_description/foreign_data.csv#row=8
  text: 'column: type

    description: The foreign type of the card. Includes any supertypes and subtypes.

    data format: text'
  textKind: csv-row-fields
  sourceVersion: ac254726eeb2d0fd574ec64bac31617ac233842623f692469b7569febe9f3310
  passageSha256: e99b63270eb7404bd1a51ee0b5509758775ff3bc61700e21cf3ac79f0ebd8538
  label: 'Database description files: foreign-data-type'
- '@id': references/database-description#foreign-data-uuid
  '@type': Passage
  locator: database_description/foreign_data.csv#row=9
  text: 'column: uuid

    data format: text'
  textKind: csv-row-fields
  sourceVersion: ac254726eeb2d0fd574ec64bac31617ac233842623f692469b7569febe9f3310
  passageSha256: 580a866ed07eebe76dc358306aef0aff10eb7c7122c0e8822f8fb4a8c71dc582
  label: 'Database description files: foreign-data-uuid'
- '@id': references/database-description#legalities-id
  '@type': Passage
  locator: database_description/legalities.csv#row=2
  text: 'column: id

    description: unique id identifying this legality

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 223def1785f0f6f277db07a7881e8938e4314382697da47c080d14b52f1253e9
  passageSha256: 3624369610bea4701170ab7d560d09f35e94dc2ed5c538dfd1aad57963af34a3
  label: 'Database description files: legalities-id'
- '@id': references/database-description#legalities-format
  '@type': Passage
  locator: database_description/legalities.csv#row=3
  text: 'column: format

    description: format of play

    data format: text

    value description: each value refers to different rules to play'
  textKind: csv-row-fields
  sourceVersion: 223def1785f0f6f277db07a7881e8938e4314382697da47c080d14b52f1253e9
  passageSha256: 05cb2f67688a5d222cdaf23046f23627aec49e4279d8c9ed081b89bd6ddc6e21
  label: 'Database description files: legalities-format'
- '@id': references/database-description#legalities-status
  '@type': Passage
  locator: database_description/legalities.csv#row=4
  text: 'column: status

    data format: text

    value description: • legal

    • banned

    • restricted'
  textKind: csv-row-fields
  sourceVersion: 223def1785f0f6f277db07a7881e8938e4314382697da47c080d14b52f1253e9
  passageSha256: 287a55c4f8fd5ccce23e1fc79dcf5c747321b4263c8a9ca612a4c3bd23a5c22c
  label: 'Database description files: legalities-status'
- '@id': references/database-description#legalities-uuid
  '@type': Passage
  locator: database_description/legalities.csv#row=5
  text: 'column: uuid

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 223def1785f0f6f277db07a7881e8938e4314382697da47c080d14b52f1253e9
  passageSha256: 580a866ed07eebe76dc358306aef0aff10eb7c7122c0e8822f8fb4a8c71dc582
  label: 'Database description files: legalities-uuid'
- '@id': references/database-description#rulings-id
  '@type': Passage
  locator: database_description/rulings.csv#row=2
  text: 'column: id

    description: unique id identifying this ruling

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: c50c64dd4d882a17d1a8478cd48b889103a39464c78f3da5dd904fde966bd3d4
  passageSha256: 94476db8e0687525de9396bba03920a1a56b2903410db39a8bf88d38c0681d90
  label: 'Database description files: rulings-id'
- '@id': references/database-description#rulings-date
  '@type': Passage
  locator: database_description/rulings.csv#row=3
  text: 'column: date

    description: date

    data format: date'
  textKind: csv-row-fields
  sourceVersion: c50c64dd4d882a17d1a8478cd48b889103a39464c78f3da5dd904fde966bd3d4
  passageSha256: 761fc6ed3e536896c29cef4dba436e758ab7ff4b0044e6402a57b89af1e64a5f
  label: 'Database description files: rulings-date'
- '@id': references/database-description#rulings-text
  '@type': Passage
  locator: database_description/rulings.csv#row=4
  text: 'column: text

    description: description about this ruling

    data format: text'
  textKind: csv-row-fields
  sourceVersion: c50c64dd4d882a17d1a8478cd48b889103a39464c78f3da5dd904fde966bd3d4
  passageSha256: 3017e8e559ecb7d8b8326f4b3adccc6d15189367fc95e24a332ea0234389c824
  label: 'Database description files: rulings-text'
- '@id': references/database-description#rulings-uuid
  '@type': Passage
  locator: database_description/rulings.csv#row=5
  text: 'column: uuid

    data format: text'
  textKind: csv-row-fields
  sourceVersion: c50c64dd4d882a17d1a8478cd48b889103a39464c78f3da5dd904fde966bd3d4
  passageSha256: 580a866ed07eebe76dc358306aef0aff10eb7c7122c0e8822f8fb4a8c71dc582
  label: 'Database description files: rulings-uuid'
- '@id': references/database-description#set-translations-id
  '@type': Passage
  locator: database_description/set_translations.csv#row=2
  text: 'column: id

    description: unique id identifying this set

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: d6f172ff2add8a399176cdb9ef32a5d60c8cf11186363e6142bb48a09debb2ff
  passageSha256: 1c9fea13e54a612cb9def4933febfc1623567820d7053292439487f7c4720c3a
  label: 'Database description files: set-translations-id'
- '@id': references/database-description#set-translations-language
  '@type': Passage
  locator: database_description/set_translations.csv#row=3
  text: 'column: language

    description: language of this card

    data format: text'
  textKind: csv-row-fields
  sourceVersion: d6f172ff2add8a399176cdb9ef32a5d60c8cf11186363e6142bb48a09debb2ff
  passageSha256: 45d7d0e80a3d9a2760fe0902bbc556c08aa8c8aa996e77d804318f0508ba5ad1
  label: 'Database description files: set-translations-language'
- '@id': references/database-description#set-translations-setcode
  '@type': Passage
  locator: database_description/set_translations.csv#row=4
  text: 'column: setCode

    expanded name: set code

    description: the set code for this set

    data format: text'
  textKind: csv-row-fields
  sourceVersion: d6f172ff2add8a399176cdb9ef32a5d60c8cf11186363e6142bb48a09debb2ff
  passageSha256: 19a83a0e2a0fe898744676ce4f4f49ba12e2e5bebe3295edfbb14699962f0c29
  label: 'Database description files: set-translations-setcode'
- '@id': references/database-description#set-translations-translation
  '@type': Passage
  locator: database_description/set_translations.csv#row=5
  text: 'column: translation

    description: translation of this card

    data format: text'
  textKind: csv-row-fields
  sourceVersion: d6f172ff2add8a399176cdb9ef32a5d60c8cf11186363e6142bb48a09debb2ff
  passageSha256: c8cbca91f4bd49243744f41afa1c3ff52bb18471f21762716451bea93d98f1db
  label: 'Database description files: set-translations-translation'
- '@id': references/database-description#sets-id
  '@type': Passage
  locator: database_description/sets.csv#row=2
  text: 'column: id

    description: unique id identifying this set

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 3679c8051713f1574d40ff6793eaebf590705915d20f086ffe3ee930a4ddbb0e
  passageSha256: 1c9fea13e54a612cb9def4933febfc1623567820d7053292439487f7c4720c3a
  label: 'Database description files: sets-id'
- '@id': references/database-description#sets-basesetsize
  '@type': Passage
  locator: database_description/sets.csv#row=3
  text: 'column: baseSetSize

    expanded name: base Set Size

    description: The number of cards in the set.

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 3679c8051713f1574d40ff6793eaebf590705915d20f086ffe3ee930a4ddbb0e
  passageSha256: 67fe7c9c300531758284ffe80088ce96a285eee41936be8260e502331874a271
  label: 'Database description files: sets-basesetsize'
- '@id': references/database-description#sets-block
  '@type': Passage
  locator: database_description/sets.csv#row=4
  text: 'column: block

    description: The block name the set was in.

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 3679c8051713f1574d40ff6793eaebf590705915d20f086ffe3ee930a4ddbb0e
  passageSha256: a06c2edff5c721b869b204de947ce65d595f8b98e43a9eedff67754e69052280
  label: 'Database description files: sets-block'
- '@id': references/database-description#sets-booster
  '@type': Passage
  locator: database_description/sets.csv#row=5
  text: 'column: booster

    description: A breakdown of possibilities and weights of cards in a booster pack.

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 3679c8051713f1574d40ff6793eaebf590705915d20f086ffe3ee930a4ddbb0e
  passageSha256: e07b50898da48fdc38fd8245733d5b5850393fba2273a646d1f891b39550fffd
  label: 'Database description files: sets-booster'
- '@id': references/database-description#sets-code
  '@type': Passage
  locator: database_description/sets.csv#row=6
  text: 'column: code

    description: The set code for the set.

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 3679c8051713f1574d40ff6793eaebf590705915d20f086ffe3ee930a4ddbb0e
  passageSha256: c5f3146c88c2f3c667e14b2c032d0d01cf9938f1dacb3be484288db5ea1f6319
  label: 'Database description files: sets-code'
- '@id': references/database-description#sets-isfoilonly
  '@type': Passage
  locator: database_description/sets.csv#row=7
  text: 'column: isFoilOnly

    expanded name: is Foil Only

    description: If the set is only available in foil.

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 3679c8051713f1574d40ff6793eaebf590705915d20f086ffe3ee930a4ddbb0e
  passageSha256: d64a6111b7a16d06588e5083c7b7cf635667c498aa8a441ac670ad2fe9b29429
  label: 'Database description files: sets-isfoilonly'
- '@id': references/database-description#sets-isforeignonly
  '@type': Passage
  locator: database_description/sets.csv#row=8
  text: 'column: isForeignOnly

    expanded name: is Foreign Only

    description: If the set is available only outside the United States of America.

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 3679c8051713f1574d40ff6793eaebf590705915d20f086ffe3ee930a4ddbb0e
  passageSha256: d6d67b30792035d274516adc9a59c7e9c1e819b5a38187bc50db411470e9e454
  label: 'Database description files: sets-isforeignonly'
- '@id': references/database-description#sets-isnonfoilonly
  '@type': Passage
  locator: database_description/sets.csv#row=9
  text: 'column: isNonFoilOnly

    expanded name: is Non Foil Only

    description: If the set is only available in non-foil.

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 3679c8051713f1574d40ff6793eaebf590705915d20f086ffe3ee930a4ddbb0e
  passageSha256: 227bba4cc7babaaeddbcef21c7a789defd9066c22f5a44fc5a10eecc70578671
  label: 'Database description files: sets-isnonfoilonly'
- '@id': references/database-description#sets-isonlineonly
  '@type': Passage
  locator: database_description/sets.csv#row=10
  text: 'column: isOnlineOnly

    expanded name: is Online Only

    description: If the set is only available in online game variations.

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 3679c8051713f1574d40ff6793eaebf590705915d20f086ffe3ee930a4ddbb0e
  passageSha256: 6b47d3d2f115b524c4ad6cb7b64ddc951b04251b32b7448b7dadb3242c811fa5
  label: 'Database description files: sets-isonlineonly'
- '@id': references/database-description#sets-ispartialpreview
  '@type': Passage
  locator: database_description/sets.csv#row=11
  text: 'column: isPartialPreview

    expanded name: is Partial Preview

    description: If the set is still in preview (spoiled). Preview sets do not have complete data.

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 3679c8051713f1574d40ff6793eaebf590705915d20f086ffe3ee930a4ddbb0e
  passageSha256: 74c53ee4ed550fd5b041027dcb353a37c22059853cd7c53011840e3865791178
  label: 'Database description files: sets-ispartialpreview'
- '@id': references/database-description#sets-keyrunecode
  '@type': Passage
  locator: database_description/sets.csv#row=12
  text: 'column: keyruneCode

    expanded name: keyrune Code

    description: The matching Keyrune code for set image icons.

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 3679c8051713f1574d40ff6793eaebf590705915d20f086ffe3ee930a4ddbb0e
  passageSha256: adb6b14f1bf77e27650414b5b59720d0501211b722133dc3e8609cee3e02faa4
  label: 'Database description files: sets-keyrunecode'
- '@id': references/database-description#sets-mcmid
  '@type': Passage
  locator: database_description/sets.csv#row=13
  text: 'column: mcmId

    expanded name: magic card market id

    description: The Magic Card Marketset identifier.

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 3679c8051713f1574d40ff6793eaebf590705915d20f086ffe3ee930a4ddbb0e
  passageSha256: 7fc896c77c2d60f7d3899178f714ba87fede162abfdb16b31427d12f311e797e
  label: 'Database description files: sets-mcmid'
- '@id': references/database-description#sets-mcmidextras
  '@type': Passage
  locator: database_description/sets.csv#row=14
  text: 'column: mcmIdExtras

    expanded name: magic card market ID Extras

    description: The split Magic Card Market set identifier if a set is printed in two sets. This identifier represents the second set''s identifier.

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 3679c8051713f1574d40ff6793eaebf590705915d20f086ffe3ee930a4ddbb0e
  passageSha256: 5fe401f69f5e6321fcceeb71b45b8bf8d135cacc8087633564b91f650f0899b3
  label: 'Database description files: sets-mcmidextras'
- '@id': references/database-description#sets-mcmname
  '@type': Passage
  locator: database_description/sets.csv#row=15
  text: 'column: mcmName

    expanded name: magic card market name

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 3679c8051713f1574d40ff6793eaebf590705915d20f086ffe3ee930a4ddbb0e
  passageSha256: c03c93fd148552df8f7a430b8aa47b20679857f594c91e940329f45540b4faba
  label: 'Database description files: sets-mcmname'
- '@id': references/database-description#sets-mtgocode
  '@type': Passage
  locator: database_description/sets.csv#row=16
  text: 'column: mtgoCode

    expanded name: magic the gathering online code

    description: The set code for the set as it appears on Magic: The Gathering Online

    data format: text

    value description: commonsense evidence:

    if the value is null or empty, then it doesn''t appear on Magic: The Gathering Online'
  textKind: csv-row-fields
  sourceVersion: 3679c8051713f1574d40ff6793eaebf590705915d20f086ffe3ee930a4ddbb0e
  passageSha256: 30a29697376c2fef97c467d4c1287ac93a5eacff8588e0b5cd4f598185a99ab5
  label: 'Database description files: sets-mtgocode'
- '@id': references/database-description#sets-name
  '@type': Passage
  locator: database_description/sets.csv#row=17
  text: 'column: name

    description: The name of the set.

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 3679c8051713f1574d40ff6793eaebf590705915d20f086ffe3ee930a4ddbb0e
  passageSha256: b7962d702171092266c1608c55aeae76ae5b6d069c77f888609f3a9a166201fe
  label: 'Database description files: sets-name'
- '@id': references/database-description#sets-parentcode
  '@type': Passage
  locator: database_description/sets.csv#row=18
  text: 'column: parentCode

    expanded name: parent Code

    description: The parent set code for set variations like promotions, guild kits, etc.

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 3679c8051713f1574d40ff6793eaebf590705915d20f086ffe3ee930a4ddbb0e
  passageSha256: f30f0b974af2f4744300a52fd98ae7342d40e446087734865ae0abdc7e0b0f74
  label: 'Database description files: sets-parentcode'
- '@id': references/database-description#sets-releasedate
  '@type': Passage
  locator: database_description/sets.csv#row=19
  text: 'column: releaseDate

    expanded name: release Date

    description: The release date in ISO 8601 format for the set.

    data format: date'
  textKind: csv-row-fields
  sourceVersion: 3679c8051713f1574d40ff6793eaebf590705915d20f086ffe3ee930a4ddbb0e
  passageSha256: c3f956af240ac21977ceaa445e4dd7fb7f5369590dc86eff8365a52222f4f98c
  label: 'Database description files: sets-releasedate'
- '@id': references/database-description#sets-tcgplayergroupid
  '@type': Passage
  locator: database_description/sets.csv#row=20
  text: 'column: tcgplayerGroupId

    expanded name: tcg player Group Id

    description: The group identifier of the set on TCGplayer

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 3679c8051713f1574d40ff6793eaebf590705915d20f086ffe3ee930a4ddbb0e
  passageSha256: 0e90bf6a5daa4231051493602109178f8bff9db2356040d9a1e861b3b51d994d
  label: 'Database description files: sets-tcgplayergroupid'
- '@id': references/database-description#sets-totalsetsize
  '@type': Passage
  locator: database_description/sets.csv#row=21
  text: 'column: totalSetSize

    expanded name: total Set Size

    description: The total number of cards in the set, including promotional and related supplemental products but excluding Alchemy modifications - however those cards are included in the set itself.

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 3679c8051713f1574d40ff6793eaebf590705915d20f086ffe3ee930a4ddbb0e
  passageSha256: 32941367731535e849c6b98c5417699cd24a5ff514332224537e3775b5b3109a
  label: 'Database description files: sets-totalsetsize'
- '@id': references/database-description#sets-type
  '@type': Passage
  locator: database_description/sets.csv#row=22
  text: 'column: type

    description: The expansion type of the set.

    data format: text

    value description: "alchemy", "archenemy", "arsenal", "box", "commander", "core", "draft_innovation", "duel_deck", "expansion", "from_the_vault", "funny", "masterpiece", "masters", "memorabilia", "planechase", "premium_deck", "promo", "spellbook", "starter", "token", "treasure_chest", "vanguard"'
  textKind: csv-row-fields
  sourceVersion: 3679c8051713f1574d40ff6793eaebf590705915d20f086ffe3ee930a4ddbb0e
  passageSha256: 1114bcc3d92a0e31a2ad0ea06561cfae696e343356d1a7b922cc6e61b40ba9fa
  label: 'Database description files: sets-type'
prov:wasDerivedFrom:
  '@id': https://drive.google.com/file/d/13VLWIwpw5E3d5DUkMvzw7hvHE67a4XkG/view
  label: BIRD Mini-Dev complete package minidev_0703.zip (2025-07-03)
  sourceFileSha256: aeb211c0e39010bbdae3838bb5e8bd27dc446ed77495b1709f85ccc9bf67f2be
  resource: minidev/MINIDEV/dev_databases/card_games/database_description
snapshot: references/database-snapshot
scopeNote: Description files taken unchanged from BIRD Mini-Dev complete package minidev_0703.zip (2025-07-03) (minidev/MINIDEV/dev_databases/card_games/database_description, archive SHA-256 aeb211c0e39010bbdae3838bb5e8bd27dc446ed77495b1709f85ccc9bf67f2be) and used with BIRD Mini-Dev 2026 SQLite snapshot (Mini-Dev 1024) (snapshot SHA-256 c98bdb57fe7474da798b407785544b9af0daaad5d61fd21e2a73309493bc1227).
---

# Database description files

## Provenance

Description files taken unchanged from BIRD Mini-Dev complete package minidev_0703.zip (2025-07-03) (minidev/MINIDEV/dev_databases/card_games/database_description, archive SHA-256 aeb211c0e39010bbdae3838bb5e8bd27dc446ed77495b1709f85ccc9bf67f2be) and used with BIRD Mini-Dev 2026 SQLite snapshot (Mini-Dev 1024) (snapshot SHA-256 c98bdb57fe7474da798b407785544b9af0daaad5d61fd21e2a73309493bc1227). Source: <https://drive.google.com/file/d/13VLWIwpw5E3d5DUkMvzw7hvHE67a4XkG/view>.

| File | SHA-256 |
|---|---|
| `cards.csv` | `41bc566e91e165f43f7484a1d3d3f17e66094e2c0cc3092829366f6e2f019d23` |
| `foreign_data.csv` | `ac254726eeb2d0fd574ec64bac31617ac233842623f692469b7569febe9f3310` |
| `legalities.csv` | `223def1785f0f6f277db07a7881e8938e4314382697da47c080d14b52f1253e9` |
| `rulings.csv` | `c50c64dd4d882a17d1a8478cd48b889103a39464c78f3da5dd904fde966bd3d4` |
| `set_translations.csv` | `d6f172ff2add8a399176cdb9ef32a5d60c8cf11186363e6142bb48a09debb2ff` |
| `sets.csv` | `3679c8051713f1574d40ff6793eaebf590705915d20f086ffe3ee930a4ddbb0e` |

## cards-id

Locator: `database_description/cards.csv#row=2`

```text
column: id
expanded name: unique id number identifying the cards
data format: integer
```

## cards-artist

Locator: `database_description/cards.csv#row=3`

```text
column: artist
description: The name of the artist that illustrated the card art.
data format: text
```

## cards-asciiname

Locator: `database_description/cards.csv#row=4`

```text
column: asciiName
expanded name: ascii Name
description: The ASCII(opens new window) (Basic/128) code formatted card name with no special unicode characters.
data format: text
```

## cards-availability

Locator: `database_description/cards.csv#row=5`

```text
column: availability
description: A list of the card's available printing types.
data format: text
value description: "arena", "dreamcast", "mtgo", "paper", "shandalar"
```

## cards-bordercolor

Locator: `database_description/cards.csv#row=6`

```text
column: borderColor
expanded name: border Color
description: The color of the card border.
data format: text
value description: "black", "borderless", "gold", "silver", "white"
```

## cards-cardkingdomfoilid

Locator: `database_description/cards.csv#row=7`

```text
column: cardKingdomFoilId
expanded name: card Kingdom Foil Id
description: card Kingdom Foil Id
data format: text
value description: commonsense evidence:
cardKingdomFoilId, when paired with cardKingdomId that is not Null, is incredibly powerful.
```

## cards-cardkingdomid

Locator: `database_description/cards.csv#row=8`

```text
column: cardKingdomId
expanded name: card Kingdom Id
description: card Kingdom Id
data format: text
value description: A list of all the colors in the color indicator
```

## cards-coloridentity

Locator: `database_description/cards.csv#row=9`

```text
column: colorIdentity
expanded name: color Identity
description: A list of all the colors found in manaCost, colorIndicator, and text
data format: text
```

## cards-colorindicator

Locator: `database_description/cards.csv#row=10`

```text
column: colorIndicator
expanded name: color Indicator
description: A list of all the colors in the color indicator (The symbol prefixed to a card's types).
data format: text
```

## cards-colors

Locator: `database_description/cards.csv#row=11`

```text
column: colors
description: A list of all the colors in manaCost and colorIndicator.
data format: text
value description: Some cards may not have values, such as cards with "Devoid" in its text.
```

## cards-convertedmanacost

Locator: `database_description/cards.csv#row=12`

```text
column: convertedManaCost
expanded name: converted Mana Cost
description: The converted mana cost of the card. Use the manaValue property.
data format: real
value description: if value is higher, it means that this card cost more converted mana
```

## cards-dueldeck

Locator: `database_description/cards.csv#row=13`

```text
column: duelDeck
expanded name: duel Deck
description: The indicator for which duel deck the card is in.
data format: text
```

## cards-edhrecrank

Locator: `database_description/cards.csv#row=14`

```text
column: edhrecRank
expanded name: rec Rank in edh
description: The card rank on EDHRec
data format: integer
```

## cards-faceconvertedmanacost

Locator: `database_description/cards.csv#row=15`

```text
column: faceConvertedManaCost
expanded name: face Converted Mana Cost
description: The converted mana cost or mana value for the face for either half or part of the card.
data format: real
value description: if value is higher, it means that this card cost more converted mana for the face
```

## cards-facename

Locator: `database_description/cards.csv#row=16`

```text
column: faceName
expanded name: face Name
description: The name on the face of the card.
data format: text
```

## cards-flavorname

Locator: `database_description/cards.csv#row=17`

```text
column: flavorName
expanded name: flavor Name
description: The promotional card name printed above the true card name on special cards that has no game function.
data format: text
value description: The promotional card name printed above the true card name on special cards that has no game function.
```

## cards-flavortext

Locator: `database_description/cards.csv#row=18`

```text
column: flavorText
expanded name: flavor Text
description: The italicized text found below the rules text that has no game function.
data format: text
value description: The italicized text found below the rules text that has no game function.
```

## cards-frameeffects

Locator: `database_description/cards.csv#row=19`

```text
column: frameEffects
expanded name: frame Effects
description: The visual frame effects.
data format: text
value description: "colorshifted", "companion", "compasslanddfc", "devoid", "draft", "etched", "extendedart", "fullart", "inverted", "legendary", "lesson", "miracle", "mooneldrazidfc", "nyxtouched", "originpwdfc", "showcase", "snow", "sunmoondfc", "textless", "tombstone", "waxingandwaningmoondfc"
```

## cards-frameversion

Locator: `database_description/cards.csv#row=20`

```text
column: frameVersion
expanded name: frame Version
description: The version of the card frame style.
data format: text
value description: "1993", "1997", "2003", "2015", "future"
```

## cards-hand

Locator: `database_description/cards.csv#row=21`

```text
column: hand
description: The starting maximum hand size total modifier.
data format: text
value description: A + or - character precedes an integer. 
commonsense evidence:
positive maximum hand size: +1, +2, ....
negative maximum hand size: -1, ....
neural maximum hand size: 0....
```

## cards-hasalternativedecklimit

Locator: `database_description/cards.csv#row=22`

```text
column: hasAlternativeDeckLimit
expanded name: has Alternative Deck Limit
description: If the card allows a value other than 4 copies in a deck.
data format: integer
value description: 0: disallow 1: allow
```

## cards-hascontentwarning

Locator: `database_description/cards.csv#row=23`

```text
column: hasContentWarning
expanded name: has Content Warning
description: If the card marked by Wizards of the Coast (opens new window) for having sensitive content. See this official article (opens new window) for more information.
data format: integer
value description: 0: doesn't have 1: has sensitve content or Wizards of the Coast
commonsense evidence:
Cards with this property may have missing or degraded properties and values.
```

## cards-hasfoil

Locator: `database_description/cards.csv#row=24`

```text
column: hasFoil
expanded name: has Foil
description: If the card can be found in foil
data format: integer
value description: 0: cannot be found 1: can be found
```

## cards-hasnonfoil

Locator: `database_description/cards.csv#row=25`

```text
column: hasNonFoil
expanded name: has Non Foil
description: If the card can be found in non-foil
data format: integer
value description: 0: cannot be found 1: can be found
```

## cards-isalternative

Locator: `database_description/cards.csv#row=26`

```text
column: isAlternative
expanded name: is Alternative
description: If the card is an alternate variation to an original printing
data format: integer
value description: 0: is not 1: is
```

## cards-isfullart

Locator: `database_description/cards.csv#row=27`

```text
column: isFullArt
expanded name: is Full Art
description: If the card has full artwork.
data format: integer
value description: 0: doesn't have, 1: has full artwork
```

## cards-isonlineonly

Locator: `database_description/cards.csv#row=28`

```text
column: isOnlineOnly
expanded name: is Online Only
description: If the card is only available in online game variations.
data format: integer
value description: 0: is not 1: is
```

## cards-isoversized

Locator: `database_description/cards.csv#row=29`

```text
column: isOversized
expanded name: is Oversized
description: If the card is oversized.
data format: integer
value description: 0: is not 1: is
```

## cards-ispromo

Locator: `database_description/cards.csv#row=30`

```text
column: isPromo
expanded name: is Promotion
description: If the card is a promotional printing.
data format: integer
value description: 0: is not 1: is
```

## cards-isreprint

Locator: `database_description/cards.csv#row=31`

```text
column: isReprint
expanded name: is Reprint
description: If the card has been reprinted.
data format: integer
value description: 0: has not 1: has not been
```

## cards-isreserved

Locator: `database_description/cards.csv#row=32`

```text
column: isReserved
expanded name: is Reserved
description: If the card is on the Magic: The Gathering Reserved List (opens new window)
data format: integer
value description: If the card is on the Magic, it will appear in The Gathering Reserved List
```

## cards-isstarter

Locator: `database_description/cards.csv#row=33`

```text
column: isStarter
expanded name: is Starter
description: If the card is found in a starter deck such as Planeswalker/Brawl decks.
data format: integer
value description: 0: is not 1: is
```

## cards-isstoryspotlight

Locator: `database_description/cards.csv#row=34`

```text
column: isStorySpotlight
expanded name: is Story Spotlight
description: If the card is a Story Spotlight card.
data format: integer
value description: 0: is not 1: is
```

## cards-istextless

Locator: `database_description/cards.csv#row=35`

```text
column: isTextless
expanded name: is Text less
description: If the card does not have a text box.
data format: integer
value description: commonsense evidence:
0: has a text box;
1: doesn't have a text box;
```

## cards-istimeshifted

Locator: `database_description/cards.csv#row=36`

```text
column: isTimeshifted
expanded name: is Time shifted
description: If the card is time shifted
data format: integer
value description: commonsense evidence:
If the card is "timeshifted", a feature of certain sets where a card will have a different frameVersion.
```

## cards-keywords

Locator: `database_description/cards.csv#row=37`

```text
column: keywords
description: A list of keywords found on the card.
data format: text
```

## cards-layout

Locator: `database_description/cards.csv#row=38`

```text
column: layout
description: The type of card layout. For a token card, this will be "token"
data format: text
```

## cards-leadershipskills

Locator: `database_description/cards.csv#row=39`

```text
column: leadershipSkills
expanded name: leadership Skills
description: A list of formats the card is legal to be a commander in
data format: text
```

## cards-life

Locator: `database_description/cards.csv#row=40`

```text
column: life
description: The starting life total modifier. A plus or minus character precedes an integer.
data format: text
```

## cards-loyalty

Locator: `database_description/cards.csv#row=41`

```text
column: loyalty
description: The starting loyalty value of the card.
data format: text
value description: Used only on cards with "Planeswalker" in its types. empty means unkown
```

## cards-manacost

Locator: `database_description/cards.csv#row=42`

```text
column: manaCost
expanded name: mana Cost
description: The mana cost of the card wrapped in brackets for each value.
data format: text
value description: commonsense evidence:
manaCost is unconverted mana cost
```

## cards-mcmid

Locator: `database_description/cards.csv#row=43`

```text
column: mcmId
data format: text
value description: NOT USEFUL
```

## cards-mcmmetaid

Locator: `database_description/cards.csv#row=44`

```text
column: mcmMetaId
data format: text
value description: NOT USEFUL
```

## cards-mtgarenaid

Locator: `database_description/cards.csv#row=45`

```text
column: mtgArenaId
data format: text
value description: NOT USEFUL
```

## cards-mtgjsonv4id

Locator: `database_description/cards.csv#row=46`

```text
column: mtgjsonV4Id
data format: text
value description: NOT USEFUL
```

## cards-mtgofoilid

Locator: `database_description/cards.csv#row=47`

```text
column: mtgoFoilId
data format: text
value description: NOT USEFUL
```

## cards-mtgoid

Locator: `database_description/cards.csv#row=48`

```text
column: mtgoId
data format: text
value description: NOT USEFUL
```

## cards-multiverseid

Locator: `database_description/cards.csv#row=49`

```text
column: multiverseId
data format: text
value description: NOT USEFUL
```

## cards-name

Locator: `database_description/cards.csv#row=50`

```text
column: name
description: The name of the card.
data format: text
value description: Cards with multiple faces, like "Split" and "Meld" cards are given a delimiter.
```

## cards-number

Locator: `database_description/cards.csv#row=51`

```text
column: number
description: The number of the card
data format: text
```

## cards-originalreleasedate

Locator: `database_description/cards.csv#row=52`

```text
column: originalReleaseDate
description: original Release Date
data format: text
value description: The original release date in ISO 8601(opens new window) format for a promotional card printed outside of a cycle window, such as Secret Lair Drop promotions.
```

## cards-originaltext

Locator: `database_description/cards.csv#row=53`

```text
column: originalText
description: original Text
data format: text
value description: The text on the card as originally printed.
```

## cards-originaltype

Locator: `database_description/cards.csv#row=54`

```text
column: originalType
description: original Type
data format: text
value description: The type of the card as originally printed. Includes any supertypes and subtypes.
```

## cards-otherfaceids

Locator: `database_description/cards.csv#row=55`

```text
column: otherFaceIds
description: other Face Ids
data format: text
value description: A list of card UUID's to this card's counterparts, such as transformed or melded faces.
```

## cards-power

Locator: `database_description/cards.csv#row=56`

```text
column: power
description: The power of the card.
data format: text
value description: commonsense evidence:
∞ means infinite power
null or * refers to unknown power
```

## cards-printings

Locator: `database_description/cards.csv#row=57`

```text
column: printings
description: A list of set printing codes the card was printed in, formatted in uppercase.
data format: text
```

## cards-promotypes

Locator: `database_description/cards.csv#row=58`

```text
column: promoTypes
expanded name: promo Types
description: A list of promotional types for a card.
data format: text
value description: "arenaleague", "boosterfun", "boxtopper", "brawldeck", "bundle", "buyabox", "convention", "datestamped", "draculaseries", "draftweekend", "duels", "event", "fnm", "gameday", "gateway", "giftbox", "gilded", "godzillaseries", "instore", "intropack", "jpwalker", "judgegift", "league", "mediainsert", "neonink", "openhouse", "planeswalkerstamped", "playerrewards", "playpromo", "premiereshop", "prerelease", "promopack", "release", "setpromo", "stamped", "textured", "themepack", "thick", "tourney", "wizardsplaynetwork"
```

## cards-purchaseurls

Locator: `database_description/cards.csv#row=59`

```text
column: purchaseUrls
expanded name: purchase Urls
description: Links that navigate to websites where the card can be purchased.
data format: text
```

## cards-rarity

Locator: `database_description/cards.csv#row=60`

```text
column: rarity
description: The card printing rarity.
data format: text
```

## cards-scryfallid

Locator: `database_description/cards.csv#row=61`

```text
column: scryfallId
data format: text
value description: NOT USEFUL
```

## cards-scryfallillustrationid

Locator: `database_description/cards.csv#row=62`

```text
column: scryfallIllustrationId
data format: text
value description: NOT USEFUL
```

## cards-scryfalloracleid

Locator: `database_description/cards.csv#row=63`

```text
column: scryfallOracleId
data format: text
value description: NOT USEFUL
```

## cards-setcode

Locator: `database_description/cards.csv#row=64`

```text
column: setCode
expanded name: Set Code
description: The set printing code that the card is from.
data format: text
```

## cards-side

Locator: `database_description/cards.csv#row=65`

```text
column: side
description: The identifier of the card side.
data format: text
value description: Used on cards with multiple faces on the same card.
commonsense evidence:
if this value is empty, then it means this card doesn't have multiple faces on the same card.
```

## cards-subtypes

Locator: `database_description/cards.csv#row=66`

```text
column: subtypes
description: A list of card subtypes found after em-dash.
data format: text
```

## cards-supertypes

Locator: `database_description/cards.csv#row=67`

```text
column: supertypes
expanded name: super types
description: A list of card supertypes found before em-dash.
data format: text
value description: commonsense evidence:
list of all types should be the union of subtypes and supertypes
```

## cards-tcgplayerproductid

Locator: `database_description/cards.csv#row=68`

```text
column: tcgplayerProductId
expanded name: tcg player ProductId
data format: text
```

## cards-text

Locator: `database_description/cards.csv#row=69`

```text
column: text
description: The rules text of the card.
data format: text
```

## cards-toughness

Locator: `database_description/cards.csv#row=70`

```text
column: toughness
description: The toughness of the card.
data format: text
```

## cards-type

Locator: `database_description/cards.csv#row=71`

```text
column: type
description: The type of the card as visible, including any supertypes and subtypes.
data format: text
value description: "Artifact", "Card", "Conspiracy", "Creature", "Dragon", "Dungeon", "Eaturecray", "Elemental", "Elite", "Emblem", "Enchantment", "Ever", "Goblin", "Hero", "Instant", "Jaguar", "Knights", "Land", "Phenomenon", "Plane", "Planeswalker", "Scariest", "Scheme", "See", "Sorcery", "Sticker", "Summon", "Token", "Tribal", "Vanguard", "Wolf", "You’ll", "instant"
```

## cards-types

Locator: `database_description/cards.csv#row=72`

```text
column: types
description: A list of all card types of the card, including Un‑sets and gameplay variants.
data format: text
```

## cards-uuid

Locator: `database_description/cards.csv#row=73`

```text
column: uuid
description: The universal unique identifier (v5) generated by MTGJSON. Each entry is unique.
data format: text
value description: NOT USEFUL
```

## cards-variations

Locator: `database_description/cards.csv#row=74`

```text
column: variations
data format: text
```

## cards-watermark

Locator: `database_description/cards.csv#row=75`

```text
column: watermark
description: The name of the watermark on the card.
data format: text
```

## foreign-data-id

Locator: `database_description/foreign_data.csv#row=2`

```text
column: id
description: unique id number identifying this row of data
data format: integer
```

## foreign-data-flavortext

Locator: `database_description/foreign_data.csv#row=3`

```text
column: flavorText
expanded name: flavor Text
description: The foreign flavor text of the card.
data format: text
```

## foreign-data-language

Locator: `database_description/foreign_data.csv#row=4`

```text
column: language
description: The foreign language of card.
data format: text
```

## foreign-data-multiverseid

Locator: `database_description/foreign_data.csv#row=5`

```text
column: multiverseid
description: The foreign multiverse identifier of the card.
data format: integer
```

## foreign-data-name

Locator: `database_description/foreign_data.csv#row=6`

```text
column: name
description: The foreign name of the card.
data format: text
```

## foreign-data-text

Locator: `database_description/foreign_data.csv#row=7`

```text
column: text
description: The foreign text ruling of the card.
data format: text
```

## foreign-data-type

Locator: `database_description/foreign_data.csv#row=8`

```text
column: type
description: The foreign type of the card. Includes any supertypes and subtypes.
data format: text
```

## foreign-data-uuid

Locator: `database_description/foreign_data.csv#row=9`

```text
column: uuid
data format: text
```

## legalities-id

Locator: `database_description/legalities.csv#row=2`

```text
column: id
description: unique id identifying this legality
data format: integer
```

## legalities-format

Locator: `database_description/legalities.csv#row=3`

```text
column: format
description: format of play
data format: text
value description: each value refers to different rules to play
```

## legalities-status

Locator: `database_description/legalities.csv#row=4`

```text
column: status
data format: text
value description: • legal
• banned
• restricted
```

## legalities-uuid

Locator: `database_description/legalities.csv#row=5`

```text
column: uuid
data format: text
```

## rulings-id

Locator: `database_description/rulings.csv#row=2`

```text
column: id
description: unique id identifying this ruling
data format: integer
```

## rulings-date

Locator: `database_description/rulings.csv#row=3`

```text
column: date
description: date
data format: date
```

## rulings-text

Locator: `database_description/rulings.csv#row=4`

```text
column: text
description: description about this ruling
data format: text
```

## rulings-uuid

Locator: `database_description/rulings.csv#row=5`

```text
column: uuid
data format: text
```

## set-translations-id

Locator: `database_description/set_translations.csv#row=2`

```text
column: id
description: unique id identifying this set
data format: integer
```

## set-translations-language

Locator: `database_description/set_translations.csv#row=3`

```text
column: language
description: language of this card
data format: text
```

## set-translations-setcode

Locator: `database_description/set_translations.csv#row=4`

```text
column: setCode
expanded name: set code
description: the set code for this set
data format: text
```

## set-translations-translation

Locator: `database_description/set_translations.csv#row=5`

```text
column: translation
description: translation of this card
data format: text
```

## sets-id

Locator: `database_description/sets.csv#row=2`

```text
column: id
description: unique id identifying this set
data format: integer
```

## sets-basesetsize

Locator: `database_description/sets.csv#row=3`

```text
column: baseSetSize
expanded name: base Set Size
description: The number of cards in the set.
data format: integer
```

## sets-block

Locator: `database_description/sets.csv#row=4`

```text
column: block
description: The block name the set was in.
data format: text
```

## sets-booster

Locator: `database_description/sets.csv#row=5`

```text
column: booster
description: A breakdown of possibilities and weights of cards in a booster pack.
data format: text
```

## sets-code

Locator: `database_description/sets.csv#row=6`

```text
column: code
description: The set code for the set.
data format: text
```

## sets-isfoilonly

Locator: `database_description/sets.csv#row=7`

```text
column: isFoilOnly
expanded name: is Foil Only
description: If the set is only available in foil.
data format: integer
```

## sets-isforeignonly

Locator: `database_description/sets.csv#row=8`

```text
column: isForeignOnly
expanded name: is Foreign Only
description: If the set is available only outside the United States of America.
data format: integer
```

## sets-isnonfoilonly

Locator: `database_description/sets.csv#row=9`

```text
column: isNonFoilOnly
expanded name: is Non Foil Only
description: If the set is only available in non-foil.
data format: integer
```

## sets-isonlineonly

Locator: `database_description/sets.csv#row=10`

```text
column: isOnlineOnly
expanded name: is Online Only
description: If the set is only available in online game variations.
data format: integer
```

## sets-ispartialpreview

Locator: `database_description/sets.csv#row=11`

```text
column: isPartialPreview
expanded name: is Partial Preview
description: If the set is still in preview (spoiled). Preview sets do not have complete data.
data format: integer
```

## sets-keyrunecode

Locator: `database_description/sets.csv#row=12`

```text
column: keyruneCode
expanded name: keyrune Code
description: The matching Keyrune code for set image icons.
data format: text
```

## sets-mcmid

Locator: `database_description/sets.csv#row=13`

```text
column: mcmId
expanded name: magic card market id
description: The Magic Card Marketset identifier.
data format: integer
```

## sets-mcmidextras

Locator: `database_description/sets.csv#row=14`

```text
column: mcmIdExtras
expanded name: magic card market ID Extras
description: The split Magic Card Market set identifier if a set is printed in two sets. This identifier represents the second set's identifier.
data format: integer
```

## sets-mcmname

Locator: `database_description/sets.csv#row=15`

```text
column: mcmName
expanded name: magic card market name
data format: text
```

## sets-mtgocode

Locator: `database_description/sets.csv#row=16`

```text
column: mtgoCode
expanded name: magic the gathering online code
description: The set code for the set as it appears on Magic: The Gathering Online
data format: text
value description: commonsense evidence:
if the value is null or empty, then it doesn't appear on Magic: The Gathering Online
```

## sets-name

Locator: `database_description/sets.csv#row=17`

```text
column: name
description: The name of the set.
data format: text
```

## sets-parentcode

Locator: `database_description/sets.csv#row=18`

```text
column: parentCode
expanded name: parent Code
description: The parent set code for set variations like promotions, guild kits, etc.
data format: text
```

## sets-releasedate

Locator: `database_description/sets.csv#row=19`

```text
column: releaseDate
expanded name: release Date
description: The release date in ISO 8601 format for the set.
data format: date
```

## sets-tcgplayergroupid

Locator: `database_description/sets.csv#row=20`

```text
column: tcgplayerGroupId
expanded name: tcg player Group Id
description: The group identifier of the set on TCGplayer
data format: integer
```

## sets-totalsetsize

Locator: `database_description/sets.csv#row=21`

```text
column: totalSetSize
expanded name: total Set Size
description: The total number of cards in the set, including promotional and related supplemental products but excluding Alchemy modifications - however those cards are included in the set itself.
data format: integer
```

## sets-type

Locator: `database_description/sets.csv#row=22`

```text
column: type
description: The expansion type of the set.
data format: text
value description: "alchemy", "archenemy", "arsenal", "box", "commander", "core", "draft_innovation", "duel_deck", "expansion", "from_the_vault", "funny", "masterpiece", "masters", "memorabilia", "planechase", "premium_deck", "promo", "spellbook", "starter", "token", "treasure_chest", "vanguard"
```
