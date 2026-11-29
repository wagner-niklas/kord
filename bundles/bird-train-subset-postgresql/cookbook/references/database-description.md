---
type: reference
title: Database description files
description: The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cookbook/
'@id': references/database-description
'@type': Reference
isPartOf: ./
page: references/database-description.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: benchmark-database-description
lifecycle: accepted
passage:
- '@id': references/database-description#ingredient-ingredient-id
  '@type': Passage
  locator: database_description/Ingredient.csv#row=2
  text: 'column: ingredient_id

    expanded name: ingredient id

    description: the unique identifier for the ingredient

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 00ce499079edfe90c8c0fa43593e5a83c342cad2b75b6907b26c7bccc7f13fe3
  passageSha256: 200c54c6d76a55b5081ac68f78843ef9152bc82134a57a7d4432189b773a467e
  label: 'Database description files: ingredient-ingredient-id'
- '@id': references/database-description#ingredient-category
  '@type': Passage
  locator: database_description/Ingredient.csv#row=3
  text: 'column: category

    description: the category of the ingredient

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 00ce499079edfe90c8c0fa43593e5a83c342cad2b75b6907b26c7bccc7f13fe3
  passageSha256: 17b5943748e95734aa7f60e0ebe7a7cbad2a72407bf421557b94fae42ae0f305
  label: 'Database description files: ingredient-category'
- '@id': references/database-description#ingredient-name
  '@type': Passage
  locator: database_description/Ingredient.csv#row=4
  text: 'column: name

    description: the name of the ingredient

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 00ce499079edfe90c8c0fa43593e5a83c342cad2b75b6907b26c7bccc7f13fe3
  passageSha256: 279b4314033114505833e937337183c2b74ab6aa076d09f308fba644985a1ae6
  label: 'Database description files: ingredient-name'
- '@id': references/database-description#ingredient-plural
  '@type': Passage
  locator: database_description/Ingredient.csv#row=5
  text: 'column: plural

    description: the plural suffix of the ingredient

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 00ce499079edfe90c8c0fa43593e5a83c342cad2b75b6907b26c7bccc7f13fe3
  passageSha256: c06d566c183a9ad797810c13284fb3ea65c6bf8d3ba8887d615034cb8f35f961
  label: 'Database description files: ingredient-plural'
- '@id': references/database-description#nutrition-recipe-id
  '@type': Passage
  locator: database_description/Nutrition.csv#row=2
  text: 'column: recipe_id

    expanded name: recipe id

    description: the id of the recipe

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 4a3095b375113a2d6eaeed01332010e68f70e7461accf5e810dab965d19a1bc7
  passageSha256: 7f2a8e1ff17101fc038c294a7ce9f5448b322e919aebe233e57e2a27ba7c9fb9
  label: 'Database description files: nutrition-recipe-id'
- '@id': references/database-description#nutrition-protein
  '@type': Passage
  locator: database_description/Nutrition.csv#row=3
  text: 'column: protein

    description: the protein content in the recipe

    data format: real'
  textKind: csv-row-fields
  sourceVersion: 4a3095b375113a2d6eaeed01332010e68f70e7461accf5e810dab965d19a1bc7
  passageSha256: 26f2840f073aad45e1f6054d5f4126cc79c2863d9f418f2fbb77543007478787
  label: 'Database description files: nutrition-protein'
- '@id': references/database-description#nutrition-carbo
  '@type': Passage
  locator: database_description/Nutrition.csv#row=4
  text: 'column: carbo

    description: the carbo content in the recipe

    data format: real'
  textKind: csv-row-fields
  sourceVersion: 4a3095b375113a2d6eaeed01332010e68f70e7461accf5e810dab965d19a1bc7
  passageSha256: ddd495e462ed000ce7ac32c65b5928607eac175cafb002883a26ca12bbf79d4f
  label: 'Database description files: nutrition-carbo'
- '@id': references/database-description#nutrition-alcohol
  '@type': Passage
  locator: database_description/Nutrition.csv#row=5
  text: 'column: alcohol

    description: the alcohol content in the recipe

    data format: real'
  textKind: csv-row-fields
  sourceVersion: 4a3095b375113a2d6eaeed01332010e68f70e7461accf5e810dab965d19a1bc7
  passageSha256: abc065be02388352675de068953a2facb262cccb9428a98698b90a781e823727
  label: 'Database description files: nutrition-alcohol'
- '@id': references/database-description#nutrition-total-fat
  '@type': Passage
  locator: database_description/Nutrition.csv#row=6
  text: 'column: total_fat

    expanded name: total fat

    description: the total fat content in the recipe

    data format: real

    value description: commonsense evidence: higher --> higher possibility to gain weight'
  textKind: csv-row-fields
  sourceVersion: 4a3095b375113a2d6eaeed01332010e68f70e7461accf5e810dab965d19a1bc7
  passageSha256: 0f8e15bebb816a71cdcf2fb1303a0c58f9ed4fbf9c0771b55b7e9b78683e7cb7
  label: 'Database description files: nutrition-total-fat'
- '@id': references/database-description#nutrition-sat-fat
  '@type': Passage
  locator: database_description/Nutrition.csv#row=7
  text: 'column: sat_fat

    expanded name: saturated fat

    description: the saturated fat content in the recipe

    data format: real

    value description: commonsense evidence: unsaturated fat = total_fat - saturated fat'
  textKind: csv-row-fields
  sourceVersion: 4a3095b375113a2d6eaeed01332010e68f70e7461accf5e810dab965d19a1bc7
  passageSha256: 697c4b0cc55060890b1f856e72a4ac7778dfbb663120d67eaf715878443917dd
  label: 'Database description files: nutrition-sat-fat'
- '@id': references/database-description#nutrition-cholestrl
  '@type': Passage
  locator: database_description/Nutrition.csv#row=8
  text: 'column: cholestrl

    expanded name: cholesterol

    description: the cholesterol content in the recipe

    data format: real'
  textKind: csv-row-fields
  sourceVersion: 4a3095b375113a2d6eaeed01332010e68f70e7461accf5e810dab965d19a1bc7
  passageSha256: 83451d025f57fa920c90ca72825b936ab9c2d5750f22f7185e4f01fc14a8f198
  label: 'Database description files: nutrition-cholestrl'
- '@id': references/database-description#nutrition-sodium
  '@type': Passage
  locator: database_description/Nutrition.csv#row=9
  text: 'column: sodium

    description: the sodium content in the recipe

    data format: real

    value description: commonsense evidence:

    Salt/Sodium-Free - Less than 5 mg of sodium per serving

    Very Low Sodium - 35 mg of sodium or less per serving

    Low Sodium -140 mg of sodium or less per serving

    Reduced Sodium - At least 25% less sodium than the regular product

    Light in Sodium or Lightly Salted - At least 50% less sodium than the regular product

    No-Salt-Added or Unsalted - No salt is added during processing - but these products may not be salt/sodium-free unless stated'
  textKind: csv-row-fields
  sourceVersion: 4a3095b375113a2d6eaeed01332010e68f70e7461accf5e810dab965d19a1bc7
  passageSha256: dd42e38f2975f5905255de7acfbf18a572cf19400fd7a62f4bebeb57df8a6ae1
  label: 'Database description files: nutrition-sodium'
- '@id': references/database-description#nutrition-iron
  '@type': Passage
  locator: database_description/Nutrition.csv#row=10
  text: "column: iron\ndescription: the iron content in the recipe\ndata format: real\nvalue description: commonsense evidence: if iron > 20mg, it will lead to  \n• constipation \n• feeling sick \n• being sick \n• stomach pain \nquestion could mention any of functions listed before."
  textKind: csv-row-fields
  sourceVersion: 4a3095b375113a2d6eaeed01332010e68f70e7461accf5e810dab965d19a1bc7
  passageSha256: 086b04467de9694a3689fc57faf5923570734e95c655a60747d8c84a4935db46
  label: 'Database description files: nutrition-iron'
- '@id': references/database-description#nutrition-vitamin-c
  '@type': Passage
  locator: database_description/Nutrition.csv#row=11
  text: "column: vitamin_c\nexpanded name: vitamin c\ndescription: the vitamin c content in the recipe\ndata format: real\nvalue description: commonsense evidence: Vitamin C, also known as ascorbic acid, if the VC is higher, it will:\n• helping to protect cells and keeping them healthy \n• maintaining healthy skin, blood vessels, bones and cartilage \n• helping with wound healing \nquestion could mention any of functions listed before."
  textKind: csv-row-fields
  sourceVersion: 4a3095b375113a2d6eaeed01332010e68f70e7461accf5e810dab965d19a1bc7
  passageSha256: a963e5a217dc5ac8108cc02d0a105ff88ea6f5ea475fdc0e4ec659bde4355ab0
  label: 'Database description files: nutrition-vitamin-c'
- '@id': references/database-description#nutrition-vitamin-a
  '@type': Passage
  locator: database_description/Nutrition.csv#row=12
  text: "column: vitamin_a\nexpanded name: vitamin a\ndescription: the vitamin a content in the recipe\ndata format: real\nvalue description: commonsense evidence:\nhigher --> beneficial to \n• helping your body's natural defense against illness and infection (the immune system) work properly \n• helping vision in dim light \n• keeping skin and the lining of some parts of the body, such as the nose, healthy \nquestion could mention any of functions listed before."
  textKind: csv-row-fields
  sourceVersion: 4a3095b375113a2d6eaeed01332010e68f70e7461accf5e810dab965d19a1bc7
  passageSha256: bd4412ce99123ed03d3dd333cc1138761f48f931606574601a9be325e97d179e
  label: 'Database description files: nutrition-vitamin-a'
- '@id': references/database-description#nutrition-fiber
  '@type': Passage
  locator: database_description/Nutrition.csv#row=13
  text: 'column: fiber

    description: the fiber a content in the recipe

    data format: real'
  textKind: csv-row-fields
  sourceVersion: 4a3095b375113a2d6eaeed01332010e68f70e7461accf5e810dab965d19a1bc7
  passageSha256: fe50ef34d8519d666ca3bb3a6bfd80fca8167dbb2b1fb3947bab23436b2e5898
  label: 'Database description files: nutrition-fiber'
- '@id': references/database-description#nutrition-pcnt-cal-carb
  '@type': Passage
  locator: database_description/Nutrition.csv#row=14
  text: 'column: pcnt_cal_carb

    expanded name: percentage calculation carbo

    description: percentage of carbo in total nutrient composition

    data format: real'
  textKind: csv-row-fields
  sourceVersion: 4a3095b375113a2d6eaeed01332010e68f70e7461accf5e810dab965d19a1bc7
  passageSha256: da763e0f41042142ffaf0c4d9109f198f1b5fd99e3629799de114aa7281091f7
  label: 'Database description files: nutrition-pcnt-cal-carb'
- '@id': references/database-description#nutrition-pcnt-cal-fat
  '@type': Passage
  locator: database_description/Nutrition.csv#row=15
  text: 'column: pcnt_cal_fat

    expanded name: percentage calculation fat

    description: percentage of fat in total nutrient composition

    data format: real'
  textKind: csv-row-fields
  sourceVersion: 4a3095b375113a2d6eaeed01332010e68f70e7461accf5e810dab965d19a1bc7
  passageSha256: a638132cecd73ab7822686b7b820335cfbb026da04dce16301556c61adc16fb3
  label: 'Database description files: nutrition-pcnt-cal-fat'
- '@id': references/database-description#nutrition-pcnt-cal-prot
  '@type': Passage
  locator: database_description/Nutrition.csv#row=16
  text: 'column: pcnt_cal_prot

    expanded name: percentage calculation protein

    description: percentage of protein in total nutrient composition

    data format: real'
  textKind: csv-row-fields
  sourceVersion: 4a3095b375113a2d6eaeed01332010e68f70e7461accf5e810dab965d19a1bc7
  passageSha256: df0b73cbae6369a5c396d99e86d63974772de68042b07497b7eb49df41f7e299
  label: 'Database description files: nutrition-pcnt-cal-prot'
- '@id': references/database-description#nutrition-calories
  '@type': Passage
  locator: database_description/Nutrition.csv#row=17
  text: 'column: calories

    description: the calories of the recipe

    data format: real'
  textKind: csv-row-fields
  sourceVersion: 4a3095b375113a2d6eaeed01332010e68f70e7461accf5e810dab965d19a1bc7
  passageSha256: 2e7dfa304323ecd2a6714fdc380b3792180c412827eee698f43cf476af94e00a
  label: 'Database description files: nutrition-calories'
- '@id': references/database-description#quantity-quantity-id
  '@type': Passage
  locator: database_description/Quantity.csv#row=2
  text: 'column: quantity_id

    expanded name: quantity id

    description: the unique identifier for the quantity

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 9cbe7bbad157fa1706c7351bea772b1d1bd6c4112b4f2e9832eeddbb6413691a
  passageSha256: 3261df96dc42156bc8795fa65f276b509a01a651a158e689ecdde5da2157f850
  label: 'Database description files: quantity-quantity-id'
- '@id': references/database-description#quantity-recipe-id
  '@type': Passage
  locator: database_description/Quantity.csv#row=3
  text: 'column: recipe_id

    expanded name: recipe id

    description: the id of the recipe

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 9cbe7bbad157fa1706c7351bea772b1d1bd6c4112b4f2e9832eeddbb6413691a
  passageSha256: 7f2a8e1ff17101fc038c294a7ce9f5448b322e919aebe233e57e2a27ba7c9fb9
  label: 'Database description files: quantity-recipe-id'
- '@id': references/database-description#quantity-ingredient-id
  '@type': Passage
  locator: database_description/Quantity.csv#row=4
  text: 'column: ingredient_id

    expanded name: ingredient id

    description: the id of the ingredient

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 9cbe7bbad157fa1706c7351bea772b1d1bd6c4112b4f2e9832eeddbb6413691a
  passageSha256: 3529d85b3370d7a669fc16116877ead972b8ea8abf33ad239cfc31def7daa78b
  label: 'Database description files: quantity-ingredient-id'
- '@id': references/database-description#quantity-max-qty
  '@type': Passage
  locator: database_description/Quantity.csv#row=5
  text: 'column: max_qty

    expanded name: maximum quantity

    description: the max quantity of the ingredient

    data format: real'
  textKind: csv-row-fields
  sourceVersion: 9cbe7bbad157fa1706c7351bea772b1d1bd6c4112b4f2e9832eeddbb6413691a
  passageSha256: 559994086f2afa78b0ddf95b3ccf4fa63cb87d684089f6cf9304d7b8ffd6f88a
  label: 'Database description files: quantity-max-qty'
- '@id': references/database-description#quantity-min-qty
  '@type': Passage
  locator: database_description/Quantity.csv#row=6
  text: 'column: min_qty

    expanded name: minimum quantity

    description: the min quantity of the ingredient

    data format: real

    value description: commonsense evidence: If max_qty equals to min_qty, it means that the ingredient must be rationed.'
  textKind: csv-row-fields
  sourceVersion: 9cbe7bbad157fa1706c7351bea772b1d1bd6c4112b4f2e9832eeddbb6413691a
  passageSha256: 14c5e197bc48dc70bf754925d2dfbbb41bc66af03557b70ef468234279a2857b
  label: 'Database description files: quantity-min-qty'
- '@id': references/database-description#quantity-unit
  '@type': Passage
  locator: database_description/Quantity.csv#row=7
  text: 'column: unit

    description: the unit of the ingredient

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 9cbe7bbad157fa1706c7351bea772b1d1bd6c4112b4f2e9832eeddbb6413691a
  passageSha256: 1d2f93eb5bef51435ea1e0670019db0809ad0c3aba1f6d1d56c8fe4afd7b5343
  label: 'Database description files: quantity-unit'
- '@id': references/database-description#quantity-preparation
  '@type': Passage
  locator: database_description/Quantity.csv#row=8
  text: 'column: preparation

    data format: text

    value description: commonsense evidence: ''No data'' means the ingredient doesn''t need preprocessing.'
  textKind: csv-row-fields
  sourceVersion: 9cbe7bbad157fa1706c7351bea772b1d1bd6c4112b4f2e9832eeddbb6413691a
  passageSha256: efea662dfd24b8eb028bde574af19754d089bcf607f7d4e310342e455cb04b41
  label: 'Database description files: quantity-preparation'
- '@id': references/database-description#quantity-optional
  '@type': Passage
  locator: database_description/Quantity.csv#row=9
  text: 'column: optional

    description: whether the ingredient is optional

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 9cbe7bbad157fa1706c7351bea772b1d1bd6c4112b4f2e9832eeddbb6413691a
  passageSha256: 445ab6d7ae05961ca55e68769def7ccaeab7f74b64d93bd1561cd6b6e4424844
  label: 'Database description files: quantity-optional'
- '@id': references/database-description#recipe-recipe-id
  '@type': Passage
  locator: database_description/Recipe.csv#row=2
  text: 'column: recipe_id

    expanded name: recipe id

    description: the unique identifier for the recipe

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: cfecc09795b876fdda9f23638851e60dfcc4eeb8c91b32bcfe3cd8ed09c19afc
  passageSha256: cc112adb055123ea938065dd6468a37514d07dc93c66465af63090ee2bfc4d56
  label: 'Database description files: recipe-recipe-id'
- '@id': references/database-description#recipe-title
  '@type': Passage
  locator: database_description/Recipe.csv#row=3
  text: 'column: title

    description: the title of the recipe

    data format: text'
  textKind: csv-row-fields
  sourceVersion: cfecc09795b876fdda9f23638851e60dfcc4eeb8c91b32bcfe3cd8ed09c19afc
  passageSha256: 21a56a09e71003626084cd6353bdb48d269b458f3f7e78f564d88f7fbe45b2a9
  label: 'Database description files: recipe-title'
- '@id': references/database-description#recipe-subtitle
  '@type': Passage
  locator: database_description/Recipe.csv#row=4
  text: 'column: subtitle

    description: the subtitle of the recipe

    data format: text'
  textKind: csv-row-fields
  sourceVersion: cfecc09795b876fdda9f23638851e60dfcc4eeb8c91b32bcfe3cd8ed09c19afc
  passageSha256: 4f00afaf308f3f92cf31c963ac6085bb80dc6559fdc9ca537d80b2effabd0328
  label: 'Database description files: recipe-subtitle'
- '@id': references/database-description#recipe-servings
  '@type': Passage
  locator: database_description/Recipe.csv#row=5
  text: 'column: servings

    description: the number of people the recipe can serve

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: cfecc09795b876fdda9f23638851e60dfcc4eeb8c91b32bcfe3cd8ed09c19afc
  passageSha256: 6973d3f8c54e87641dbc624ae23cc909ccaf461e4da6bd9e1e8cf477c5d38551
  label: 'Database description files: recipe-servings'
- '@id': references/database-description#recipe-yield-unit
  '@type': Passage
  locator: database_description/Recipe.csv#row=6
  text: 'column: yield_unit

    expanded name: yield unit

    description: the unit of the yield for the recipe

    data format: text'
  textKind: csv-row-fields
  sourceVersion: cfecc09795b876fdda9f23638851e60dfcc4eeb8c91b32bcfe3cd8ed09c19afc
  passageSha256: 513aa0a4ec99dad6709a3ca6ccc215bf05c016aa17c5870087aebfef4df5d35b
  label: 'Database description files: recipe-yield-unit'
- '@id': references/database-description#recipe-prep-min
  '@type': Passage
  locator: database_description/Recipe.csv#row=7
  text: 'column: prep_min

    expanded name: preparation minute

    description: the preparation minute of the recipe

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: cfecc09795b876fdda9f23638851e60dfcc4eeb8c91b32bcfe3cd8ed09c19afc
  passageSha256: 12b264adc58c1f64cafa5cec88dbdc9c11a8ead1252538e21b3b7d21b4f94b1c
  label: 'Database description files: recipe-prep-min'
- '@id': references/database-description#recipe-cook-min
  '@type': Passage
  locator: database_description/Recipe.csv#row=8
  text: 'column: cook_min

    expanded name: cooked minute

    description: the cooked minute of the recipe

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: cfecc09795b876fdda9f23638851e60dfcc4eeb8c91b32bcfe3cd8ed09c19afc
  passageSha256: 620d204db01469fd1b6dde304f0210559d7e3dc412ca746f5d7cfa240426eea3
  label: 'Database description files: recipe-cook-min'
- '@id': references/database-description#recipe-stnd-min
  '@type': Passage
  locator: database_description/Recipe.csv#row=9
  text: "column: stnd_min\nexpanded name: stand minute\ndescription: the stand minute of the price\ndata format: integer\nvalue description: commonsense evidence: The stand minute stands for the time to take the dish away from the heat source. \nthe total time of the recipe = prep_min + cook_min + stnd_min"
  textKind: csv-row-fields
  sourceVersion: cfecc09795b876fdda9f23638851e60dfcc4eeb8c91b32bcfe3cd8ed09c19afc
  passageSha256: dda50139762fb17a17b109923e08b7465892548b7daf070a38ede9f376a5b3f1
  label: 'Database description files: recipe-stnd-min'
- '@id': references/database-description#recipe-source
  '@type': Passage
  locator: database_description/Recipe.csv#row=10
  text: 'column: source

    description: the source of the recipe

    data format: text'
  textKind: csv-row-fields
  sourceVersion: cfecc09795b876fdda9f23638851e60dfcc4eeb8c91b32bcfe3cd8ed09c19afc
  passageSha256: 625345a369d9cf454f733f010aaf7d6197b2bd698f8aa0b7708f2959a687eed7
  label: 'Database description files: recipe-source'
- '@id': references/database-description#recipe-intro
  '@type': Passage
  locator: database_description/Recipe.csv#row=11
  text: 'column: intro

    expanded name: introduction

    description: the introduction of the recipe

    data format: text'
  textKind: csv-row-fields
  sourceVersion: cfecc09795b876fdda9f23638851e60dfcc4eeb8c91b32bcfe3cd8ed09c19afc
  passageSha256: 4aecf71302fc7f35e90de23265d6422ba5caef6376b4bda23fdba8d79071bfcf
  label: 'Database description files: recipe-intro'
- '@id': references/database-description#recipe-directions
  '@type': Passage
  locator: database_description/Recipe.csv#row=12
  text: 'column: directions

    description: the directions of the recipe

    data format: text'
  textKind: csv-row-fields
  sourceVersion: cfecc09795b876fdda9f23638851e60dfcc4eeb8c91b32bcfe3cd8ed09c19afc
  passageSha256: 91577f766cb1412ad0cc23e9fcd040890e7f7bd4c6ac9706f000ac9649529474
  label: 'Database description files: recipe-directions'
---

# Database description files

## ingredient-ingredient-id

Locator: `database_description/Ingredient.csv#row=2`

```text
column: ingredient_id
expanded name: ingredient id
description: the unique identifier for the ingredient
data format: integer
```

## ingredient-category

Locator: `database_description/Ingredient.csv#row=3`

```text
column: category
description: the category of the ingredient
data format: text
```

## ingredient-name

Locator: `database_description/Ingredient.csv#row=4`

```text
column: name
description: the name of the ingredient
data format: text
```

## ingredient-plural

Locator: `database_description/Ingredient.csv#row=5`

```text
column: plural
description: the plural suffix of the ingredient
data format: text
```

## nutrition-recipe-id

Locator: `database_description/Nutrition.csv#row=2`

```text
column: recipe_id
expanded name: recipe id
description: the id of the recipe
data format: integer
```

## nutrition-protein

Locator: `database_description/Nutrition.csv#row=3`

```text
column: protein
description: the protein content in the recipe
data format: real
```

## nutrition-carbo

Locator: `database_description/Nutrition.csv#row=4`

```text
column: carbo
description: the carbo content in the recipe
data format: real
```

## nutrition-alcohol

Locator: `database_description/Nutrition.csv#row=5`

```text
column: alcohol
description: the alcohol content in the recipe
data format: real
```

## nutrition-total-fat

Locator: `database_description/Nutrition.csv#row=6`

```text
column: total_fat
expanded name: total fat
description: the total fat content in the recipe
data format: real
value description: commonsense evidence: higher --> higher possibility to gain weight
```

## nutrition-sat-fat

Locator: `database_description/Nutrition.csv#row=7`

```text
column: sat_fat
expanded name: saturated fat
description: the saturated fat content in the recipe
data format: real
value description: commonsense evidence: unsaturated fat = total_fat - saturated fat
```

## nutrition-cholestrl

Locator: `database_description/Nutrition.csv#row=8`

```text
column: cholestrl
expanded name: cholesterol
description: the cholesterol content in the recipe
data format: real
```

## nutrition-sodium

Locator: `database_description/Nutrition.csv#row=9`

```text
column: sodium
description: the sodium content in the recipe
data format: real
value description: commonsense evidence:
Salt/Sodium-Free - Less than 5 mg of sodium per serving
Very Low Sodium - 35 mg of sodium or less per serving
Low Sodium -140 mg of sodium or less per serving
Reduced Sodium - At least 25% less sodium than the regular product
Light in Sodium or Lightly Salted - At least 50% less sodium than the regular product
No-Salt-Added or Unsalted - No salt is added during processing - but these products may not be salt/sodium-free unless stated
```

## nutrition-iron

Locator: `database_description/Nutrition.csv#row=10`

```text
column: iron
description: the iron content in the recipe
data format: real
value description: commonsense evidence: if iron > 20mg, it will lead to  
• constipation 
• feeling sick 
• being sick 
• stomach pain 
question could mention any of functions listed before.
```

## nutrition-vitamin-c

Locator: `database_description/Nutrition.csv#row=11`

```text
column: vitamin_c
expanded name: vitamin c
description: the vitamin c content in the recipe
data format: real
value description: commonsense evidence: Vitamin C, also known as ascorbic acid, if the VC is higher, it will:
• helping to protect cells and keeping them healthy 
• maintaining healthy skin, blood vessels, bones and cartilage 
• helping with wound healing 
question could mention any of functions listed before.
```

## nutrition-vitamin-a

Locator: `database_description/Nutrition.csv#row=12`

```text
column: vitamin_a
expanded name: vitamin a
description: the vitamin a content in the recipe
data format: real
value description: commonsense evidence:
higher --> beneficial to 
• helping your body's natural defense against illness and infection (the immune system) work properly 
• helping vision in dim light 
• keeping skin and the lining of some parts of the body, such as the nose, healthy 
question could mention any of functions listed before.
```

## nutrition-fiber

Locator: `database_description/Nutrition.csv#row=13`

```text
column: fiber
description: the fiber a content in the recipe
data format: real
```

## nutrition-pcnt-cal-carb

Locator: `database_description/Nutrition.csv#row=14`

```text
column: pcnt_cal_carb
expanded name: percentage calculation carbo
description: percentage of carbo in total nutrient composition
data format: real
```

## nutrition-pcnt-cal-fat

Locator: `database_description/Nutrition.csv#row=15`

```text
column: pcnt_cal_fat
expanded name: percentage calculation fat
description: percentage of fat in total nutrient composition
data format: real
```

## nutrition-pcnt-cal-prot

Locator: `database_description/Nutrition.csv#row=16`

```text
column: pcnt_cal_prot
expanded name: percentage calculation protein
description: percentage of protein in total nutrient composition
data format: real
```

## nutrition-calories

Locator: `database_description/Nutrition.csv#row=17`

```text
column: calories
description: the calories of the recipe
data format: real
```

## quantity-quantity-id

Locator: `database_description/Quantity.csv#row=2`

```text
column: quantity_id
expanded name: quantity id
description: the unique identifier for the quantity
data format: integer
```

## quantity-recipe-id

Locator: `database_description/Quantity.csv#row=3`

```text
column: recipe_id
expanded name: recipe id
description: the id of the recipe
data format: integer
```

## quantity-ingredient-id

Locator: `database_description/Quantity.csv#row=4`

```text
column: ingredient_id
expanded name: ingredient id
description: the id of the ingredient
data format: integer
```

## quantity-max-qty

Locator: `database_description/Quantity.csv#row=5`

```text
column: max_qty
expanded name: maximum quantity
description: the max quantity of the ingredient
data format: real
```

## quantity-min-qty

Locator: `database_description/Quantity.csv#row=6`

```text
column: min_qty
expanded name: minimum quantity
description: the min quantity of the ingredient
data format: real
value description: commonsense evidence: If max_qty equals to min_qty, it means that the ingredient must be rationed.
```

## quantity-unit

Locator: `database_description/Quantity.csv#row=7`

```text
column: unit
description: the unit of the ingredient
data format: text
```

## quantity-preparation

Locator: `database_description/Quantity.csv#row=8`

```text
column: preparation
data format: text
value description: commonsense evidence: 'No data' means the ingredient doesn't need preprocessing.
```

## quantity-optional

Locator: `database_description/Quantity.csv#row=9`

```text
column: optional
description: whether the ingredient is optional
data format: text
```

## recipe-recipe-id

Locator: `database_description/Recipe.csv#row=2`

```text
column: recipe_id
expanded name: recipe id
description: the unique identifier for the recipe
data format: integer
```

## recipe-title

Locator: `database_description/Recipe.csv#row=3`

```text
column: title
description: the title of the recipe
data format: text
```

## recipe-subtitle

Locator: `database_description/Recipe.csv#row=4`

```text
column: subtitle
description: the subtitle of the recipe
data format: text
```

## recipe-servings

Locator: `database_description/Recipe.csv#row=5`

```text
column: servings
description: the number of people the recipe can serve
data format: integer
```

## recipe-yield-unit

Locator: `database_description/Recipe.csv#row=6`

```text
column: yield_unit
expanded name: yield unit
description: the unit of the yield for the recipe
data format: text
```

## recipe-prep-min

Locator: `database_description/Recipe.csv#row=7`

```text
column: prep_min
expanded name: preparation minute
description: the preparation minute of the recipe
data format: integer
```

## recipe-cook-min

Locator: `database_description/Recipe.csv#row=8`

```text
column: cook_min
expanded name: cooked minute
description: the cooked minute of the recipe
data format: integer
```

## recipe-stnd-min

Locator: `database_description/Recipe.csv#row=9`

```text
column: stnd_min
expanded name: stand minute
description: the stand minute of the price
data format: integer
value description: commonsense evidence: The stand minute stands for the time to take the dish away from the heat source. 
the total time of the recipe = prep_min + cook_min + stnd_min
```

## recipe-source

Locator: `database_description/Recipe.csv#row=10`

```text
column: source
description: the source of the recipe
data format: text
```

## recipe-intro

Locator: `database_description/Recipe.csv#row=11`

```text
column: intro
expanded name: introduction
description: the introduction of the recipe
data format: text
```

## recipe-directions

Locator: `database_description/Recipe.csv#row=12`

```text
column: directions
description: the directions of the recipe
data format: text
```
