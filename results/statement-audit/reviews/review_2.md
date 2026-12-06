# Review of the statement audit

**Participant:** Reviewer 2

1. Do you consent to take part in this review? Yes
2. What is your highest academic degree? B.Sc.
3. Do you have experience with entity-relationship (ER) models? Yes
4. How many years of experience with ER models do you have? 4
5. Do you confirm that you were not involved in the development of KORD or in any other part of this project? Yes

## What this is

KORD builds, for each database, statements about what its data mean, for example what a column
holds or what a code stands for. Some statements are taken from the documentation that comes with
the database, others are proposed by a language model. The paper reports how often these
statements are correct. A language model has judged a random sample of 120 statements from the
BIRD Mini-Dev SQLite bundles. This sheet asks people to judge the same statements with the same
instructions, so that the paper can report how well the model's judgement agrees with human
judgement.

## What you see for each statement

Exactly what the model judge saw:

- **Statement**: the statement to check.
- **About**: the database, table and column (or other element) it concerns.
- **Evidence**: what the system had when it made the statement: the source passage it cites, if
  any; the description file that comes with the database for each table involved; a profile of
  each column involved, computed directly from the database (row count, NULLs, distinct values,
  minimum, maximum, most frequent values); and, for statements about a whole table or a concept,
  the table's declared schema and a few sample rows.

You do not see where the statement came from, how it was made or checked, or what the model
decided. The order is shuffled. Please do not look these up in the bundles or the repository
before you have finished, and do not discuss individual statements with another reviewer.

## What to decide

Decide only from the evidence shown whether the statement is true for this database. Use your own
knowledge of the domain only to read the evidence, not to fill gaps it leaves open. The verdicts:
- correct: the evidence supports the whole statement.
- partly: the core is supported, but a detail is wrong or not supported.
- wrong: the evidence contradicts the statement.
- unverifiable: the evidence does not allow a decision.

Write one of the four words after **Decision**. A short reason is welcome, above all for partly,
wrong and unverifiable, but not required.

## How to work

- Each reviewer works on their own copy of this file, named `review-<initials>.md`, and writes
  their name or initials after **Reviewer** below.
- Expect about one to two minutes per statement, two to three hours in total. You can stop and
  continue at any point. Long evidence blocks need not be read in full; look for the lines about
  the subject.
- When you are done, return your copy. The agreement with the model judge and between reviewers
  (Cohen's kappa) is then computed; the answers stay anonymous in the paper.

**Reviewer:** Reviewer 2

---

## Two worked examples (not part of the 120)

These two statements are not in the sample. They show how a decision is made from the evidence
alone; the model judge saw the same two examples.

### Example 1

**Statement:** Number of Test Takers in this school

**About:** column NumTstTakr of table satscores in database california_schools

**Evidence:**

```text
Source passage cited: column: NumTstTakr
expanded name: Number of Test Takers
description: Number of Test Takers in this school
data format: integer
value description: number of test takers in each school

Description file of table satscores (satscores.csv):
original_column_name,column_name,column_description,data_format,value_description
cds,,California Department Schools,text,
rtype,,rtype,text,unuseful
sname,school name,school name,text,
dname,district name,district segment,text,
cname,county name,county name,text,
enroll12,enrollment (1st-12nd grade),enrollment (1st-12nd grade),integer,
NumTstTakr,Number of Test Takers,Number of Test Takers in this school,integer,number of test takers in each school
AvgScrRead,average scores in Reading,average scores in Reading,integer,average scores in Reading
AvgScrMath,average scores in Math,average scores in Math,integer,average scores in Math
AvgScrWrite,average scores in writing,average scores in writing,integer,average scores in writing
NumGE1500,Number of Test Takers Whose Total SAT Scores Are Greater or Equal to 1500,Number of Test Takers Whose Total SAT Scores Are Greater or Equal to 1500,integer,"Number of Test Takers Whose Total SAT Scores Are Greater or Equal to 1500

commonsense evidence:

Excellence Rate = NumGE1500 / NumTstTakr"

Data profile of satscores.NumTstTakr (declared type INTEGER): 2269 rows, 0 NULL, 547 distinct values, minimum '0', maximum '24305'; most frequent values: '0' (218), '1' (123), '2' (66), '3' (51), '4' (33), '6' (27), '9' (19), '5' (18), '10' (16), '16' (15), '8' (15), '30' (14)
```

**Decision:** correct

**Reason (optional):** The cited passage says exactly this, and the profile fits it: whole numbers from 0 upwards, no NULLs.

### Example 2

**Statement:** The record type, where 'S' indicates a school-level record and 'D' indicates a district-level record.

**About:** column rtype of table satscores in database california_schools

**Evidence:**

```text
Source passage cited: CREATE TABLE satscores
(
    cds         TEXT not null
        primary key,
    rtype       TEXT  not null,
    sname       TEXT null,
    dname       TEXT null,
    cname       TEXT null,
    enroll12    INTEGER         not null,
    NumTstTakr  INTEGER          not null,
    AvgScrRead  INTEGER          null,
    AvgScrMath  INTEGER          null,
    AvgScrWrite INTEGER          null,
    NumGE1500   INTEGER          null,
--     PctGE1500   double      null,
        foreign key (cds) references schools (CDSCode)
)

Description file of table satscores (satscores.csv):
original_column_name,column_name,column_description,data_format,value_description
cds,,California Department Schools,text,
rtype,,rtype,text,unuseful
sname,school name,school name,text,
dname,district name,district segment,text,
cname,county name,county name,text,
enroll12,enrollment (1st-12nd grade),enrollment (1st-12nd grade),integer,
NumTstTakr,Number of Test Takers,Number of Test Takers in this school,integer,number of test takers in each school
AvgScrRead,average scores in Reading,average scores in Reading,integer,average scores in Reading
AvgScrMath,average scores in Math,average scores in Math,integer,average scores in Math
AvgScrWrite,average scores in writing,average scores in writing,integer,average scores in writing
NumGE1500,Number of Test Takers Whose Total SAT Scores Are Greater or Equal to 1500,Number of Test Takers Whose Total SAT Scores Are Greater or Equal to 1500,integer,"Number of Test Takers Whose Total SAT Scores Are Greater or Equal to 1500

commonsense evidence:

Excellence Rate = NumGE1500 / NumTstTakr"

Data profile of satscores.rtype (declared type TEXT): 2269 rows, 0 NULL, 2 distinct values, minimum 'D', maximum 'S'; most frequent values: 'S' (1749), 'D' (520)
```

**Decision:** unverifiable

**Reason (optional):** The column holds only 'S' and 'D', but neither the description file (which calls rtype 'unuseful') nor anything else shown says what the two letters mean. The reading is plausible, but the evidence does not decide it, so it is not correct; and nothing contradicts it, so it is not wrong.

Other cases: a statement whose core holds but which adds a detail the evidence does not support
(for example a unit that nowhere appears) is partly; a statement the evidence contradicts (for
example "never NULL" when the profile shows NULLs) is wrong.

---

## 1

**Statement:** The time of day at which the transaction occurred.

**About:** column Time of table transactions_1k in database debit_card_specializing

**Evidence:**

```text
Source passage cited: CREATE TABLE "transactions_1k"
(
    TransactionID INTEGER
        primary key autoincrement,
    Date          DATE,
    Time          TEXT,
    CustomerID    INTEGER,
    CardID        INTEGER,
    GasStationID  INTEGER,
    ProductID     INTEGER,
    Amount        INTEGER,
    Price         REAL
)

Description file of table transactions_1k (transactions_1k.csv):
original_column_name,column_name,column_description,data_format,value_description
TransactionID,Transaction ID,Transaction ID,integer,
Date,,Date,date,
Time,,Time,text,
CustomerID,Customer ID,Customer ID,integer,
CardID,Card ID,Card ID,integer,
GasStationID,Gas Station ID,Gas Station ID,integer,
ProductID,Product ID,Product ID,integer,
Amount,,Amount,integer,
Price,,Price,real,"commonsense evidence:

total price = Amount x Price"

Data profile of transactions_1k.Time (declared type TEXT): 1000 rows, 0 NULL, 599 distinct values, minimum '00:07:00', maximum '23:20:00'; most frequent values: '08:57:00' (8), '16:20:00' (5), '16:04:00' (5), '15:23:00' (5), '11:55:00' (5), '09:50:00' (5), '08:26:00' (5), '08:24:00' (5), '06:17:00' (5), '17:54:00' (4), '17:38:00' (4), '17:09:00' (4)
```

**Decision:** correct

**Reason (optional):** Supported by the table context (transactions_1k with TransactionID and Date), the column description ("Time"), and the 24-hour time values (00:07:00 to 23:20:00) in the data profile.

---

## 2

**Statement:** Stored code s means sulfur in atom.element.

**About:** valueentry 'sulfur' in database toxicology

**Evidence:**

```text
Source passage cited: column: element
description: the element of the toxicology
data format: text
value description: • cl: chlorine
• c: carbon
• h: hydrogen
• o: oxygen
• s: sulfur
• n: nitrogen
• p: phosphorus
• na: sodium
• br: bromine
• f: fluorine
• i: iodine
• sn: Tin
• pb: lead
• te: tellurium
• ca: Calcium

Description file of table atom (atom.csv):
original_column_name,column_name,column_description,data_format,value_description
atom_id,atom id,the unique id of atoms,text,
molecule_id,molecule id,identifying the molecule to which the atom belongs,text,"commonsense evidence:
TRXXX_i represents ith atom of molecule TRXXX"
element,,the element of the toxicology ,text,"• cl: chlorine
• c: carbon
• h: hydrogen
• o: oxygen
• s: sulfur
• n: nitrogen
• p: phosphorus
• na: sodium
• br: bromine
• f: fluorine
• i: iodine
• sn: Tin
• pb: lead
• te: tellurium
• ca: Calcium"

Data profile of atom.element (declared type TEXT): 9111 rows, 0 NULL, 18 distinct values, minimum 'br', maximum 'zn'; most frequent values: 'h' (4034), 'c' (3433), 'o' (737), 'n' (373), 'cl' (317), 's' (94), 'br' (46), 'na' (32), 'p' (23), 'f' (10), 'i' (3), 'sn' (2)
```

**Decision:** correct

**Reason (optional):** explicitely listed in description

---

## 3

**Statement:** the superpower name

**About:** column power_name of table superpower in database superhero

**Evidence:**

```text
Source passage cited: column: power_name
expanded name: power name
description: the superpower name
data format: text

Description file of table superpower (superpower.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,the unique identifier of the superpower,integer,
power_name,power name,the superpower name,text,

Data profile of superpower.power_name (declared type TEXT): 167 rows, 0 NULL, 167 distinct values, minimum 'Accelerated Healing', maximum 'Wind Control'; most frequent values: 'Wind Control' (1), 'Web Creation' (1), 'Weather Control' (1), 'Weapons Master' (1), 'Weapon-based Powers' (1), 'Water Control' (1), 'Wallcrawling' (1), 'Vitakinesis' (1), 'Vision - X-Ray' (1), 'Vision - Thermal' (1), 'Vision - Telescopic' (1), 'Vision - Night' (1)
```

**Decision:** correct

**Reason (optional):** same as description in evidence and sample fits

---

## 4

**Statement:** Aggregation: non-additive; a SUM over rows adds no meaningful quantity. It is a tactical attribute score on a fixed scale, so summing over rows is not meaningful.

**About:** column buildUpPlayPassing of table Team_Attributes in database european_football_2

**Evidence:**

```text
Source passage cited: CREATE TABLE `Team_Attributes` (
	`id`	INTEGER PRIMARY KEY AUTOINCREMENT,
	`team_fifa_api_id`	INTEGER,
	`team_api_id`	INTEGER,
	`date`	TEXT,
	`buildUpPlaySpeed`	INTEGER,
	`buildUpPlaySpeedClass`	TEXT,
	`buildUpPlayDribbling`	INTEGER,
	`buildUpPlayDribblingClass`	TEXT,
	`buildUpPlayPassing`	INTEGER,
	`buildUpPlayPassingClass`	TEXT,
	`buildUpPlayPositioningClass`	TEXT,
	`chanceCreationPassing`	INTEGER,
	`chanceCreationPassingClass`	TEXT,
	`chanceCreationCrossing`	INTEGER,
	`chanceCreationCrossingClass`	TEXT,
	`chanceCreationShooting`	INTEGER,
	`chanceCreationShootingClass`	TEXT,
	`chanceCreationPositioningClass`	TEXT,
	`defencePressure`	INTEGER,
	`defencePressureClass`	TEXT,
	`defenceAggression`	INTEGER,
	`defenceAggressionClass`	TEXT,
	`defenceTeamWidth`	INTEGER,
	`defenceTeamWidthClass`	TEXT,
	`defenceDefenderLineClass`	TEXT,
	FOREIGN KEY(`team_fifa_api_id`) REFERENCES `Team`(`team_fifa_api_id`),
	FOREIGN KEY(`team_api_id`) REFERENCES `Team`(`team_api_id`)
)

Description file of table Team_Attributes (Team_Attributes.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,the unique id for teams,integer,
team_fifa_api_id,team federation international football association api id,the id of the team fifa api,integer,
team_api_id,team api id,the id of the team api,integer,
date,,Date,text,e.g. 2010-02-22 00:00:00
buildUpPlaySpeed,build Up Play Speed,the speed in which attacks are put together ,integer,the score which is between 1-00 to measure the team's attack speed
buildUpPlaySpeedClass,build Up Play Speed Class,the speed class,text,"commonsense reasoning: 
• Slow: 1-33
• Balanced: 34-66
• Fast: 66-100"
buildUpPlayDribbling,build Up Play Dribbling,the tendency/ frequency of dribbling,integer,
buildUpPlayDribblingClass,build Up Play Dribbling Class,the dribbling class,text,"commonsense reasoning: 
• Little: 1-33
• Normal: 34-66
• Lots: 66-100"
buildUpPlayPassing,build Up Play Passing,affects passing distance and support from teammates,integer,
buildUpPlayPassingClass,build Up Play Passing Class,the passing class,text,"commonsense reasoning: 
• Short: 1-33
• Mixed: 34-66
• Long: 66-100"
buildUpPlayPositioningClass,build Up Play Positioning Class,A team's freedom of movement in the 1st two thirds of the pitch,text,Organised / Free Form
chanceCreationPassing,chance Creation Passing,Amount of risk in pass decision and run support,integer,
chanceCreationPassingClass,chance Creation Passing Class,the chance creation passing class,text,"commonsense reasoning: 
• Safe: 1-33
• Normal: 34-66
• Risky: 66-100"
chanceCreationCrossing,chance Creation Crossing,The tendency / frequency of crosses into the box,integer,
chanceCreationCrossingClass,chance Creation Crossing Class,the chance creation crossing class,text,"commonsense reasoning: 
• Little: 1-33
• Normal: 34-66
• Lots: 66-100"
chanceCreationShooting,chance Creation Shooting,The tendency / frequency of shots taken,integer,
chanceCreationShootingClass,chance Creation Shooting Class,the chance creation shooting class,text,"commonsense reasoning: 
• Little: 1-33
• Normal: 34-66
• Lots: 66-100"
chanceCreationPositioningClass,chance Creation Positioning Class,A team’s freedom of movement in the final third of the pitch,text,Organised / Free Form
defencePressure,defence Pressure,Affects how high up the pitch the team will start pressuring,integer,
defencePressureClass,defence Pressure Class,the defence pressure class,text,"commonsense reasoning: 
• Deep: 1-33
• Medium: 34-66
• High: 66-100"
defenceAggression,defence Aggression,Affect the team’s approach to tackling the ball possessor,integer,
defenceAggressionClass,defence Aggression Class,the defence aggression class,text,"commonsense reasoning: 
• Contain: 1-33
• Press: 34-66
• Double: 66-100"
defenceTeamWidth,defence Team Width,Affects how much the team will shift to the ball side,integer,
defenceTeamWidthClass,defence Team Width Class,the defence team width class,text,"commonsense reasoning: 
• Narrow: 1-33
• Normal: 34-66
• Wide: 66-100"
defenceDefenderLineClass,defence Defender Line Class,Affects the shape and strategy of the defence,text,Cover/ Offside Trap

Data profile of Team_Attributes.buildUpPlayPassing (declared type INTEGER): 1458 rows, 0 NULL, 58 distinct values, minimum '20', maximum '80'; most frequent values: '50' (118), '30' (81), '52' (75), '55' (69), '35' (65), '48' (62), '54' (59), '45' (58), '40' (58), '53' (51), '38' (44), '70' (43)
```

**Decision:** correct

**Reason (optional):** The statement is correct based on the values (20 - 80, as on a 1–100 scale also seen in the corresponding Class column); summing team attribute scores across rows yields no meaningful quantity. Taking an average would make sense, though that is not asked here.

---

## 5

**Statement:** unique identification number of the circuit

**About:** column circuitId of table circuits in database formula_1

**Evidence:**

```text
Source passage cited: column: circuitId
expanded name: circuit Id
description: unique identification number of the circuit
data format: integer

Description file of table circuits (circuits.csv):
original_column_name,column_name,column_description,data_format,value_description
circuitId,circuit Id ,unique identification number of the circuit ,integer ,
circuitRef,circuit reference name ,circuit reference name ,text,
name ,,full name of circuit ,text,
location  ,,location of circuit ,text,
country ,,country of circuit ,text,
lat ,latitude  ,latitude of location of circuit ,real,
lng ,longitude  ,longitude of location of circuit ,real,"commonsense evidence: 
Location coordinates: (lat, lng)"
alt ,,,integer ,not useful 
url ,,url ,text,

Data profile of circuits.circuitId (declared type INTEGER): 72 rows, 0 NULL, 72 distinct values, minimum '2', maximum '73'; most frequent values: '2' (1), '3' (1), '4' (1), '5' (1), '6' (1), '7' (1), '8' (1), '9' (1), '10' (1), '11' (1), '12' (1), '13' (1)
```

**Decision:** correct

**Reason (optional):** each number occures only one time, description is similar

---

## 6

**Statement:** Aggregation: non-additive; a SUM over rows adds no meaningful quantity. A rank is a position and summing ranks is not meaningful.

**About:** column edhrecRank of table cards in database card_games

**Evidence:**

```text
Source passage cited: CREATE TABLE "cards"
(
    id                      INTEGER           not null
        primary key autoincrement,
    artist                  TEXT,
    asciiName               TEXT,
    availability            TEXT,
    borderColor             TEXT,
    cardKingdomFoilId       TEXT,
    cardKingdomId           TEXT,
    colorIdentity           TEXT,
    colorIndicator          TEXT,
    colors                  TEXT,
    convertedManaCost       REAL,
    duelDeck                TEXT,
    edhrecRank              INTEGER,
    faceConvertedManaCost   REAL,
    faceName                TEXT,
    flavorName              TEXT,
    flavorText              TEXT,
    frameEffects            TEXT,
    frameVersion            TEXT,
    hand                    TEXT,
    hasAlternativeDeckLimit INTEGER default 0 not null,
    hasContentWarning       INTEGER default 0 not null,
    hasFoil                 INTEGER default 0 not null,
    hasNonFoil              INTEGER default 0 not null,
    isAlternative           INTEGER default 0 not null,
    isFullArt               INTEGER default 0 not null,
    isOnlineOnly            INTEGER default 0 not null,
    isOversized             INTEGER default 0 not null,
    isPromo                 INTEGER default 0 not null,
    isReprint               INTEGER default 0 not null,
    isReserved              INTEGER default 0 not null,
    isStarter               INTEGER default 0 not null,
    isStorySpotlight        INTEGER default 0 not null,
    isTextless              INTEGER default 0 not null,
    isTimeshifted           INTEGER default 0 not null,
    keywords                TEXT,
    layout                  TEXT,
    leadershipSkills        TEXT,
    life                    TEXT,
    loyalty                 TEXT,
    manaCost                TEXT,
    mcmId                   TEXT,
    mcmMetaId               TEXT,
    mtgArenaId              TEXT,
    mtgjsonV4Id             TEXT,
    mtgoFoilId              TEXT,
    mtgoId                  TEXT,
    multiverseId            TEXT,
    name                    TEXT,
    number                  TEXT,
    originalReleaseDate     TEXT,
    originalText            TEXT,
    originalType            TEXT,
    otherFaceIds            TEXT,
    power                   TEXT,
    printings               TEXT,
    promoTypes              TEXT,
    purchaseUrls            TEXT,
    rarity                  TEXT,
    scryfallId              TEXT,
    scryfallIllustrationId  TEXT,
    scryfallOracleId        TEXT,
    setCode                 TEXT,
    side                    TEXT,
    subtypes                TEXT,
    supertypes              TEXT,
    tcgplayerProductId      TEXT,
    text                    TEXT,
    toughness               TEXT,
    type                    TEXT,
    types                   TEXT,
    uuid                    TEXT              not null
        unique,
    variations              TEXT,
    watermark               TEXT
)

Description file of table cards (cards.csv):
original_column_name,column_name,column_description,data_format,value_description
id,unique id number identifying the cards,,integer,
artist,,The name of the artist that illustrated the card art.,text,
asciiName,ascii Name,The ASCII(opens new window) (Basic/128) code formatted card name with no special unicode characters.,text,
availability,,A list of the card's available printing types.,text,"""arena"", ""dreamcast"", ""mtgo"", ""paper"", ""shandalar"""
borderColor,border Color,The color of the card border.,text,"""black"", ""borderless"", ""gold"", ""silver"", ""white"""
cardKingdomFoilId,card Kingdom Foil Id,card Kingdom Foil Id,text,"commonsense evidence:
cardKingdomFoilId, when paired with cardKingdomId that is not Null, is incredibly powerful. "
cardKingdomId,card Kingdom Id,card Kingdom Id,text,A list of all the colors in the color indicator
colorIdentity,color Identity,"A list of all the colors found in manaCost, colorIndicator, and text",text,
colorIndicator,color Indicator,A list of all the colors in the color indicator (The symbol prefixed to a card's types).,text,
colors,,A list of all the colors in manaCost and colorIndicator. ,text,"Some cards may not have values, such as cards with ""Devoid"" in its text."
convertedManaCost,converted Mana Cost,The converted mana cost of the card. Use the manaValue property.,real,"if value is higher, it means that this card cost more converted mana "
duelDeck,duel Deck,The indicator for which duel deck the card is in.,text,
edhrecRank,rec Rank in edh,The card rank on EDHRec,integer,
faceConvertedManaCost,face Converted Mana Cost,The converted mana cost or mana value for the face for either half or part of the card. ,real,"if value is higher, it means that this card cost more converted mana for the face"
faceName,face Name,The name on the face of the card.,text,
flavorName,flavor Name,The promotional card name printed above the true card name on special cards that has no game function.,text,The promotional card name printed above the true card name on special cards that has no game function.
flavorText,flavor Text,The italicized text found below the rules text that has no game function.,text,The italicized text found below the rules text that has no game function.
frameEffects,frame Effects,The visual frame effects.,text,"""colorshifted"", ""companion"", ""compasslanddfc"", ""devoid"", ""draft"", ""etched"", ""extendedart"", ""fullart"", ""inverted"", ""legendary"", ""lesson"", ""miracle"", ""mooneldrazidfc"", ""nyxtouched"", ""originpwdfc"", ""showcase"", ""snow"", ""sunmoondfc"", ""textless"", ""tombstone"", ""waxingandwaningmoondfc"""
frameVersion,frame Version,The version of the card frame style.,text,"""1993"", ""1997"", ""2003"", ""2015"", ""future"""
hand,,The starting maximum hand size total modifier. ,text,"A + or - character precedes an integer. 
commonsense evidence:
positive maximum hand size: +1, +2, ....
negative maximum hand size: -1, ....
neural maximum hand size: 0...."
hasAlternativeDeckLimit,has Alternative Deck Limit,If the card allows a value other than 4 copies in a deck.,integer,0: disallow 1: allow
hasContentWarning,has Content Warning,If the card marked by Wizards of the Coast (opens new window) for having sensitive content. See this official article (opens new window) for more information.,integer,"0: doesn't have 1: has sensitve content or Wizards of the Coast
commonsense evidence:
Cards with this property may have missing or degraded properties and values. "
hasFoil,has Foil,If the card can be found in foil,integer,0: cannot be found 1: can be found
hasNonFoil,has Non Foil,If the card can be found in non-foil,integer,0: cannot be found 1: can be found
isAlternative,is Alternative,If the card is an alternate variation to an original printing,integer,0: is not 1: is
isFullArt,is Full Art,If the card has full artwork.,integer,"0: doesn't have, 1: has full artwork"
isOnlineOnly,is Online Only,If the card is only available in online game variations.,integer,0: is not 1: is
isOversized,is Oversized,If the card is oversized.,integer,0: is not 1: is
isPromo,is Promotion,If the card is a promotional printing.,integer,0: is not 1: is
isReprint,is Reprint,If the card has been reprinted.,integer,0: has not 1: has not been
isReserved,is Reserved,If the card is on the Magic: The Gathering Reserved List (opens new window),integer,"If the card is on the Magic, it will appear in The Gathering Reserved List"
isStarter,is Starter,If the card is found in a starter deck such as Planeswalker/Brawl decks.,integer,0: is not 1: is
isStorySpotlight,is Story Spotlight,If the card is a Story Spotlight card.,integer,0: is not 1: is
isTextless,is Text less,If the card does not have a text box.,integer,"commonsense evidence:
0: has a text box;
1: doesn't have a text box;"
isTimeshifted,is Time shifted,If the card is time shifted,integer,"commonsense evidence:
If the card is ""timeshifted"", a feature of certain sets where a card will have a different frameVersion."
keywords,,A list of keywords found on the card.,text,
layout,,"The type of card layout. For a token card, this will be ""token""",text,
leadershipSkills,leadership Skills,A list of formats the card is legal to be a commander in,text,
life,,The starting life total modifier. A plus or minus character precedes an integer.,text,
loyalty,,The starting loyalty value of the card.,text,"Used only on cards with ""Planeswalker"" in its types. empty means unkown"
manaCost,mana Cost ,The mana cost of the card wrapped in brackets for each value.,text,"commonsense evidence:
manaCost is unconverted mana cost"
mcmId,,,text,NOT USEFUL
mcmMetaId,,,text,NOT USEFUL
mtgArenaId,,,text,NOT USEFUL
mtgjsonV4Id,,,text,NOT USEFUL
mtgoFoilId,,,text,NOT USEFUL
mtgoId,,,text,NOT USEFUL
multiverseId,,,text,NOT USEFUL
name,,The name of the card.,text,"Cards with multiple faces, like ""Split"" and ""Meld"" cards are given a delimiter."
number,,The number of the card,text,
originalReleaseDate,,original Release Date,text,"The original release date in ISO 8601(opens new window) format for a promotional card printed outside of a cycle window, such as Secret Lair Drop promotions."
originalText,,original Text,text,The text on the card as originally printed.
originalType,,original Type,text,The type of the card as originally printed. Includes any supertypes and subtypes.
otherFaceIds,,other Face Ids,text,"A list of card UUID's to this card's counterparts, such as transformed or melded faces."
power,,The power of the card.,text,"commonsense evidence:
∞ means infinite power
null or * refers to unknown power"
printings,,"A list of set printing codes the card was printed in, formatted in uppercase.",text,
promoTypes,promo Types,A list of promotional types for a card.,text,"""arenaleague"", ""boosterfun"", ""boxtopper"", ""brawldeck"", ""bundle"", ""buyabox"", ""convention"", ""datestamped"", ""draculaseries"", ""draftweekend"", ""duels"", ""event"", ""fnm"", ""gameday"", ""gateway"", ""giftbox"", ""gilded"", ""godzillaseries"", ""instore"", ""intropack"", ""jpwalker"", ""judgegift"", ""league"", ""mediainsert"", ""neonink"", ""openhouse"", ""planeswalkerstamped"", ""playerrewards"", ""playpromo"", ""premiereshop"", ""prerelease"", ""promopack"", ""release"", ""setpromo"", ""stamped"", ""textured"", ""themepack"", ""thick"", ""tourney"", ""wizardsplaynetwork"""
purchaseUrls,purchase Urls,Links that navigate to websites where the card can be purchased.,text,
rarity,,The card printing rarity.,text,
scryfallId,,,text,NOT USEFUL
scryfallIllustrationId,,,text,NOT USEFUL
scryfallOracleId,,,text,NOT USEFUL
setCode,Set Code,The set printing code that the card is from.,text,
side,,The identifier of the card side. ,text,"Used on cards with multiple faces on the same card.
commonsense evidence:
if this value is empty, then it means this card doesn't have multiple faces on the same card."
subtypes,,A list of card subtypes found after em-dash.,text,
supertypes,super types,A list of card supertypes found before em-dash.,text,"commonsense evidence:
list of all types should be the union of subtypes and supertypes"
tcgplayerProductId,tcg player ProductId,,text,
text,,The rules text of the card.,text,
toughness,,The toughness of the card.,text,
type,,"The type of the card as visible, including any supertypes and subtypes.",text,"""Artifact"", ""Card"", ""Conspiracy"", ""Creature"", ""Dragon"", ""Dungeon"", ""Eaturecray"", ""Elemental"", ""Elite"", ""Emblem"", ""Enchantment"", ""Ever"", ""Goblin"", ""Hero"", ""Instant"", ""Jaguar"", ""Knights"", ""Land"", ""Phenomenon"", ""Plane"", ""Planeswalker"", ""Scariest"", ""Scheme"", ""See"", ""Sorcery"", ""Sticker"", ""Summon"", ""Token"", ""Tribal"", ""Vanguard"", ""Wolf"", ""You’ll"", ""instant"""
types,,"A list of all card types of the card, including Un‑sets and gameplay variants.",text,
uuid,,The universal unique identifier (v5) generated by MTGJSON. Each entry is unique.,text,NOT USEFUL
variations,,,text,
watermark,,The name of the watermark on the card.,text,

Data profile of cards.edhrecRank (declared type INTEGER): 56822 rows, 4761 NULL, 20660 distinct values, minimum '1', maximum '20900'; most frequent values: '808' (49), '5084' (48), '17' (48), '6228' (44), '47' (44), '14' (43), '172' (40), '138' (40), '8' (40), '2659' (36), '624' (36), '12' (36)
```

**Decision:** correct

**Reason (optional):** sample shows rank from 1 to 20900, weird that some ranks occure multiple times but in any case summing up ranks makes no sense

---

## 7

**Statement:** The income table logs all monetary inflows to the student club, such as membership dues, fundraising, sponsorship, and school appropriations. Each record identifies the date and amount received, the source of the funds, and optionally links to a member. The table appears to track both regular dues payments and larger one-time contributions.

**About:** table 'income' in database student_club

**Evidence:**

```text
Source passage cited: CREATE TABLE "income"
(
    income_id      TEXT
        constraint income_pk
            primary key,
    date_received  TEXT,
    amount         INTEGER,
    source         TEXT,
    notes          TEXT,
    link_to_member TEXT,
    foreign key (link_to_member) references member(member_id)
)

Description file of table income (Income.csv):
original_column_name,column_name,column_description,data_format,value_description
income_id,income id,A unique identifier for each record of income,text,
date_received,date received,the date that the fund received,text,
amount,,amount of funds,integer,the unit is dollar
source,,"A value indicating where the funds come from such as dues, or the annual university allocation",text,
notes,,A free-text value giving any needed details about the receipt of funds,text,
link_to_member,link to member,link to member,text,

Declared schema of table income:
CREATE TABLE "income"
(
    income_id      TEXT
        constraint income_pk
            primary key,
    date_received  TEXT,
    amount         INTEGER,
    source         TEXT,
    notes          TEXT,
    link_to_member TEXT,
    foreign key (link_to_member) references member(member_id)
)
5 sample rows of table income (income_id, date_received, amount, source, notes, link_to_member):
('rec0s9ZrO15zhzUeE', '2019-10-17', '50', 'Dues', NULL, 'reccW7q1KkhSKZsea')
('rec7f5XMQZexgtQJo', '2019-09-04', '50', 'Dues', NULL, 'recTjHY5xXhvkCdVT')
('rec8BUJa8GXUjiglg', '2019-10-08', '50', 'Dues', NULL, 'recUdRhbhcEO1Hk5r')
('rec8V9BPNIoewWt2z', '2019-10-02', '50', 'Dues', NULL, 'rec3pH4DxMcWHMRB7')
('recCRWMfFqifuKMc6', '2019-09-18', '50', 'Dues', NULL, 'rec28ORZgcm1dtqBZ')
```

**Decision:** partly

**Reason (optional):** core is correct but the examples (membership dues, fundraising, sponsorship, and school appropriations) are not fully covered by the evidence desc (dues, or the annual university allocation) or example (Dues) and the last sentence that it tracks "larger one-time contributions" is also not covered by the evidence.

---

## 8

**Statement:** The number of students aged 5-17 eligible for free meals, and the eligible free rate is calculated as Free Meal Count divided by Enrollment.

**About:** column Free Meal Count (Ages 5-17) of table frpm in database california_schools

**Evidence:**

```text
Source passage cited: column: Free Meal Count (Ages 5-17)
description: Free Meal Count (Ages 5-17)
data format: real
value description: commonsense evidence:

eligible free rate = Free Meal Count / Enrollment

Description file of table frpm (frpm.csv):
original_column_name,column_name,column_description,data_format,value_description
CDSCode,,CDSCode,integer,
Academic Year,,Academic Year,integer ,
County Code,,County Code,integer,
District Code,,District Code,integer,
School Code ,,School Code,integer,
County Name,,County Code ,text,
District Name ,,District Name ,text,
School Name,,School Name ,text,
District Type,,District Type,text,
School Type ,,School Type ,text,
Educational Option Type,,Educational Option Type,text,
NSLP Provision Status,,NSLP Provision Status,text,
Charter School (Y/N),,Charter School (Y/N),integer,"0: N;
1: Y"
Charter School Number,,Charter School Number,text,
Charter Funding Type,,Charter Funding Type,text,
IRC,,,integer,Not useful
Low Grade,,Low Grade,text,
High Grade,,High Grade,text,
Enrollment (K-12),,Enrollment (K-12),real,"commonsense evidence:

K-12: 1st grade - 12nd grade "
Free Meal Count (K-12),,Free Meal Count (K-12),real,"commonsense evidence:

eligible free rate = Free Meal Count / Enrollment"
Percent (%) Eligible Free (K-12),,,real,
FRPM Count (K-12),,Free or Reduced Price Meal Count (K-12),real,"commonsense evidence:

eligible FRPM rate = FRPM / Enrollment"
Percent (%) Eligible FRPM (K-12),,,real,
Enrollment (Ages 5-17),,Enrollment (Ages 5-17),real,
Free Meal Count (Ages 5-17),,Free Meal Count (Ages 5-17),real,"commonsense evidence:

eligible free rate = Free Meal Count / Enrollment"
 Percent (%) Eligible Free (Ages 5-17),,,real,
FRPM Count (Ages 5-17),,,real,
Percent (%) Eligible FRPM (Ages 5-17),,,real,
2013-14 CALPADS Fall 1 Certification Status,,2013-14 CALPADS Fall 1 Certification Status,integer,

Data profile of frpm.Free Meal Count (Ages 5-17) (declared type REAL): 9986 rows, 78 NULL, 1205 distinct values, minimum '1.0', maximum '3864.0'; most frequent values: '6.0' (63), '1.0' (59), '4.0' (58), '5.0' (56), '12.0' (55), '9.0' (54), '8.0' (53), '2.0' (53), '3.0' (52), '11.0' (49), '10.0' (47), '7.0' (46)
```

**Decision:** correct

**Reason (optional):** info in description and sample

---

## 9

**Statement:** Amount of risk in pass decision and run support

**About:** column chanceCreationPassing of table Team_Attributes in database european_football_2

**Evidence:**

```text
Source passage cited: column: chanceCreationPassing
expanded name: chance Creation Passing
description: Amount of risk in pass decision and run support
data format: integer

Description file of table Team_Attributes (Team_Attributes.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,the unique id for teams,integer,
team_fifa_api_id,team federation international football association api id,the id of the team fifa api,integer,
team_api_id,team api id,the id of the team api,integer,
date,,Date,text,e.g. 2010-02-22 00:00:00
buildUpPlaySpeed,build Up Play Speed,the speed in which attacks are put together ,integer,the score which is between 1-00 to measure the team's attack speed
buildUpPlaySpeedClass,build Up Play Speed Class,the speed class,text,"commonsense reasoning: 
• Slow: 1-33
• Balanced: 34-66
• Fast: 66-100"
buildUpPlayDribbling,build Up Play Dribbling,the tendency/ frequency of dribbling,integer,
buildUpPlayDribblingClass,build Up Play Dribbling Class,the dribbling class,text,"commonsense reasoning: 
• Little: 1-33
• Normal: 34-66
• Lots: 66-100"
buildUpPlayPassing,build Up Play Passing,affects passing distance and support from teammates,integer,
buildUpPlayPassingClass,build Up Play Passing Class,the passing class,text,"commonsense reasoning: 
• Short: 1-33
• Mixed: 34-66
• Long: 66-100"
buildUpPlayPositioningClass,build Up Play Positioning Class,A team's freedom of movement in the 1st two thirds of the pitch,text,Organised / Free Form
chanceCreationPassing,chance Creation Passing,Amount of risk in pass decision and run support,integer,
chanceCreationPassingClass,chance Creation Passing Class,the chance creation passing class,text,"commonsense reasoning: 
• Safe: 1-33
• Normal: 34-66
• Risky: 66-100"
chanceCreationCrossing,chance Creation Crossing,The tendency / frequency of crosses into the box,integer,
chanceCreationCrossingClass,chance Creation Crossing Class,the chance creation crossing class,text,"commonsense reasoning: 
• Little: 1-33
• Normal: 34-66
• Lots: 66-100"
chanceCreationShooting,chance Creation Shooting,The tendency / frequency of shots taken,integer,
chanceCreationShootingClass,chance Creation Shooting Class,the chance creation shooting class,text,"commonsense reasoning: 
• Little: 1-33
• Normal: 34-66
• Lots: 66-100"
chanceCreationPositioningClass,chance Creation Positioning Class,A team’s freedom of movement in the final third of the pitch,text,Organised / Free Form
defencePressure,defence Pressure,Affects how high up the pitch the team will start pressuring,integer,
defencePressureClass,defence Pressure Class,the defence pressure class,text,"commonsense reasoning: 
• Deep: 1-33
• Medium: 34-66
• High: 66-100"
defenceAggression,defence Aggression,Affect the team’s approach to tackling the ball possessor,integer,
defenceAggressionClass,defence Aggression Class,the defence aggression class,text,"commonsense reasoning: 
• Contain: 1-33
• Press: 34-66
• Double: 66-100"
defenceTeamWidth,defence Team Width,Affects how much the team will shift to the ball side,integer,
defenceTeamWidthClass,defence Team Width Class,the defence team width class,text,"commonsense reasoning: 
• Narrow: 1-33
• Normal: 34-66
• Wide: 66-100"
defenceDefenderLineClass,defence Defender Line Class,Affects the shape and strategy of the defence,text,Cover/ Offside Trap

Data profile of Team_Attributes.chanceCreationPassing (declared type INTEGER): 1458 rows, 0 NULL, 50 distinct values, minimum '21', maximum '80'; most frequent values: '50' (109), '55' (94), '52' (90), '53' (76), '48' (71), '49' (68), '45' (61), '70' (60), '65' (49), '54' (48), '60' (47), '56' (43)
```

**Decision:** correct

**Reason (optional):** equal description

---

## 10

**Statement:** Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. PT is a prothrombin time measured per patient per date, so summing across rows is meaningful if the same unit applies.

**About:** column PT of table Laboratory in database thrombosis_prediction

**Evidence:**

```text
Source passage cited: CREATE TABLE Laboratory
(
    ID        INTEGER  default 0            not null,
    Date      DATE default '0000-00-00' not null,
    GOT       INTEGER                       null,
    GPT       INTEGER                        null,
    LDH       INTEGER                        null,
    ALP       INTEGER                        null,
    TP        REAL             null,
    ALB       REAL             null,
    UA        REAL             null,
    UN        INTEGER                       null,
    CRE       REAL             null,
    `T-BIL`   REAL             null,
    `T-CHO`   INTEGER                       null,
    TG        INTEGER                       null,
    CPK       INTEGER                       null,
    GLU       INTEGER                       null,
    WBC       REAL             null,
    RBC       REAL             null,
    HGB       REAL             null,
    HCT       REAL             null,
    PLT       INTEGER                       null,
    PT        REAL             null,
    APTT      INTEGER                       null,
    FG        REAL             null,
    PIC       INTEGER                       null,
    TAT       INTEGER                       null,
    TAT2      INTEGER                       null,
    `U-PRO`   TEXT              null,
    IGG       INTEGER                       null,
    IGA       INTEGER                       null,
    IGM       INTEGER                       null,
    CRP       TEXT              null,
    RA        TEXT              null,
    RF        TEXT              null,
    C3        INTEGER                       null,
    C4        INTEGER                       null,
    RNP       TEXT              null,
    SM        TEXT              null,
    SC170     TEXT              null,
    SSA       TEXT              null,
    SSB       TEXT              null,
    CENTROMEA TEXT              null,
    DNA       TEXT              null,
    `DNA-II`  INTEGER                       null,
    primary key (ID, Date),
        foreign key (ID) references Patient (ID)
            on update cascade on delete cascade
)

Description file of table Laboratory (Laboratory.csv):
original_column_name,column_name,column_description,data_format,value_description
ID,,identification of the patient,integer,
Date,,Date of the laboratory tests (YYMMDD),date,
GOT,AST glutamic oxaloacetic transaminase,AST glutamic oxaloacetic transaminase,integer,"Commonsense evidence:

Normal range: N < 60"
GPT,ALT glutamic pyruvic transaminase,ALT glutamic pyruvic transaminase,integer,"Commonsense evidence:

Normal range: N < 60"
LDH,lactate dehydrogenase,lactate dehydrogenase,integer,"Commonsense evidence:

Normal range: N < 500"
ALP,alkaliphophatase,alkaliphophatase,integer,"Commonsense evidence:

Normal range: N < 300"
TP,total protein,total protein,real,"Commonsense evidence:

Normal range: 6.0 < N < 8.5"
ALB,albumin,albumin,real,"Commonsense evidence:

Normal range: 3.5 < N < 5.5"
UA,uric acid,uric acid,real,"Commonsense evidence:

Normal range: N > 8.0 (Male)N > 6.5 (Female)"
UN,urea nitrogen,urea nitrogen,integer,"Commonsense evidence:

Normal range: N < 30"
CRE,creatinine,creatinine,real,"Commonsense evidence:

Normal range: N < 1.5"
T-BIL,total bilirubin,total bilirubin,real,"Commonsense evidence:

Normal range: N < 2.0"
T-CHO,total cholesterol,total cholesterol,integer,"Commonsense evidence:
Normal range: N < 250"
TG,triglyceride,triglyceride,integer,"Commonsense evidence:

Normal range: N < 200"
CPK,creatinine phosphokinase,creatinine phosphokinase,integer,"Commonsense evidence:
Normal range: N < 250"
GLU,blood glucose,blood glucose,integer,"Commonsense evidence:
Normal range: N < 180"
WBC,White blood cell,White blood cell,real,"Commonsense evidence:
Normal range: 3.5 < N < 9.0"
RBC,Red blood cell,Red blood cell,real,"Commonsense evidence:

Normal range: 3.5 < N < 6.0"
HGB,Hemoglobin,Hemoglobin,real,"Commonsense evidence:

Normal range: 10 < N < 17"
HCT,Hematoclit,Hematoclit,real,"Commonsense evidence:
Normal range: 29 < N < 52"
PLT,platelet,platelet,integer,"Commonsense evidence:

Normal range: 100 < N < 400"
PT,prothrombin time,prothrombin time,real,"Commonsense evidence:

Normal range: N < 14"
APTT,activated partial prothrombin time,activated partial prothrombin time,integer,"Commonsense evidence:

Normal range: N < 45"
FG,fibrinogen,fibrinogen,real,"Commonsense evidence:

Normal range: 150 < N < 450"
PIC,,,,
TAT,,,,
TAT2,,,,
U-PRO,proteinuria,proteinuria,text,"Commonsense evidence:

Normal range: 0 < N < 30"
IGG,Ig G,Ig G,integer,"Commonsense evidence:

Normal range: 900 < N < 2000"
IGA,Ig A,Ig A,integer,"Commonsense evidence:

Normal range: 80 < N < 500"
IGM,Ig M,Ig M,integer,"Commonsense evidence:

Normal range: 40 < N < 400"
CRP,C-reactive protein,C-reactive protein,text,"Commonsense evidence:

Normal range: N= -, +-, or N < 1.0"
RA,Rhuematoid Factor,Rhuematoid Factor,text,"Commonsense evidence:

Normal range: N= -, +-"
RF,RAHA,RAHA,text,"Commonsense evidence:

Normal range: N < 20"
C3,complement 3,complement 3,integer,"Commonsense evidence:

Normal range: N > 35"
C4,complement 4,complement 4,integer,"Commonsense evidence:

Normal range: N > 10"
RNP,anti-ribonuclear protein,anti-ribonuclear protein,text,"Commonsense evidence:

Normal range: N= -, +-"
SM,anti-SM,anti-SM,text,"Commonsense evidence:

Normal range: N= -, +-"
SC170,anti-scl70,anti-scl70,text,"Commonsense evidence:

Normal range: N= -, +-"
SSA,anti-SSA,anti-SSA,text,"Commonsense evidence:

Normal range: N= -, +-"
SSB,anti-SSB,anti-SSB,text,"Commonsense evidence:

Normal range: N= -, +-"
CENTROMEA,anti-centromere,anti-centromere,text,"Commonsense evidence:

Normal range: N= -, +-"
DNA,anti-DNA,anti-DNA,text,"Commonsense evidence:

Normal range: N < 8"
DNA-II,anti-DNA,anti-DNA,integer,"Commonsense evidence:

Normal range: N < 8"

Data profile of Laboratory.PT (declared type REAL): 13908 rows, 13287 NULL, 104 distinct values, minimum '10.1', maximum '27.0'; most frequent values: '11.3' (27), '11.4' (26), '11.8' (23), '11.9' (22), '12.0' (19), '11.6' (18), '12.2' (17), '11.7' (17), '11.2' (17), '11.1' (17), '11.0' (17), '12.1' (15)
```

**Decision:** wrong

**Reason (optional):** not meaningful to sum pacient specific values

---

## 11

**Statement:** duration time

**About:** column date of table races in database formula_1

**Evidence:**

```text
Source passage cited: column: date
description: duration time
data format: date

Description file of table races (races.csv):
original_column_name,column_name,column_description,data_format,value_description
raceId ,race ID ,the unique identification number identifying the race ,integer ,
year ,,year ,integer ,
round ,,round ,integer ,
circuitId ,Circuit Id ,circuit Id ,integer ,
name ,,name of the race ,text,
date ,,duration time ,date,
time ,,time of the location ,text,
url ,,introduction of races ,text,

Data profile of races.date (declared type DATE): 954 rows, 0 NULL, 954 distinct values, minimum '1950-05-13', maximum '2017-11-26'; most frequent values: '2017-11-26' (1), '2017-11-12' (1), '2017-10-29' (1), '2017-10-22' (1), '2017-10-08' (1), '2017-10-01' (1), '2017-09-17' (1), '2017-09-03' (1), '2017-08-27' (1), '2017-07-30' (1), '2017-07-16' (1), '2017-07-09' (1)
```

**Decision:** wrong

**Reason (optional):** description in evidence (and therefore the statement that is the same) dont fit sample which is date not (duration) time

---

## 12

**Statement:** The area for which the amount is budgeted, such as, advertisement, food, parking

**About:** column category of table budget in database student_club

**Evidence:**

```text
Source passage cited: column: category
description: The area for which the amount is budgeted, such as, advertisement, food, parking
data format: text

Description file of table budget (Budget.csv):
original_column_name,column_name,column_description,data_format,value_description
budget_id,budget id,A unique identifier for the budget entry,text,
category,,"The area for which the amount is budgeted, such as, advertisement, food, parking",text,
spent,,The total amount spent in the budgeted category for an event.,real,the unit is dollar. This is summarized from the Expense table
remaining,,A value calculated as the amount budgeted minus the amount spent,real,"the unit is dollar 
commonsense evidence: If the remaining < 0, it means that the cost has exceeded the budget."
amount,,The amount budgeted for the specified category and event,integer,"the unit is dollar 
commonsense evidence:
some computation like: amount = spent + remaining "
event_status,event status,the status of the event,text,"Closed / Open/ Planning 
commonsense evidence: 
• Closed: It means that the event is closed. The spent and the remaining won't change anymore.
• Open: It means that the event is already opened. The spent and the remaining will change with new expenses.
• Planning: The event is not started yet but is planning. The spent and the remaining won't change at this stage. "
link_to_event,link to event,The unique identifier of the event to which the budget line applies.,text,References the Event table

Data profile of budget.category (declared type TEXT): 52 rows, 0 NULL, 5 distinct values, minimum 'Advertisement', maximum 'Speaker Gifts'; most frequent values: 'Food' (22), 'Advertisement' (15), 'Speaker Gifts' (7), 'Parking' (7), 'Club T-Shirts' (1)
```

**Decision:** correct

**Reason (optional):**

---

## 13

**Statement:** Stored code UROK means interest credited in trans.k_symbol.

**About:** valueentry 'interest credited' in database financial

**Evidence:**

```text
Source passage cited: column: k_symbol
expanded name: characterization of the transaction
data format: text
value description: "POJISTNE": stands for insurrance payment
"SLUZBY": stands for payment for statement
"UROK": stands for interest credited
"SANKC. UROK": sanction interest if negative balance
"SIPO": stands for household
"DUCHOD": stands for old-age pension
"UVER": stands for loan payment

Description file of table trans (trans.csv):
original_column_name,column_name,column_description,data_format,value_description
trans_id,transaction id,transaction id,integer,
account_id,,,integer,
date,date of transaction,date of transaction,date,
type,+/- transaction,+/- transaction,text,"""PRIJEM"" stands for credit
""VYDAJ"" stands for withdrawal"
operation,mode of transaction,mode of transaction,text,"""VYBER KARTOU"": credit card withdrawal
""VKLAD"": credit in cash
""PREVOD Z UCTU"" :collection from another bank
""VYBER"": withdrawal in cash
""PREVOD NA UCET"": remittance to another bank"
amount,amount of money,amount of money,integer,Unit：USD
balance,balance after transaction,balance after transaction,integer,Unit：USD
k_symbol,characterization of the transaction,,text,"""POJISTNE"": stands for insurrance payment
""SLUZBY"": stands for payment for statement
""UROK"": stands for interest credited
""SANKC. UROK"": sanction interest if negative balance
""SIPO"": stands for household
""DUCHOD"": stands for old-age pension
""UVER"": stands for loan payment"
bank,bank of the partner,,text,each bank has unique two-letter code
account,account of the partner,,integer,

Data profile of trans.k_symbol (declared type TEXT): 1056320 rows, 481881 NULL, 8 distinct values, minimum ' ', maximum 'UVER'; most frequent values: 'UROK' (183114), 'SLUZBY' (155832), 'SIPO' (118065), ' ' (53433), 'DUCHOD' (30338), 'POJISTNE' (18500), 'UVER' (13580), 'SANKC. UROK' (1577)
```

**Decision:** correct

**Reason (optional):**

---

## 14

**Statement:** Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. CommentCount is a count of comments per post, so summing over posts gives the total number of comments.

**About:** column CommentCount of table posts in database codebase_community

**Evidence:**

```text
Source passage cited: CREATE TABLE posts
(
    Id                    INTEGER          not null UNIQUE
        primary key,
    PostTypeId            INTEGER          null,
    AcceptedAnswerId      INTEGER          null,
    CreaionDate           DATETIME     null,
    Score                 INTEGER          null,
    ViewCount             INTEGER          null,
    Body                  TEXT     null,
    OwnerUserId           INTEGER          null,
    LasActivityDate       DATETIME     null,
    Title                 TEXT null,
    Tags                  TEXT null,
    AnswerCount           INTEGER          null,
    CommentCount          INTEGER          null,
    FavoriteCount         INTEGER          null,
    LastEditorUserId      INTEGER          null,
    LastEditDate          DATETIME     null,
    CommunityOwnedDate    DATETIME    null,
    ParentId              INTEGER          null,
    ClosedDate            DATETIME     null,
    OwnerDisplayName      TEXT null,
    LastEditorDisplayName TEXT null,
        foreign key (LastEditorUserId) references users (Id)
            on update cascade on delete cascade,
        foreign key (OwnerUserId) references users (Id)
            on update cascade on delete cascade,
        foreign key (ParentId) references posts (Id)
            on update cascade on delete cascade
)

Description file of table posts (posts.csv):
original_column_name,column_name,column_description,data_format,value_description
Id,,the post id,integer,
PostTypeId,Post Type Id,the id of the post type,integer,
AcceptedAnswerId,Accepted Answer Id,the accepted answer id of the post ,integer,
CreaionDate,Creation Date,the creation date of the post,datetime,
Score,,the score of the post,integer,
ViewCount,View Count,the view count of the post,integer,"commonsense evidence:
Higher view count means the post has higher popularity"
Body,,the body of the post,text,
OwnerUserId,Owner User Id,the id of the owner user,integer,
LasActivityDate,Last Activity Date,the last activity date,datetime,
Title,,the title of the post,text,
Tags,,the tag of the post,text,
AnswerCount,Answer Count,the total number of answers of the post,integer,
CommentCount,Comment Count,the total number of comments of the post,integer,
FavoriteCount,Favorite Count,the total number of favorites of the post,integer,"commonsense evidence:
more favorite count refers to more valuable posts. "
LastEditorUserId,Last Editor User Id,the id of the last editor,integer,
LastEditDate,Last Edit Date,the last edit date,datetime,
CommunityOwnedDate,Community Owned Date,the community owned date,datetime,
ParentId,ParentId,the id of the parent post,integer,"commonsense evidence:
If the parent id is null, the post is the root post. Otherwise, the post is the child post of other post. "
ClosedDate,Closed Date,the closed date of the post,data_format,"commonsense evidence:
if ClosedDate is null or empty, it means this post is not well-finished
if CloseDate is not null or empty, it means this post has well-finished."
OwnerDisplayName,Owner Display Name,the display name of the post owner,text,
LastEditorDisplayName,Last Editor Display Name,the display name of the last editor,text,

Data profile of posts.CommentCount (declared type INTEGER): 91966 rows, 0 NULL, 39 distinct values, minimum '0', maximum '45'; most frequent values: '0' (38553), '1' (15091), '2' (12741), '3' (7965), '4' (5645), '5' (3699), '6' (2636), '7' (1723), '8' (1210), '9' (844), '10' (560), '11' (363)
```

**Decision:** correct

**Reason (optional):**

---

## 15

**Statement:** A single row represents one debit card transaction at a gas station, recording the date, time, customer, card, station, product, amount, and total price.

**About:** table 'transactions_1k' in database debit_card_specializing

**Evidence:**

```text
Source passage cited: CREATE TABLE "transactions_1k"
(
    TransactionID INTEGER
        primary key autoincrement,
    Date          DATE,
    Time          TEXT,
    CustomerID    INTEGER,
    CardID        INTEGER,
    GasStationID  INTEGER,
    ProductID     INTEGER,
    Amount        INTEGER,
    Price         REAL
)

Description file of table transactions_1k (transactions_1k.csv):
original_column_name,column_name,column_description,data_format,value_description
TransactionID,Transaction ID,Transaction ID,integer,
Date,,Date,date,
Time,,Time,text,
CustomerID,Customer ID,Customer ID,integer,
CardID,Card ID,Card ID,integer,
GasStationID,Gas Station ID,Gas Station ID,integer,
ProductID,Product ID,Product ID,integer,
Amount,,Amount,integer,
Price,,Price,real,"commonsense evidence:

total price = Amount x Price"

Declared schema of table transactions_1k:
CREATE TABLE "transactions_1k"
(
    TransactionID INTEGER
        primary key autoincrement,
    Date          DATE,
    Time          TEXT,
    CustomerID    INTEGER,
    CardID        INTEGER,
    GasStationID  INTEGER,
    ProductID     INTEGER,
    Amount        INTEGER,
    Price         REAL
)
5 sample rows of table transactions_1k (TransactionID, Date, Time, CustomerID, CardID, GasStationID, ProductID, Amount, Price):
('1', '2012-08-24', '09:41:00', '31543', '486621', '3704', '2', '28', '672.64')
('2', '2012-08-24', '10:03:00', '46707', '550134', '3704', '2', '18', '430.72')
('3', '2012-08-24', '10:03:00', '46707', '550134', '3704', '23', '1', '121.99')
('4', '2012-08-24', '13:53:00', '7654', '684220', '656', '5', '5', '120.74')
('5', '2012-08-24', '08:49:00', '17373', '536109', '741', '2', '28', '645.05')
```

**Decision:** correct

**Reason (optional):** description says price not total price but sample seems to be total price (calculate price / amount for record 1 and 2 -> very close solution, seems to be the price per amount)

---

## 16

**Statement:** The table stores comments that users post on posts. Each comment has a unique identifier, references the post it belongs to, contains the comment text, a creation date, and the user who posted it, along with an optional display name. The table appears to be part of a community Q&A or discussion platform, as evidenced by the sample comments and the presence of scores and user references.

**About:** table 'comments' in database codebase_community

**Evidence:**

```text
Source passage cited: CREATE TABLE comments
(
    Id              INTEGER          not null
        primary key,
    PostId          INTEGER          null,
    Score           INTEGER          null,
    Text            TEXT     null,
    CreationDate    DATETIME     null,
    UserId          INTEGER          null,
    UserDisplayName TEXT null,
        foreign key (PostId) references posts (Id)
            on update cascade on delete cascade,
        foreign key (UserId) references users (Id)
            on update cascade on delete cascade
)

Description file of table comments (comments.csv):
original_column_name,column_name,column_description,data_format,value_description
Id,,the comment Id,integer,
PostId,Post Id,the unique id of the post,integer,
Score,,rating score,integer,"commonsense evidence:
The score is from 0 to 100. The score more than 60 refers that the comment is a positive comment. The score less than 60 refers that the comment is a negative comment. "
Text,,the detailed content of the comment,text,
CreationDate,Creation Date,the creation date of the comment,datetime,
UserId,User Id,the id of the user who post the comment,integer,
UserDisplayName,User Display Name,user's display name,text,

Declared schema of table comments:
CREATE TABLE comments
(
    Id              INTEGER          not null
        primary key,
    PostId          INTEGER          null,
    Score           INTEGER          null,
    Text            TEXT     null,
    CreationDate    DATETIME     null,
    UserId          INTEGER          null,
    UserDisplayName TEXT null,
        foreign key (PostId) references posts (Id)
            on update cascade on delete cascade,
        foreign key (UserId) references users (Id)
            on update cascade on delete cascade
)
5 sample rows of table comments (Id, PostId, Score, Text, CreationDate, UserId, UserDisplayName):
('1', '3', '5', 'Could be a poster child fo argumentative', '2010-07-19 19:15:52.0', '13', NULL)
('2', '5', '0', "Yes, R is nice- but WHY is it 'valuable'", '2010-07-19 19:16:14.0', '13', NULL)
('3', '9', '0', 'Again- why?  How would I convince my bos', '2010-07-19 19:18:54.0', '13', NULL)
('4', '5', '11', "It's mature, well supported, and a stand", '2010-07-19 19:19:56.0', '37', NULL)
('5', '3', '1', 'Define "valuable"...', '2010-07-19 19:20:28.0', '5', NULL)
```

**Decision:** correct

**Reason (optional):**

---

## 17

**Statement:** the name of the tag

**About:** column TagName of table tags in database codebase_community

**Evidence:**

```text
Source passage cited: column: TagName
expanded name: Tag Name
description: the name of the tag
data format: text

Description file of table tags (tags.csv):
original_column_name,column_name,column_description,data_format,value_description
Id,,the tag id,integer,
TagName,Tag Name,the name of the tag,text,
Count,,the count of posts that contain this tag,integer,more counts --> this tag is more popular
ExcerptPostId,Excerpt Post Id,the excerpt post id of the tag,integer,
WikiPostId,Wiki Post Id,the wiki post id of the tag,integer,

Data profile of tags.TagName (declared type TEXT): 1032 rows, 0 NULL, 1032 distinct values, minimum '2sls', maximum 'zipf'; most frequent values: 'zipf' (1), 'zero-inflation' (1), 'zero-inflated' (1), 'z-test' (1), 'z-statistic' (1), 'yates-correction' (1), 'xorshift' (1), 'wlln' (1), 'within-subjects' (1), 'wishart' (1), 'winbugs' (1), 'wilcoxon' (1)
```

**Decision:** correct

**Reason (optional):**

---

## 18

**Statement:** A numeric rating score recorded for comments and posts.

**About:** concept 'score' in database codebase_community

**Evidence:**

```text
No source passage is cited.

Description file of table comments (comments.csv):
original_column_name,column_name,column_description,data_format,value_description
Id,,the comment Id,integer,
PostId,Post Id,the unique id of the post,integer,
Score,,rating score,integer,"commonsense evidence:
The score is from 0 to 100. The score more than 60 refers that the comment is a positive comment. The score less than 60 refers that the comment is a negative comment. "
Text,,the detailed content of the comment,text,
CreationDate,Creation Date,the creation date of the comment,datetime,
UserId,User Id,the id of the user who post the comment,integer,
UserDisplayName,User Display Name,user's display name,text,

Description file of table posts (posts.csv):
original_column_name,column_name,column_description,data_format,value_description
Id,,the post id,integer,
PostTypeId,Post Type Id,the id of the post type,integer,
AcceptedAnswerId,Accepted Answer Id,the accepted answer id of the post ,integer,
CreaionDate,Creation Date,the creation date of the post,datetime,
Score,,the score of the post,integer,
ViewCount,View Count,the view count of the post,integer,"commonsense evidence:
Higher view count means the post has higher popularity"
Body,,the body of the post,text,
OwnerUserId,Owner User Id,the id of the owner user,integer,
LasActivityDate,Last Activity Date,the last activity date,datetime,
Title,,the title of the post,text,
Tags,,the tag of the post,text,
AnswerCount,Answer Count,the total number of answers of the post,integer,
CommentCount,Comment Count,the total number of comments of the post,integer,
FavoriteCount,Favorite Count,the total number of favorites of the post,integer,"commonsense evidence:
more favorite count refers to more valuable posts. "
LastEditorUserId,Last Editor User Id,the id of the last editor,integer,
LastEditDate,Last Edit Date,the last edit date,datetime,
CommunityOwnedDate,Community Owned Date,the community owned date,datetime,
ParentId,ParentId,the id of the parent post,integer,"commonsense evidence:
If the parent id is null, the post is the root post. Otherwise, the post is the child post of other post. "
ClosedDate,Closed Date,the closed date of the post,data_format,"commonsense evidence:
if ClosedDate is null or empty, it means this post is not well-finished
if CloseDate is not null or empty, it means this post has well-finished."
OwnerDisplayName,Owner Display Name,the display name of the post owner,text,
LastEditorDisplayName,Last Editor Display Name,the display name of the last editor,text,

Declared schema of table comments:
CREATE TABLE comments
(
    Id              INTEGER          not null
        primary key,
    PostId          INTEGER          null,
    Score           INTEGER          null,
    Text            TEXT     null,
    CreationDate    DATETIME     null,
    UserId          INTEGER          null,
    UserDisplayName TEXT null,
        foreign key (PostId) references posts (Id)
            on update cascade on delete cascade,
        foreign key (UserId) references users (Id)
            on update cascade on delete cascade
)
5 sample rows of table comments (Id, PostId, Score, Text, CreationDate, UserId, UserDisplayName):
('1', '3', '5', 'Could be a poster child fo argumentative', '2010-07-19 19:15:52.0', '13', NULL)
('2', '5', '0', "Yes, R is nice- but WHY is it 'valuable'", '2010-07-19 19:16:14.0', '13', NULL)
('3', '9', '0', 'Again- why?  How would I convince my bos', '2010-07-19 19:18:54.0', '13', NULL)
('4', '5', '11', "It's mature, well supported, and a stand", '2010-07-19 19:19:56.0', '37', NULL)
('5', '3', '1', 'Define "valuable"...', '2010-07-19 19:20:28.0', '5', NULL)

Declared schema of table posts:
CREATE TABLE posts
(
    Id                    INTEGER          not null UNIQUE
        primary key,
    PostTypeId            INTEGER          null,
    AcceptedAnswerId      INTEGER          null,
    CreaionDate           DATETIME     null,
    Score                 INTEGER          null,
    ViewCount             INTEGER          null,
    Body                  TEXT     null,
    OwnerUserId           INTEGER          null,
    LasActivityDate       DATETIME     null,
    Title                 TEXT null,
    Tags                  TEXT null,
    AnswerCount           INTEGER          null,
    CommentCount          INTEGER          null,
    FavoriteCount         INTEGER          null,
    LastEditorUserId      INTEGER          null,
    LastEditDate          DATETIME     null,
    CommunityOwnedDate    DATETIME    null,
    ParentId              INTEGER          null,
    ClosedDate            DATETIME     null,
    OwnerDisplayName      TEXT null,
    LastEditorDisplayName TEXT null,
        foreign key (LastEditorUserId) references users (Id)
            on update cascade on delete cascade,
        foreign key (OwnerUserId) references users (Id)
            on update cascade on delete cascade,
        foreign key (ParentId) references posts (Id)
            on update cascade on delete cascade
)
5 sample rows of table posts (Id, PostTypeId, AcceptedAnswerId, CreaionDate, Score, ViewCount, Body, OwnerUserId, LasActivityDate, Title, Tags, AnswerCount, CommentCount, FavoriteCount, LastEditorUserId, LastEditDate, CommunityOwnedDate, ParentId, ClosedDate, OwnerDisplayName, first 20 of 21 columns):
('1', '1', '15', '2010-07-19 19:12:12.0', '23', '1278', '<p>How should I elicit prior distributio', '8', '2010-09-15 21:08:26.0', 'Eliciting priors from experts', '<bayesian><prior><elicitation>', '5', '1', '14', NULL, NULL, NULL, NULL, NULL, NULL)
('2', '1', '59', '2010-07-19 19:12:57.0', '22', '8198', '<p>In many different statistical methods', '24', '2012-11-12 09:21:54.0', 'What is normality?', '<distributions><normality>', '7', '1', '8', '88', '2010-08-07 17:56:44.0', NULL, NULL, NULL, NULL)
('3', '1', '5', '2010-07-19 19:13:28.0', '54', '3613', '<p>What are some valuable Statistical An', '18', '2013-05-27 14:48:36.0', 'What are some valuable Statistical Analy', '<software><open-source>', '19', '4', '36', '183', '2011-02-12 05:50:03.0', '2010-07-19 19:13:28.0', NULL, NULL, NULL)
('4', '1', '135', '2010-07-19 19:13:31.0', '13', '5224', '<p>I have two groups of data.  Each with', '23', '2010-09-08 03:00:19.0', 'Assessing the significance of difference', '<distributions><statistical-significance', '5', '2', '2', NULL, NULL, NULL, NULL, NULL, NULL)
('5', '2', NULL, '2010-07-19 19:14:43.0', '81', NULL, '<p>The R-project</p>\n\n<p><a href="http:/', '23', '2010-07-19 19:21:15.0', NULL, NULL, NULL, '3', NULL, '23', '2010-07-19 19:21:15.0', '2010-07-19 19:14:43.0', '3', NULL, NULL)

Data profile of comments.Score (declared type INTEGER): 174285 rows, 0 NULL, 36 distinct values, minimum '0', maximum '90'; most frequent values: '0' (134873), '1' (25002), '2' (8360), '3' (3195), '4' (1311), '5' (619), '6' (325), '7' (211), '8' (125), '9' (61), '10' (49), '11' (28)

Data profile of posts.Score (declared type INTEGER): 91966 rows, 0 NULL, 130 distinct values, minimum '-19', maximum '192'; most frequent values: '1' (23215), '0' (20194), '2' (15477), '3' (10067), '4' (6320), '5' (4208), '6' (2893), '7' (1975), '8' (1331), '9' (973), '10' (741), '-1' (668)
```

**Decision:** correct

**Reason (optional):**

---

## 19

**Statement:** The email address of a second administrator, with the same meaning as AdmEmail1.

**About:** column AdmEmail2 of table schools in database california_schools

**Evidence:**

```text
Source passage cited: CREATE TABLE schools
(
    CDSCode     TEXT not null
        primary key,
    NCESDist    TEXT  null,
    NCESSchool  TEXT  null,
    StatusType  TEXT  not null,
    County      TEXT not null,
    District    TEXT not null,
    School      TEXT null,
    Street      TEXT null,
    StreetAbr   TEXT null,
    City        TEXT null,
    Zip         TEXT null,
    State       TEXT  null,
    MailStreet  TEXT null,
    MailStrAbr  TEXT null,
    MailCity    TEXT null,
    MailZip     TEXT null,
    MailState   TEXT  null,
    Phone       TEXT null,
    Ext         TEXT  null,
    Website     TEXT null,
    OpenDate    DATE        null,
    ClosedDate  DATE        null,
    Charter     INTEGER    null,
    CharterNum  TEXT  null,
    FundingType TEXT null,
    DOC         TEXT  not null,
    DOCType     TEXT not null,
    SOC         TEXT  null,
    SOCType     TEXT null,
    EdOpsCode   TEXT  null,
    EdOpsName   TEXT null,
    EILCode     TEXT  null,
    EILName     TEXT null,
    GSoffered   TEXT null,
    GSserved    TEXT  null,
    Virtual     TEXT  null,
    Magnet      INTEGER   null,
    Latitude    REAL      null,
    Longitude   REAL      null,
    AdmFName1   TEXT null,
    AdmLName1   TEXT null,
    AdmEmail1   TEXT null,
    AdmFName2   TEXT null,
    AdmLName2   TEXT null,
    AdmEmail2   TEXT null,
    AdmFName3   TEXT  null,
    AdmLName3   TEXT null,
    AdmEmail3   TEXT null,
    LastUpdate  DATE        not null
)

Description file of table schools (schools.csv):
original_column_name,column_name,column_description,data_format,value_description
CDSCode,CDSCode,CDSCode,text,
NCESDist,National Center for Educational Statistics school district identification number,"This field represents the 7-digit National Center for Educational Statistics (NCES) school district identification number. The first 2 digits identify the state and the last 5 digits identify the school district. Combined, they make a unique 7-digit ID for each school district.",text,
NCESSchool,National Center for Educational Statistics school identification number,This field represents the 5-digit NCES school identification number. The NCESSchool combined with the NCESDist form a unique 12-digit ID for each school.,text,
StatusType,,This field identifies the status of the district. ,text,"Definitions of the valid status types are listed below:
·       Active: The district is in operation and providing instructional services.
·       Closed: The district is not in operation and no longer providing instructional services.
·       Merged: The district has combined with another district or districts.
·       Pending: The district has not opened for operation and instructional services yet, but plans to open within the next 9–12 months."
County,,County name,text,
District,,District,text,
School,,School,text,
Street,,Street,text,
StreetAbr,street address ,"The abbreviated street address of the school, district, or administrative authority’s physical location.",text,"The abbreviated street address of the school, district, or administrative authority’s physical location. Note: Some records (primarily records of closed or retired schools) may not have data in this field."
City,,City,text,
Zip,,Zip,text,
State,,State,text,
MailStreet,,MailStreet,text,"The unabbreviated mailing address of the school, district, or administrative authority. Note: 1) Some entities (primarily closed or retired schools) may not have data in this field; 2) Many active entities have not provided a mailing street address. For your convenience we have filled the unpopulated MailStreet cells with Street data."
MailStrAbr,mailing street address ,,text,"the abbreviated mailing street address of the school, district, or administrative authority.Note: Many active entities have not provided a mailing street address. For your convenience we have filled the unpopulated MailStrAbr cells with StreetAbr data."
MailCity,mailing city,,text,"The city associated with the mailing address of the school, district, or administrative authority. Note: Many entities have not provided a mailing address city. For your convenience we have filled the unpopulated MailCity cells with City data."
MailZip,mailing zip ,,text,"The zip code associated with the mailing address of the school, district, or administrative authority. Note: Many entities have not provided a mailing address zip code. For your convenience we have filled the unpopulated MailZip cells with Zip data."
MailState,mailing state,,text,The state within the mailing address. For your convenience we have filled the unpopulated MailState cells with State data.
Phone,,Phone,text,
Ext,extension,"The phone number extension of the school, district, or administrative authority.",text,"The phone number extension of the school, district, or administrative authority."
Website,,"The website address of the school, district, or administrative authority.",text,"The website address of the school, district, or administrative authority."
OpenDate,,The date the school opened.,date,
ClosedDate,,The date the school closed.,date,
Charter,,This field identifies a charter school. ,integer,"The field is coded as follows:

·       1 = The school is a charter

·       0 = The school is not a charter"
CharterNum,,"The charter school number,",text,4-digit number assigned to a charter school.
FundingType,,Indicates the charter school funding type,text,"Values are as follows:

·       Not in CS (California School) funding model

·       Locally funded

·       Directly funded"
DOC,District Ownership Code,District Ownership Code,text,"The District Ownership Code (DOC) is the numeric code used to identify the category of the Administrative Authority.
•       00 - County Office of Education
•       02 – State Board of Education
•       03 – Statewide Benefit Charter
•       31 – State Special Schools
•       34 – Non-school Location*
•       52 – Elementary School District
•       54 – Unified School District
•       56 – High School District
•       98 – Regional Occupational Center/Program (ROC/P)
commonsense evidence:
*Only the California Education Authority has been included in the non-school location category."
DOCType,The District Ownership Code Type,The District Ownership Code Type is the text description of the DOC category.,text,(See text values in DOC field description above)
SOC,School Ownership Code,The School Ownership Code is a numeric code used to identify the type of school.,text,"•      08 - Preschool      
•       09 – Special Education Schools (Public)
•      11 – Youth Authority Facilities (CEA)
•       13 – Opportunity Schools
•       14 – Juvenile Court Schools
•       15 – Other County or District Programs
•       31 – State Special Schools
•       60 – Elementary School (Public)
•       61 – Elementary School in 1 School District (Public)
•       62 – Intermediate/Middle Schools (Public)
•       63 – Alternative Schools of Choice
•       64 – Junior High Schools (Public)
•       65 – K-12 Schools (Public)
•       66 – High Schools (Public)
•       67 – High Schools in 1 School District (Public)
•       68 – Continuation High Schools
•       69 – District Community Day Schools
•       70 – Adult Education Centers
•       98 – Regional Occupational Center/Program (ROC/P)"
SOCType,School Ownership Code Type,The School Ownership Code Type is the text description of the type of school.,text,The School Ownership Code Type is the text description of the type of school.
EdOpsCode,Education Option Code,The Education Option Code is a short text description of the type of education offered.,text,"
•      ALTSOC – Alternative School of Choice
•      COMM – County Community School
•       COMMDAY – Community Day School
•       CON – Continuation School
•       JUV – Juvenile Court School
•       OPP – Opportunity School
•       YTH – Youth Authority School
•       SSS – State Special School
•       SPEC – Special Education School
•       TRAD – Traditional
•       ROP – Regional Occupational Program
•       HOMHOS – Home and Hospital
•       SPECON – District Consortia Special Education School"
EdOpsName,Educational Option Name,Educational Option Name,text,The Educational Option Name is the long text description of the type of education being offered.
EILCode,Educational Instruction Level Code,The Educational Instruction Level Code is a short text description of the institution's type relative to the grade range served.,text,"•       A – Adult
•       ELEM – Elementary
•       ELEMHIGH – Elementary-High Combination
•       HS – High School
•       INTMIDJR – Intermediate/Middle/Junior High
•       PS – Preschool
•       UG – Ungraded"
EILName,Educational Instruction Level Name ,The Educational Instruction Level Name is the long text description of the institution’s type relative to the grade range served.,text,The Educational Instruction Level Name is the long text description of the institution’s type relative to the grade range served.
GSoffered,grade span offered,"The grade span offered is the lowest grade and the highest grade offered or supported by the school, district, or administrative authority. This field might differ from the grade span served as reported in the most recent certified California Longitudinal Pupil Achievement (CALPADS) Fall 1 data collection.",text,"For example XYZ School might display the following data:

GSoffered = P–Adult

GSserved = K–12"
GSserved,grade span served.,It is the lowest grade and the highest grade of student enrollment as reported in the most recent certified CALPADS Fall 1 data collection. Only K–12 enrollment is reported through CALPADS. This field may differ from the grade span offered.,text,"commonsense evidence:

1.     Only K–12 enrollment is reported through CALPADS

2.     Note: Special programs at independent study, alternative education, and special education schools will often exceed the typical grade span for schools of that type"
Virtual,,"This field identifies the type of virtual instruction offered by the school. Virtual instruction is instruction in which students and teachers are separated by time and/or location, and interaction occurs via computers and/or telecommunications technologies. ",text,"The field is coded as follows:

·       F = Exclusively Virtual – The school has no physical building where students meet with each other or with teachers, all instruction is virtual.

·       V = Primarily Virtual – The school focuses on a systematic program of virtual instruction but includes some physical meetings among students or with teachers.

·       C = Primarily Classroom – The school offers virtual courses but virtual instruction is not the primary means of instruction.

·       N = Not Virtual – The school does not offer any virtual instruction.

·       P = Partial Virtual – The school offers some, but not all, instruction through virtual instruction. Note: This value was retired and replaced with the Primarily Virtual and Primarily Classroom values beginning with the 2016–17 school year."
Magnet,,This field identifies whether a school is a magnet school and/or provides a magnet program. ,integer,"The field is coded as follows:

·       1 = Magnet - The school is a magnet school and/or offers a magnet program.

·       0 = Not Magnet - The school is not a magnet school and/or does not offer a magnet program.

commonsense evidence:

Note: Preschools and adult education centers do not contain a magnet school indicator."
Latitude,,"The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the equator measured north to south.",real,"The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the equator measured north to south."
Longitude,,"The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the prime meridian (Greenwich, England) measured from west to east.",real,"The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the prime meridian (Greenwich, England) measured from west to east."
AdmFName1,administrator's first name,administrator's first name,text,"The superintendent’s or principal’s first name.

commonsense evidence:

Only active and pending districts and schools will display administrator information, if applicable."
AdmLName1,administrator's last name,administrator's last name,text,"The superintendent’s or principal’s last name.

commonsense evidence:
Only active and pending districts and schools will display administrator information, if applicable."
AdmEmail1,administrator's email address,administrator's email address,text,"The superintendent’s or principal’s email address.

commonsense evidence:

Only active and pending districts and schools will display administrator information, if applicable."
AdmFName2,,,text,SAME as 1
AdmLName2,,,text,
AdmEmail2,,,text,
AdmFName3,,,text,not useful
AdmLName3,,,text,not useful
AdmEmail3,,,text,not useful
LastUpdate,,,date,when is this record updated last time

Data profile of schools.AdmEmail2 (declared type TEXT): 17686 rows, 17262 NULL, 382 distinct values, minimum 'Pccshigh@mcn.org', maximum 'wwilliams@aoaschools.org'; most frequent values: 'delphine.sherman@aspirepublicschools.org' (9), 'steve.gocke@learn4life.org' (4), 'shambright@sccs.net' (4), 'jefflandry@sohumusd.com' (4), 'cindy.petersen@gcccharters.org' (4), 'aatoian@maderacoe.us' (4), 'wlaird@avhsd.org' (3), 'rromo@corningelementary.org' (3), 'vicki_ford@sbcss.k12.ca.us' (2), 'vhanna@yrekausd.net' (2), 'ttuter@altusinstitute.net' (2), 'stsang@unityhigh.org' (2)
```

**Decision:** correct

**Reason (optional):**

---

## 20

**Statement:** A single row represents one alignment category for a superhero, identified by a unique id and a text label.

**About:** table 'alignment' in database superhero

**Evidence:**

```text
Source passage cited: CREATE TABLE alignment
(
    id        INTEGER not null
            primary key,
    alignment TEXT default NULL
)

Description file of table alignment (alignment.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,the unique identifier of the alignment,integer,
alignment,,the alignment of the superhero,text,"commonsense evidence:
Alignment refers to a character's moral and ethical stance and can be used to describe the overall attitude or behavior of a superhero. Some common alignments for superheroes include:
Good: These superheroes are typically kind, selfless, and dedicated to protecting others and upholding justice. Examples of good alignments include Superman, Wonder Woman, and Spider-Man.
Neutral: These superheroes may not always prioritize the greater good, but they are not necessarily evil either. They may act in their own self-interest or make decisions based on their own moral code. Examples of neutral alignments include the Hulk and Deadpool.
•	Bad: These superheroes are typically selfish, manipulative, and willing to harm others in pursuit of their own goals. Examples of evil alignments include Lex Luthor and the Joker."

Declared schema of table alignment:
CREATE TABLE alignment
(
    id        INTEGER not null
            primary key,
    alignment TEXT default NULL
)
4 sample rows of table alignment (id, alignment):
('1', 'Good')
('2', 'Bad')
('3', 'Neutral')
('4', 'N/A')
```

**Decision:** correct

**Reason (optional):**

---

## 21

**Statement:** This table stores periodic attribute ratings for teams, capturing various tactical parameters such as build-up play speed, dribbling, passing, chance creation crossing and shooting, and defensive pressure, aggression, and width. Each row is associated with a team via team_api_id and team_fifa_api_id, and the date indicates when the attribute snapshot was taken. The attributes are likely derived from a football video game or simulation, with numeric scores and corresponding categorical classes.

**About:** table 'Team_Attributes' in database european_football_2

**Evidence:**

```text
Source passage cited: CREATE TABLE `Team_Attributes` (
	`id`	INTEGER PRIMARY KEY AUTOINCREMENT,
	`team_fifa_api_id`	INTEGER,
	`team_api_id`	INTEGER,
	`date`	TEXT,
	`buildUpPlaySpeed`	INTEGER,
	`buildUpPlaySpeedClass`	TEXT,
	`buildUpPlayDribbling`	INTEGER,
	`buildUpPlayDribblingClass`	TEXT,
	`buildUpPlayPassing`	INTEGER,
	`buildUpPlayPassingClass`	TEXT,
	`buildUpPlayPositioningClass`	TEXT,
	`chanceCreationPassing`	INTEGER,
	`chanceCreationPassingClass`	TEXT,
	`chanceCreationCrossing`	INTEGER,
	`chanceCreationCrossingClass`	TEXT,
	`chanceCreationShooting`	INTEGER,
	`chanceCreationShootingClass`	TEXT,
	`chanceCreationPositioningClass`	TEXT,
	`defencePressure`	INTEGER,
	`defencePressureClass`	TEXT,
	`defenceAggression`	INTEGER,
	`defenceAggressionClass`	TEXT,
	`defenceTeamWidth`	INTEGER,
	`defenceTeamWidthClass`	TEXT,
	`defenceDefenderLineClass`	TEXT,
	FOREIGN KEY(`team_fifa_api_id`) REFERENCES `Team`(`team_fifa_api_id`),
	FOREIGN KEY(`team_api_id`) REFERENCES `Team`(`team_api_id`)
)

Description file of table Team_Attributes (Team_Attributes.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,the unique id for teams,integer,
team_fifa_api_id,team federation international football association api id,the id of the team fifa api,integer,
team_api_id,team api id,the id of the team api,integer,
date,,Date,text,e.g. 2010-02-22 00:00:00
buildUpPlaySpeed,build Up Play Speed,the speed in which attacks are put together ,integer,the score which is between 1-00 to measure the team's attack speed
buildUpPlaySpeedClass,build Up Play Speed Class,the speed class,text,"commonsense reasoning: 
• Slow: 1-33
• Balanced: 34-66
• Fast: 66-100"
buildUpPlayDribbling,build Up Play Dribbling,the tendency/ frequency of dribbling,integer,
buildUpPlayDribblingClass,build Up Play Dribbling Class,the dribbling class,text,"commonsense reasoning: 
• Little: 1-33
• Normal: 34-66
• Lots: 66-100"
buildUpPlayPassing,build Up Play Passing,affects passing distance and support from teammates,integer,
buildUpPlayPassingClass,build Up Play Passing Class,the passing class,text,"commonsense reasoning: 
• Short: 1-33
• Mixed: 34-66
• Long: 66-100"
buildUpPlayPositioningClass,build Up Play Positioning Class,A team's freedom of movement in the 1st two thirds of the pitch,text,Organised / Free Form
chanceCreationPassing,chance Creation Passing,Amount of risk in pass decision and run support,integer,
chanceCreationPassingClass,chance Creation Passing Class,the chance creation passing class,text,"commonsense reasoning: 
• Safe: 1-33
• Normal: 34-66
• Risky: 66-100"
chanceCreationCrossing,chance Creation Crossing,The tendency / frequency of crosses into the box,integer,
chanceCreationCrossingClass,chance Creation Crossing Class,the chance creation crossing class,text,"commonsense reasoning: 
• Little: 1-33
• Normal: 34-66
• Lots: 66-100"
chanceCreationShooting,chance Creation Shooting,The tendency / frequency of shots taken,integer,
chanceCreationShootingClass,chance Creation Shooting Class,the chance creation shooting class,text,"commonsense reasoning: 
• Little: 1-33
• Normal: 34-66
• Lots: 66-100"
chanceCreationPositioningClass,chance Creation Positioning Class,A team’s freedom of movement in the final third of the pitch,text,Organised / Free Form
defencePressure,defence Pressure,Affects how high up the pitch the team will start pressuring,integer,
defencePressureClass,defence Pressure Class,the defence pressure class,text,"commonsense reasoning: 
• Deep: 1-33
• Medium: 34-66
• High: 66-100"
defenceAggression,defence Aggression,Affect the team’s approach to tackling the ball possessor,integer,
defenceAggressionClass,defence Aggression Class,the defence aggression class,text,"commonsense reasoning: 
• Contain: 1-33
• Press: 34-66
• Double: 66-100"
defenceTeamWidth,defence Team Width,Affects how much the team will shift to the ball side,integer,
defenceTeamWidthClass,defence Team Width Class,the defence team width class,text,"commonsense reasoning: 
• Narrow: 1-33
• Normal: 34-66
• Wide: 66-100"
defenceDefenderLineClass,defence Defender Line Class,Affects the shape and strategy of the defence,text,Cover/ Offside Trap

Declared schema of table Team_Attributes:
CREATE TABLE `Team_Attributes` (
	`id`	INTEGER PRIMARY KEY AUTOINCREMENT,
	`team_fifa_api_id`	INTEGER,
	`team_api_id`	INTEGER,
	`date`	TEXT,
	`buildUpPlaySpeed`	INTEGER,
	`buildUpPlaySpeedClass`	TEXT,
	`buildUpPlayDribbling`	INTEGER,
	`buildUpPlayDribblingClass`	TEXT,
	`buildUpPlayPassing`	INTEGER,
	`buildUpPlayPassingClass`	TEXT,
	`buildUpPlayPositioningClass`	TEXT,
	`chanceCreationPassing`	INTEGER,
	`chanceCreationPassingClass`	TEXT,
	`chanceCreationCrossing`	INTEGER,
	`chanceCreationCrossingClass`	TEXT,
	`chanceCreationShooting`	INTEGER,
	`chanceCreationShootingClass`	TEXT,
	`chanceCreationPositioningClass`	TEXT,
	`defencePressure`	INTEGER,
	`defencePressureClass`	TEXT,
	`defenceAggression`	INTEGER,
	`defenceAggressionClass`	TEXT,
	`defenceTeamWidth`	INTEGER,
	`defenceTeamWidthClass`	TEXT,
	`defenceDefenderLineClass`	TEXT,
	FOREIGN KEY(`team_fifa_api_id`) REFERENCES `Team`(`team_fifa_api_id`),
	FOREIGN KEY(`team_api_id`) REFERENCES `Team`(`team_api_id`)
)
5 sample rows of table Team_Attributes (id, team_fifa_api_id, team_api_id, date, buildUpPlaySpeed, buildUpPlaySpeedClass, buildUpPlayDribbling, buildUpPlayDribblingClass, buildUpPlayPassing, buildUpPlayPassingClass, buildUpPlayPositioningClass, chanceCreationPassing, chanceCreationPassingClass, chanceCreationCrossing, chanceCreationCrossingClass, chanceCreationShooting, chanceCreationShootingClass, chanceCreationPositioningClass, defencePressure, defencePressureClass, first 20 of 25 columns):
('1', '434', '9930', '2010-02-22 00:00:00', '60', 'Balanced', NULL, 'Little', '50', 'Mixed', 'Organised', '60', 'Normal', '65', 'Normal', '55', 'Normal', 'Organised', '50', 'Medium')
('2', '434', '9930', '2014-09-19 00:00:00', '52', 'Balanced', '48', 'Normal', '56', 'Mixed', 'Organised', '54', 'Normal', '63', 'Normal', '64', 'Normal', 'Organised', '47', 'Medium')
('3', '434', '9930', '2015-09-10 00:00:00', '47', 'Balanced', '41', 'Normal', '54', 'Mixed', 'Organised', '54', 'Normal', '63', 'Normal', '64', 'Normal', 'Organised', '47', 'Medium')
('4', '77', '8485', '2010-02-22 00:00:00', '70', 'Fast', NULL, 'Little', '70', 'Long', 'Organised', '70', 'Risky', '70', 'Lots', '70', 'Lots', 'Organised', '60', 'Medium')
('5', '77', '8485', '2011-02-22 00:00:00', '47', 'Balanced', NULL, 'Little', '52', 'Mixed', 'Organised', '53', 'Normal', '48', 'Normal', '52', 'Normal', 'Organised', '47', 'Medium')
```

**Decision:** partly

**Reason (optional):** first part seems correct, based on table schema and sample but the last sentence could not be derived from the evidence

---

## 22

**Statement:** A row represents the translation of a card set's name into a specific language.

**About:** table 'set_translations' in database card_games

**Evidence:**

```text
Source passage cited: CREATE TABLE "set_translations"
(
    id          INTEGER not null
        primary key autoincrement,
    language    TEXT,
    setCode     TEXT
        references sets (code)
            on update cascade on delete cascade,
    translation TEXT
)

Description file of table set_translations (set_translations.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,unique id identifying this set,integer,
language,,language of this card,text,
setCode,set code,the set code for this set,text,
translation,,translation of this card,text,

Declared schema of table set_translations:
CREATE TABLE "set_translations"
(
    id          INTEGER not null
        primary key autoincrement,
    language    TEXT,
    setCode     TEXT
        references sets (code)
            on update cascade on delete cascade,
    translation TEXT
)
5 sample rows of table set_translations (id, language, setCode, translation):
('1', 'Chinese Simplified', '10E', '核心系列第十版')
('2', 'Chinese Traditional', '10E', '核心系列第十版')
('3', 'French', '10E', 'Dixième édition')
('4', 'German', '10E', 'Hauptset Zehnte Edition')
('5', 'Italian', '10E', 'Set Base Decima Edizione')
```

**Decision:** correct

**Reason (optional):**

---

## 23

**Statement:** Aggregation: non-additive; a SUM over rows adds no meaningful quantity; a rank within `raceId`. The final grid position is a rank within each race, so summing positions across rows is not meaningful.

**About:** column position of table qualifying in database formula_1

**Evidence:**

```text
Source passage cited: CREATE TABLE qualifying
(
    qualifyId     INTEGER
        primary key autoincrement,
    raceId        INTEGER default 0 not null,
    driverId      INTEGER default 0 not null,
    constructorId INTEGER default 0 not null,
    number        INTEGER default 0 not null,
    position      INTEGER,
    q1            TEXT,
    q2            TEXT,
    q3            TEXT,
    foreign key (raceId) references races(raceId),
    foreign key (driverId) references drivers(driverId),
    foreign key (constructorId) references constructors(constructorId)
)

Description file of table qualifying (qualifying.csv):
original_column_name,column_name,column_description,data_format,value_description
qualifyId ,qualify Id ,the unique identification number identifying qualifying ,integer ,"How does F1 Sprint qualifying work? Sprint qualifying is essentially a short-form Grand Prix – a race that is one-third the number of laps of the main event on Sunday. However, the drivers are battling for positions on the grid for the start of Sunday's race. "
raceId ,race Id ,the identification number identifying each race ,integer ,
driverId ,driver Id,the identification number identifying each driver ,integer ,
constructorId ,constructor id ,constructor Id ,integer ,
number ,,number ,integer ,
position ,,position or track of circuit ,integer ,
q1 ,qualifying 1 ,time in qualifying 1 ,text,"in minutes / seconds / ... 
commonsense evidence: 
Q1 lap times determine pole position and the order of the front 10 positions on the grid. The slowest driver in Q1 starts 10th, the next starts ninth and so on. 
All 20 F1 drivers participate in the first period, called Q1, with each trying to set the fastest time possible. Those in the top 15 move on to the next period of qualifying, called Q2. The five slowest drivers are eliminated and will start the race in the last five positions on the grid. "
q2 ,qualifying 2 ,time in qualifying 2 ,text,"in minutes / seconds / ... 
commonsense evidence: 
only top 15 in the q1 has the record of q2 
Q2 is slightly shorter but follows the same format. Drivers try to put down their best times to move on to Q1 as one of the 10 fastest cars. The five outside of the top 10 are eliminated and start the race from 11th to 15th based on their best lap time. "
q3 ,qualifying 3 ,time in qualifying 3 ,text,"in minutes / seconds / ... 
commonsense evidence: 
only top 10 in the q2 has the record of q3 "

Data profile of qualifying.position (declared type INTEGER): 6967 rows, 0 NULL, 28 distinct values, minimum '1', maximum '28'; most frequent values: '18' (319), '17' (319), '16' (319), '15' (319), '14' (319), '13' (319), '12' (319), '11' (319), '10' (319), '9' (319), '8' (319), '7' (319)
```

**Decision:** correct

**Reason (optional):**

---

## 24

**Statement:** frequency of the acount

**About:** column frequency of table account in database financial

**Evidence:**

```text
Source passage cited: column: frequency
expanded name: frequency
description: frequency of the acount
data format: text
value description: "POPLATEK MESICNE" stands for monthly issuance
"POPLATEK TYDNE" stands for weekly issuance
"POPLATEK PO OBRATU" stands for issuance after transaction

Description file of table account (account.csv):
original_column_name,column_name,column_description,data_format,value_description,
account_id,account id,the id of the account,integer,,
district_id,location of branch,location of branch,integer ,,
frequency,frequency,frequency of the acount,text,,"""POPLATEK MESICNE"" stands for monthly issuance
""POPLATEK TYDNE"" stands for weekly issuance
""POPLATEK PO OBRATU"" stands for issuance after transaction"
date,date,the creation date of the account,date,in the form YYMMDD,

Data profile of account.frequency (declared type TEXT): 4500 rows, 0 NULL, 3 distinct values, minimum 'POPLATEK MESICNE', maximum 'POPLATEK TYDNE'; most frequent values: 'POPLATEK MESICNE' (4167), 'POPLATEK TYDNE' (240), 'POPLATEK PO OBRATU' (93)
```

**Decision:** correct

**Reason (optional):**

---

## 25

**Statement:** The event table records details about club events, including their name, date, type, notes, location, and status. Each event has a unique identifier. The status field indicates whether an event is in planning, open, or closed.

**About:** table 'event' in database student_club

**Evidence:**

```text
Source passage cited: CREATE TABLE event
(
    event_id   TEXT
        constraint event_pk
            primary key,
    event_name TEXT,
    event_date TEXT,
    type       TEXT,
    notes      TEXT,
    location   TEXT,
    status     TEXT
)

Description file of table event (Event.csv):
original_column_name,column_name,column_description,data_format,value_description
event_id,event id,A unique identifier for the event,text,
event_name,event name,event name,text,
event_date,event date,The date the event took place or is scheduled to take place,text,e.g. 2020-03-10T12:00:00
type,,"The kind of event, such as game, social, election",text,
notes,,A free text field for any notes about the event,text,
location,,Address where the event was held or is to be held or the name of such a location,text,
status,,"One of three values indicating if the event is in planning, is opened, or is closed",text,Open/ Closed/ Planning

Declared schema of table event:
CREATE TABLE event
(
    event_id   TEXT
        constraint event_pk
            primary key,
    event_name TEXT,
    event_date TEXT,
    type       TEXT,
    notes      TEXT,
    location   TEXT,
    status     TEXT
)
5 sample rows of table event (event_id, event_name, event_date, type, notes, location, status):
('rec0Si5cQ4rJRVzd6', 'March Meeting', '2020-03-10T12:00:00', 'Meeting', NULL, 'MU 215', 'Open')
('rec0akZnLLpGUloLH', 'Officers meeting - January', '2020-01-14T09:30:00', 'Meeting', NULL, NULL, 'Open')
('rec0dZPcWXF0QjNnE', 'Spring Elections', '2019-11-24T09:00:00', 'Election', 'All active members can vote for new offi', 'MU 215', 'Open')
('rec180D2MI4EpckHy', 'Officers meeting - March', '2020-03-10T09:30:00', 'Meeting', NULL, NULL, 'Planning')
('rec2N69DMcrqN9PJC', "Women's Soccer", '2019-10-05T12:00:00', 'Game', "Attend Women's soccer game as a group.", 'Campus Soccer/Lacrosse stadium', 'Closed')
```

**Decision:** correct

**Reason (optional):**

---

## 26

**Statement:** Stored code 70 means Adult Education Centers in schools.SOC.

**About:** valueentry 'Adult Education Centers' in database california_schools

**Evidence:**

```text
Source passage cited: column: SOC
expanded name: School Ownership Code
description: The School Ownership Code is a numeric code used to identify the type of school.
data format: text
value description: •      08 - Preschool      
•       09 – Special Education Schools (Public)
•      11 – Youth Authority Facilities (CEA)
•       13 – Opportunity Schools
•       14 – Juvenile Court Schools
•       15 – Other County or District Programs
•       31 – State Special Schools
•       60 – Elementary School (Public)
•       61 – Elementary School in 1 School District (Public)
•       62 – Intermediate/Middle Schools (Public)
•       63 – Alternative Schools of Choice
•       64 – Junior High Schools (Public)
•       65 – K-12 Schools (Public)
•       66 – High Schools (Public)
•       67 – High Schools in 1 School District (Public)
•       68 – Continuation High Schools
•       69 – District Community Day Schools
•       70 – Adult Education Centers
•       98 – Regional Occupational Center/Program (ROC/P)

Description file of table schools (schools.csv):
original_column_name,column_name,column_description,data_format,value_description
CDSCode,CDSCode,CDSCode,text,
NCESDist,National Center for Educational Statistics school district identification number,"This field represents the 7-digit National Center for Educational Statistics (NCES) school district identification number. The first 2 digits identify the state and the last 5 digits identify the school district. Combined, they make a unique 7-digit ID for each school district.",text,
NCESSchool,National Center for Educational Statistics school identification number,This field represents the 5-digit NCES school identification number. The NCESSchool combined with the NCESDist form a unique 12-digit ID for each school.,text,
StatusType,,This field identifies the status of the district. ,text,"Definitions of the valid status types are listed below:
·       Active: The district is in operation and providing instructional services.
·       Closed: The district is not in operation and no longer providing instructional services.
·       Merged: The district has combined with another district or districts.
·       Pending: The district has not opened for operation and instructional services yet, but plans to open within the next 9–12 months."
County,,County name,text,
District,,District,text,
School,,School,text,
Street,,Street,text,
StreetAbr,street address ,"The abbreviated street address of the school, district, or administrative authority’s physical location.",text,"The abbreviated street address of the school, district, or administrative authority’s physical location. Note: Some records (primarily records of closed or retired schools) may not have data in this field."
City,,City,text,
Zip,,Zip,text,
State,,State,text,
MailStreet,,MailStreet,text,"The unabbreviated mailing address of the school, district, or administrative authority. Note: 1) Some entities (primarily closed or retired schools) may not have data in this field; 2) Many active entities have not provided a mailing street address. For your convenience we have filled the unpopulated MailStreet cells with Street data."
MailStrAbr,mailing street address ,,text,"the abbreviated mailing street address of the school, district, or administrative authority.Note: Many active entities have not provided a mailing street address. For your convenience we have filled the unpopulated MailStrAbr cells with StreetAbr data."
MailCity,mailing city,,text,"The city associated with the mailing address of the school, district, or administrative authority. Note: Many entities have not provided a mailing address city. For your convenience we have filled the unpopulated MailCity cells with City data."
MailZip,mailing zip ,,text,"The zip code associated with the mailing address of the school, district, or administrative authority. Note: Many entities have not provided a mailing address zip code. For your convenience we have filled the unpopulated MailZip cells with Zip data."
MailState,mailing state,,text,The state within the mailing address. For your convenience we have filled the unpopulated MailState cells with State data.
Phone,,Phone,text,
Ext,extension,"The phone number extension of the school, district, or administrative authority.",text,"The phone number extension of the school, district, or administrative authority."
Website,,"The website address of the school, district, or administrative authority.",text,"The website address of the school, district, or administrative authority."
OpenDate,,The date the school opened.,date,
ClosedDate,,The date the school closed.,date,
Charter,,This field identifies a charter school. ,integer,"The field is coded as follows:

·       1 = The school is a charter

·       0 = The school is not a charter"
CharterNum,,"The charter school number,",text,4-digit number assigned to a charter school.
FundingType,,Indicates the charter school funding type,text,"Values are as follows:

·       Not in CS (California School) funding model

·       Locally funded

·       Directly funded"
DOC,District Ownership Code,District Ownership Code,text,"The District Ownership Code (DOC) is the numeric code used to identify the category of the Administrative Authority.
•       00 - County Office of Education
•       02 – State Board of Education
•       03 – Statewide Benefit Charter
•       31 – State Special Schools
•       34 – Non-school Location*
•       52 – Elementary School District
•       54 – Unified School District
•       56 – High School District
•       98 – Regional Occupational Center/Program (ROC/P)
commonsense evidence:
*Only the California Education Authority has been included in the non-school location category."
DOCType,The District Ownership Code Type,The District Ownership Code Type is the text description of the DOC category.,text,(See text values in DOC field description above)
SOC,School Ownership Code,The School Ownership Code is a numeric code used to identify the type of school.,text,"•      08 - Preschool      
•       09 – Special Education Schools (Public)
•      11 – Youth Authority Facilities (CEA)
•       13 – Opportunity Schools
•       14 – Juvenile Court Schools
•       15 – Other County or District Programs
•       31 – State Special Schools
•       60 – Elementary School (Public)
•       61 – Elementary School in 1 School District (Public)
•       62 – Intermediate/Middle Schools (Public)
•       63 – Alternative Schools of Choice
•       64 – Junior High Schools (Public)
•       65 – K-12 Schools (Public)
•       66 – High Schools (Public)
•       67 – High Schools in 1 School District (Public)
•       68 – Continuation High Schools
•       69 – District Community Day Schools
•       70 – Adult Education Centers
•       98 – Regional Occupational Center/Program (ROC/P)"
SOCType,School Ownership Code Type,The School Ownership Code Type is the text description of the type of school.,text,The School Ownership Code Type is the text description of the type of school.
EdOpsCode,Education Option Code,The Education Option Code is a short text description of the type of education offered.,text,"
•      ALTSOC – Alternative School of Choice
•      COMM – County Community School
•       COMMDAY – Community Day School
•       CON – Continuation School
•       JUV – Juvenile Court School
•       OPP – Opportunity School
•       YTH – Youth Authority School
•       SSS – State Special School
•       SPEC – Special Education School
•       TRAD – Traditional
•       ROP – Regional Occupational Program
•       HOMHOS – Home and Hospital
•       SPECON – District Consortia Special Education School"
EdOpsName,Educational Option Name,Educational Option Name,text,The Educational Option Name is the long text description of the type of education being offered.
EILCode,Educational Instruction Level Code,The Educational Instruction Level Code is a short text description of the institution's type relative to the grade range served.,text,"•       A – Adult
•       ELEM – Elementary
•       ELEMHIGH – Elementary-High Combination
•       HS – High School
•       INTMIDJR – Intermediate/Middle/Junior High
•       PS – Preschool
•       UG – Ungraded"
EILName,Educational Instruction Level Name ,The Educational Instruction Level Name is the long text description of the institution’s type relative to the grade range served.,text,The Educational Instruction Level Name is the long text description of the institution’s type relative to the grade range served.
GSoffered,grade span offered,"The grade span offered is the lowest grade and the highest grade offered or supported by the school, district, or administrative authority. This field might differ from the grade span served as reported in the most recent certified California Longitudinal Pupil Achievement (CALPADS) Fall 1 data collection.",text,"For example XYZ School might display the following data:

GSoffered = P–Adult

GSserved = K–12"
GSserved,grade span served.,It is the lowest grade and the highest grade of student enrollment as reported in the most recent certified CALPADS Fall 1 data collection. Only K–12 enrollment is reported through CALPADS. This field may differ from the grade span offered.,text,"commonsense evidence:

1.     Only K–12 enrollment is reported through CALPADS

2.     Note: Special programs at independent study, alternative education, and special education schools will often exceed the typical grade span for schools of that type"
Virtual,,"This field identifies the type of virtual instruction offered by the school. Virtual instruction is instruction in which students and teachers are separated by time and/or location, and interaction occurs via computers and/or telecommunications technologies. ",text,"The field is coded as follows:

·       F = Exclusively Virtual – The school has no physical building where students meet with each other or with teachers, all instruction is virtual.

·       V = Primarily Virtual – The school focuses on a systematic program of virtual instruction but includes some physical meetings among students or with teachers.

·       C = Primarily Classroom – The school offers virtual courses but virtual instruction is not the primary means of instruction.

·       N = Not Virtual – The school does not offer any virtual instruction.

·       P = Partial Virtual – The school offers some, but not all, instruction through virtual instruction. Note: This value was retired and replaced with the Primarily Virtual and Primarily Classroom values beginning with the 2016–17 school year."
Magnet,,This field identifies whether a school is a magnet school and/or provides a magnet program. ,integer,"The field is coded as follows:

·       1 = Magnet - The school is a magnet school and/or offers a magnet program.

·       0 = Not Magnet - The school is not a magnet school and/or does not offer a magnet program.

commonsense evidence:

Note: Preschools and adult education centers do not contain a magnet school indicator."
Latitude,,"The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the equator measured north to south.",real,"The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the equator measured north to south."
Longitude,,"The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the prime meridian (Greenwich, England) measured from west to east.",real,"The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the prime meridian (Greenwich, England) measured from west to east."
AdmFName1,administrator's first name,administrator's first name,text,"The superintendent’s or principal’s first name.

commonsense evidence:

Only active and pending districts and schools will display administrator information, if applicable."
AdmLName1,administrator's last name,administrator's last name,text,"The superintendent’s or principal’s last name.

commonsense evidence:
Only active and pending districts and schools will display administrator information, if applicable."
AdmEmail1,administrator's email address,administrator's email address,text,"The superintendent’s or principal’s email address.

commonsense evidence:

Only active and pending districts and schools will display administrator information, if applicable."
AdmFName2,,,text,SAME as 1
AdmLName2,,,text,
AdmEmail2,,,text,
AdmFName3,,,text,not useful
AdmLName3,,,text,not useful
AdmEmail3,,,text,not useful
LastUpdate,,,date,when is this record updated last time

Data profile of schools.SOC (declared type TEXT): 17686 rows, 1369 NULL, 20 distinct values, minimum '08', maximum '98'; most frequent values: '60' (7591), '66' (1776), '62' (1652), '68' (754), '09' (750), '69' (615), '70' (551), '63' (500), '10' (500), '65' (438), '61' (273), '08' (272)
```

**Decision:** correct

**Reason (optional):**

---

## 27

**Statement:** The account number of the recipient, where each bank has a unique two-letter code.

**About:** column account_to of table order in database financial

**Evidence:**

```text
Source passage cited: column: account_to
expanded name: account of the recipient
description: account of the recipient
data format: integer
value description: each bank has unique two-letter code

Description file of table order (order.csv):
original_column_name,column_name,column_description,data_format,value_description
order_id,,identifying the unique order,integer,
account_id,,id number of account,integer,
bank_to,bank of the recipient,bank of the recipient,text,
account_to,account of the recipient,account of the recipient,integer,each bank has unique two-letter code
amount,debited amount,debited amount,real,
k_symbol,characterization of the payment,purpose of the payment,text,"""POJISTNE"" stands for insurance payment
""SIPO"" stands for household payment
""LEASING"" stands for leasing
""UVER"" stands for loan payment"

Data profile of order.account_to (declared type INTEGER): 6471 rows, 0 NULL, 6446 distinct values, minimum '399', maximum '99994199'; most frequent values: '99149345' (2), '97387158' (2), '96968262' (2), '95437645' (2), '89597016' (2), '86397230' (2), '83435654' (2), '79838293' (2), '79067885' (2), '69415771' (2), '67186093' (2), '64685678' (2)
```

**Decision:** partly

**Reason (optional):** number of recipient is correct but it does not contain a two letter bank code (seems that this is a description fitting to the bank_to_bank col)

---

## 28

**Statement:** A measure of degree of coagulation, with values '+' (positive) and '-' (negative) as documented.

**About:** column RVVT of table Examination in database thrombosis_prediction

**Evidence:**

```text
Source passage cited: column: RVVT
expanded name: measure of degree of coagulation
description: measure of degree of coagulation
data format: text
value description: +: positive

-: negative

Description file of table Examination (Examination.csv):
original_column_name,column_name,column_description,data_format,value_description
ID,,identification of the patient,integer,
Examination Date,,Examination Date,date ,
aCL IgG,anti-Cardiolipin antibody (IgG) ,anti-Cardiolipin antibody (IgG) concentration,real,
aCL IgM,anti-Cardiolipin antibody (IgM) ,anti-Cardiolipin antibody (IgM) concentration,real,
ANA,anti-nucleus antibody ,anti-nucleus antibody concentration,integer,
ANA Pattern,pattern observed in the sheet of ANA examination,pattern observed in the sheet of ANA examination,text,
aCL IgA,anti-Cardiolipin antibody (IgA) concentration,anti-Cardiolipin antibody (IgA) concentration,integer,
Diagnosis,,disease names,text,
KCT,measure of degree of coagulation,measure of degree of coagulation,text,"+: positive

-: negative"
RVVT,measure of degree of coagulation,measure of degree of coagulation,text,"+: positive

-: negative"
LAC,measure of degree of coagulation,measure of degree of coagulation,text,"+: positive

-: negative"
Symptoms,,other symptoms observed,text,
Thrombosis,,degree of thrombosis,integer,"0: negative (no thrombosis)
1: positive (the most severe one)
2: positive (severe)3: positive (mild)"

Data profile of Examination.RVVT (declared type TEXT): 106 rows, 85 NULL, 2 distinct values, minimum '+', maximum '-'; most frequent values: '-' (14), '+' (7)
```

**Decision:** correct

**Reason (optional):**

---

## 29

**Statement:** The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the prime meridian (Greenwich, England) measured from west to east.

**About:** column Longitude of table schools in database california_schools

**Evidence:**

```text
Source passage cited: column: Longitude
description: The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the prime meridian (Greenwich, England) measured from west to east.
data format: real
value description: The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the prime meridian (Greenwich, England) measured from west to east.

Description file of table schools (schools.csv):
original_column_name,column_name,column_description,data_format,value_description
CDSCode,CDSCode,CDSCode,text,
NCESDist,National Center for Educational Statistics school district identification number,"This field represents the 7-digit National Center for Educational Statistics (NCES) school district identification number. The first 2 digits identify the state and the last 5 digits identify the school district. Combined, they make a unique 7-digit ID for each school district.",text,
NCESSchool,National Center for Educational Statistics school identification number,This field represents the 5-digit NCES school identification number. The NCESSchool combined with the NCESDist form a unique 12-digit ID for each school.,text,
StatusType,,This field identifies the status of the district. ,text,"Definitions of the valid status types are listed below:
·       Active: The district is in operation and providing instructional services.
·       Closed: The district is not in operation and no longer providing instructional services.
·       Merged: The district has combined with another district or districts.
·       Pending: The district has not opened for operation and instructional services yet, but plans to open within the next 9–12 months."
County,,County name,text,
District,,District,text,
School,,School,text,
Street,,Street,text,
StreetAbr,street address ,"The abbreviated street address of the school, district, or administrative authority’s physical location.",text,"The abbreviated street address of the school, district, or administrative authority’s physical location. Note: Some records (primarily records of closed or retired schools) may not have data in this field."
City,,City,text,
Zip,,Zip,text,
State,,State,text,
MailStreet,,MailStreet,text,"The unabbreviated mailing address of the school, district, or administrative authority. Note: 1) Some entities (primarily closed or retired schools) may not have data in this field; 2) Many active entities have not provided a mailing street address. For your convenience we have filled the unpopulated MailStreet cells with Street data."
MailStrAbr,mailing street address ,,text,"the abbreviated mailing street address of the school, district, or administrative authority.Note: Many active entities have not provided a mailing street address. For your convenience we have filled the unpopulated MailStrAbr cells with StreetAbr data."
MailCity,mailing city,,text,"The city associated with the mailing address of the school, district, or administrative authority. Note: Many entities have not provided a mailing address city. For your convenience we have filled the unpopulated MailCity cells with City data."
MailZip,mailing zip ,,text,"The zip code associated with the mailing address of the school, district, or administrative authority. Note: Many entities have not provided a mailing address zip code. For your convenience we have filled the unpopulated MailZip cells with Zip data."
MailState,mailing state,,text,The state within the mailing address. For your convenience we have filled the unpopulated MailState cells with State data.
Phone,,Phone,text,
Ext,extension,"The phone number extension of the school, district, or administrative authority.",text,"The phone number extension of the school, district, or administrative authority."
Website,,"The website address of the school, district, or administrative authority.",text,"The website address of the school, district, or administrative authority."
OpenDate,,The date the school opened.,date,
ClosedDate,,The date the school closed.,date,
Charter,,This field identifies a charter school. ,integer,"The field is coded as follows:

·       1 = The school is a charter

·       0 = The school is not a charter"
CharterNum,,"The charter school number,",text,4-digit number assigned to a charter school.
FundingType,,Indicates the charter school funding type,text,"Values are as follows:

·       Not in CS (California School) funding model

·       Locally funded

·       Directly funded"
DOC,District Ownership Code,District Ownership Code,text,"The District Ownership Code (DOC) is the numeric code used to identify the category of the Administrative Authority.
•       00 - County Office of Education
•       02 – State Board of Education
•       03 – Statewide Benefit Charter
•       31 – State Special Schools
•       34 – Non-school Location*
•       52 – Elementary School District
•       54 – Unified School District
•       56 – High School District
•       98 – Regional Occupational Center/Program (ROC/P)
commonsense evidence:
*Only the California Education Authority has been included in the non-school location category."
DOCType,The District Ownership Code Type,The District Ownership Code Type is the text description of the DOC category.,text,(See text values in DOC field description above)
SOC,School Ownership Code,The School Ownership Code is a numeric code used to identify the type of school.,text,"•      08 - Preschool      
•       09 – Special Education Schools (Public)
•      11 – Youth Authority Facilities (CEA)
•       13 – Opportunity Schools
•       14 – Juvenile Court Schools
•       15 – Other County or District Programs
•       31 – State Special Schools
•       60 – Elementary School (Public)
•       61 – Elementary School in 1 School District (Public)
•       62 – Intermediate/Middle Schools (Public)
•       63 – Alternative Schools of Choice
•       64 – Junior High Schools (Public)
•       65 – K-12 Schools (Public)
•       66 – High Schools (Public)
•       67 – High Schools in 1 School District (Public)
•       68 – Continuation High Schools
•       69 – District Community Day Schools
•       70 – Adult Education Centers
•       98 – Regional Occupational Center/Program (ROC/P)"
SOCType,School Ownership Code Type,The School Ownership Code Type is the text description of the type of school.,text,The School Ownership Code Type is the text description of the type of school.
EdOpsCode,Education Option Code,The Education Option Code is a short text description of the type of education offered.,text,"
•      ALTSOC – Alternative School of Choice
•      COMM – County Community School
•       COMMDAY – Community Day School
•       CON – Continuation School
•       JUV – Juvenile Court School
•       OPP – Opportunity School
•       YTH – Youth Authority School
•       SSS – State Special School
•       SPEC – Special Education School
•       TRAD – Traditional
•       ROP – Regional Occupational Program
•       HOMHOS – Home and Hospital
•       SPECON – District Consortia Special Education School"
EdOpsName,Educational Option Name,Educational Option Name,text,The Educational Option Name is the long text description of the type of education being offered.
EILCode,Educational Instruction Level Code,The Educational Instruction Level Code is a short text description of the institution's type relative to the grade range served.,text,"•       A – Adult
•       ELEM – Elementary
•       ELEMHIGH – Elementary-High Combination
•       HS – High School
•       INTMIDJR – Intermediate/Middle/Junior High
•       PS – Preschool
•       UG – Ungraded"
EILName,Educational Instruction Level Name ,The Educational Instruction Level Name is the long text description of the institution’s type relative to the grade range served.,text,The Educational Instruction Level Name is the long text description of the institution’s type relative to the grade range served.
GSoffered,grade span offered,"The grade span offered is the lowest grade and the highest grade offered or supported by the school, district, or administrative authority. This field might differ from the grade span served as reported in the most recent certified California Longitudinal Pupil Achievement (CALPADS) Fall 1 data collection.",text,"For example XYZ School might display the following data:

GSoffered = P–Adult

GSserved = K–12"
GSserved,grade span served.,It is the lowest grade and the highest grade of student enrollment as reported in the most recent certified CALPADS Fall 1 data collection. Only K–12 enrollment is reported through CALPADS. This field may differ from the grade span offered.,text,"commonsense evidence:

1.     Only K–12 enrollment is reported through CALPADS

2.     Note: Special programs at independent study, alternative education, and special education schools will often exceed the typical grade span for schools of that type"
Virtual,,"This field identifies the type of virtual instruction offered by the school. Virtual instruction is instruction in which students and teachers are separated by time and/or location, and interaction occurs via computers and/or telecommunications technologies. ",text,"The field is coded as follows:

·       F = Exclusively Virtual – The school has no physical building where students meet with each other or with teachers, all instruction is virtual.

·       V = Primarily Virtual – The school focuses on a systematic program of virtual instruction but includes some physical meetings among students or with teachers.

·       C = Primarily Classroom – The school offers virtual courses but virtual instruction is not the primary means of instruction.

·       N = Not Virtual – The school does not offer any virtual instruction.

·       P = Partial Virtual – The school offers some, but not all, instruction through virtual instruction. Note: This value was retired and replaced with the Primarily Virtual and Primarily Classroom values beginning with the 2016–17 school year."
Magnet,,This field identifies whether a school is a magnet school and/or provides a magnet program. ,integer,"The field is coded as follows:

·       1 = Magnet - The school is a magnet school and/or offers a magnet program.

·       0 = Not Magnet - The school is not a magnet school and/or does not offer a magnet program.

commonsense evidence:

Note: Preschools and adult education centers do not contain a magnet school indicator."
Latitude,,"The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the equator measured north to south.",real,"The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the equator measured north to south."
Longitude,,"The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the prime meridian (Greenwich, England) measured from west to east.",real,"The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the prime meridian (Greenwich, England) measured from west to east."
AdmFName1,administrator's first name,administrator's first name,text,"The superintendent’s or principal’s first name.

commonsense evidence:

Only active and pending districts and schools will display administrator information, if applicable."
AdmLName1,administrator's last name,administrator's last name,text,"The superintendent’s or principal’s last name.

commonsense evidence:
Only active and pending districts and schools will display administrator information, if applicable."
AdmEmail1,administrator's email address,administrator's email address,text,"The superintendent’s or principal’s email address.

commonsense evidence:

Only active and pending districts and schools will display administrator information, if applicable."
AdmFName2,,,text,SAME as 1
AdmLName2,,,text,
AdmEmail2,,,text,
AdmFName3,,,text,not useful
AdmLName3,,,text,not useful
AdmEmail3,,,text,not useful
LastUpdate,,,date,when is this record updated last time

Data profile of schools.Longitude (declared type REAL): 17686 rows, 4823 NULL, 11278 distinct values, minimum '-124.28481', maximum '-83.781133'; most frequent values: '-118.79798' (10), '-118.83089' (8), '-117.38054' (7), '-117.15366' (6), '-118.17547' (6), '-118.21119' (6), '-118.22541' (6), '-119.902' (6), '-120.13465' (6), '-120.86639' (6), '-121.08235' (6), '-122.79985' (6)
```

**Decision:** correct

**Reason (optional):**

---

## 30

**Statement:** If the set is only available in foil.

**About:** column isFoilOnly of table sets in database card_games

**Evidence:**

```text
Source passage cited: column: isFoilOnly
expanded name: is Foil Only
description: If the set is only available in foil.
data format: integer

Description file of table sets (sets.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,unique id identifying this set,integer,
baseSetSize,base Set Size,The number of cards in the set.,integer,
block,,The block name the set was in.,text,
booster,,A breakdown of possibilities and weights of cards in a booster pack.,text,
code,,The set code for the set.,text,
isFoilOnly,is Foil Only,If the set is only available in foil.,integer,
isForeignOnly,is Foreign Only,If the set is available only outside the United States of America.,integer,
isNonFoilOnly,is Non Foil Only,If the set is only available in non-foil.,integer,
isOnlineOnly,is Online Only,If the set is only available in online game variations.,integer,
isPartialPreview,is Partial Preview,If the set is still in preview (spoiled). Preview sets do not have complete data.,integer,
keyruneCode,keyrune Code,The matching Keyrune code for set image icons.,text,
mcmId,magic card market id,The Magic Card Marketset identifier.,integer,
mcmIdExtras,magic card market ID Extras,The split Magic Card Market set identifier if a set is printed in two sets. This identifier represents the second set's identifier.,integer,
mcmName,magic card market name ,,text,
mtgoCode,magic the gathering online code,The set code for the set as it appears on Magic: The Gathering Online,text,"commonsense evidence:
if the value is null or empty, then it doesn't appear on Magic: The Gathering Online"
name,,The name of the set.,text,
parentCode,parent Code,"The parent set code for set variations like promotions, guild kits, etc.",text,
releaseDate,release Date,The release date in ISO 8601 format for the set.,date,
tcgplayerGroupId,tcg player Group Id,The group identifier of the set on TCGplayer,integer,
totalSetSize,total Set Size,"The total number of cards in the set, including promotional and related supplemental products but excluding Alchemy modifications - however those cards are included in the set itself.",integer,
type,,The expansion type of the set.,text,"""alchemy"", ""archenemy"", ""arsenal"", ""box"", ""commander"", ""core"", ""draft_innovation"", ""duel_deck"", ""expansion"", ""from_the_vault"", ""funny"", ""masterpiece"", ""masters"", ""memorabilia"", ""planechase"", ""premium_deck"", ""promo"", ""spellbook"", ""starter"", ""token"", ""treasure_chest"", ""vanguard"""

Data profile of sets.isFoilOnly (declared type INTEGER): 551 rows, 0 NULL, 2 distinct values, minimum '0', maximum '1'; most frequent values: '0' (384), '1' (167)
```

**Decision:** correct

**Reason (optional):**

---

## 31

**Statement:** The results table contains one row per driver per race, capturing the outcome of each race entry. It links to races, drivers, constructors, and status tables via foreign keys. The table includes both final classification data and performance metrics such as fastest lap information.

**About:** table 'results' in database formula_1

**Evidence:**

```text
Source passage cited: CREATE TABLE results
(
    resultId        INTEGER
        primary key autoincrement,
    raceId          INTEGER default 0  not null,
    driverId        INTEGER default 0  not null,
    constructorId   INTEGER default 0  not null,
    number          INTEGER,
    grid            INTEGER default 0  not null,
    position        INTEGER,
    positionText    TEXT    default '' not null,
    positionOrder   INTEGER default 0  not null,
    points          REAL   default 0  not null,
    laps            INTEGER default 0  not null,
    time            TEXT,
    milliseconds    INTEGER,
    fastestLap      INTEGER,
    rank            INTEGER default 0,
    fastestLapTime  TEXT,
    fastestLapSpeed TEXT,
    statusId        INTEGER default 0  not null,
    foreign key (raceId) references races(raceId),
    foreign key (driverId) references drivers(driverId),
    foreign key (constructorId) references constructors(constructorId),
    foreign key (statusId) references status(statusId)
)

Description file of table results (results.csv):
original_column_name,column_name,column_description,data_format,value_description
resultId,Result ID ,the unique identification number identifying race result ,integer,
raceId,race ID ,the identification number identifying the race ,integer ,
driverId ,driver ID,the identification number identifying the driver ,integer ,
constructorId ,constructor Id ,the identification number identifying which constructors ,integer ,
number ,,number  ,integer ,
grid ,,the number identifying the area where cars are set into a grid formation in order to start the race. ,integer ,
position ,,The finishing position or track of circuits ,integer ,
positionText ,position text ,,text,not quite useful 
positionOrder ,position order ,the finishing order of positions ,integer ,
points ,,points ,real,
laps ,,lap number ,integer ,
time  ,,finish time ,text,"commonsense evidence: 
1. if the value exists, it means the driver finished the race. 
2. Only the time of the champion shows in the format of ""minutes: seconds.millionsecond"", the time of the other drivers shows as ""seconds.millionsecond"" , which means their actual time is the time of the champion adding the value in this cell."
milliseconds ,,the actual finishing time of drivers in milliseconds  ,integer ,the actual finishing time of drivers  
fastestLap ,fastest lap ,fastest lap number ,integer ,
rank ,,starting rank positioned by fastest lap speed,integer ,
fastestLapTime ,fastest Lap Time,fastest Lap Time,text,"faster (smaller in the value) ""fastestLapTime"" leads to higher rank (smaller is higher rank) "
fastestLapSpeed ,fastest Lap Speed ,fastest Lap Speed ,text, (km / h) 
statusId ,status Id ,status ID ,integer,its category description appear in the table status

Declared schema of table results:
CREATE TABLE results
(
    resultId        INTEGER
        primary key autoincrement,
    raceId          INTEGER default 0  not null,
    driverId        INTEGER default 0  not null,
    constructorId   INTEGER default 0  not null,
    number          INTEGER,
    grid            INTEGER default 0  not null,
    position        INTEGER,
    positionText    TEXT    default '' not null,
    positionOrder   INTEGER default 0  not null,
    points          REAL   default 0  not null,
    laps            INTEGER default 0  not null,
    time            TEXT,
    milliseconds    INTEGER,
    fastestLap      INTEGER,
    rank            INTEGER default 0,
    fastestLapTime  TEXT,
    fastestLapSpeed TEXT,
    statusId        INTEGER default 0  not null,
    foreign key (raceId) references races(raceId),
    foreign key (driverId) references drivers(driverId),
    foreign key (constructorId) references constructors(constructorId),
    foreign key (statusId) references status(statusId)
)
5 sample rows of table results (resultId, raceId, driverId, constructorId, number, grid, position, positionText, positionOrder, points, laps, time, milliseconds, fastestLap, rank, fastestLapTime, fastestLapSpeed, statusId):
('23', '19', '8', '6', '1', '2', '1', '1', '1', '10.0', '56', '1:31:18.555', '5478555', '37', '2', '1:35.405', '209.158', '1')
('24', '19', '9', '2', '4', '4', '2', '2', '2', '8.0', '56', '+19.570', '5498125', '39', '6', '1:35.921', '208.033', '1')
('25', '19', '5', '1', '23', '8', '3', '3', '3', '6.0', '56', '+38.450', '5517005', '19', '7', '1:35.922', '208.031', '1')
('26', '19', '15', '7', '11', '3', '4', '4', '4', '5.0', '56', '+45.832', '5524387', '53', '8', '1:36.068', '207.715', '1')
('27', '19', '1', '1', '22', '9', '5', '5', '5', '4.0', '56', '+46.548', '5525103', '53', '3', '1:35.462', '209.033', '1')
```

**Decision:** correct

**Reason (optional):**

---

## 32

**Statement:** the full name of the superhero

**About:** column full_name of table superhero in database superhero

**Evidence:**

```text
Source passage cited: column: full_name
expanded name: full name
description: the full name of the superhero
data format: text
value description: commonsense evidence:
The full name of a person typically consists of their given name, also known as their first name or personal name, and their surname, also known as their last name or family name. For example, if someone's given name is "John" and their surname is "Smith," their full name would be "John Smith."

Description file of table superhero (superhero.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,the unique identifier of the superhero,integer,
superhero_name,superhero name,the name of the superhero,text,
full_name,full name,the full name of the superhero,text,"commonsense evidence:
The full name of a person typically consists of their given name, also known as their first name or personal name, and their surname, also known as their last name or family name. For example, if someone's given name is ""John"" and their surname is ""Smith,"" their full name would be ""John Smith."""
gender_id,gender id,the id of the superhero's gender,integer,
eye_colour_id,eye colour id,the id of the superhero's eye color,integer,
hair_colour_id,hair colour id,the id of the superhero's hair color,integer,
skin_colour_id,skin colour id,the id of the superhero's skin color,integer,
race_id,race id,the id of the superhero's race,integer,
publisher_id,publisher id,the id of the publisher,integer,
alignment_id,alignment id,the id of the superhero's alignment,integer,
height_cm,height cm,the height of the superhero,integer,"commonsense evidence:
The unit of height is centimeter. If the height_cm is NULL or 0, it means the height of the superhero is missing. "
weight_kg,weight kg,the weight of the superhero,integer,"commonsense evidence:
The unit of weight is kilogram. If the weight_kg is NULL or 0, it means the weight of the superhero is missing."

Data profile of superhero.full_name (declared type TEXT): 750 rows, 122 NULL, 483 distinct values, minimum '-', maximum 'Zebediah Killgrave'; most frequent values: '-' (125), 'Richard John Grayson' (3), 'Bartholomew Allen II' (3), 'Wallace Rudolph West' (2), 'Timothy Jackson Drake' (2), 'Tabitha Smith' (2), 'Sharon Ventura' (2), 'Nathaniel Christopher Adam' (2), 'MacDonald Gargan' (2), 'Liam' (2), 'Jean Grey-Summers' (2), 'Jason Peter Todd' (2)
```

**Decision:** correct

**Reason (optional):**

---

## 33

**Statement:** patient was admitted to the hospital (+) or followed at the outpatient clinic (-)

**About:** column Admission of table Patient in database thrombosis_prediction

**Evidence:**

```text
Source passage cited: column: Admission
description: patient was admitted to the hospital (+) or followed at the outpatient clinic (-)
data format: text
value description: patient was admitted to the hospital (+) or followed at the outpatient clinic (-)

Description file of table Patient (Patient.csv):
original_column_name,column_name,column_description,data_format,value_description
ID,,identification of the patient,integer,
SEX,,Sex,text,F: female; M: male
Birthday,,Birthday,date,
Description,,the first date when a patient data was recorded,date,null or empty: not recorded
First Date,,the date when a patient came to the hospital,date,
Admission,,patient was admitted to the hospital (+) or followed at the outpatient clinic (-),text,patient was admitted to the hospital (+) or followed at the outpatient clinic (-)
Diagnosis,,disease names,text,

Data profile of Patient.Admission (declared type TEXT): 1238 rows, 0 NULL, 4 distinct values, minimum '', maximum '-'; most frequent values: '-' (713), '+' (488), '' (34), '+(' (3)
```

**Decision:** partly

**Reason (optional):** sample show that null ('') and typo ('+(') can occure - should be mentioned?

---

## 34

**Statement:** the id of the team fifa api

**About:** column team_fifa_api_id of table Team_Attributes in database european_football_2

**Evidence:**

```text
Source passage cited: column: team_fifa_api_id
expanded name: team federation international football association api id
description: the id of the team fifa api
data format: integer

Description file of table Team_Attributes (Team_Attributes.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,the unique id for teams,integer,
team_fifa_api_id,team federation international football association api id,the id of the team fifa api,integer,
team_api_id,team api id,the id of the team api,integer,
date,,Date,text,e.g. 2010-02-22 00:00:00
buildUpPlaySpeed,build Up Play Speed,the speed in which attacks are put together ,integer,the score which is between 1-00 to measure the team's attack speed
buildUpPlaySpeedClass,build Up Play Speed Class,the speed class,text,"commonsense reasoning: 
• Slow: 1-33
• Balanced: 34-66
• Fast: 66-100"
buildUpPlayDribbling,build Up Play Dribbling,the tendency/ frequency of dribbling,integer,
buildUpPlayDribblingClass,build Up Play Dribbling Class,the dribbling class,text,"commonsense reasoning: 
• Little: 1-33
• Normal: 34-66
• Lots: 66-100"
buildUpPlayPassing,build Up Play Passing,affects passing distance and support from teammates,integer,
buildUpPlayPassingClass,build Up Play Passing Class,the passing class,text,"commonsense reasoning: 
• Short: 1-33
• Mixed: 34-66
• Long: 66-100"
buildUpPlayPositioningClass,build Up Play Positioning Class,A team's freedom of movement in the 1st two thirds of the pitch,text,Organised / Free Form
chanceCreationPassing,chance Creation Passing,Amount of risk in pass decision and run support,integer,
chanceCreationPassingClass,chance Creation Passing Class,the chance creation passing class,text,"commonsense reasoning: 
• Safe: 1-33
• Normal: 34-66
• Risky: 66-100"
chanceCreationCrossing,chance Creation Crossing,The tendency / frequency of crosses into the box,integer,
chanceCreationCrossingClass,chance Creation Crossing Class,the chance creation crossing class,text,"commonsense reasoning: 
• Little: 1-33
• Normal: 34-66
• Lots: 66-100"
chanceCreationShooting,chance Creation Shooting,The tendency / frequency of shots taken,integer,
chanceCreationShootingClass,chance Creation Shooting Class,the chance creation shooting class,text,"commonsense reasoning: 
• Little: 1-33
• Normal: 34-66
• Lots: 66-100"
chanceCreationPositioningClass,chance Creation Positioning Class,A team’s freedom of movement in the final third of the pitch,text,Organised / Free Form
defencePressure,defence Pressure,Affects how high up the pitch the team will start pressuring,integer,
defencePressureClass,defence Pressure Class,the defence pressure class,text,"commonsense reasoning: 
• Deep: 1-33
• Medium: 34-66
• High: 66-100"
defenceAggression,defence Aggression,Affect the team’s approach to tackling the ball possessor,integer,
defenceAggressionClass,defence Aggression Class,the defence aggression class,text,"commonsense reasoning: 
• Contain: 1-33
• Press: 34-66
• Double: 66-100"
defenceTeamWidth,defence Team Width,Affects how much the team will shift to the ball side,integer,
defenceTeamWidthClass,defence Team Width Class,the defence team width class,text,"commonsense reasoning: 
• Narrow: 1-33
• Normal: 34-66
• Wide: 66-100"
defenceDefenderLineClass,defence Defender Line Class,Affects the shape and strategy of the defence,text,Cover/ Offside Trap

Data profile of Team_Attributes.team_fifa_api_id (declared type INTEGER): 1458 rows, 0 NULL, 285 distinct values, minimum '1', maximum '112513'; most frequent values: '301' (8), '111989' (6), '111974' (6), '111092' (6), '111091' (6), '111083' (6), '110915' (6), '110770' (6), '110745' (6), '110724' (6), '110636' (6), '110569' (6)
```

**Decision:** correct

**Reason (optional):**

---

## 35

**Statement:** The UUID that links this foreign-language row to the corresponding card in the `cards` table, as indicated by the foreign key reference.

**About:** column uuid of table foreign_data in database card_games

**Evidence:**

```text
Source passage cited: CREATE TABLE "foreign_data"
(
    id           INTEGER not null
        primary key autoincrement,
    flavorText   TEXT,
    language     TEXT,
    multiverseid INTEGER,
    name         TEXT,
    text         TEXT,
    type         TEXT,
    uuid         TEXT
        references cards (uuid)
)

Description file of table foreign_data (foreign_data.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,unique id number identifying this row of data,integer,
flavorText,flavor Text,The foreign flavor text of the card.,text,
language,,The foreign language of card.,text,
multiverseid,,The foreign multiverse identifier of the card.,integer,
name,,The foreign name of the card.,text,
text,,The foreign text ruling of the card.,text,
type,,The foreign type of the card. Includes any supertypes and subtypes.,text,
uuid,,,text,

Data profile of foreign_data.uuid (declared type TEXT): 229186 rows, 0 NULL, 34056 distinct values, minimum '0001e0d0-2dcd-5640-aadc-a84765cf5fc9', maximum 'fffb659e-b3fa-5cd8-9423-fe5ac74248b5'; most frequent values: 'fffa4546-e7ac-5291-b878-2e66ea1b1dfa' (10), 'fff52524-bc7c-5c5d-b790-22b5b32bb5e9' (10), 'fff27b15-ccc8-555f-a0df-a26e3bc1a3d4' (10), 'fff1ecb0-c0e3-538d-bfda-6336ed71ba42' (10), 'ffeef7c1-8ef2-5322-bbe0-4817db9143ae' (10), 'ffed3087-c310-5a19-a05c-f87c9e8a0d26' (10), 'ffe88f06-c830-5be4-b9fe-916d6c2b8d53' (10), 'ffe1bd4c-4008-5d04-b3c2-2f71cb0f8c60' (10), 'ffdd0a0b-d797-539c-8e91-cc89106a7702' (10), 'ffdaaf00-7c99-58cd-9bdb-14a0485f21a9' (10), 'ffda1ffd-b843-5c2b-896b-ed28d1fd6205' (10), 'ffd3b061-b52f-521e-b9f9-a3cd10aff163' (10)
```

**Decision:** correct

**Reason (optional):**

---

## 36

**Statement:** The table stores the driver championship standings for each race, with one row per driver per race. It links to the races and drivers tables via foreign keys. The positionText column appears to provide a text representation of the position, possibly including special values like 'D' for disqualified.

**About:** table 'driverStandings' in database formula_1

**Evidence:**

```text
Source passage cited: CREATE TABLE driverStandings
(
    driverStandingsId INTEGER
        primary key autoincrement,
    raceId            INTEGER default 0 not null,
    driverId          INTEGER default 0 not null,
    points            REAL   default 0 not null,
    position          INTEGER,
    positionText      TEXT,
    wins              INTEGER default 0 not null,
    foreign key (raceId) references races(raceId),
    foreign key (driverId) references drivers(driverId)
)

Description file of table driverStandings (driverStandings.csv):
original_column_name,column_name,column_description,data_format,value_description
driverStandingsId ,driver Standings Id ,the unique identification number identifying driver standing records ,integer,
raceId ,constructor Reference name ,id number identifying which races ,integer,
driverId ,,id number identifying which drivers ,integer,
points ,,how many points acquired in each race ,real,
position ,,position or track of circuits ,integer,
positionText ,position text ,,text,"same with position, not quite useful "
wins ,,wins ,integer,

Declared schema of table driverStandings:
CREATE TABLE driverStandings
(
    driverStandingsId INTEGER
        primary key autoincrement,
    raceId            INTEGER default 0 not null,
    driverId          INTEGER default 0 not null,
    points            REAL   default 0 not null,
    position          INTEGER,
    positionText      TEXT,
    wins              INTEGER default 0 not null,
    foreign key (raceId) references races(raceId),
    foreign key (driverId) references drivers(driverId)
)
5 sample rows of table driverStandings (driverStandingsId, raceId, driverId, points, position, positionText, wins):
('1', '18', '1', '10.0', '1', '1', '1')
('2', '18', '2', '8.0', '2', '2', '0')
('3', '18', '3', '6.0', '3', '3', '0')
('4', '18', '4', '5.0', '4', '4', '0')
('5', '18', '5', '4.0', '5', '5', '0')
```

**Decision:** partly

**Reason (optional):** ok except for "possibly including special values like 'D' for disqualified" - which cant be verified and based on samples and description (same with position, not quite useful) probably not

---

## 37

**Statement:** The size of tee shirt that member wants when shirts are ordered

**About:** column t_shirt_size of table member in database student_club

**Evidence:**

```text
Source passage cited: column: t_shirt_size
description: The size of tee shirt that member wants when shirts are ordered
data format: text
value description: commonsense evidence: usually the student ordered t-shirt with lager size has bigger body shape

Description file of table member (Member.csv):
original_column_name,column_name,column_description,data_format,value_description
member_id,member id,unique id of member,text,
first_name,first name,member's first name,text,
last_name,last name,member's last name,text,"commonsense evidence: 
full name is first_name + last_name. e.g. A member's first name is Angela and last name is Sanders. Thus, his/her full name is Angela Sanders."
email,,member's email,text,
position,,The position the member holds in the club,text,
t_shirt_size,,The size of tee shirt that member wants when shirts are ordered,text,commonsense evidence: usually the student ordered t-shirt with lager size has bigger body shape 
phone,,The best telephone at which to contact the member,text,
zip,,the zip code of the member's hometown,integer,
link_to_major,link to major,The unique identifier of the major of the member. References the Major table,text,

Data profile of member.t_shirt_size (declared type TEXT): 33 rows, 0 NULL, 4 distinct values, minimum 'Large', maximum 'X-Large'; most frequent values: 'Large' (13), 'Medium' (10), 'X-Large' (8), 'Small' (2)
```

**Decision:** correct

**Reason (optional):**

---

## 38

**Statement:** Documented rule: The crossing score is between 0-100

**About:** rule 'crossing score range' in database european_football_2

**Evidence:**

```text
Source passage cited: column: crossing
description: the player's crossing score
data format: integer
value description: commonsense reasoning: 
Cross is a long pass into the opponent's goal towards the header of sixth-yard teammate.
 The crossing score is between 0-100 which measures the tendency/frequency of crosses in the box.
 Higher potential score means that the player performs better in crossing actions.

Description file of table Player_Attributes (Player_Attributes.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,the unique id for players,integer,
player_fifa_api_id,player federation international football association api id,the id of the player fifa api,integer,
player_api_id,player api id,the id of the player api,integer,
date,,date,text,e.g. 2016-02-18 00:00:00
overall_rating,,the overall rating of the player,integer,"commonsense reasoning: 
The rating is between 0-100 which is calculated by FIFA.
 Higher overall rating means the player has a stronger overall strength."
potential,,potential of the player,integer,"commonsense reasoning: 
The potential score is between 0-100 which is calculated by FIFA.
 Higher potential score means that the player has more potential"
preferred_foot,preferred foot,the player's preferred foot when attacking,text,right/ left
attacking_work_rate,attacking work rate,the player's attacking work rate,text,"commonsense reasoning: 
• high: implies that the player is going to be in all of your attack moves
• medium: implies that the player will select the attack actions he will join in
• low: remain in his position while the team attacks "
defensive_work_rate,,the player's defensive work rate,text,"commonsense reasoning: 
• high: remain in his position and defense while the team attacks 
• medium: implies that the player will select the defensive actions he will join in
• low: implies that the player is going to be in all of your attack moves instead of defensing"
crossing,,the player's crossing score ,integer,"commonsense reasoning: 
Cross is a long pass into the opponent's goal towards the header of sixth-yard teammate.
 The crossing score is between 0-100 which measures the tendency/frequency of crosses in the box.
 Higher potential score means that the player performs better in crossing actions. "
finishing,,the player's finishing rate,integer,0-100 which is calculated by FIFA
heading_accuracy,heading accuracy,the player's heading accuracy,integer,0-100 which is calculated by FIFA
short_passing,short passing,the player's short passing score,integer,0-100 which is calculated by FIFA
volleys,,the player's volley score,integer,0-100 which is calculated by FIFA
dribbling,,the player's dribbling score,integer,0-100 which is calculated by FIFA
curve,,the player's curve score,integer,0-100 which is calculated by FIFA
free_kick_accuracy,free kick accuracy,the player's free kick accuracy,integer,0-100 which is calculated by FIFA
long_passing,long passing,the player's long passing score,integer,0-100 which is calculated by FIFA
ball_control,ball control,the player's ball control score,integer,0-100 which is calculated by FIFA
acceleration,,the player's acceleration score,integer,0-100 which is calculated by FIFA
sprint_speed,sprint speed,"the player's sprint speed
",integer,0-100 which is calculated by FIFA
agility,,the player's agility,integer,0-100 which is calculated by FIFA
reactions,,the player's reactions score,integer,0-100 which is calculated by FIFA
balance,,the player's balance score,integer,0-100 which is calculated by FIFA
shot_power,shot power,the player's shot power,integer,0-100 which is calculated by FIFA
jumping,,the player's jumping score,integer,0-100 which is calculated by FIFA
stamina,,the player's stamina score,integer,0-100 which is calculated by FIFA
strength,,the player's strength score,integer,0-100 which is calculated by FIFA
long_shots,long shots,the player's long shots score,integer,0-100 which is calculated by FIFA
aggression,,the player's aggression score,integer,0-100 which is calculated by FIFA
interceptions,,the player's interceptions score,integer,0-100 which is calculated by FIFA
positioning,,"the player's 
positioning score
",integer,0-100 which is calculated by FIFA
vision,,"the player's vision score
",integer,0-100 which is calculated by FIFA
penalties,,"the player's penalties score
",integer,0-100 which is calculated by FIFA
marking,,the player's markingscore,integer,0-100 which is calculated by FIFA
standing_tackle,standing tackle,the player's standing tackle score,integer,0-100 which is calculated by FIFA
sliding_tackle,sliding tackle,the player's sliding tackle score,integer,0-100 which is calculated by FIFA
gk_diving,goalkeep diving,the player's goalkeep diving score,integer,0-100 which is calculated by FIFA
gk_handling,goalkeep handling,the player's goalkeep diving score,integer,0-100 which is calculated by FIFA
gk_kicking,goalkeep kicking,the player's goalkeep kicking score,integer,0-100 which is calculated by FIFA
gk_positioning,goalkeep positioning,the player's goalkeep positioning score,integer,0-100 which is calculated by FIFA
gk_reflexes,goalkeep reflexes,the player's goalkeep reflexes score,integer,0-100 which is calculated by FIFA

Data profile of Player_Attributes.crossing (declared type INTEGER): 183978 rows, 836 NULL, 95 distinct values, minimum '1', maximum '95'; most frequent values: '68' (5812), '62' (5669), '67' (5592), '60' (5502), '64' (5432), '25' (5410), '63' (5266), '65' (5153), '66' (5002), '61' (4900), '58' (4813), '70' (4574)
```

**Decision:** correct

**Reason (optional):** in sample and description

---

## 39

**Statement:** Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The column stores an average SAT score in Math per school or district, so summing over rows is not meaningful.

**About:** column AvgScrMath of table satscores in database california_schools

**Evidence:**

```text
Source passage cited: CREATE TABLE satscores
(
    cds         TEXT not null
        primary key,
    rtype       TEXT  not null,
    sname       TEXT null,
    dname       TEXT null,
    cname       TEXT null,
    enroll12    INTEGER         not null,
    NumTstTakr  INTEGER          not null,
    AvgScrRead  INTEGER          null,
    AvgScrMath  INTEGER          null,
    AvgScrWrite INTEGER          null,
    NumGE1500   INTEGER          null,
--     PctGE1500   double      null,
        foreign key (cds) references schools (CDSCode)
)

Description file of table satscores (satscores.csv):
original_column_name,column_name,column_description,data_format,value_description
cds,,California Department Schools,text,
rtype,,rtype,text,unuseful
sname,school name,school name,text,
dname,district name,district segment,text,
cname,county name,county name,text,
enroll12,enrollment (1st-12nd grade),enrollment (1st-12nd grade),integer,
NumTstTakr,Number of Test Takers,Number of Test Takers in this school,integer,number of test takers in each school
AvgScrRead,average scores in Reading,average scores in Reading,integer,average scores in Reading
AvgScrMath,average scores in Math,average scores in Math,integer,average scores in Math
AvgScrWrite,average scores in writing,average scores in writing,integer,average scores in writing
NumGE1500,Number of Test Takers Whose Total SAT Scores Are Greater or Equal to 1500,Number of Test Takers Whose Total SAT Scores Are Greater or Equal to 1500,integer,"Number of Test Takers Whose Total SAT Scores Are Greater or Equal to 1500

commonsense evidence:

Excellence Rate = NumGE1500 / NumTstTakr"

Data profile of satscores.AvgScrMath (declared type INTEGER): 2269 rows, 596 NULL, 295 distinct values, minimum '289', maximum '699'; most frequent values: '462' (22), '451' (21), '505' (18), '445' (18), '506' (17), '471' (17), '529' (16), '449' (16), '509' (15), '473' (15), '448' (15), '446' (15)
```

**Decision:** correct

**Reason (optional):**

---

## 40

**Statement:** Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. It is a concentration of an antibody in a blood sample, so summing concentrations across examinations is meaningful if the same unit applies.

**About:** column aCL IgA of table Examination in database thrombosis_prediction

**Evidence:**

```text
Source passage cited: CREATE TABLE Examination
(
    ID                 INTEGER          null,
    `Examination Date` DATE         null,
    `aCL IgG`          REAL        null,
    `aCL IgM`          REAL        null,
    ANA                INTEGER          null,
    `ANA Pattern`      TEXT null,
    `aCL IgA`          INTEGER          null,
    Diagnosis          TEXT null,
    KCT                TEXT null,
    RVVT              TEXT null,
    LAC                TEXT null,
    Symptoms           TEXT null,
    Thrombosis         INTEGER          null,
    foreign key (ID) references Patient (ID)
            on update cascade on delete cascade
)

Description file of table Examination (Examination.csv):
original_column_name,column_name,column_description,data_format,value_description
ID,,identification of the patient,integer,
Examination Date,,Examination Date,date ,
aCL IgG,anti-Cardiolipin antibody (IgG) ,anti-Cardiolipin antibody (IgG) concentration,real,
aCL IgM,anti-Cardiolipin antibody (IgM) ,anti-Cardiolipin antibody (IgM) concentration,real,
ANA,anti-nucleus antibody ,anti-nucleus antibody concentration,integer,
ANA Pattern,pattern observed in the sheet of ANA examination,pattern observed in the sheet of ANA examination,text,
aCL IgA,anti-Cardiolipin antibody (IgA) concentration,anti-Cardiolipin antibody (IgA) concentration,integer,
Diagnosis,,disease names,text,
KCT,measure of degree of coagulation,measure of degree of coagulation,text,"+: positive

-: negative"
RVVT,measure of degree of coagulation,measure of degree of coagulation,text,"+: positive

-: negative"
LAC,measure of degree of coagulation,measure of degree of coagulation,text,"+: positive

-: negative"
Symptoms,,other symptoms observed,text,
Thrombosis,,degree of thrombosis,integer,"0: negative (no thrombosis)
1: positive (the most severe one)
2: positive (severe)3: positive (mild)"

Data profile of Examination.aCL IgA (declared type INTEGER): 106 rows, 0 NULL, 21 distinct values, minimum '0', maximum '223'; most frequent values: '0' (56), '2' (9), '3' (7), '9' (5), '8' (4), '7' (4), '6' (3), '12' (2), '10' (2), '5' (2), '4' (2), '223' (1)
```

**Decision:** wrong

**Reason (optional):** sum health values over patients makes no sense

---

## 41

**Statement:** A client of the financial institution, identified by client_id, with gender, birth date, and district.

**About:** concept 'client' in database financial

**Evidence:**

```text
Source passage cited: column: client_id
description: the unique number
data format: integer

Description file of table client (client.csv):
original_column_name,column_name,column_description,data_format,value_description
client_id,,the unique number,integer,
gender,,,text,"F：female 
M：male "
birth_date,,birth date,date,
district_id,location of branch,location of branch,integer,

Description file of table disp (disp.csv):
original_column_name,column_name,column_description,data_format,value_description
disp_id,disposition id,unique number of identifying this row of record,integer,
client_id,,id number of client,integer,
account_id,,id number of account,integer,
type,,type of disposition,text,"""OWNER"" : ""USER"" : ""DISPONENT""
commonsense evidence:
the account can only have the right to issue permanent orders or apply for loans"

Declared schema of table client:
CREATE TABLE client
(
    client_id   INTEGER        not null
        primary key,
    gender      TEXT not null,
    birth_date  DATE       not null,
    district_id INTEGER        not null,
    foreign key (district_id) references district (district_id)
)
5 sample rows of table client (client_id, gender, birth_date, district_id):
('1', 'F', '1970-12-13', '18')
('2', 'M', '1945-02-04', '1')
('3', 'F', '1940-10-09', '1')
('4', 'M', '1956-12-01', '5')
('5', 'F', '1960-07-03', '5')

Declared schema of table disp:
CREATE TABLE disp
(
    disp_id    INTEGER        not null
        primary key,
    client_id  INTEGER        not null,
    account_id INTEGER        not null,
    type      TEXT not null,
    foreign key (account_id) references account (account_id),
    foreign key (client_id) references client (client_id)
)
5 sample rows of table disp (disp_id, client_id, account_id, type):
('1', '1', '1', 'OWNER')
('2', '2', '2', 'OWNER')
('3', '3', '2', 'DISPONENT')
('4', '4', '3', 'OWNER')
('5', '5', '3', 'DISPONENT')

Data profile of disp.client_id (declared type INTEGER): 5369 rows, 0 NULL, 5369 distinct values, minimum '1', maximum '13998'; most frequent values: '13998' (1), '13971' (1), '13968' (1), '13956' (1), '13955' (1), '13931' (1), '13924' (1), '13923' (1), '13921' (1), '13915' (1), '13912' (1), '13886' (1)
```

**Decision:** correct

**Reason (optional):**

---

## 42

**Statement:** The identifier of the customer, referencing the customers table.

**About:** column CustomerID of table yearmonth in database debit_card_specializing

**Evidence:**

```text
Source passage cited: CREATE TABLE "yearmonth"
(
    CustomerID  INTEGER not null
        references customers
            on update cascade on delete cascade
        references customers,
    Date        TEXT    not null,
    Consumption REAL,
    primary key (Date, CustomerID)
)

Description file of table yearmonth (yearmonth.csv):
original_column_name,column_name,column_description,data_format,value_description
CustomerID,Customer ID,Customer ID,integer,
Date,,Date,text,
Consumption,,consumption,real,

Data profile of yearmonth.CustomerID (declared type INTEGER): 383282 rows, 0 NULL, 30566 distinct values, minimum '5', maximum '52353'; most frequent values: '46987' (20), '45554' (20), '45354' (20), '45348' (20), '44480' (20), '42861' (20), '42164' (20), '39281' (20), '38508' (20), '35679' (20), '35570' (20), '35042' (20)
```

**Decision:** correct

**Reason (optional):**

---

## 43

**Statement:** The ratio of urban inhabitants in the district.

**About:** column A10 of table district in database financial

**Evidence:**

```text
Source passage cited: column: A10
expanded name: ratio of urban inhabitants
description: ratio of urban inhabitants
data format: real

Description file of table district (district.csv):
original_column_name,column_name,column_description,data_format,value_description
district_id,location of branch,location of branch,integer ,
A2,district_name,district_name,text,
A3,region,region,text,
A4,number of inhabitants ,,text,
A5,no. of municipalities with inhabitants < 499,municipality < district < region,text,
A6,no. of municipalities with inhabitants 500-1999,municipality < district < region,text,
A7,no. of municipalities with inhabitants 2000-9999,municipality < district < region,text,
A8,no. of municipalities with inhabitants > 10000,municipality < district < region,integer,
A9,,,integer,not useful
A10,ratio of urban inhabitants,ratio of urban inhabitants,real,
A11,average salary,average salary,integer,
A12,unemployment rate 1995,unemployment rate 1995,real,
A13,unemployment rate 1996,unemployment rate 1996,real,
A14,no. of entrepreneurs per 1000 inhabitants,no. of entrepreneurs per 1000 inhabitants,integer,
A15,no. of committed crimes 1995,no. of committed crimes 1995,integer,
A16,no. of committed crimes 1996,no. of committed crimes 1996,integer,

Data profile of district.A10 (declared type REAL): 77 rows, 0 NULL, 70 distinct values, minimum '33.9', maximum '100.0'; most frequent values: '100.0' (4), '89.9' (2), '53.5' (2), '51.9' (2), '46.7' (2), '87.7' (1), '85.6' (1), '85.5' (1), '85.3' (1), '85.2' (1), '84.7' (1), '81.8' (1)
```

**Decision:** correct

**Reason (optional):**

---

## 44

**Statement:** the count of posts that contain this tag

**About:** column Count of table tags in database codebase_community

**Evidence:**

```text
Source passage cited: column: Count
description: the count of posts that contain this tag
data format: integer
value description: more counts --> this tag is more popular

Description file of table tags (tags.csv):
original_column_name,column_name,column_description,data_format,value_description
Id,,the tag id,integer,
TagName,Tag Name,the name of the tag,text,
Count,,the count of posts that contain this tag,integer,more counts --> this tag is more popular
ExcerptPostId,Excerpt Post Id,the excerpt post id of the tag,integer,
WikiPostId,Wiki Post Id,the wiki post id of the tag,integer,

Data profile of tags.Count (declared type INTEGER): 1032 rows, 0 NULL, 272 distinct values, minimum '1', maximum '7244'; most frequent values: '1' (59), '2' (43), '3' (39), '4' (35), '5' (32), '6' (31), '7' (19), '9' (18), '8' (18), '10' (17), '16' (16), '11' (16)
```

**Decision:** correct

**Reason (optional):**

---

## 45

**Statement:** sunmoondfc is a documented value of cards.frameEffects; the documentation gives no separate meaning.

**About:** valueentry 'sunmoondfc' in database card_games

**Evidence:**

```text
Source passage cited: column: frameEffects
expanded name: frame Effects
description: The visual frame effects.
data format: text
value description: "colorshifted", "companion", "compasslanddfc", "devoid", "draft", "etched", "extendedart", "fullart", "inverted", "legendary", "lesson", "miracle", "mooneldrazidfc", "nyxtouched", "originpwdfc", "showcase", "snow", "sunmoondfc", "textless", "tombstone", "waxingandwaningmoondfc"

Description file of table cards (cards.csv):
original_column_name,column_name,column_description,data_format,value_description
id,unique id number identifying the cards,,integer,
artist,,The name of the artist that illustrated the card art.,text,
asciiName,ascii Name,The ASCII(opens new window) (Basic/128) code formatted card name with no special unicode characters.,text,
availability,,A list of the card's available printing types.,text,"""arena"", ""dreamcast"", ""mtgo"", ""paper"", ""shandalar"""
borderColor,border Color,The color of the card border.,text,"""black"", ""borderless"", ""gold"", ""silver"", ""white"""
cardKingdomFoilId,card Kingdom Foil Id,card Kingdom Foil Id,text,"commonsense evidence:
cardKingdomFoilId, when paired with cardKingdomId that is not Null, is incredibly powerful. "
cardKingdomId,card Kingdom Id,card Kingdom Id,text,A list of all the colors in the color indicator
colorIdentity,color Identity,"A list of all the colors found in manaCost, colorIndicator, and text",text,
colorIndicator,color Indicator,A list of all the colors in the color indicator (The symbol prefixed to a card's types).,text,
colors,,A list of all the colors in manaCost and colorIndicator. ,text,"Some cards may not have values, such as cards with ""Devoid"" in its text."
convertedManaCost,converted Mana Cost,The converted mana cost of the card. Use the manaValue property.,real,"if value is higher, it means that this card cost more converted mana "
duelDeck,duel Deck,The indicator for which duel deck the card is in.,text,
edhrecRank,rec Rank in edh,The card rank on EDHRec,integer,
faceConvertedManaCost,face Converted Mana Cost,The converted mana cost or mana value for the face for either half or part of the card. ,real,"if value is higher, it means that this card cost more converted mana for the face"
faceName,face Name,The name on the face of the card.,text,
flavorName,flavor Name,The promotional card name printed above the true card name on special cards that has no game function.,text,The promotional card name printed above the true card name on special cards that has no game function.
flavorText,flavor Text,The italicized text found below the rules text that has no game function.,text,The italicized text found below the rules text that has no game function.
frameEffects,frame Effects,The visual frame effects.,text,"""colorshifted"", ""companion"", ""compasslanddfc"", ""devoid"", ""draft"", ""etched"", ""extendedart"", ""fullart"", ""inverted"", ""legendary"", ""lesson"", ""miracle"", ""mooneldrazidfc"", ""nyxtouched"", ""originpwdfc"", ""showcase"", ""snow"", ""sunmoondfc"", ""textless"", ""tombstone"", ""waxingandwaningmoondfc"""
frameVersion,frame Version,The version of the card frame style.,text,"""1993"", ""1997"", ""2003"", ""2015"", ""future"""
hand,,The starting maximum hand size total modifier. ,text,"A + or - character precedes an integer. 
commonsense evidence:
positive maximum hand size: +1, +2, ....
negative maximum hand size: -1, ....
neural maximum hand size: 0...."
hasAlternativeDeckLimit,has Alternative Deck Limit,If the card allows a value other than 4 copies in a deck.,integer,0: disallow 1: allow
hasContentWarning,has Content Warning,If the card marked by Wizards of the Coast (opens new window) for having sensitive content. See this official article (opens new window) for more information.,integer,"0: doesn't have 1: has sensitve content or Wizards of the Coast
commonsense evidence:
Cards with this property may have missing or degraded properties and values. "
hasFoil,has Foil,If the card can be found in foil,integer,0: cannot be found 1: can be found
hasNonFoil,has Non Foil,If the card can be found in non-foil,integer,0: cannot be found 1: can be found
isAlternative,is Alternative,If the card is an alternate variation to an original printing,integer,0: is not 1: is
isFullArt,is Full Art,If the card has full artwork.,integer,"0: doesn't have, 1: has full artwork"
isOnlineOnly,is Online Only,If the card is only available in online game variations.,integer,0: is not 1: is
isOversized,is Oversized,If the card is oversized.,integer,0: is not 1: is
isPromo,is Promotion,If the card is a promotional printing.,integer,0: is not 1: is
isReprint,is Reprint,If the card has been reprinted.,integer,0: has not 1: has not been
isReserved,is Reserved,If the card is on the Magic: The Gathering Reserved List (opens new window),integer,"If the card is on the Magic, it will appear in The Gathering Reserved List"
isStarter,is Starter,If the card is found in a starter deck such as Planeswalker/Brawl decks.,integer,0: is not 1: is
isStorySpotlight,is Story Spotlight,If the card is a Story Spotlight card.,integer,0: is not 1: is
isTextless,is Text less,If the card does not have a text box.,integer,"commonsense evidence:
0: has a text box;
1: doesn't have a text box;"
isTimeshifted,is Time shifted,If the card is time shifted,integer,"commonsense evidence:
If the card is ""timeshifted"", a feature of certain sets where a card will have a different frameVersion."
keywords,,A list of keywords found on the card.,text,
layout,,"The type of card layout. For a token card, this will be ""token""",text,
leadershipSkills,leadership Skills,A list of formats the card is legal to be a commander in,text,
life,,The starting life total modifier. A plus or minus character precedes an integer.,text,
loyalty,,The starting loyalty value of the card.,text,"Used only on cards with ""Planeswalker"" in its types. empty means unkown"
manaCost,mana Cost ,The mana cost of the card wrapped in brackets for each value.,text,"commonsense evidence:
manaCost is unconverted mana cost"
mcmId,,,text,NOT USEFUL
mcmMetaId,,,text,NOT USEFUL
mtgArenaId,,,text,NOT USEFUL
mtgjsonV4Id,,,text,NOT USEFUL
mtgoFoilId,,,text,NOT USEFUL
mtgoId,,,text,NOT USEFUL
multiverseId,,,text,NOT USEFUL
name,,The name of the card.,text,"Cards with multiple faces, like ""Split"" and ""Meld"" cards are given a delimiter."
number,,The number of the card,text,
originalReleaseDate,,original Release Date,text,"The original release date in ISO 8601(opens new window) format for a promotional card printed outside of a cycle window, such as Secret Lair Drop promotions."
originalText,,original Text,text,The text on the card as originally printed.
originalType,,original Type,text,The type of the card as originally printed. Includes any supertypes and subtypes.
otherFaceIds,,other Face Ids,text,"A list of card UUID's to this card's counterparts, such as transformed or melded faces."
power,,The power of the card.,text,"commonsense evidence:
∞ means infinite power
null or * refers to unknown power"
printings,,"A list of set printing codes the card was printed in, formatted in uppercase.",text,
promoTypes,promo Types,A list of promotional types for a card.,text,"""arenaleague"", ""boosterfun"", ""boxtopper"", ""brawldeck"", ""bundle"", ""buyabox"", ""convention"", ""datestamped"", ""draculaseries"", ""draftweekend"", ""duels"", ""event"", ""fnm"", ""gameday"", ""gateway"", ""giftbox"", ""gilded"", ""godzillaseries"", ""instore"", ""intropack"", ""jpwalker"", ""judgegift"", ""league"", ""mediainsert"", ""neonink"", ""openhouse"", ""planeswalkerstamped"", ""playerrewards"", ""playpromo"", ""premiereshop"", ""prerelease"", ""promopack"", ""release"", ""setpromo"", ""stamped"", ""textured"", ""themepack"", ""thick"", ""tourney"", ""wizardsplaynetwork"""
purchaseUrls,purchase Urls,Links that navigate to websites where the card can be purchased.,text,
rarity,,The card printing rarity.,text,
scryfallId,,,text,NOT USEFUL
scryfallIllustrationId,,,text,NOT USEFUL
scryfallOracleId,,,text,NOT USEFUL
setCode,Set Code,The set printing code that the card is from.,text,
side,,The identifier of the card side. ,text,"Used on cards with multiple faces on the same card.
commonsense evidence:
if this value is empty, then it means this card doesn't have multiple faces on the same card."
subtypes,,A list of card subtypes found after em-dash.,text,
supertypes,super types,A list of card supertypes found before em-dash.,text,"commonsense evidence:
list of all types should be the union of subtypes and supertypes"
tcgplayerProductId,tcg player ProductId,,text,
text,,The rules text of the card.,text,
toughness,,The toughness of the card.,text,
type,,"The type of the card as visible, including any supertypes and subtypes.",text,"""Artifact"", ""Card"", ""Conspiracy"", ""Creature"", ""Dragon"", ""Dungeon"", ""Eaturecray"", ""Elemental"", ""Elite"", ""Emblem"", ""Enchantment"", ""Ever"", ""Goblin"", ""Hero"", ""Instant"", ""Jaguar"", ""Knights"", ""Land"", ""Phenomenon"", ""Plane"", ""Planeswalker"", ""Scariest"", ""Scheme"", ""See"", ""Sorcery"", ""Sticker"", ""Summon"", ""Token"", ""Tribal"", ""Vanguard"", ""Wolf"", ""You’ll"", ""instant"""
types,,"A list of all card types of the card, including Un‑sets and gameplay variants.",text,
uuid,,The universal unique identifier (v5) generated by MTGJSON. Each entry is unique.,text,NOT USEFUL
variations,,,text,
watermark,,The name of the watermark on the card.,text,

Data profile of cards.frameEffects (declared type TEXT): 56822 rows, 53864 NULL, 36 distinct values, minimum 'colorshifted', maximum 'tombstone'; most frequent values: 'legendary' (1102), 'extendedart' (383), 'nyxtouched' (193), 'sunmoondfc' (188), 'showcase' (154), 'devoid' (134), 'tombstone' (111), 'compasslanddfc' (90), 'legendary,etched' (68), 'legendary,extendedart' (64), 'showcase,legendary' (53), 'nyxtouched,legendary' (49)
```

**Decision:** correct

**Reason (optional):**

---

## 46

**Statement:** Stored code Standard means the normal codes with which most people are familiar in zip_code.type.

**About:** valueentry 'the normal codes with which most people are familiar' in database student_club

**Evidence:**

```text
Source passage cited: column: type
description: The kind of ZIP code
data format: text
value description: commonsense evidence: 
� Standard: the normal codes with which most people are familiar 
� PO Box: zip codes have post office boxes 
� Unique: zip codes that are assigned to individual organizations.

Description file of table zip_code (Zip_Code.csv):
original_column_name,column_name,column_description,data_format,value_description
zip_code,zip code,The ZIP code itself. A five-digit number identifying a US post office.,integer,
type,,The kind of ZIP code,text,"commonsense evidence: 
� Standard: the normal codes with which most people are familiar 
� PO Box: zip codes have post office boxes 
� Unique: zip codes that are assigned to individual organizations."
city,,The city to which the ZIP pertains,text,
county,,The county to which the ZIP pertains,text,
state,,The name of the state to which the ZIP pertains,text,
short_state,short state,The abbreviation of the state to which the ZIP pertains,text,

Data profile of zip_code.type (declared type TEXT): 41877 rows, 0 NULL, 3 distinct values, minimum 'PO Box', maximum 'Unique'; most frequent values: 'Standard' (29973), 'PO Box' (9438), 'Unique' (2466)
```

**Decision:** correct

**Reason (optional):**

---

## 47

**Statement:** the view count of the post

**About:** column ViewCount of table posts in database codebase_community

**Evidence:**

```text
Source passage cited: column: ViewCount
expanded name: View Count
description: the view count of the post
data format: integer
value description: commonsense evidence:
Higher view count means the post has higher popularity

Description file of table posts (posts.csv):
original_column_name,column_name,column_description,data_format,value_description
Id,,the post id,integer,
PostTypeId,Post Type Id,the id of the post type,integer,
AcceptedAnswerId,Accepted Answer Id,the accepted answer id of the post ,integer,
CreaionDate,Creation Date,the creation date of the post,datetime,
Score,,the score of the post,integer,
ViewCount,View Count,the view count of the post,integer,"commonsense evidence:
Higher view count means the post has higher popularity"
Body,,the body of the post,text,
OwnerUserId,Owner User Id,the id of the owner user,integer,
LasActivityDate,Last Activity Date,the last activity date,datetime,
Title,,the title of the post,text,
Tags,,the tag of the post,text,
AnswerCount,Answer Count,the total number of answers of the post,integer,
CommentCount,Comment Count,the total number of comments of the post,integer,
FavoriteCount,Favorite Count,the total number of favorites of the post,integer,"commonsense evidence:
more favorite count refers to more valuable posts. "
LastEditorUserId,Last Editor User Id,the id of the last editor,integer,
LastEditDate,Last Edit Date,the last edit date,datetime,
CommunityOwnedDate,Community Owned Date,the community owned date,datetime,
ParentId,ParentId,the id of the parent post,integer,"commonsense evidence:
If the parent id is null, the post is the root post. Otherwise, the post is the child post of other post. "
ClosedDate,Closed Date,the closed date of the post,data_format,"commonsense evidence:
if ClosedDate is null or empty, it means this post is not well-finished
if CloseDate is not null or empty, it means this post has well-finished."
OwnerDisplayName,Owner Display Name,the display name of the post owner,text,
LastEditorDisplayName,Last Editor Display Name,the display name of the last editor,text,

Data profile of posts.ViewCount (declared type INTEGER): 91966 rows, 49054 NULL, 3714 distinct values, minimum '1', maximum '175495'; most frequent values: '31' (299), '38' (297), '27' (281), '37' (280), '24' (276), '36' (273), '30' (271), '33' (269), '25' (267), '32' (262), '29' (262), '28' (261)
```

**Decision:** correct

**Reason (optional):**

---

## 48

**Statement:** This table contains a sample of 1,000 debit card transactions, each identified by a unique TransactionID. It records the date and time of each transaction, along with identifiers for the customer, card, gas station, and product, as well as the amount and total price. The data appears to cover a few days in August 2012 and includes a variety of customers, cards, stations, and products.

**About:** table 'transactions_1k' in database debit_card_specializing

**Evidence:**

```text
Source passage cited: CREATE TABLE "transactions_1k"
(
    TransactionID INTEGER
        primary key autoincrement,
    Date          DATE,
    Time          TEXT,
    CustomerID    INTEGER,
    CardID        INTEGER,
    GasStationID  INTEGER,
    ProductID     INTEGER,
    Amount        INTEGER,
    Price         REAL
)

Description file of table transactions_1k (transactions_1k.csv):
original_column_name,column_name,column_description,data_format,value_description
TransactionID,Transaction ID,Transaction ID,integer,
Date,,Date,date,
Time,,Time,text,
CustomerID,Customer ID,Customer ID,integer,
CardID,Card ID,Card ID,integer,
GasStationID,Gas Station ID,Gas Station ID,integer,
ProductID,Product ID,Product ID,integer,
Amount,,Amount,integer,
Price,,Price,real,"commonsense evidence:

total price = Amount x Price"

Declared schema of table transactions_1k:
CREATE TABLE "transactions_1k"
(
    TransactionID INTEGER
        primary key autoincrement,
    Date          DATE,
    Time          TEXT,
    CustomerID    INTEGER,
    CardID        INTEGER,
    GasStationID  INTEGER,
    ProductID     INTEGER,
    Amount        INTEGER,
    Price         REAL
)
5 sample rows of table transactions_1k (TransactionID, Date, Time, CustomerID, CardID, GasStationID, ProductID, Amount, Price):
('1', '2012-08-24', '09:41:00', '31543', '486621', '3704', '2', '28', '672.64')
('2', '2012-08-24', '10:03:00', '46707', '550134', '3704', '2', '18', '430.72')
('3', '2012-08-24', '10:03:00', '46707', '550134', '3704', '23', '1', '121.99')
('4', '2012-08-24', '13:53:00', '7654', '684220', '656', '5', '5', '120.74')
('5', '2012-08-24', '08:49:00', '17373', '536109', '741', '2', '28', '645.05')
```

**Decision:** partly

**Reason (optional):** seems right but some details like sample of 1000 and only in 2012 cant get verified by evidence. price seems to be the total price against the description in the evidence.

---

## 49

**Statement:** Stored code cl means chlorine in atom.element.

**About:** valueentry 'chlorine' in database toxicology

**Evidence:**

```text
Source passage cited: column: element
description: the element of the toxicology
data format: text
value description: • cl: chlorine
• c: carbon
• h: hydrogen
• o: oxygen
• s: sulfur
• n: nitrogen
• p: phosphorus
• na: sodium
• br: bromine
• f: fluorine
• i: iodine
• sn: Tin
• pb: lead
• te: tellurium
• ca: Calcium

Description file of table atom (atom.csv):
original_column_name,column_name,column_description,data_format,value_description
atom_id,atom id,the unique id of atoms,text,
molecule_id,molecule id,identifying the molecule to which the atom belongs,text,"commonsense evidence:
TRXXX_i represents ith atom of molecule TRXXX"
element,,the element of the toxicology ,text,"• cl: chlorine
• c: carbon
• h: hydrogen
• o: oxygen
• s: sulfur
• n: nitrogen
• p: phosphorus
• na: sodium
• br: bromine
• f: fluorine
• i: iodine
• sn: Tin
• pb: lead
• te: tellurium
• ca: Calcium"

Data profile of atom.element (declared type TEXT): 9111 rows, 0 NULL, 18 distinct values, minimum 'br', maximum 'zn'; most frequent values: 'h' (4034), 'c' (3433), 'o' (737), 'n' (373), 'cl' (317), 's' (94), 'br' (46), 'na' (32), 'p' (23), 'f' (10), 'i' (3), 'sn' (2)
```

**Decision:** correct

**Reason (optional):**

---

## 50

**Statement:** The percentage of students aged 5-17 eligible for free or reduced-price meals, calculated as FRPM Count divided by Enrollment.

**About:** column Percent (%) Eligible FRPM (Ages 5-17) of table frpm in database california_schools

**Evidence:**

```text
Source passage cited: CREATE TABLE frpm
(
    CDSCode                                       TEXT not null
        primary key,
    `Academic Year`                               TEXT  null,
    `County Code`                                 TEXT  null,
    `District Code`                               INTEGER         null,
    `School Code`                                 TEXT  null,
    `County Name`                                 TEXT null,
    `District Name`                               TEXT null,
    `School Name`                                 TEXT null,
    `District Type`                               TEXT null,
    `School Type`                                 TEXT null,
    `Educational Option Type`                     TEXT null,
    `NSLP Provision Status`                       TEXT null,
    `Charter School (Y/N)`                        INTEGER    null,
    `Charter School Number`                       TEXT  null,
    `Charter Funding Type`                        TEXT null,
    IRC                                           INTEGER    null,
    `Low Grade`                                   TEXT  null,
    `High Grade`                                  TEXT null,
    `Enrollment (K-12)`                           REAL      null,
    `Free Meal Count (K-12)`                      REAL       null,
    `Percent (%) Eligible Free (K-12)`            REAL       null,
    `FRPM Count (K-12)`                           REAL       null,
    `Percent (%) Eligible FRPM (K-12)`            REAL       null,
    `Enrollment (Ages 5-17)`                      REAL       null,
    `Free Meal Count (Ages 5-17)`                 REAL       null,
    `Percent (%) Eligible Free (Ages 5-17)`       REAL       null,
    `FRPM Count (Ages 5-17)`                      REAL       null,
    `Percent (%) Eligible FRPM (Ages 5-17)`       REAL       null,
    `2013-14 CALPADS Fall 1 Certification Status` INTEGER    null,
    foreign key (CDSCode) references schools (CDSCode)
)

Description file of table frpm (frpm.csv):
original_column_name,column_name,column_description,data_format,value_description
CDSCode,,CDSCode,integer,
Academic Year,,Academic Year,integer ,
County Code,,County Code,integer,
District Code,,District Code,integer,
School Code ,,School Code,integer,
County Name,,County Code ,text,
District Name ,,District Name ,text,
School Name,,School Name ,text,
District Type,,District Type,text,
School Type ,,School Type ,text,
Educational Option Type,,Educational Option Type,text,
NSLP Provision Status,,NSLP Provision Status,text,
Charter School (Y/N),,Charter School (Y/N),integer,"0: N;
1: Y"
Charter School Number,,Charter School Number,text,
Charter Funding Type,,Charter Funding Type,text,
IRC,,,integer,Not useful
Low Grade,,Low Grade,text,
High Grade,,High Grade,text,
Enrollment (K-12),,Enrollment (K-12),real,"commonsense evidence:

K-12: 1st grade - 12nd grade "
Free Meal Count (K-12),,Free Meal Count (K-12),real,"commonsense evidence:

eligible free rate = Free Meal Count / Enrollment"
Percent (%) Eligible Free (K-12),,,real,
FRPM Count (K-12),,Free or Reduced Price Meal Count (K-12),real,"commonsense evidence:

eligible FRPM rate = FRPM / Enrollment"
Percent (%) Eligible FRPM (K-12),,,real,
Enrollment (Ages 5-17),,Enrollment (Ages 5-17),real,
Free Meal Count (Ages 5-17),,Free Meal Count (Ages 5-17),real,"commonsense evidence:

eligible free rate = Free Meal Count / Enrollment"
 Percent (%) Eligible Free (Ages 5-17),,,real,
FRPM Count (Ages 5-17),,,real,
Percent (%) Eligible FRPM (Ages 5-17),,,real,
2013-14 CALPADS Fall 1 Certification Status,,2013-14 CALPADS Fall 1 Certification Status,integer,

Data profile of frpm.Percent (%) Eligible FRPM (Ages 5-17) (declared type REAL): 9986 rows, 72 NULL, 8557 distinct values, minimum '0.00220507166482911', maximum '1.0'; most frequent values: '1.0' (175), '0.5' (40), '0.666666666666667' (32), '0.75' (31), '0.857142857142857' (25), '0.8' (21), '0.333333333333333' (21), '0.833333333333333' (16), '0.888888888888889' (14), '0.777777777777778' (13), '0.714285714285714' (13), '0.923076923076923' (12)
```

**Decision:** correct

**Reason (optional):**

---

## 51

**Statement:** Stored code SIPO means household payment in order.k_symbol.

**About:** valueentry 'household payment' in database financial

**Evidence:**

```text
Source passage cited: column: k_symbol
expanded name: characterization of the payment
description: purpose of the payment
data format: text
value description: "POJISTNE" stands for insurance payment
"SIPO" stands for household payment
"LEASING" stands for leasing
"UVER" stands for loan payment

Description file of table order (order.csv):
original_column_name,column_name,column_description,data_format,value_description
order_id,,identifying the unique order,integer,
account_id,,id number of account,integer,
bank_to,bank of the recipient,bank of the recipient,text,
account_to,account of the recipient,account of the recipient,integer,each bank has unique two-letter code
amount,debited amount,debited amount,real,
k_symbol,characterization of the payment,purpose of the payment,text,"""POJISTNE"" stands for insurance payment
""SIPO"" stands for household payment
""LEASING"" stands for leasing
""UVER"" stands for loan payment"

Data profile of order.k_symbol (declared type TEXT): 6471 rows, 0 NULL, 5 distinct values, minimum '', maximum 'UVER'; most frequent values: 'SIPO' (3502), '' (1379), 'UVER' (717), 'POJISTNE' (532), 'LEASING' (341)
```

**Decision:** correct

**Reason (optional):**

---

## 52

**Statement:** The set code for the set as it appears on Magic: The Gathering Online

**About:** column mtgoCode of table sets in database card_games

**Evidence:**

```text
Source passage cited: column: mtgoCode
expanded name: magic the gathering online code
description: The set code for the set as it appears on Magic: The Gathering Online
data format: text
value description: commonsense evidence:
if the value is null or empty, then it doesn't appear on Magic: The Gathering Online

Description file of table sets (sets.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,unique id identifying this set,integer,
baseSetSize,base Set Size,The number of cards in the set.,integer,
block,,The block name the set was in.,text,
booster,,A breakdown of possibilities and weights of cards in a booster pack.,text,
code,,The set code for the set.,text,
isFoilOnly,is Foil Only,If the set is only available in foil.,integer,
isForeignOnly,is Foreign Only,If the set is available only outside the United States of America.,integer,
isNonFoilOnly,is Non Foil Only,If the set is only available in non-foil.,integer,
isOnlineOnly,is Online Only,If the set is only available in online game variations.,integer,
isPartialPreview,is Partial Preview,If the set is still in preview (spoiled). Preview sets do not have complete data.,integer,
keyruneCode,keyrune Code,The matching Keyrune code for set image icons.,text,
mcmId,magic card market id,The Magic Card Marketset identifier.,integer,
mcmIdExtras,magic card market ID Extras,The split Magic Card Market set identifier if a set is printed in two sets. This identifier represents the second set's identifier.,integer,
mcmName,magic card market name ,,text,
mtgoCode,magic the gathering online code,The set code for the set as it appears on Magic: The Gathering Online,text,"commonsense evidence:
if the value is null or empty, then it doesn't appear on Magic: The Gathering Online"
name,,The name of the set.,text,
parentCode,parent Code,"The parent set code for set variations like promotions, guild kits, etc.",text,
releaseDate,release Date,The release date in ISO 8601 format for the set.,date,
tcgplayerGroupId,tcg player Group Id,The group identifier of the set on TCGplayer,integer,
totalSetSize,total Set Size,"The total number of cards in the set, including promotional and related supplemental products but excluding Alchemy modifications - however those cards are included in the set itself.",integer,
type,,The expansion type of the set.,text,"""alchemy"", ""archenemy"", ""arsenal"", ""box"", ""commander"", ""core"", ""draft_innovation"", ""duel_deck"", ""expansion"", ""from_the_vault"", ""funny"", ""masterpiece"", ""masters"", ""memorabilia"", ""planechase"", ""premium_deck"", ""promo"", ""spellbook"", ""starter"", ""token"", ""treasure_chest"", ""vanguard"""

Data profile of sets.mtgoCode (declared type TEXT): 551 rows, 391 NULL, 160 distinct values, minimum '10E', maximum 'ZNR'; most frequent values: 'ZNR' (1), 'ZEN' (1), 'XLN' (1), 'WWK' (1), 'WL' (1), 'WAR' (1), 'W17' (1), 'W16' (1), 'VMA' (1), 'VI' (1), 'V17' (1), 'V16' (1)
```

**Decision:** correct

**Reason (optional):**

---

## 53

**Statement:** A single row represents one gas station, identified by its unique GasStationID.

**About:** table 'gasstations' in database debit_card_specializing

**Evidence:**

```text
Source passage cited: CREATE TABLE gasstations
(
    GasStationID INTEGER    UNIQUE   not null
        primary key,
    ChainID      INTEGER          null,
    Country      TEXT null,
    Segment      TEXT null
)

Description file of table gasstations (gasstations.csv):
original_column_name,column_name,column_description,data_format,value_description
GasStationID,Gas Station ID,Gas Station ID,integer,
ChainID,Chain ID,Chain ID,integer,
Country,,,text,
Segment,chain segment,chain segment,text,

Declared schema of table gasstations:
CREATE TABLE gasstations
(
    GasStationID INTEGER    UNIQUE   not null
        primary key,
    ChainID      INTEGER          null,
    Country      TEXT null,
    Segment      TEXT null
)
5 sample rows of table gasstations (GasStationID, ChainID, Country, Segment):
('44', '13', 'CZE', 'Value for money')
('45', '6', 'CZE', 'Premium')
('46', '23', 'CZE', 'Other')
('47', '33', 'CZE', 'Premium')
('48', '4', 'CZE', 'Premium')
```

**Decision:** correct

**Reason (optional):**

---

## 54

**Statement:** Unit: pounds

**About:** column weight of table Player in database european_football_2

**Evidence:**

```text
Source passage cited: CREATE TABLE `Player` (
	`id`	INTEGER PRIMARY KEY AUTOINCREMENT,
	`player_api_id`	INTEGER UNIQUE,
	`player_name`	TEXT,
	`player_fifa_api_id`	INTEGER UNIQUE,
	`birthday`	TEXT,
	`height`	INTEGER,
	`weight`	INTEGER
)

Description file of table Player (Player.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,the unique id for players,integer,
player_api_id,player api id,the id of the player api,integer,
player_name,player name,player name,text,
player_fifa_api_id,player federation international football association api id,the id of the player fifa api,integer,
birthday,,the player's birthday,text,"e.g. 1992-02-29 00:00:00 
commonsense reasoning: 
Player A is older than player B means that A's birthday is earlier than B's"
height,,the player's height,integer,
weight,,the player's weight,integer,

Data profile of Player.weight (declared type INTEGER): 11060 rows, 0 NULL, 50 distinct values, minimum '117', maximum '243'; most frequent values: '165' (811), '176' (697), '154' (660), '172' (656), '168' (600), '159' (595), '163' (577), '161' (565), '170' (551), '174' (488), '181' (441), '183' (404)
```

**Decision:** correct

**Reason (optional):** based on samples, should be right

---

## 55

**Statement:** The races table contains information about individual Formula 1 race events, including the season year, round number, circuit, race name, date, time, and a URL. It links to the seasons and circuits tables via foreign keys.

**About:** table 'races' in database formula_1

**Evidence:**

```text
Source passage cited: CREATE TABLE races
(
    raceId    INTEGER
        primary key autoincrement,
    year      INTEGER default 0            not null,
    round     INTEGER default 0            not null,
    circuitId INTEGER default 0            not null,
    name      TEXT    default ''           not null,
    date      DATE    default '0000-00-00' not null,
    time      TEXT,
    url       TEXT unique,
    foreign key (year) references seasons(year),
    foreign key (circuitId) references circuits(circuitId)
)

Description file of table races (races.csv):
original_column_name,column_name,column_description,data_format,value_description
raceId ,race ID ,the unique identification number identifying the race ,integer ,
year ,,year ,integer ,
round ,,round ,integer ,
circuitId ,Circuit Id ,circuit Id ,integer ,
name ,,name of the race ,text,
date ,,duration time ,date,
time ,,time of the location ,text,
url ,,introduction of races ,text,

Declared schema of table races:
CREATE TABLE races
(
    raceId    INTEGER
        primary key autoincrement,
    year      INTEGER default 0            not null,
    round     INTEGER default 0            not null,
    circuitId INTEGER default 0            not null,
    name      TEXT    default ''           not null,
    date      DATE    default '0000-00-00' not null,
    time      TEXT,
    url       TEXT unique,
    foreign key (year) references seasons(year),
    foreign key (circuitId) references circuits(circuitId)
)
5 sample rows of table races (raceId, year, round, circuitId, name, date, time, url):
('2', '2009', '2', '2', 'Malaysian Grand Prix', '2009-04-05', '09:00:00', 'http://en.wikipedia.org/wiki/2009_Malays')
('3', '2009', '3', '17', 'Chinese Grand Prix', '2009-04-19', '07:00:00', 'http://en.wikipedia.org/wiki/2009_Chines')
('4', '2009', '4', '3', 'Bahrain Grand Prix', '2009-04-26', '12:00:00', 'http://en.wikipedia.org/wiki/2009_Bahrai')
('5', '2009', '5', '4', 'Spanish Grand Prix', '2009-05-10', '12:00:00', 'http://en.wikipedia.org/wiki/2009_Spanis')
('6', '2009', '6', '6', 'Monaco Grand Prix', '2009-05-24', '12:00:00', 'http://en.wikipedia.org/wiki/2009_Monaco')
```

**Decision:** correct

**Reason (optional):**

---

## 56

**Statement:** The speed achieved during the fastest lap, expressed in kilometers per hour.

**About:** column fastestLapSpeed of table results in database formula_1

**Evidence:**

```text
Source passage cited: column: fastestLapSpeed
expanded name: fastest Lap Speed
description: fastest Lap Speed
data format: text
value description: (km / h)

Description file of table results (results.csv):
original_column_name,column_name,column_description,data_format,value_description
resultId,Result ID ,the unique identification number identifying race result ,integer,
raceId,race ID ,the identification number identifying the race ,integer ,
driverId ,driver ID,the identification number identifying the driver ,integer ,
constructorId ,constructor Id ,the identification number identifying which constructors ,integer ,
number ,,number  ,integer ,
grid ,,the number identifying the area where cars are set into a grid formation in order to start the race. ,integer ,
position ,,The finishing position or track of circuits ,integer ,
positionText ,position text ,,text,not quite useful 
positionOrder ,position order ,the finishing order of positions ,integer ,
points ,,points ,real,
laps ,,lap number ,integer ,
time  ,,finish time ,text,"commonsense evidence: 
1. if the value exists, it means the driver finished the race. 
2. Only the time of the champion shows in the format of ""minutes: seconds.millionsecond"", the time of the other drivers shows as ""seconds.millionsecond"" , which means their actual time is the time of the champion adding the value in this cell."
milliseconds ,,the actual finishing time of drivers in milliseconds  ,integer ,the actual finishing time of drivers  
fastestLap ,fastest lap ,fastest lap number ,integer ,
rank ,,starting rank positioned by fastest lap speed,integer ,
fastestLapTime ,fastest Lap Time,fastest Lap Time,text,"faster (smaller in the value) ""fastestLapTime"" leads to higher rank (smaller is higher rank) "
fastestLapSpeed ,fastest Lap Speed ,fastest Lap Speed ,text, (km / h) 
statusId ,status Id ,status ID ,integer,its category description appear in the table status

Data profile of results.fastestLapSpeed (declared type TEXT): 23179 rows, 18185 NULL, 4794 distinct values, minimum '100.615', maximum '91.610'; most frequent values: '222.592' (3), '201.478' (3), '201.330' (3), '200.091' (3), '196.785' (3), '195.933' (3), '189.423' (3), '250.162' (2), '236.526' (2), '234.036' (2), '229.145' (2), '228.095' (2)
```

**Decision:** correct

**Reason (optional):** based on desciption and sample - weird that sample says max is lower than min

---

## 57

**Statement:** X-coordinate on the pitch for the eighth away player in the starting lineup.

**About:** column away_player_X8 of table Match in database european_football_2

**Evidence:**

```text
Source passage cited: CREATE TABLE "Match"
(
    id               INTEGER
        primary key autoincrement,
    country_id       INTEGER
        references Country,
    league_id        INTEGER
        references League,
    season           TEXT,
    stage            INTEGER,
    date             TEXT,
    match_api_id     INTEGER
        unique,
    home_team_api_id INTEGER
        references Team (team_api_id),
    away_team_api_id INTEGER
        references Team (team_api_id),
    home_team_goal   INTEGER,
    away_team_goal   INTEGER,
    home_player_X1   INTEGER,
    home_player_X2   INTEGER,
    home_player_X3   INTEGER,
    home_player_X4   INTEGER,
    home_player_X5   INTEGER,
    home_player_X6   INTEGER,
    home_player_X7   INTEGER,
    home_player_X8   INTEGER,
    home_player_X9   INTEGER,
    home_player_X10  INTEGER,
    home_player_X11  INTEGER,
    away_player_X1   INTEGER,
    away_player_X2   INTEGER,
    away_player_X3   INTEGER,
    away_player_X4   INTEGER,
    away_player_X5   INTEGER,
    away_player_X6   INTEGER,
    away_player_X7   INTEGER,
    away_player_X8   INTEGER,
    away_player_X9   INTEGER,
    away_player_X10  INTEGER,
    away_player_X11  INTEGER,
    home_player_Y1   INTEGER,
    home_player_Y2   INTEGER,
    home_player_Y3   INTEGER,
    home_player_Y4   INTEGER,
    home_player_Y5   INTEGER,
    home_player_Y6   INTEGER,
    home_player_Y7   INTEGER,
    home_player_Y8   INTEGER,
    home_player_Y9   INTEGER,
    home_player_Y10  INTEGER,
    home_player_Y11  INTEGER,
    away_player_Y1   INTEGER,
    away_player_Y2   INTEGER,
    away_player_Y3   INTEGER,
    away_player_Y4   INTEGER,
    away_player_Y5   INTEGER,
    away_player_Y6   INTEGER,
    away_player_Y7   INTEGER,
    away_player_Y8   INTEGER,
    away_player_Y9   INTEGER,
    away_player_Y10  INTEGER,
    away_player_Y11  INTEGER,
    home_player_1    INTEGER
        references Player (player_api_id),
    home_player_2    INTEGER
        references Player (player_api_id),
    home_player_3    INTEGER
        references Player (player_api_id),
    home_player_4    INTEGER
        references Player (player_api_id),
    home_player_5    INTEGER
        references Player (player_api_id),
    home_player_6    INTEGER
        references Player (player_api_id),
    home_player_7    INTEGER
        references Player (player_api_id),
    home_player_8    INTEGER
        references Player (player_api_id),
    home_player_9    INTEGER
        references Player (player_api_id),
    home_player_10   INTEGER
        references Player (player_api_id),
    home_player_11   INTEGER
        references Player (player_api_id),
    away_player_1    INTEGER
        references Player (player_api_id),
    away_player_2    INTEGER
        references Player (player_api_id),
    away_player_3    INTEGER
        references Player (player_api_id),
    away_player_4    INTEGER
        references Player (player_api_id),
    away_player_5    INTEGER
        references Player (player_api_id),
    away_player_6    INTEGER
        references Player (player_api_id),
    away_player_7    INTEGER
        references Player (player_api_id),
    away_player_8    INTEGER
        references Player (player_api_id),
    away_player_9    INTEGER
        references Player (player_api_id),
    away_player_10   INTEGER
        references Player (player_api_id),
    away_player_11   INTEGER
        references Player (player_api_id),
    goal             TEXT,
    shoton           TEXT,
    shotoff          TEXT,
    foulcommit       TEXT,
    card             TEXT,
    "cross"          TEXT,
    corner           TEXT,
    possession       TEXT,
    B365H            REAL,
    B365D            REAL,
    B365A            REAL,
    BWH              REAL,
    BWD              REAL,
    BWA              REAL,
    IWH              REAL,
    IWD              REAL,
    IWA              REAL,
    LBH              REAL,
    LBD              REAL,
    LBA              REAL,
    PSH              REAL,
    PSD              REAL,
    PSA              REAL,
    WHH              REAL,
    WHD              REAL,
    WHA              REAL,
    SJH              REAL,
    SJD              REAL,
    SJA              REAL,
    VCH              REAL,
    VCD              REAL,
    VCA              REAL,
    GBH              REAL,
    GBD              REAL,
    GBA              REAL,
    BSH              REAL,
    BSD              REAL,
    BSA              REAL
)

Description file of table Match (Match.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,the unique id for matches,integer,
country_id,country id,country id,integer,
league_id,league id,league id,integer,
season,,the season of the match,text,
stage,,the stage of the match,integer,
date,,the date of the match,text,e.g. 2008-08-17 00:00:00
match_api_id,match api id,the id of the match api,integer,
home_team_api_id,home team api id,the id of the home team api,integer,
away_team_api_id,away team api id,the id of the away team api,integer,
home_team_goal,home team goal,the goal of the home team,integer,
away_team_goal,away team goal,the goal of the away team,integer,
home_player_X1,,,,
home_player_X2,,,,
home_player_X3,,,,
home_player_X4,,,,
home_player_X5,,,,
home_player_X6,,,,
home_player_X7,,,,
home_player_X8,,,,
home_player_X9,,,,
home_player_X10,,,,
home_player_X11,,,,
away_player_X1,,,,
away_player_X2,,,,
away_player_X3,,,,
away_player_X4,,,,
away_player_X5,,,,
away_player_X6,,,,
away_player_X7,,,,
away_player_X8,,,,
away_player_X9,,,,
away_player_X10,,,,
away_player_X11,,,,
home_player_Y1,,,,
home_player_Y2,,,,
home_player_Y3,,,,
home_player_Y4,,,,
home_player_Y5,,,,
home_player_Y6,,,,
home_player_Y7,,,,
home_player_Y8,,,,
home_player_Y9,,,,
home_player_Y10,,,,
home_player_Y11,,,,
away_player_Y1,,,,
away_player_Y2,,,,
away_player_Y3,,,,
away_player_Y4,,,,
away_player_Y5,,,,
away_player_Y6,,,,
away_player_Y7,,,,
away_player_Y8,,,,
away_player_Y9,,,,
away_player_Y10,,,,
away_player_Y11,,,,
home_player_1,,,,
home_player_2,,,,
home_player_3,,,,
home_player_4,,,,
home_player_5,,,,
home_player_6,,,,
home_player_7,,,,
home_player_8,,,,
home_player_9,,,,
home_player_10,,,,
home_player_11,,,,
away_player_1,,,,
away_player_2,,,,
away_player_3,,,,
away_player_4,,,,
away_player_5,,,,
away_player_6,,,,
away_player_7,,,,
away_player_8,,,,
away_player_9,,,,
away_player_10,,,,
away_player_11,,,,
goal,,the goal of the match,text,
shoton,shot on,the shot on goal of the match,text,"commonsense reasoning: 
A shot on goal is a shot that enters the goal or would have entered the goal if it had not been blocked by the goalkeeper or another defensive player.
"
shotoff,shot off,"the shot off goal of the match, which is the opposite of shot on",text,
foulcommit,foul commit,the fouls occurred in the match,text,
card,,the cards given in the match,text,
cross,,Balls sent into the opposition team's area from a wide position in the match,text,
corner,,Ball goes out of play for a corner kick in the match,text,
possession,,The duration from a player taking over the ball in the match,text,
B365H,,,,
B365D,,,,
B365A,,,,
BWH,,,,
BWD,,,,
BWA,,,,
IWH,,,,
IWD,,,,
IWA,,,,
LBH,,,,
LBD,,,,
LBA,,,,
PSH,,,,
PSD,,,,
PSA,,,,
WHH,,,,
WHD,,,,
WHA,,,,
SJH,,,,
SJD,,,,
SJA,,,,
VCH,,,,
VCD,,,,
VCA,,,,
GBH,,,,
GBD,,,,
GBA,,,,
BSH,,,,
BSD,,,,
BSA,,,,

Data profile of Match.away_player_X8 (declared type INTEGER): 25979 rows, 1832 NULL, 9 distinct values, minimum '1', maximum '9'; most frequent values: '6' (7621), '3' (6268), '7' (6007), '5' (1894), '4' (905), '8' (858), '2' (574), '9' (17), '1' (3)
```

**Decision:** unverifiably

**Reason (optional):** X and Y coordinates? not verifiable

---

## 58

**Statement:** A status value associated with the result.

**About:** column status of table constructorResults in database formula_1

**Evidence:**

```text
Source passage cited: CREATE TABLE constructorResults
(
    constructorResultsId INTEGER
        primary key autoincrement,
    raceId               INTEGER default 0 not null,
    constructorId        INTEGER default 0 not null,
    points               REAL,
    status               TEXT,
    foreign key (raceId) references races(raceId),
    foreign key (constructorId) references constructors(constructorId)

)

Description file of table constructorResults (constructorResults.csv):
original_column_name,column_name,column_description,data_format,value_description
constructorResultsId,constructor Results Id,constructor Results Id,integer,
raceId,race Id,race id,integer,
constructorId,constructor Id,constructor id,integer,
points,,points,real,
status,,status,text,

Data profile of constructorResults.status (declared type TEXT): 11082 rows, 11065 NULL, 1 distinct values, minimum 'D', maximum 'D'; most frequent values: 'D' (17)
```

**Decision:** correct

**Reason (optional):**

---

## 59

**Statement:** X-coordinate on the pitch for the ninth away player in the starting lineup.

**About:** column away_player_X9 of table Match in database european_football_2

**Evidence:**

```text
Source passage cited: CREATE TABLE "Match"
(
    id               INTEGER
        primary key autoincrement,
    country_id       INTEGER
        references Country,
    league_id        INTEGER
        references League,
    season           TEXT,
    stage            INTEGER,
    date             TEXT,
    match_api_id     INTEGER
        unique,
    home_team_api_id INTEGER
        references Team (team_api_id),
    away_team_api_id INTEGER
        references Team (team_api_id),
    home_team_goal   INTEGER,
    away_team_goal   INTEGER,
    home_player_X1   INTEGER,
    home_player_X2   INTEGER,
    home_player_X3   INTEGER,
    home_player_X4   INTEGER,
    home_player_X5   INTEGER,
    home_player_X6   INTEGER,
    home_player_X7   INTEGER,
    home_player_X8   INTEGER,
    home_player_X9   INTEGER,
    home_player_X10  INTEGER,
    home_player_X11  INTEGER,
    away_player_X1   INTEGER,
    away_player_X2   INTEGER,
    away_player_X3   INTEGER,
    away_player_X4   INTEGER,
    away_player_X5   INTEGER,
    away_player_X6   INTEGER,
    away_player_X7   INTEGER,
    away_player_X8   INTEGER,
    away_player_X9   INTEGER,
    away_player_X10  INTEGER,
    away_player_X11  INTEGER,
    home_player_Y1   INTEGER,
    home_player_Y2   INTEGER,
    home_player_Y3   INTEGER,
    home_player_Y4   INTEGER,
    home_player_Y5   INTEGER,
    home_player_Y6   INTEGER,
    home_player_Y7   INTEGER,
    home_player_Y8   INTEGER,
    home_player_Y9   INTEGER,
    home_player_Y10  INTEGER,
    home_player_Y11  INTEGER,
    away_player_Y1   INTEGER,
    away_player_Y2   INTEGER,
    away_player_Y3   INTEGER,
    away_player_Y4   INTEGER,
    away_player_Y5   INTEGER,
    away_player_Y6   INTEGER,
    away_player_Y7   INTEGER,
    away_player_Y8   INTEGER,
    away_player_Y9   INTEGER,
    away_player_Y10  INTEGER,
    away_player_Y11  INTEGER,
    home_player_1    INTEGER
        references Player (player_api_id),
    home_player_2    INTEGER
        references Player (player_api_id),
    home_player_3    INTEGER
        references Player (player_api_id),
    home_player_4    INTEGER
        references Player (player_api_id),
    home_player_5    INTEGER
        references Player (player_api_id),
    home_player_6    INTEGER
        references Player (player_api_id),
    home_player_7    INTEGER
        references Player (player_api_id),
    home_player_8    INTEGER
        references Player (player_api_id),
    home_player_9    INTEGER
        references Player (player_api_id),
    home_player_10   INTEGER
        references Player (player_api_id),
    home_player_11   INTEGER
        references Player (player_api_id),
    away_player_1    INTEGER
        references Player (player_api_id),
    away_player_2    INTEGER
        references Player (player_api_id),
    away_player_3    INTEGER
        references Player (player_api_id),
    away_player_4    INTEGER
        references Player (player_api_id),
    away_player_5    INTEGER
        references Player (player_api_id),
    away_player_6    INTEGER
        references Player (player_api_id),
    away_player_7    INTEGER
        references Player (player_api_id),
    away_player_8    INTEGER
        references Player (player_api_id),
    away_player_9    INTEGER
        references Player (player_api_id),
    away_player_10   INTEGER
        references Player (player_api_id),
    away_player_11   INTEGER
        references Player (player_api_id),
    goal             TEXT,
    shoton           TEXT,
    shotoff          TEXT,
    foulcommit       TEXT,
    card             TEXT,
    "cross"          TEXT,
    corner           TEXT,
    possession       TEXT,
    B365H            REAL,
    B365D            REAL,
    B365A            REAL,
    BWH              REAL,
    BWD              REAL,
    BWA              REAL,
    IWH              REAL,
    IWD              REAL,
    IWA              REAL,
    LBH              REAL,
    LBD              REAL,
    LBA              REAL,
    PSH              REAL,
    PSD              REAL,
    PSA              REAL,
    WHH              REAL,
    WHD              REAL,
    WHA              REAL,
    SJH              REAL,
    SJD              REAL,
    SJA              REAL,
    VCH              REAL,
    VCD              REAL,
    VCA              REAL,
    GBH              REAL,
    GBD              REAL,
    GBA              REAL,
    BSH              REAL,
    BSD              REAL,
    BSA              REAL
)

Description file of table Match (Match.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,the unique id for matches,integer,
country_id,country id,country id,integer,
league_id,league id,league id,integer,
season,,the season of the match,text,
stage,,the stage of the match,integer,
date,,the date of the match,text,e.g. 2008-08-17 00:00:00
match_api_id,match api id,the id of the match api,integer,
home_team_api_id,home team api id,the id of the home team api,integer,
away_team_api_id,away team api id,the id of the away team api,integer,
home_team_goal,home team goal,the goal of the home team,integer,
away_team_goal,away team goal,the goal of the away team,integer,
home_player_X1,,,,
home_player_X2,,,,
home_player_X3,,,,
home_player_X4,,,,
home_player_X5,,,,
home_player_X6,,,,
home_player_X7,,,,
home_player_X8,,,,
home_player_X9,,,,
home_player_X10,,,,
home_player_X11,,,,
away_player_X1,,,,
away_player_X2,,,,
away_player_X3,,,,
away_player_X4,,,,
away_player_X5,,,,
away_player_X6,,,,
away_player_X7,,,,
away_player_X8,,,,
away_player_X9,,,,
away_player_X10,,,,
away_player_X11,,,,
home_player_Y1,,,,
home_player_Y2,,,,
home_player_Y3,,,,
home_player_Y4,,,,
home_player_Y5,,,,
home_player_Y6,,,,
home_player_Y7,,,,
home_player_Y8,,,,
home_player_Y9,,,,
home_player_Y10,,,,
home_player_Y11,,,,
away_player_Y1,,,,
away_player_Y2,,,,
away_player_Y3,,,,
away_player_Y4,,,,
away_player_Y5,,,,
away_player_Y6,,,,
away_player_Y7,,,,
away_player_Y8,,,,
away_player_Y9,,,,
away_player_Y10,,,,
away_player_Y11,,,,
home_player_1,,,,
home_player_2,,,,
home_player_3,,,,
home_player_4,,,,
home_player_5,,,,
home_player_6,,,,
home_player_7,,,,
home_player_8,,,,
home_player_9,,,,
home_player_10,,,,
home_player_11,,,,
away_player_1,,,,
away_player_2,,,,
away_player_3,,,,
away_player_4,,,,
away_player_5,,,,
away_player_6,,,,
away_player_7,,,,
away_player_8,,,,
away_player_9,,,,
away_player_10,,,,
away_player_11,,,,
goal,,the goal of the match,text,
shoton,shot on,the shot on goal of the match,text,"commonsense reasoning: 
A shot on goal is a shot that enters the goal or would have entered the goal if it had not been blocked by the goalkeeper or another defensive player.
"
shotoff,shot off,"the shot off goal of the match, which is the opposite of shot on",text,
foulcommit,foul commit,the fouls occurred in the match,text,
card,,the cards given in the match,text,
cross,,Balls sent into the opposition team's area from a wide position in the match,text,
corner,,Ball goes out of play for a corner kick in the match,text,
possession,,The duration from a player taking over the ball in the match,text,
B365H,,,,
B365D,,,,
B365A,,,,
BWH,,,,
BWD,,,,
BWA,,,,
IWH,,,,
IWD,,,,
IWA,,,,
LBH,,,,
LBD,,,,
LBA,,,,
PSH,,,,
PSD,,,,
PSA,,,,
WHH,,,,
WHD,,,,
WHA,,,,
SJH,,,,
SJD,,,,
SJA,,,,
VCH,,,,
VCD,,,,
VCA,,,,
GBH,,,,
GBD,,,,
GBA,,,,
BSH,,,,
BSD,,,,
BSA,,,,

Data profile of Match.away_player_X9 (declared type INTEGER): 25979 rows, 1833 NULL, 9 distinct values, minimum '1', maximum '9'; most frequent values: '5' (7525), '8' (7350), '3' (4749), '7' (1823), '6' (929), '4' (879), '9' (847), '2' (39), '1' (5)
```

**Decision:** unverifiably

**Reason (optional):** X and Y coordinates? not verifiable

---

## 60

**Statement:** The cards table contains detailed information about individual card printings, including their names, mana costs, types, rules text, rarity, and availability. It also stores identifiers for various external systems such as Scryfall, MTGJSON, and online marketplaces, as well as flags for special card features like foils, promos, and full art.

**About:** table 'cards' in database card_games

**Evidence:**

```text
Source passage cited: CREATE TABLE "cards"
(
    id                      INTEGER           not null
        primary key autoincrement,
    artist                  TEXT,
    asciiName               TEXT,
    availability            TEXT,
    borderColor             TEXT,
    cardKingdomFoilId       TEXT,
    cardKingdomId           TEXT,
    colorIdentity           TEXT,
    colorIndicator          TEXT,
    colors                  TEXT,
    convertedManaCost       REAL,
    duelDeck                TEXT,
    edhrecRank              INTEGER,
    faceConvertedManaCost   REAL,
    faceName                TEXT,
    flavorName              TEXT,
    flavorText              TEXT,
    frameEffects            TEXT,
    frameVersion            TEXT,
    hand                    TEXT,
    hasAlternativeDeckLimit INTEGER default 0 not null,
    hasContentWarning       INTEGER default 0 not null,
    hasFoil                 INTEGER default 0 not null,
    hasNonFoil              INTEGER default 0 not null,
    isAlternative           INTEGER default 0 not null,
    isFullArt               INTEGER default 0 not null,
    isOnlineOnly            INTEGER default 0 not null,
    isOversized             INTEGER default 0 not null,
    isPromo                 INTEGER default 0 not null,
    isReprint               INTEGER default 0 not null,
    isReserved              INTEGER default 0 not null,
    isStarter               INTEGER default 0 not null,
    isStorySpotlight        INTEGER default 0 not null,
    isTextless              INTEGER default 0 not null,
    isTimeshifted           INTEGER default 0 not null,
    keywords                TEXT,
    layout                  TEXT,
    leadershipSkills        TEXT,
    life                    TEXT,
    loyalty                 TEXT,
    manaCost                TEXT,
    mcmId                   TEXT,
    mcmMetaId               TEXT,
    mtgArenaId              TEXT,
    mtgjsonV4Id             TEXT,
    mtgoFoilId              TEXT,
    mtgoId                  TEXT,
    multiverseId            TEXT,
    name                    TEXT,
    number                  TEXT,
    originalReleaseDate     TEXT,
    originalText            TEXT,
    originalType            TEXT,
    otherFaceIds            TEXT,
    power                   TEXT,
    printings               TEXT,
    promoTypes              TEXT,
    purchaseUrls            TEXT,
    rarity                  TEXT,
    scryfallId              TEXT,
    scryfallIllustrationId  TEXT,
    scryfallOracleId        TEXT,
    setCode                 TEXT,
    side                    TEXT,
    subtypes                TEXT,
    supertypes              TEXT,
    tcgplayerProductId      TEXT,
    text                    TEXT,
    toughness               TEXT,
    type                    TEXT,
    types                   TEXT,
    uuid                    TEXT              not null
        unique,
    variations              TEXT,
    watermark               TEXT
)

Description file of table cards (cards.csv):
original_column_name,column_name,column_description,data_format,value_description
id,unique id number identifying the cards,,integer,
artist,,The name of the artist that illustrated the card art.,text,
asciiName,ascii Name,The ASCII(opens new window) (Basic/128) code formatted card name with no special unicode characters.,text,
availability,,A list of the card's available printing types.,text,"""arena"", ""dreamcast"", ""mtgo"", ""paper"", ""shandalar"""
borderColor,border Color,The color of the card border.,text,"""black"", ""borderless"", ""gold"", ""silver"", ""white"""
cardKingdomFoilId,card Kingdom Foil Id,card Kingdom Foil Id,text,"commonsense evidence:
cardKingdomFoilId, when paired with cardKingdomId that is not Null, is incredibly powerful. "
cardKingdomId,card Kingdom Id,card Kingdom Id,text,A list of all the colors in the color indicator
colorIdentity,color Identity,"A list of all the colors found in manaCost, colorIndicator, and text",text,
colorIndicator,color Indicator,A list of all the colors in the color indicator (The symbol prefixed to a card's types).,text,
colors,,A list of all the colors in manaCost and colorIndicator. ,text,"Some cards may not have values, such as cards with ""Devoid"" in its text."
convertedManaCost,converted Mana Cost,The converted mana cost of the card. Use the manaValue property.,real,"if value is higher, it means that this card cost more converted mana "
duelDeck,duel Deck,The indicator for which duel deck the card is in.,text,
edhrecRank,rec Rank in edh,The card rank on EDHRec,integer,
faceConvertedManaCost,face Converted Mana Cost,The converted mana cost or mana value for the face for either half or part of the card. ,real,"if value is higher, it means that this card cost more converted mana for the face"
faceName,face Name,The name on the face of the card.,text,
flavorName,flavor Name,The promotional card name printed above the true card name on special cards that has no game function.,text,The promotional card name printed above the true card name on special cards that has no game function.
flavorText,flavor Text,The italicized text found below the rules text that has no game function.,text,The italicized text found below the rules text that has no game function.
frameEffects,frame Effects,The visual frame effects.,text,"""colorshifted"", ""companion"", ""compasslanddfc"", ""devoid"", ""draft"", ""etched"", ""extendedart"", ""fullart"", ""inverted"", ""legendary"", ""lesson"", ""miracle"", ""mooneldrazidfc"", ""nyxtouched"", ""originpwdfc"", ""showcase"", ""snow"", ""sunmoondfc"", ""textless"", ""tombstone"", ""waxingandwaningmoondfc"""
frameVersion,frame Version,The version of the card frame style.,text,"""1993"", ""1997"", ""2003"", ""2015"", ""future"""
hand,,The starting maximum hand size total modifier. ,text,"A + or - character precedes an integer. 
commonsense evidence:
positive maximum hand size: +1, +2, ....
negative maximum hand size: -1, ....
neural maximum hand size: 0...."
hasAlternativeDeckLimit,has Alternative Deck Limit,If the card allows a value other than 4 copies in a deck.,integer,0: disallow 1: allow
hasContentWarning,has Content Warning,If the card marked by Wizards of the Coast (opens new window) for having sensitive content. See this official article (opens new window) for more information.,integer,"0: doesn't have 1: has sensitve content or Wizards of the Coast
commonsense evidence:
Cards with this property may have missing or degraded properties and values. "
hasFoil,has Foil,If the card can be found in foil,integer,0: cannot be found 1: can be found
hasNonFoil,has Non Foil,If the card can be found in non-foil,integer,0: cannot be found 1: can be found
isAlternative,is Alternative,If the card is an alternate variation to an original printing,integer,0: is not 1: is
isFullArt,is Full Art,If the card has full artwork.,integer,"0: doesn't have, 1: has full artwork"
isOnlineOnly,is Online Only,If the card is only available in online game variations.,integer,0: is not 1: is
isOversized,is Oversized,If the card is oversized.,integer,0: is not 1: is
isPromo,is Promotion,If the card is a promotional printing.,integer,0: is not 1: is
isReprint,is Reprint,If the card has been reprinted.,integer,0: has not 1: has not been
isReserved,is Reserved,If the card is on the Magic: The Gathering Reserved List (opens new window),integer,"If the card is on the Magic, it will appear in The Gathering Reserved List"
isStarter,is Starter,If the card is found in a starter deck such as Planeswalker/Brawl decks.,integer,0: is not 1: is
isStorySpotlight,is Story Spotlight,If the card is a Story Spotlight card.,integer,0: is not 1: is
isTextless,is Text less,If the card does not have a text box.,integer,"commonsense evidence:
0: has a text box;
1: doesn't have a text box;"
isTimeshifted,is Time shifted,If the card is time shifted,integer,"commonsense evidence:
If the card is ""timeshifted"", a feature of certain sets where a card will have a different frameVersion."
keywords,,A list of keywords found on the card.,text,
layout,,"The type of card layout. For a token card, this will be ""token""",text,
leadershipSkills,leadership Skills,A list of formats the card is legal to be a commander in,text,
life,,The starting life total modifier. A plus or minus character precedes an integer.,text,
loyalty,,The starting loyalty value of the card.,text,"Used only on cards with ""Planeswalker"" in its types. empty means unkown"
manaCost,mana Cost ,The mana cost of the card wrapped in brackets for each value.,text,"commonsense evidence:
manaCost is unconverted mana cost"
mcmId,,,text,NOT USEFUL
mcmMetaId,,,text,NOT USEFUL
mtgArenaId,,,text,NOT USEFUL
mtgjsonV4Id,,,text,NOT USEFUL
mtgoFoilId,,,text,NOT USEFUL
mtgoId,,,text,NOT USEFUL
multiverseId,,,text,NOT USEFUL
name,,The name of the card.,text,"Cards with multiple faces, like ""Split"" and ""Meld"" cards are given a delimiter."
number,,The number of the card,text,
originalReleaseDate,,original Release Date,text,"The original release date in ISO 8601(opens new window) format for a promotional card printed outside of a cycle window, such as Secret Lair Drop promotions."
originalText,,original Text,text,The text on the card as originally printed.
originalType,,original Type,text,The type of the card as originally printed. Includes any supertypes and subtypes.
otherFaceIds,,other Face Ids,text,"A list of card UUID's to this card's counterparts, such as transformed or melded faces."
power,,The power of the card.,text,"commonsense evidence:
∞ means infinite power
null or * refers to unknown power"
printings,,"A list of set printing codes the card was printed in, formatted in uppercase.",text,
promoTypes,promo Types,A list of promotional types for a card.,text,"""arenaleague"", ""boosterfun"", ""boxtopper"", ""brawldeck"", ""bundle"", ""buyabox"", ""convention"", ""datestamped"", ""draculaseries"", ""draftweekend"", ""duels"", ""event"", ""fnm"", ""gameday"", ""gateway"", ""giftbox"", ""gilded"", ""godzillaseries"", ""instore"", ""intropack"", ""jpwalker"", ""judgegift"", ""league"", ""mediainsert"", ""neonink"", ""openhouse"", ""planeswalkerstamped"", ""playerrewards"", ""playpromo"", ""premiereshop"", ""prerelease"", ""promopack"", ""release"", ""setpromo"", ""stamped"", ""textured"", ""themepack"", ""thick"", ""tourney"", ""wizardsplaynetwork"""
purchaseUrls,purchase Urls,Links that navigate to websites where the card can be purchased.,text,
rarity,,The card printing rarity.,text,
scryfallId,,,text,NOT USEFUL
scryfallIllustrationId,,,text,NOT USEFUL
scryfallOracleId,,,text,NOT USEFUL
setCode,Set Code,The set printing code that the card is from.,text,
side,,The identifier of the card side. ,text,"Used on cards with multiple faces on the same card.
commonsense evidence:
if this value is empty, then it means this card doesn't have multiple faces on the same card."
subtypes,,A list of card subtypes found after em-dash.,text,
supertypes,super types,A list of card supertypes found before em-dash.,text,"commonsense evidence:
list of all types should be the union of subtypes and supertypes"
tcgplayerProductId,tcg player ProductId,,text,
text,,The rules text of the card.,text,
toughness,,The toughness of the card.,text,
type,,"The type of the card as visible, including any supertypes and subtypes.",text,"""Artifact"", ""Card"", ""Conspiracy"", ""Creature"", ""Dragon"", ""Dungeon"", ""Eaturecray"", ""Elemental"", ""Elite"", ""Emblem"", ""Enchantment"", ""Ever"", ""Goblin"", ""Hero"", ""Instant"", ""Jaguar"", ""Knights"", ""Land"", ""Phenomenon"", ""Plane"", ""Planeswalker"", ""Scariest"", ""Scheme"", ""See"", ""Sorcery"", ""Sticker"", ""Summon"", ""Token"", ""Tribal"", ""Vanguard"", ""Wolf"", ""You’ll"", ""instant"""
types,,"A list of all card types of the card, including Un‑sets and gameplay variants.",text,
uuid,,The universal unique identifier (v5) generated by MTGJSON. Each entry is unique.,text,NOT USEFUL
variations,,,text,
watermark,,The name of the watermark on the card.,text,

Declared schema of table cards:
CREATE TABLE "cards"
(
    id                      INTEGER           not null
        primary key autoincrement,
    artist                  TEXT,
    asciiName               TEXT,
    availability            TEXT,
    borderColor             TEXT,
    cardKingdomFoilId       TEXT,
    cardKingdomId           TEXT,
    colorIdentity           TEXT,
    colorIndicator          TEXT,
    colors                  TEXT,
    convertedManaCost       REAL,
    duelDeck                TEXT,
    edhrecRank              INTEGER,
    faceConvertedManaCost   REAL,
    faceName                TEXT,
    flavorName              TEXT,
    flavorText              TEXT,
    frameEffects            TEXT,
    frameVersion            TEXT,
    hand                    TEXT,
    hasAlternativeDeckLimit INTEGER default 0 not null,
    hasContentWarning       INTEGER default 0 not null,
    hasFoil                 INTEGER default 0 not null,
    hasNonFoil              INTEGER default 0 not null,
    isAlternative           INTEGER default 0 not null,
    isFullArt               INTEGER default 0 not null,
    isOnlineOnly            INTEGER default 0 not null,
    isOversized             INTEGER default 0 not null,
    isPromo                 INTEGER default 0 not null,
    isReprint               INTEGER default 0 not null,
    isReserved              INTEGER default 0 not null,
    isStarter               INTEGER default 0 not null,
    isStorySpotlight        INTEGER default 0 not null,
    isTextless              INTEGER default 0 not null,
    isTimeshifted           INTEGER default 0 not null,
    keywords                TEXT,
    layout                  TEXT,
    leadershipSkills        TEXT,
    life                    TEXT,
    loyalty                 TEXT,
    manaCost                TEXT,
    mcmId                   TEXT,
    mcmMetaId               TEXT,
    mtgArenaId              TEXT,
    mtgjsonV4Id             TEXT,
    mtgoFoilId              TEXT,
    mtgoId                  TEXT,
    multiverseId            TEXT,
    name                    TEXT,
    number                  TEXT,
    originalReleaseDate     TEXT,
    originalText            TEXT,
    originalType            TEXT,
    otherFaceIds            TEXT,
    power                   TEXT,
    printings               TEXT,
    promoTypes              TEXT,
    purchaseUrls            TEXT,
    rarity                  TEXT,
    scryfallId              TEXT,
    scryfallIllustrationId  TEXT,
    scryfallOracleId        TEXT,
    setCode                 TEXT,
    side                    TEXT,
    subtypes                TEXT,
    supertypes              TEXT,
    tcgplayerProductId      TEXT,
    text                    TEXT,
    toughness               TEXT,
    type                    TEXT,
    types                   TEXT,
    uuid                    TEXT              not null
        unique,
    variations              TEXT,
    watermark               TEXT
)
5 sample rows of table cards (id, artist, asciiName, availability, borderColor, cardKingdomFoilId, cardKingdomId, colorIdentity, colorIndicator, colors, convertedManaCost, duelDeck, edhrecRank, faceConvertedManaCost, faceName, flavorName, flavorText, frameEffects, frameVersion, hand, first 20 of 74 columns):
('1', 'Pete Venters', NULL, 'mtgo,paper', 'black', NULL, '122719', 'W', NULL, 'W', '7.0', NULL, '15650', NULL, NULL, NULL, NULL, NULL, '2003', NULL)
('2', 'Volkan Baǵa', NULL, 'mtgo,paper', 'black', NULL, '122720', 'W', NULL, 'W', '5.0', NULL, '12702', NULL, NULL, NULL, 'Every tear shed is a drop of immortality', NULL, '2003', NULL)
('3', 'Justin Sweet', NULL, 'mtgo,paper', 'black', NULL, '122725', 'W', NULL, 'W', '4.0', NULL, '11081', NULL, NULL, NULL, NULL, NULL, '2003', NULL)
('4', 'Matthew D. Wilson', NULL, 'mtgo,paper', 'black', '123094', '122726', 'W', NULL, 'W', '4.0', NULL, '12901', NULL, NULL, NULL, 'The perfect antidote for a tightly packe', NULL, '2003', NULL)
('5', 'Rebecca Guay', NULL, 'mtgo,paper', 'black', '123095', '122727', 'W', NULL, 'W', '1.0', NULL, '3988', NULL, NULL, NULL, 'Life is measured in inches. To a healer,', NULL, '2003', NULL)
```

**Decision:** correct

**Reason (optional):**

---

## 61

**Statement:** A country participating in the European football database, identified by its unique id and name.

**About:** concept 'country' in database european_football_2

**Evidence:**

```text
Source passage cited: column: id
description: the unique id for countries
data format: integer

Description file of table Country (Country.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,the unique id for countries,integer,
name,,country name,text,

Description file of table League (League.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,the unique id for leagues,integer,
country_id,country id,the unique id for countries,integer,
name,,league name,text,

Description file of table Match (Match.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,the unique id for matches,integer,
country_id,country id,country id,integer,
league_id,league id,league id,integer,
season,,the season of the match,text,
stage,,the stage of the match,integer,
date,,the date of the match,text,e.g. 2008-08-17 00:00:00
match_api_id,match api id,the id of the match api,integer,
home_team_api_id,home team api id,the id of the home team api,integer,
away_team_api_id,away team api id,the id of the away team api,integer,
home_team_goal,home team goal,the goal of the home team,integer,
away_team_goal,away team goal,the goal of the away team,integer,
home_player_X1,,,,
home_player_X2,,,,
home_player_X3,,,,
home_player_X4,,,,
home_player_X5,,,,
home_player_X6,,,,
home_player_X7,,,,
home_player_X8,,,,
home_player_X9,,,,
home_player_X10,,,,
home_player_X11,,,,
away_player_X1,,,,
away_player_X2,,,,
away_player_X3,,,,
away_player_X4,,,,
away_player_X5,,,,
away_player_X6,,,,
away_player_X7,,,,
away_player_X8,,,,
away_player_X9,,,,
away_player_X10,,,,
away_player_X11,,,,
home_player_Y1,,,,
home_player_Y2,,,,
home_player_Y3,,,,
home_player_Y4,,,,
home_player_Y5,,,,
home_player_Y6,,,,
home_player_Y7,,,,
home_player_Y8,,,,
home_player_Y9,,,,
home_player_Y10,,,,
home_player_Y11,,,,
away_player_Y1,,,,
away_player_Y2,,,,
away_player_Y3,,,,
away_player_Y4,,,,
away_player_Y5,,,,
away_player_Y6,,,,
away_player_Y7,,,,
away_player_Y8,,,,
away_player_Y9,,,,
away_player_Y10,,,,
away_player_Y11,,,,
home_player_1,,,,
home_player_2,,,,
home_player_3,,,,
home_player_4,,,,
home_player_5,,,,
home_player_6,,,,
home_player_7,,,,
home_player_8,,,,
home_player_9,,,,
home_player_10,,,,
home_player_11,,,,
away_player_1,,,,
away_player_2,,,,
away_player_3,,,,
away_player_4,,,,
away_player_5,,,,
away_player_6,,,,
away_player_7,,,,
away_player_8,,,,
away_player_9,,,,
away_player_10,,,,
away_player_11,,,,
goal,,the goal of the match,text,
shoton,shot on,the shot on goal of the match,text,"commonsense reasoning: 
A shot on goal is a shot that enters the goal or would have entered the goal if it had not been blocked by the goalkeeper or another defensive player.
"
shotoff,shot off,"the shot off goal of the match, which is the opposite of shot on",text,
foulcommit,foul commit,the fouls occurred in the match,text,
card,,the cards given in the match,text,
cross,,Balls sent into the opposition team's area from a wide position in the match,text,
corner,,Ball goes out of play for a corner kick in the match,text,
possession,,The duration from a player taking over the ball in the match,text,
B365H,,,,
B365D,,,,
B365A,,,,
BWH,,,,
BWD,,,,
BWA,,,,
IWH,,,,
IWD,,,,
IWA,,,,
LBH,,,,
LBD,,,,
LBA,,,,
PSH,,,,
PSD,,,,
PSA,,,,
WHH,,,,
WHD,,,,
WHA,,,,
SJH,,,,
SJD,,,,
SJA,,,,
VCH,,,,
VCD,,,,
VCA,,,,
GBH,,,,
GBD,,,,
GBA,,,,
BSH,,,,
BSD,,,,
BSA,,,,

Declared schema of table Country:
CREATE TABLE `Country` (
	`id`	INTEGER PRIMARY KEY AUTOINCREMENT,
	`name`	TEXT UNIQUE
)
5 sample rows of table Country (id, name):
('1', 'Belgium')
('1729', 'England')
('4769', 'France')
('7809', 'Germany')
('10257', 'Italy')

Declared schema of table League:
CREATE TABLE `League` (
	`id`	INTEGER PRIMARY KEY AUTOINCREMENT,
	`country_id`	INTEGER,
	`name`	TEXT UNIQUE,
	FOREIGN KEY(`country_id`) REFERENCES `country`(`id`)
)
5 sample rows of table League (id, country_id, name):
('1', '1', 'Belgium Jupiler League')
('1729', '1729', 'England Premier League')
('4769', '4769', 'France Ligue 1')
('7809', '7809', 'Germany 1. Bundesliga')
('10257', '10257', 'Italy Serie A')

Data profile of Country.name (declared type TEXT): 11 rows, 0 NULL, 11 distinct values, minimum 'Belgium', maximum 'Switzerland'; most frequent values: 'Belgium' (1), 'England' (1), 'France' (1), 'Germany' (1), 'Italy' (1), 'Netherlands' (1), 'Poland' (1), 'Portugal' (1), 'Scotland' (1), 'Spain' (1), 'Switzerland' (1)

Data profile of League.country_id (declared type INTEGER): 11 rows, 0 NULL, 11 distinct values, minimum '1', maximum '24558'; most frequent values: '24558' (1), '21518' (1), '19694' (1), '17642' (1), '15722' (1), '13274' (1), '10257' (1), '7809' (1), '4769' (1), '1729' (1), '1' (1)

Data profile of Match.country_id (declared type INTEGER): 25979 rows, 0 NULL, 11 distinct values, minimum '1', maximum '24558'; most frequent values: '21518' (3040), '4769' (3040), '1729' (3040), '10257' (3017), '13274' (2448), '7809' (2448), '17642' (2052), '15722' (1920), '19694' (1824), '1' (1728), '24558' (1422)
```

**Decision:** correct

**Reason (optional):**

---

## 62

**Statement:** Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. DownVotes is a count of downvotes that can be summed across users.

**About:** column DownVotes of table users in database codebase_community

**Evidence:**

```text
Source passage cited: CREATE TABLE users
(
    Id              INTEGER          not null UNIQUE
        primary key,
    Reputation      INTEGER          null,
    CreationDate    DATETIME     null,
    DisplayName     TEXT null,
    LastAccessDate  DATETIME     null,
    WebsiteUrl      TEXT null,
    Location        TEXT null,
    AboutMe         TEXT     null,
    Views           INTEGER          null,
    UpVotes         INTEGER          null,
    DownVotes       INTEGER          null,
    AccountId       INTEGER          null,
    Age             INTEGER          null,
    ProfileImageUrl TEXT null
)

Description file of table users (users.csv):
original_column_name,column_name,column_description,data_format,value_description
Id,,the user id,integer,
Reputation,,the user's reputation,integer,"commonsense evidence:
The user with higher reputation has more influence. "
CreationDate,Creation Date,the creation date of the user account,datetime,
DisplayName,Display Name,the user's display name,text,
LastAccessDate,Last Access Date,the last access date of the user account,datetime,
WebsiteUrl,Website Url,the website url of the user account,text,
Location,,user's location,text,
AboutMe,About Me,the self introduction of the user,text,
Views,,the number of views ,integer,
UpVotes,,the number of upvotes,integer,
DownVotes,,the number of downvotes,integer,
AccountId,Account Id,the unique id of the account,integer,
Age,,user's age,integer,"• teenager: 13-18
• adult: 19-65
• elder: > 65"
ProfileImageUrl,Profile Image Url,the profile image url,text,

Data profile of users.DownVotes (declared type INTEGER): 40325 rows, 0 NULL, 76 distinct values, minimum '0', maximum '1920'; most frequent values: '0' (39578), '1' (304), '2' (118), '3' (61), '4' (38), '5' (36), '6' (22), '7' (17), '8' (15), '11' (11), '12' (10), '10' (7)
```

**Decision:** correct

**Reason (optional):** sum of total downvotes

---

## 63

**Statement:** Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. It is a concentration of an antibody in a blood sample, so summing concentrations across examinations is meaningful if the same unit applies.

**About:** column aCL IgM of table Examination in database thrombosis_prediction

**Evidence:**

```text
Source passage cited: CREATE TABLE Examination
(
    ID                 INTEGER          null,
    `Examination Date` DATE         null,
    `aCL IgG`          REAL        null,
    `aCL IgM`          REAL        null,
    ANA                INTEGER          null,
    `ANA Pattern`      TEXT null,
    `aCL IgA`          INTEGER          null,
    Diagnosis          TEXT null,
    KCT                TEXT null,
    RVVT              TEXT null,
    LAC                TEXT null,
    Symptoms           TEXT null,
    Thrombosis         INTEGER          null,
    foreign key (ID) references Patient (ID)
            on update cascade on delete cascade
)

Description file of table Examination (Examination.csv):
original_column_name,column_name,column_description,data_format,value_description
ID,,identification of the patient,integer,
Examination Date,,Examination Date,date ,
aCL IgG,anti-Cardiolipin antibody (IgG) ,anti-Cardiolipin antibody (IgG) concentration,real,
aCL IgM,anti-Cardiolipin antibody (IgM) ,anti-Cardiolipin antibody (IgM) concentration,real,
ANA,anti-nucleus antibody ,anti-nucleus antibody concentration,integer,
ANA Pattern,pattern observed in the sheet of ANA examination,pattern observed in the sheet of ANA examination,text,
aCL IgA,anti-Cardiolipin antibody (IgA) concentration,anti-Cardiolipin antibody (IgA) concentration,integer,
Diagnosis,,disease names,text,
KCT,measure of degree of coagulation,measure of degree of coagulation,text,"+: positive

-: negative"
RVVT,measure of degree of coagulation,measure of degree of coagulation,text,"+: positive

-: negative"
LAC,measure of degree of coagulation,measure of degree of coagulation,text,"+: positive

-: negative"
Symptoms,,other symptoms observed,text,
Thrombosis,,degree of thrombosis,integer,"0: negative (no thrombosis)
1: positive (the most severe one)
2: positive (severe)3: positive (mild)"

Data profile of Examination.aCL IgM (declared type REAL): 106 rows, 0 NULL, 49 distinct values, minimum '0.0', maximum '200.0'; most frequent values: '0.0' (11), '1.8' (9), '2.0' (8), '1.7' (8), '2.4' (4), '1.9' (4), '4.0' (3), '2.7' (3), '2.6' (3), '2.5' (3), '2.2' (3), '2.1' (3)
```

**Decision:** wrong

**Reason (optional):** not meaningful to sum over patients

---

## 64

**Statement:** Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The amount budgeted for a category and event is a quantity that can be summed across rows of the same category and event.

**About:** column amount of table budget in database student_club

**Evidence:**

```text
Source passage cited: CREATE TABLE "budget"
(
    budget_id     TEXT
            primary key,
    category      TEXT,
    spent         REAL,
    remaining     REAL,
    amount        INTEGER,
    event_status  TEXT,
    link_to_event TEXT,
    foreign key (link_to_event) references event(event_id)
)

Description file of table budget (Budget.csv):
original_column_name,column_name,column_description,data_format,value_description
budget_id,budget id,A unique identifier for the budget entry,text,
category,,"The area for which the amount is budgeted, such as, advertisement, food, parking",text,
spent,,The total amount spent in the budgeted category for an event.,real,the unit is dollar. This is summarized from the Expense table
remaining,,A value calculated as the amount budgeted minus the amount spent,real,"the unit is dollar 
commonsense evidence: If the remaining < 0, it means that the cost has exceeded the budget."
amount,,The amount budgeted for the specified category and event,integer,"the unit is dollar 
commonsense evidence:
some computation like: amount = spent + remaining "
event_status,event status,the status of the event,text,"Closed / Open/ Planning 
commonsense evidence: 
• Closed: It means that the event is closed. The spent and the remaining won't change anymore.
• Open: It means that the event is already opened. The spent and the remaining will change with new expenses.
• Planning: The event is not started yet but is planning. The spent and the remaining won't change at this stage. "
link_to_event,link to event,The unique identifier of the event to which the budget line applies.,text,References the Event table

Data profile of budget.amount (declared type INTEGER): 52 rows, 0 NULL, 9 distinct values, minimum '10', maximum '350'; most frequent values: '150' (14), '75' (7), '55' (7), '25' (7), '20' (7), '10' (7), '350' (1), '300' (1), '155' (1)
```

**Decision:** correct

**Reason (optional):**

---

## 65

**Statement:** the id of the related post

**About:** column RelatedPostId of table postLinks in database codebase_community

**Evidence:**

```text
Source passage cited: column: RelatedPostId
expanded name: Related Post Id
description: the id of the related post
data format: integer

Description file of table postLinks (postLinks.csv):
original_column_name,column_name,column_description,data_format,value_description
Id,,the post link id,integer,
CreationDate,Creation Date,the creation date of the post link,datetime,
PostId,Post Id,the post id,integer,
RelatedPostId,Related Post Id,the id of the related post,integer,
LinkTypeId,Link Type Id,the id of the link type,integer,

Data profile of postLinks.RelatedPostId (declared type INTEGER): 11102 rows, 0 NULL, 5177 distinct values, minimum '1', maximum '115163'; most frequent values: '2492' (96), '20836' (93), '20523' (59), '4220' (57), '12262' (55), '2691' (45), '14500' (41), '51718' (39), '31' (39), '3466' (37), '298' (37), '13314' (36)
```

**Decision:** correct

**Reason (optional):**

---

## 66

**Statement:** A single row represents a vote cast on a post, optionally by a user, with a vote type and creation date, and possibly a bounty amount.

**About:** table 'votes' in database codebase_community

**Evidence:**

```text
Source passage cited: CREATE TABLE votes
(
    Id           INTEGER  not null
        primary key,
    PostId       INTEGER  null,
    VoteTypeId   INTEGER  null,
    CreationDate DATE null,
    UserId       INTEGER  null,
    BountyAmount INTEGER  null,
        foreign key (PostId) references posts (Id)
            on update cascade on delete cascade,
        foreign key (UserId) references users (Id)
            on update cascade on delete cascade
)

Description file of table votes (votes.csv):
original_column_name,column_name,column_description,data_format,value_description
Id,,the vote id,integer,
PostId,Post Id,the id of the post that is voted,integer,
VoteTypeId,Vote Type Id,the id of the vote type,integer,
CreationDate,Creation Date,the creation date of the vote,datetime,
UserId,User Id,the id of the voter,integer,
BountyAmount,Bounty Amount,the amount of bounty,integer,

Declared schema of table votes:
CREATE TABLE votes
(
    Id           INTEGER  not null
        primary key,
    PostId       INTEGER  null,
    VoteTypeId   INTEGER  null,
    CreationDate DATE null,
    UserId       INTEGER  null,
    BountyAmount INTEGER  null,
        foreign key (PostId) references posts (Id)
            on update cascade on delete cascade,
        foreign key (UserId) references users (Id)
            on update cascade on delete cascade
)
5 sample rows of table votes (Id, PostId, VoteTypeId, CreationDate, UserId, BountyAmount):
('1', '3', '2', '2010-07-19', NULL, NULL)
('2', '2', '2', '2010-07-19', NULL, NULL)
('3', '5', '2', '2010-07-19', NULL, NULL)
('4', '5', '2', '2010-07-19', NULL, NULL)
('5', '3', '2', '2010-07-19', NULL, NULL)
```

**Decision:** correct

**Reason (optional):**

---

## 67

**Statement:** A gender category for superheroes.

**About:** concept 'gender' in database superhero

**Evidence:**

```text
Source passage cited: column: id
description: the unique identifier of the gender
data format: integer

Description file of table gender (gender.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,the unique identifier of the gender,integer,
gender,,the gender of the superhero,text,

Description file of table superhero (superhero.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,the unique identifier of the superhero,integer,
superhero_name,superhero name,the name of the superhero,text,
full_name,full name,the full name of the superhero,text,"commonsense evidence:
The full name of a person typically consists of their given name, also known as their first name or personal name, and their surname, also known as their last name or family name. For example, if someone's given name is ""John"" and their surname is ""Smith,"" their full name would be ""John Smith."""
gender_id,gender id,the id of the superhero's gender,integer,
eye_colour_id,eye colour id,the id of the superhero's eye color,integer,
hair_colour_id,hair colour id,the id of the superhero's hair color,integer,
skin_colour_id,skin colour id,the id of the superhero's skin color,integer,
race_id,race id,the id of the superhero's race,integer,
publisher_id,publisher id,the id of the publisher,integer,
alignment_id,alignment id,the id of the superhero's alignment,integer,
height_cm,height cm,the height of the superhero,integer,"commonsense evidence:
The unit of height is centimeter. If the height_cm is NULL or 0, it means the height of the superhero is missing. "
weight_kg,weight kg,the weight of the superhero,integer,"commonsense evidence:
The unit of weight is kilogram. If the weight_kg is NULL or 0, it means the weight of the superhero is missing."

Declared schema of table gender:
CREATE TABLE gender
(
    id     INTEGER not null
            primary key,
    gender TEXT default NULL
)
3 sample rows of table gender (id, gender):
('1', 'Male')
('2', 'Female')
('3', 'N/A')

Declared schema of table superhero:
CREATE TABLE superhero
(
    id             INTEGER not null
            primary key,
    superhero_name TEXT default NULL,
    full_name      TEXT default NULL,
    gender_id      INTEGER          default NULL,
    eye_colour_id  INTEGER          default NULL,
    hair_colour_id INTEGER          default NULL,
    skin_colour_id INTEGER          default NULL,
    race_id        INTEGER          default NULL,
    publisher_id   INTEGER          default NULL,
    alignment_id   INTEGER          default NULL,
    height_cm      INTEGER          default NULL,
    weight_kg      INTEGER          default NULL,
    foreign key (alignment_id) references alignment(id),
    foreign key (eye_colour_id) references colour(id),
    foreign key (gender_id) references gender(id),
    foreign key (hair_colour_id) references colour(id),
    foreign key (publisher_id) references publisher(id),
    foreign key (race_id) references race(id),
    foreign key (skin_colour_id) references colour(id)
)
5 sample rows of table superhero (id, superhero_name, full_name, gender_id, eye_colour_id, hair_colour_id, skin_colour_id, race_id, publisher_id, alignment_id, height_cm, weight_kg):
('1', '3-D Man', 'Charles Chandler', '1', '9', '13', '1', '1', '13', '1', '188', '90')
('2', 'A-Bomb', 'Richard Milhouse Jones', '1', '33', '1', '1', '24', '13', '1', '203', '441')
('3', 'Abe Sapien', 'Abraham Sapien', '1', '7', '1', '7', '33', '3', '1', '191', '65')
('4', 'Abin Sur', '-', '1', '7', '1', '23', '55', '4', '1', '185', '90')
('5', 'Abomination', 'Emil Blonsky', '1', '14', '1', '1', '28', '13', '2', '203', '441')

Data profile of gender.gender (declared type TEXT): 3 rows, 0 NULL, 3 distinct values, minimum 'Female', maximum 'N/A'; most frequent values: 'N/A' (1), 'Male' (1), 'Female' (1)

Data profile of superhero.gender_id (declared type INTEGER): 750 rows, 0 NULL, 3 distinct values, minimum '1', maximum '3'; most frequent values: '1' (519), '2' (203), '3' (28)
```

**Decision:** correct

**Reason (optional):**

---

## 68

**Statement:** introduction of races

**About:** column url of table races in database formula_1

**Evidence:**

```text
Source passage cited: column: url
description: introduction of races
data format: text

Description file of table races (races.csv):
original_column_name,column_name,column_description,data_format,value_description
raceId ,race ID ,the unique identification number identifying the race ,integer ,
year ,,year ,integer ,
round ,,round ,integer ,
circuitId ,Circuit Id ,circuit Id ,integer ,
name ,,name of the race ,text,
date ,,duration time ,date,
time ,,time of the location ,text,
url ,,introduction of races ,text,

Data profile of races.url (declared type TEXT): 954 rows, 0 NULL, 954 distinct values, minimum 'http://en.wikipedia.org/wiki/1950_Belgia', maximum 'https://en.wikipedia.org/wiki/2017_Unite'; most frequent values: 'http://en.wikipedia.org/wiki/1950_Belgian_Grand_Prix' (1), 'http://en.wikipedia.org/wiki/1950_British_Grand_Prix' (1), 'http://en.wikipedia.org/wiki/1950_French_Grand_Prix' (1), 'http://en.wikipedia.org/wiki/1950_Indianapolis_500' (1), 'http://en.wikipedia.org/wiki/1950_Italian_Grand_Prix' (1), 'http://en.wikipedia.org/wiki/1950_Monaco_Grand_Prix' (1), 'http://en.wikipedia.org/wiki/1950_Swiss_Grand_Prix' (1), 'http://en.wikipedia.org/wiki/1951_Belgian_Grand_Prix' (1), 'http://en.wikipedia.org/wiki/1951_British_Grand_Prix' (1), 'http://en.wikipedia.org/wiki/1951_French_Grand_Prix' (1), 'http://en.wikipedia.org/wiki/1951_German_Grand_Prix' (1), 'http://en.wikipedia.org/wiki/1951_Indianapolis_500' (1)
```

**Decision:** correct

**Reason (optional):**

---

## 69

**Statement:** amount of funds

**About:** column amount of table income in database student_club

**Evidence:**

```text
Source passage cited: column: amount
description: amount of funds
data format: integer
value description: the unit is dollar

Description file of table income (Income.csv):
original_column_name,column_name,column_description,data_format,value_description
income_id,income id,A unique identifier for each record of income,text,
date_received,date received,the date that the fund received,text,
amount,,amount of funds,integer,the unit is dollar
source,,"A value indicating where the funds come from such as dues, or the annual university allocation",text,
notes,,A free-text value giving any needed details about the receipt of funds,text,
link_to_member,link to member,link to member,text,

Data profile of income.amount (declared type INTEGER): 36 rows, 0 NULL, 4 distinct values, minimum '50', maximum '3000'; most frequent values: '50' (33), '3000' (1), '1000' (1), '200' (1)
```

**Decision:** correct

**Reason (optional):**

---

## 70

**Statement:** The name of the school district to which the school belongs.

**About:** column District Name of table frpm in database california_schools

**Evidence:**

```text
Source passage cited: CREATE TABLE frpm
(
    CDSCode                                       TEXT not null
        primary key,
    `Academic Year`                               TEXT  null,
    `County Code`                                 TEXT  null,
    `District Code`                               INTEGER         null,
    `School Code`                                 TEXT  null,
    `County Name`                                 TEXT null,
    `District Name`                               TEXT null,
    `School Name`                                 TEXT null,
    `District Type`                               TEXT null,
    `School Type`                                 TEXT null,
    `Educational Option Type`                     TEXT null,
    `NSLP Provision Status`                       TEXT null,
    `Charter School (Y/N)`                        INTEGER    null,
    `Charter School Number`                       TEXT  null,
    `Charter Funding Type`                        TEXT null,
    IRC                                           INTEGER    null,
    `Low Grade`                                   TEXT  null,
    `High Grade`                                  TEXT null,
    `Enrollment (K-12)`                           REAL      null,
    `Free Meal Count (K-12)`                      REAL       null,
    `Percent (%) Eligible Free (K-12)`            REAL       null,
    `FRPM Count (K-12)`                           REAL       null,
    `Percent (%) Eligible FRPM (K-12)`            REAL       null,
    `Enrollment (Ages 5-17)`                      REAL       null,
    `Free Meal Count (Ages 5-17)`                 REAL       null,
    `Percent (%) Eligible Free (Ages 5-17)`       REAL       null,
    `FRPM Count (Ages 5-17)`                      REAL       null,
    `Percent (%) Eligible FRPM (Ages 5-17)`       REAL       null,
    `2013-14 CALPADS Fall 1 Certification Status` INTEGER    null,
    foreign key (CDSCode) references schools (CDSCode)
)

Description file of table frpm (frpm.csv):
original_column_name,column_name,column_description,data_format,value_description
CDSCode,,CDSCode,integer,
Academic Year,,Academic Year,integer ,
County Code,,County Code,integer,
District Code,,District Code,integer,
School Code ,,School Code,integer,
County Name,,County Code ,text,
District Name ,,District Name ,text,
School Name,,School Name ,text,
District Type,,District Type,text,
School Type ,,School Type ,text,
Educational Option Type,,Educational Option Type,text,
NSLP Provision Status,,NSLP Provision Status,text,
Charter School (Y/N),,Charter School (Y/N),integer,"0: N;
1: Y"
Charter School Number,,Charter School Number,text,
Charter Funding Type,,Charter Funding Type,text,
IRC,,,integer,Not useful
Low Grade,,Low Grade,text,
High Grade,,High Grade,text,
Enrollment (K-12),,Enrollment (K-12),real,"commonsense evidence:

K-12: 1st grade - 12nd grade "
Free Meal Count (K-12),,Free Meal Count (K-12),real,"commonsense evidence:

eligible free rate = Free Meal Count / Enrollment"
Percent (%) Eligible Free (K-12),,,real,
FRPM Count (K-12),,Free or Reduced Price Meal Count (K-12),real,"commonsense evidence:

eligible FRPM rate = FRPM / Enrollment"
Percent (%) Eligible FRPM (K-12),,,real,
Enrollment (Ages 5-17),,Enrollment (Ages 5-17),real,
Free Meal Count (Ages 5-17),,Free Meal Count (Ages 5-17),real,"commonsense evidence:

eligible free rate = Free Meal Count / Enrollment"
 Percent (%) Eligible Free (Ages 5-17),,,real,
FRPM Count (Ages 5-17),,,real,
Percent (%) Eligible FRPM (Ages 5-17),,,real,
2013-14 CALPADS Fall 1 Certification Status,,2013-14 CALPADS Fall 1 Certification Status,integer,

Data profile of frpm.District Name (declared type TEXT): 9986 rows, 0 NULL, 1000 distinct values, minimum 'ABC Unified', maximum 'Yucaipa-Calimesa Joint Unified'; most frequent values: 'Los Angeles Unified' (996), 'San Diego Unified' (225), 'Oakland Unified' (121), 'San Francisco Unified' (117), 'Fresno Unified' (106), 'San Bernardino City Unified' (86), 'Long Beach Unified' (85), 'Sacramento City Unified' (82), 'San Juan Unified' (74), 'Elk Grove Unified' (66), 'Garden Grove Unified' (64), 'Capistrano Unified' (63)
```

**Decision:** correct

**Reason (optional):**

---

## 71

**Statement:** Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Consumption is the amount consumed by a customer in a period, so summing over rows of the same customer and period type is meaningful.

**About:** column Consumption of table yearmonth in database debit_card_specializing

**Evidence:**

```text
Source passage cited: CREATE TABLE "yearmonth"
(
    CustomerID  INTEGER not null
        references customers
            on update cascade on delete cascade
        references customers,
    Date        TEXT    not null,
    Consumption REAL,
    primary key (Date, CustomerID)
)

Description file of table yearmonth (yearmonth.csv):
original_column_name,column_name,column_description,data_format,value_description
CustomerID,Customer ID,Customer ID,integer,
Date,,Date,text,
Consumption,,consumption,real,

Data profile of yearmonth.Consumption (declared type REAL): 383282 rows, 0 NULL, 279091 distinct values, minimum '-582092.86', maximum '2052187.11'; most frequent values: '33.22' (572), '0.75' (254), '683.57' (239), '26.04' (222), '43.56' (185), '312.16' (182), '64.99' (173), '38.69' (157), '82.47' (155), '1.58' (149), '624.32' (144), '25.83' (139)
```

**Decision:** correct

**Reason (optional):**

---

## 72

**Statement:** Unit: month

**About:** column payments of table loan in database financial

**Evidence:**

```text
Source passage cited: column: payments
expanded name: monthly payments
description: monthly payments
data format: real
value description: unit：month

Description file of table loan (loan.csv):
original_column_name,column_name,column_description,data_format,value_description
loan_id,,the id number identifying the loan data,integer,
account_id,,the id number identifying the account,integer,
date,,the date when the loan is approved,date,
amount,,approved amount,integer,unit：US dollar
duration,,loan duration,integer,unit：month
payments,monthly payments,monthly payments,real,unit：month
status,,repayment status,text,"'A' stands for contract finished, no problems;
'B' stands for contract finished, loan not paid;
'C' stands for running contract, OK so far;
'D' stands for running contract, client in debt"

Data profile of loan.payments (declared type REAL): 682 rows, 0 NULL, 577 distinct values, minimum '304.0', maximum '9910.0'; most frequent values: '3151.0' (4), '2523.0' (4), '7370.0' (3), '6484.0' (3), '5354.0' (3), '4845.0' (3), '4537.0' (3), '4363.0' (3), '3874.0' (3), '3698.0' (3), '3017.0' (3), '2779.0' (3)
```

**Decision:** wrong

**Reason (optional):** unit month is wrong, seems to be dollar or euro

---

## 73

**Statement:** Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Points are a quantity acquired per race and can be summed across races for a constructor.

**About:** column points of table constructorStandings in database formula_1

**Evidence:**

```text
Source passage cited: CREATE TABLE constructorStandings
(
    constructorStandingsId INTEGER
        primary key autoincrement,
    raceId                 INTEGER default 0 not null,
    constructorId          INTEGER default 0 not null,
    points                 REAL   default 0 not null,
    position               INTEGER,
    positionText           TEXT,
    wins                   INTEGER default 0 not null,
    foreign key (raceId) references races(raceId),
    foreign key (constructorId) references constructors(constructorId)
)

Description file of table constructorStandings (constructorStandings.csv):
original_column_name,column_name,column_description,data_format,value_description
constructorStandingsId ,constructor Standings Id ,unique identification of the constructor standing records ,integer ,
raceId ,race id ,id number identifying which races ,integer ,
constructorId ,constructor id ,id number identifying which id ,integer ,
points,,how many points acquired in each race ,,
position ,,position or track of circuits ,integer ,
positionText ,position text ,,text,"same with position, not quite useful "
wins ,,wins ,integer ,

Data profile of constructorStandings.points (declared type REAL): 11836 rows, 0 NULL, 436 distinct values, minimum '0.0', maximum '765.0'; most frequent values: '0.0' (3800), '1.0' (600), '3.0' (438), '2.0' (424), '6.0' (380), '4.0' (359), '5.0' (284), '8.0' (259), '10.0' (243), '9.0' (223), '7.0' (209), '12.0' (174)
```

**Decision:** wrong

**Reason (optional):** seems to be the sum of point because it can reach 765 and the sum of the sum has no meaning

---

## 74

**Statement:** type of the bond

**About:** column bond_type of table bond in database toxicology

**Evidence:**

```text
Source passage cited: column: bond_type
description: type of the bond
data format: text
value description: commonsense evidence:
“-”: single bond
'=': double bond
'#': triple bond

Description file of table bond (bond.csv):
original_column_name,column_name,column_description,data_format,value_description
bond_id,,unique id representing bonds,text,"TRxxx_A1_A2:
TRXXX refers to which molecule
A1 and A2 refers to which atom"
molecule_id,,identifying the molecule in which the bond appears,text,
bond_type,,type of the bond,text,"commonsense evidence:
“-”: single bond
'=': double bond
'#': triple bond"

Data profile of bond.bond_type (declared type TEXT): 9156 rows, 0 NULL, 3 distinct values, minimum '#', maximum '='; most frequent values: '-' (7743), '=' (1408), '#' (5)
```

**Decision:** correct

**Reason (optional):**

---

## 75

**Statement:** The National School Lunch Program provision status under which the school operates, if any.

**About:** column NSLP Provision Status of table frpm in database california_schools

**Evidence:**

```text
Source passage cited: CREATE TABLE frpm
(
    CDSCode                                       TEXT not null
        primary key,
    `Academic Year`                               TEXT  null,
    `County Code`                                 TEXT  null,
    `District Code`                               INTEGER         null,
    `School Code`                                 TEXT  null,
    `County Name`                                 TEXT null,
    `District Name`                               TEXT null,
    `School Name`                                 TEXT null,
    `District Type`                               TEXT null,
    `School Type`                                 TEXT null,
    `Educational Option Type`                     TEXT null,
    `NSLP Provision Status`                       TEXT null,
    `Charter School (Y/N)`                        INTEGER    null,
    `Charter School Number`                       TEXT  null,
    `Charter Funding Type`                        TEXT null,
    IRC                                           INTEGER    null,
    `Low Grade`                                   TEXT  null,
    `High Grade`                                  TEXT null,
    `Enrollment (K-12)`                           REAL      null,
    `Free Meal Count (K-12)`                      REAL       null,
    `Percent (%) Eligible Free (K-12)`            REAL       null,
    `FRPM Count (K-12)`                           REAL       null,
    `Percent (%) Eligible FRPM (K-12)`            REAL       null,
    `Enrollment (Ages 5-17)`                      REAL       null,
    `Free Meal Count (Ages 5-17)`                 REAL       null,
    `Percent (%) Eligible Free (Ages 5-17)`       REAL       null,
    `FRPM Count (Ages 5-17)`                      REAL       null,
    `Percent (%) Eligible FRPM (Ages 5-17)`       REAL       null,
    `2013-14 CALPADS Fall 1 Certification Status` INTEGER    null,
    foreign key (CDSCode) references schools (CDSCode)
)

Description file of table frpm (frpm.csv):
original_column_name,column_name,column_description,data_format,value_description
CDSCode,,CDSCode,integer,
Academic Year,,Academic Year,integer ,
County Code,,County Code,integer,
District Code,,District Code,integer,
School Code ,,School Code,integer,
County Name,,County Code ,text,
District Name ,,District Name ,text,
School Name,,School Name ,text,
District Type,,District Type,text,
School Type ,,School Type ,text,
Educational Option Type,,Educational Option Type,text,
NSLP Provision Status,,NSLP Provision Status,text,
Charter School (Y/N),,Charter School (Y/N),integer,"0: N;
1: Y"
Charter School Number,,Charter School Number,text,
Charter Funding Type,,Charter Funding Type,text,
IRC,,,integer,Not useful
Low Grade,,Low Grade,text,
High Grade,,High Grade,text,
Enrollment (K-12),,Enrollment (K-12),real,"commonsense evidence:

K-12: 1st grade - 12nd grade "
Free Meal Count (K-12),,Free Meal Count (K-12),real,"commonsense evidence:

eligible free rate = Free Meal Count / Enrollment"
Percent (%) Eligible Free (K-12),,,real,
FRPM Count (K-12),,Free or Reduced Price Meal Count (K-12),real,"commonsense evidence:

eligible FRPM rate = FRPM / Enrollment"
Percent (%) Eligible FRPM (K-12),,,real,
Enrollment (Ages 5-17),,Enrollment (Ages 5-17),real,
Free Meal Count (Ages 5-17),,Free Meal Count (Ages 5-17),real,"commonsense evidence:

eligible free rate = Free Meal Count / Enrollment"
 Percent (%) Eligible Free (Ages 5-17),,,real,
FRPM Count (Ages 5-17),,,real,
Percent (%) Eligible FRPM (Ages 5-17),,,real,
2013-14 CALPADS Fall 1 Certification Status,,2013-14 CALPADS Fall 1 Certification Status,integer,

Data profile of frpm.NSLP Provision Status (declared type TEXT): 9986 rows, 8139 NULL, 7 distinct values, minimum 'Breakfast Provision 2', maximum 'Provision 3'; most frequent values: 'Provision 2' (1365), 'Breakfast Provision 2' (285), 'CEP' (172), 'Multiple Provision Types' (11), 'Provision 1' (7), 'Lunch Provision 2' (5), 'Provision 3' (2)
```

**Decision:** correct

**Reason (optional):**

---

## 76

**Statement:** gateway is a documented value of cards.promoTypes; the documentation gives no separate meaning.

**About:** valueentry 'gateway' in database card_games

**Evidence:**

```text
Source passage cited: column: promoTypes
expanded name: promo Types
description: A list of promotional types for a card.
data format: text
value description: "arenaleague", "boosterfun", "boxtopper", "brawldeck", "bundle", "buyabox", "convention", "datestamped", "draculaseries", "draftweekend", "duels", "event", "fnm", "gameday", "gateway", "giftbox", "gilded", "godzillaseries", "instore", "intropack", "jpwalker", "judgegift", "league", "mediainsert", "neonink", "openhouse", "planeswalkerstamped", "playerrewards", "playpromo", "premiereshop", "prerelease", "promopack", "release", "setpromo", "stamped", "textured", "themepack", "thick", "tourney", "wizardsplaynetwork"

Description file of table cards (cards.csv):
original_column_name,column_name,column_description,data_format,value_description
id,unique id number identifying the cards,,integer,
artist,,The name of the artist that illustrated the card art.,text,
asciiName,ascii Name,The ASCII(opens new window) (Basic/128) code formatted card name with no special unicode characters.,text,
availability,,A list of the card's available printing types.,text,"""arena"", ""dreamcast"", ""mtgo"", ""paper"", ""shandalar"""
borderColor,border Color,The color of the card border.,text,"""black"", ""borderless"", ""gold"", ""silver"", ""white"""
cardKingdomFoilId,card Kingdom Foil Id,card Kingdom Foil Id,text,"commonsense evidence:
cardKingdomFoilId, when paired with cardKingdomId that is not Null, is incredibly powerful. "
cardKingdomId,card Kingdom Id,card Kingdom Id,text,A list of all the colors in the color indicator
colorIdentity,color Identity,"A list of all the colors found in manaCost, colorIndicator, and text",text,
colorIndicator,color Indicator,A list of all the colors in the color indicator (The symbol prefixed to a card's types).,text,
colors,,A list of all the colors in manaCost and colorIndicator. ,text,"Some cards may not have values, such as cards with ""Devoid"" in its text."
convertedManaCost,converted Mana Cost,The converted mana cost of the card. Use the manaValue property.,real,"if value is higher, it means that this card cost more converted mana "
duelDeck,duel Deck,The indicator for which duel deck the card is in.,text,
edhrecRank,rec Rank in edh,The card rank on EDHRec,integer,
faceConvertedManaCost,face Converted Mana Cost,The converted mana cost or mana value for the face for either half or part of the card. ,real,"if value is higher, it means that this card cost more converted mana for the face"
faceName,face Name,The name on the face of the card.,text,
flavorName,flavor Name,The promotional card name printed above the true card name on special cards that has no game function.,text,The promotional card name printed above the true card name on special cards that has no game function.
flavorText,flavor Text,The italicized text found below the rules text that has no game function.,text,The italicized text found below the rules text that has no game function.
frameEffects,frame Effects,The visual frame effects.,text,"""colorshifted"", ""companion"", ""compasslanddfc"", ""devoid"", ""draft"", ""etched"", ""extendedart"", ""fullart"", ""inverted"", ""legendary"", ""lesson"", ""miracle"", ""mooneldrazidfc"", ""nyxtouched"", ""originpwdfc"", ""showcase"", ""snow"", ""sunmoondfc"", ""textless"", ""tombstone"", ""waxingandwaningmoondfc"""
frameVersion,frame Version,The version of the card frame style.,text,"""1993"", ""1997"", ""2003"", ""2015"", ""future"""
hand,,The starting maximum hand size total modifier. ,text,"A + or - character precedes an integer. 
commonsense evidence:
positive maximum hand size: +1, +2, ....
negative maximum hand size: -1, ....
neural maximum hand size: 0...."
hasAlternativeDeckLimit,has Alternative Deck Limit,If the card allows a value other than 4 copies in a deck.,integer,0: disallow 1: allow
hasContentWarning,has Content Warning,If the card marked by Wizards of the Coast (opens new window) for having sensitive content. See this official article (opens new window) for more information.,integer,"0: doesn't have 1: has sensitve content or Wizards of the Coast
commonsense evidence:
Cards with this property may have missing or degraded properties and values. "
hasFoil,has Foil,If the card can be found in foil,integer,0: cannot be found 1: can be found
hasNonFoil,has Non Foil,If the card can be found in non-foil,integer,0: cannot be found 1: can be found
isAlternative,is Alternative,If the card is an alternate variation to an original printing,integer,0: is not 1: is
isFullArt,is Full Art,If the card has full artwork.,integer,"0: doesn't have, 1: has full artwork"
isOnlineOnly,is Online Only,If the card is only available in online game variations.,integer,0: is not 1: is
isOversized,is Oversized,If the card is oversized.,integer,0: is not 1: is
isPromo,is Promotion,If the card is a promotional printing.,integer,0: is not 1: is
isReprint,is Reprint,If the card has been reprinted.,integer,0: has not 1: has not been
isReserved,is Reserved,If the card is on the Magic: The Gathering Reserved List (opens new window),integer,"If the card is on the Magic, it will appear in The Gathering Reserved List"
isStarter,is Starter,If the card is found in a starter deck such as Planeswalker/Brawl decks.,integer,0: is not 1: is
isStorySpotlight,is Story Spotlight,If the card is a Story Spotlight card.,integer,0: is not 1: is
isTextless,is Text less,If the card does not have a text box.,integer,"commonsense evidence:
0: has a text box;
1: doesn't have a text box;"
isTimeshifted,is Time shifted,If the card is time shifted,integer,"commonsense evidence:
If the card is ""timeshifted"", a feature of certain sets where a card will have a different frameVersion."
keywords,,A list of keywords found on the card.,text,
layout,,"The type of card layout. For a token card, this will be ""token""",text,
leadershipSkills,leadership Skills,A list of formats the card is legal to be a commander in,text,
life,,The starting life total modifier. A plus or minus character precedes an integer.,text,
loyalty,,The starting loyalty value of the card.,text,"Used only on cards with ""Planeswalker"" in its types. empty means unkown"
manaCost,mana Cost ,The mana cost of the card wrapped in brackets for each value.,text,"commonsense evidence:
manaCost is unconverted mana cost"
mcmId,,,text,NOT USEFUL
mcmMetaId,,,text,NOT USEFUL
mtgArenaId,,,text,NOT USEFUL
mtgjsonV4Id,,,text,NOT USEFUL
mtgoFoilId,,,text,NOT USEFUL
mtgoId,,,text,NOT USEFUL
multiverseId,,,text,NOT USEFUL
name,,The name of the card.,text,"Cards with multiple faces, like ""Split"" and ""Meld"" cards are given a delimiter."
number,,The number of the card,text,
originalReleaseDate,,original Release Date,text,"The original release date in ISO 8601(opens new window) format for a promotional card printed outside of a cycle window, such as Secret Lair Drop promotions."
originalText,,original Text,text,The text on the card as originally printed.
originalType,,original Type,text,The type of the card as originally printed. Includes any supertypes and subtypes.
otherFaceIds,,other Face Ids,text,"A list of card UUID's to this card's counterparts, such as transformed or melded faces."
power,,The power of the card.,text,"commonsense evidence:
∞ means infinite power
null or * refers to unknown power"
printings,,"A list of set printing codes the card was printed in, formatted in uppercase.",text,
promoTypes,promo Types,A list of promotional types for a card.,text,"""arenaleague"", ""boosterfun"", ""boxtopper"", ""brawldeck"", ""bundle"", ""buyabox"", ""convention"", ""datestamped"", ""draculaseries"", ""draftweekend"", ""duels"", ""event"", ""fnm"", ""gameday"", ""gateway"", ""giftbox"", ""gilded"", ""godzillaseries"", ""instore"", ""intropack"", ""jpwalker"", ""judgegift"", ""league"", ""mediainsert"", ""neonink"", ""openhouse"", ""planeswalkerstamped"", ""playerrewards"", ""playpromo"", ""premiereshop"", ""prerelease"", ""promopack"", ""release"", ""setpromo"", ""stamped"", ""textured"", ""themepack"", ""thick"", ""tourney"", ""wizardsplaynetwork"""
purchaseUrls,purchase Urls,Links that navigate to websites where the card can be purchased.,text,
rarity,,The card printing rarity.,text,
scryfallId,,,text,NOT USEFUL
scryfallIllustrationId,,,text,NOT USEFUL
scryfallOracleId,,,text,NOT USEFUL
setCode,Set Code,The set printing code that the card is from.,text,
side,,The identifier of the card side. ,text,"Used on cards with multiple faces on the same card.
commonsense evidence:
if this value is empty, then it means this card doesn't have multiple faces on the same card."
subtypes,,A list of card subtypes found after em-dash.,text,
supertypes,super types,A list of card supertypes found before em-dash.,text,"commonsense evidence:
list of all types should be the union of subtypes and supertypes"
tcgplayerProductId,tcg player ProductId,,text,
text,,The rules text of the card.,text,
toughness,,The toughness of the card.,text,
type,,"The type of the card as visible, including any supertypes and subtypes.",text,"""Artifact"", ""Card"", ""Conspiracy"", ""Creature"", ""Dragon"", ""Dungeon"", ""Eaturecray"", ""Elemental"", ""Elite"", ""Emblem"", ""Enchantment"", ""Ever"", ""Goblin"", ""Hero"", ""Instant"", ""Jaguar"", ""Knights"", ""Land"", ""Phenomenon"", ""Plane"", ""Planeswalker"", ""Scariest"", ""Scheme"", ""See"", ""Sorcery"", ""Sticker"", ""Summon"", ""Token"", ""Tribal"", ""Vanguard"", ""Wolf"", ""You’ll"", ""instant"""
types,,"A list of all card types of the card, including Un‑sets and gameplay variants.",text,
uuid,,The universal unique identifier (v5) generated by MTGJSON. Each entry is unique.,text,NOT USEFUL
variations,,,text,
watermark,,The name of the watermark on the card.,text,

Data profile of cards.promoTypes (declared type TEXT): 56822 rows, 50685 NULL, 64 distinct values, minimum 'arenaleague', maximum 'wizardsplaynetwork'; most frequent values: 'mediainsert' (1075), 'setpromo,prerelease,datestamped' (1059), 'boosterfun' (810), 'prerelease,datestamped' (550), 'promostamped,promopack,planeswalkerstamped' (511), 'promostamped,setpromo,promopack,planeswalkerstamped' (276), 'tourney,fnm' (210), 'setpromo,datestamped,prerelease' (181), 'instore' (172), 'judgegift' (144), 'tourney' (94), 'arenaleague' (84)
```

**Decision:** correct

**Reason (optional):**

---

## 77

**Statement:** Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Finishing is a skill score on a scale, not a quantity that can be summed across players or rows.

**About:** column finishing of table Player_Attributes in database european_football_2

**Evidence:**

```text
Source passage cited: CREATE TABLE "Player_Attributes" (
	`id`	INTEGER PRIMARY KEY AUTOINCREMENT,
	`player_fifa_api_id`	INTEGER,
	`player_api_id`	INTEGER,
	`date`	TEXT,
	`overall_rating`	INTEGER,
	`potential`	INTEGER,
	`preferred_foot`	TEXT,
	`attacking_work_rate`	TEXT,
	`defensive_work_rate`	TEXT,
	`crossing`	INTEGER,
	`finishing`	INTEGER,
	`heading_accuracy`	INTEGER,
	`short_passing`	INTEGER,
	`volleys`	INTEGER,
	`dribbling`	INTEGER,
	`curve`	INTEGER,
	`free_kick_accuracy`	INTEGER,
	`long_passing`	INTEGER,
	`ball_control`	INTEGER,
	`acceleration`	INTEGER,
	`sprint_speed`	INTEGER,
	`agility`	INTEGER,
	`reactions`	INTEGER,
	`balance`	INTEGER,
	`shot_power`	INTEGER,
	`jumping`	INTEGER,
	`stamina`	INTEGER,
	`strength`	INTEGER,
	`long_shots`	INTEGER,
	`aggression`	INTEGER,
	`interceptions`	INTEGER,
	`positioning`	INTEGER,
	`vision`	INTEGER,
	`penalties`	INTEGER,
	`marking`	INTEGER,
	`standing_tackle`	INTEGER,
	`sliding_tackle`	INTEGER,
	`gk_diving`	INTEGER,
	`gk_handling`	INTEGER,
	`gk_kicking`	INTEGER,
	`gk_positioning`	INTEGER,
	`gk_reflexes`	INTEGER,
	FOREIGN KEY(`player_fifa_api_id`) REFERENCES `Player`(`player_fifa_api_id`),
	FOREIGN KEY(`player_api_id`) REFERENCES `Player`(`player_api_id`)
)

Description file of table Player_Attributes (Player_Attributes.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,the unique id for players,integer,
player_fifa_api_id,player federation international football association api id,the id of the player fifa api,integer,
player_api_id,player api id,the id of the player api,integer,
date,,date,text,e.g. 2016-02-18 00:00:00
overall_rating,,the overall rating of the player,integer,"commonsense reasoning: 
The rating is between 0-100 which is calculated by FIFA.
 Higher overall rating means the player has a stronger overall strength."
potential,,potential of the player,integer,"commonsense reasoning: 
The potential score is between 0-100 which is calculated by FIFA.
 Higher potential score means that the player has more potential"
preferred_foot,preferred foot,the player's preferred foot when attacking,text,right/ left
attacking_work_rate,attacking work rate,the player's attacking work rate,text,"commonsense reasoning: 
• high: implies that the player is going to be in all of your attack moves
• medium: implies that the player will select the attack actions he will join in
• low: remain in his position while the team attacks "
defensive_work_rate,,the player's defensive work rate,text,"commonsense reasoning: 
• high: remain in his position and defense while the team attacks 
• medium: implies that the player will select the defensive actions he will join in
• low: implies that the player is going to be in all of your attack moves instead of defensing"
crossing,,the player's crossing score ,integer,"commonsense reasoning: 
Cross is a long pass into the opponent's goal towards the header of sixth-yard teammate.
 The crossing score is between 0-100 which measures the tendency/frequency of crosses in the box.
 Higher potential score means that the player performs better in crossing actions. "
finishing,,the player's finishing rate,integer,0-100 which is calculated by FIFA
heading_accuracy,heading accuracy,the player's heading accuracy,integer,0-100 which is calculated by FIFA
short_passing,short passing,the player's short passing score,integer,0-100 which is calculated by FIFA
volleys,,the player's volley score,integer,0-100 which is calculated by FIFA
dribbling,,the player's dribbling score,integer,0-100 which is calculated by FIFA
curve,,the player's curve score,integer,0-100 which is calculated by FIFA
free_kick_accuracy,free kick accuracy,the player's free kick accuracy,integer,0-100 which is calculated by FIFA
long_passing,long passing,the player's long passing score,integer,0-100 which is calculated by FIFA
ball_control,ball control,the player's ball control score,integer,0-100 which is calculated by FIFA
acceleration,,the player's acceleration score,integer,0-100 which is calculated by FIFA
sprint_speed,sprint speed,"the player's sprint speed
",integer,0-100 which is calculated by FIFA
agility,,the player's agility,integer,0-100 which is calculated by FIFA
reactions,,the player's reactions score,integer,0-100 which is calculated by FIFA
balance,,the player's balance score,integer,0-100 which is calculated by FIFA
shot_power,shot power,the player's shot power,integer,0-100 which is calculated by FIFA
jumping,,the player's jumping score,integer,0-100 which is calculated by FIFA
stamina,,the player's stamina score,integer,0-100 which is calculated by FIFA
strength,,the player's strength score,integer,0-100 which is calculated by FIFA
long_shots,long shots,the player's long shots score,integer,0-100 which is calculated by FIFA
aggression,,the player's aggression score,integer,0-100 which is calculated by FIFA
interceptions,,the player's interceptions score,integer,0-100 which is calculated by FIFA
positioning,,"the player's 
positioning score
",integer,0-100 which is calculated by FIFA
vision,,"the player's vision score
",integer,0-100 which is calculated by FIFA
penalties,,"the player's penalties score
",integer,0-100 which is calculated by FIFA
marking,,the player's markingscore,integer,0-100 which is calculated by FIFA
standing_tackle,standing tackle,the player's standing tackle score,integer,0-100 which is calculated by FIFA
sliding_tackle,sliding tackle,the player's sliding tackle score,integer,0-100 which is calculated by FIFA
gk_diving,goalkeep diving,the player's goalkeep diving score,integer,0-100 which is calculated by FIFA
gk_handling,goalkeep handling,the player's goalkeep diving score,integer,0-100 which is calculated by FIFA
gk_kicking,goalkeep kicking,the player's goalkeep kicking score,integer,0-100 which is calculated by FIFA
gk_positioning,goalkeep positioning,the player's goalkeep positioning score,integer,0-100 which is calculated by FIFA
gk_reflexes,goalkeep reflexes,the player's goalkeep reflexes score,integer,0-100 which is calculated by FIFA

Data profile of Player_Attributes.finishing (declared type INTEGER): 183978 rows, 836 NULL, 97 distinct values, minimum '1', maximum '97'; most frequent values: '25' (7855), '64' (4659), '66' (4510), '65' (4428), '62' (4361), '60' (4243), '68' (4153), '63' (4096), '67' (4014), '58' (3781), '61' (3701), '69' (3686)
```

**Decision:** correct

**Reason (optional):**

---

## 78

**Statement:** A row records that a specific member attended a specific event.

**About:** table 'attendance' in database student_club

**Evidence:**

```text
Source passage cited: CREATE TABLE "attendance"
(
    link_to_event  TEXT,
    link_to_member TEXT,
    primary key (link_to_event, link_to_member),
    foreign key (link_to_event) references event(event_id),
    foreign key (link_to_member) references member(member_id)
)

Description file of table attendance (Attendance.csv):
original_column_name,column_name,column_description,data_format,value_description
link_to_event,link to event,The unique identifier of the event which was attended,text,References the Event table
link_to_member,link to member,The unique identifier of the member who attended the event,text,References the Member table

Declared schema of table attendance:
CREATE TABLE "attendance"
(
    link_to_event  TEXT,
    link_to_member TEXT,
    primary key (link_to_event, link_to_member),
    foreign key (link_to_event) references event(event_id),
    foreign key (link_to_member) references member(member_id)
)
5 sample rows of table attendance (link_to_event, link_to_member):
('rec2N69DMcrqN9PJC', 'recD078PnS3x2doBe')
('rec2N69DMcrqN9PJC', 'recP6DJPyi5donvXL')
('rec2N69DMcrqN9PJC', 'rec28ORZgcm1dtqBZ')
('rec2N69DMcrqN9PJC', 'recTjHY5xXhvkCdVT')
('rec2N69DMcrqN9PJC', 'recZ4PkGERzl9ziHO')
```

**Decision:** correct

**Reason (optional):**

---

## 79

**Statement:** Stored code SLUZBY means payment for statement in trans.k_symbol.

**About:** valueentry 'payment for statement' in database financial

**Evidence:**

```text
Source passage cited: column: k_symbol
expanded name: characterization of the transaction
data format: text
value description: "POJISTNE": stands for insurrance payment
"SLUZBY": stands for payment for statement
"UROK": stands for interest credited
"SANKC. UROK": sanction interest if negative balance
"SIPO": stands for household
"DUCHOD": stands for old-age pension
"UVER": stands for loan payment

Description file of table trans (trans.csv):
original_column_name,column_name,column_description,data_format,value_description
trans_id,transaction id,transaction id,integer,
account_id,,,integer,
date,date of transaction,date of transaction,date,
type,+/- transaction,+/- transaction,text,"""PRIJEM"" stands for credit
""VYDAJ"" stands for withdrawal"
operation,mode of transaction,mode of transaction,text,"""VYBER KARTOU"": credit card withdrawal
""VKLAD"": credit in cash
""PREVOD Z UCTU"" :collection from another bank
""VYBER"": withdrawal in cash
""PREVOD NA UCET"": remittance to another bank"
amount,amount of money,amount of money,integer,Unit：USD
balance,balance after transaction,balance after transaction,integer,Unit：USD
k_symbol,characterization of the transaction,,text,"""POJISTNE"": stands for insurrance payment
""SLUZBY"": stands for payment for statement
""UROK"": stands for interest credited
""SANKC. UROK"": sanction interest if negative balance
""SIPO"": stands for household
""DUCHOD"": stands for old-age pension
""UVER"": stands for loan payment"
bank,bank of the partner,,text,each bank has unique two-letter code
account,account of the partner,,integer,

Data profile of trans.k_symbol (declared type TEXT): 1056320 rows, 481881 NULL, 8 distinct values, minimum ' ', maximum 'UVER'; most frequent values: 'UROK' (183114), 'SLUZBY' (155832), 'SIPO' (118065), ' ' (53433), 'DUCHOD' (30338), 'POJISTNE' (18500), 'UVER' (13580), 'SANKC. UROK' (1577)
```

**Decision:** correct

**Reason (optional):**

---

## 80

**Statement:** A localized card version is the translated name, type, rules text, flavor text, and multiverse identifier of a card in a specific language.

**About:** concept 'localized card version' in database card_games

**Evidence:**

```text
No source passage is cited.

Description file of table foreign_data (foreign_data.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,unique id number identifying this row of data,integer,
flavorText,flavor Text,The foreign flavor text of the card.,text,
language,,The foreign language of card.,text,
multiverseid,,The foreign multiverse identifier of the card.,integer,
name,,The foreign name of the card.,text,
text,,The foreign text ruling of the card.,text,
type,,The foreign type of the card. Includes any supertypes and subtypes.,text,
uuid,,,text,

Declared schema of table foreign_data:
CREATE TABLE "foreign_data"
(
    id           INTEGER not null
        primary key autoincrement,
    flavorText   TEXT,
    language     TEXT,
    multiverseid INTEGER,
    name         TEXT,
    text         TEXT,
    type         TEXT,
    uuid         TEXT
        references cards (uuid)
)
5 sample rows of table foreign_data (id, flavorText, language, multiverseid, name, text, type, uuid):
('1', '„Es ist der Wille aller, und meine Hand,', 'German', '148411', 'Ausgewählter der Ahnfrau', 'Erstschlag (Diese Kreatur fügt Kampfscha', 'Kreatur — Mensch, Kleriker', '5f8287b1-5bb6-5f4c-ad17-316a40d5bb0c')
('2', '"La voluntad de todos, realizada por mi ', 'Spanish', '150317', 'Elegido de la Antepasada', 'Daña primero. (Esta criatura hace daño d', 'Criatura — Clérigo humano', '5f8287b1-5bb6-5f4c-ad17-316a40d5bb0c')
('3', '« La volonté de tous passe par ma main. ', 'French', '149934', "Élu de l'Ancêtre", 'Initiative (Cette créature inflige des b', 'Créature : humain et clerc', '5f8287b1-5bb6-5f4c-ad17-316a40d5bb0c')
('4', '"La volontà di tutti, eseguita per mano ', 'Italian', '148794', "Prescelto dell'Antenata", 'Attacco improvviso (Questa creatura infl', 'Creatura — Chierico Umano', '5f8287b1-5bb6-5f4c-ad17-316a40d5bb0c')
('5', 'すべての意思を、この手で成そう。', 'Japanese', '148028', '祖神に選ばれし者', '先制攻撃 （このクリーチャーは先制攻撃を持たないクリーチャーよりも先に戦闘ダメー', 'クリーチャー — 人間・クレリック', '5f8287b1-5bb6-5f4c-ad17-316a40d5bb0c')

Data profile of foreign_data.name (declared type TEXT): 229186 rows, 0 NULL, 160581 distinct values, minimum '100.000 Pfeile borgen', maximum '힘찬 도약'; most frequent values: 'Pacifismo' (49), 'Naturalizar' (34), 'Trial // Error' (30), 'Desencantar' (30), '心之衰' (29), 'Terremoto' (29), 'Negar' (29), 'Choque' (29), '失效' (28), '平原' (26), '成形野地' (25), '取消' (25)
```

**Decision:** correct

**Reason (optional):**

---

## 81

**Statement:** unique id identifying this set

**About:** column id of table set_translations in database card_games

**Evidence:**

```text
Source passage cited: column: id
description: unique id identifying this set
data format: integer

Description file of table set_translations (set_translations.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,unique id identifying this set,integer,
language,,language of this card,text,
setCode,set code,the set code for this set,text,
translation,,translation of this card,text,

Data profile of set_translations.id (declared type INTEGER): 1210 rows, 0 NULL, 1210 distinct values, minimum '1', maximum '1210'; most frequent values: '1' (1), '2' (1), '3' (1), '4' (1), '5' (1), '6' (1), '7' (1), '8' (1), '9' (1), '10' (1), '11' (1), '12' (1)
```

**Decision:** correct

**Reason (optional):**

---

## 82

**Statement:** A lap time is the time and position of a driver in a specific lap of a race.

**About:** concept 'lap time (lapTimes)' in database formula_1

**Evidence:**

```text
No source passage is cited.

Description file of table lapTimes (lapTimes.csv):
original_column_name,column_name,column_description,data_format,value_description
raceId ,race ID ,the identification number identifying race,integer ,
driverId ,driver ID ,the identification number identifying each driver ,integer ,
lap ,,lap number ,integer ,
position ,,position or track of circuits  ,integer ,
time ,,lap time  ,text,in minutes / seconds / ... 
milliseconds ,,milliseconds ,integer ,

Declared schema of table lapTimes:
CREATE TABLE lapTimes
(
    raceId       INTEGER not null,
    driverId     INTEGER not null,
    lap          INTEGER not null,
    position     INTEGER,
    time         TEXT,
    milliseconds INTEGER,
    primary key (raceId, driverId, lap),
    foreign key (raceId) references races(raceId),
    foreign key (driverId) references drivers(driverId)
)
5 sample rows of table lapTimes (raceId, driverId, lap, position, time, milliseconds):
('2', '1', '1', '10', '1:52.965', '112965')
('2', '1', '2', '10', '1:41.865', '101865')
('2', '1', '3', '10', '1:40.869', '100869')
('2', '1', '4', '11', '1:42.006', '102006')
('2', '1', '5', '11', '1:40.427', '100427')
```

**Decision:** correct

**Reason (optional):** based on primary key

---

## 83

**Statement:** the race of the superhero

**About:** column race of table race in database superhero

**Evidence:**

```text
Source passage cited: column: race
description: the race of the superhero
data format: text
value description: commonsense evidence:
In the context of superheroes, a superhero's race would refer to the particular group of people that the superhero belongs to base on these physical characteristics

Description file of table race (race.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,the unique identifier of the race,integer,
race,,the race of the superhero,text,"commonsense evidence:
In the context of superheroes, a superhero's race would refer to the particular group of people that the superhero belongs to base on these physical characteristics"

Data profile of race.race (declared type TEXT): 61 rows, 0 NULL, 61 distinct values, minimum '-', maximum 'Zombie'; most frequent values: 'Zombie' (1), 'Zen-Whoberian' (1), "Yoda's species" (1), 'Yautja' (1), 'Xenomorph XX121' (1), 'Vampire' (1), 'Ungaran' (1), 'Tamaranean' (1), 'Talokite' (1), 'Symbiote' (1), 'Strontian' (1), 'Spartoi' (1)
```

**Decision:** correct

**Reason (optional):**

---

## 84

**Statement:** Stored code Normal means 34-66 in Team_Attributes.defenceTeamWidthClass.

**About:** valueentry '34-66' in database european_football_2

**Evidence:**

```text
Source passage cited: column: defenceTeamWidthClass
expanded name: defence Team Width Class
description: the defence team width class
data format: text
value description: commonsense reasoning: 
• Narrow: 1-33
• Normal: 34-66
• Wide: 66-100

Description file of table Team_Attributes (Team_Attributes.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,the unique id for teams,integer,
team_fifa_api_id,team federation international football association api id,the id of the team fifa api,integer,
team_api_id,team api id,the id of the team api,integer,
date,,Date,text,e.g. 2010-02-22 00:00:00
buildUpPlaySpeed,build Up Play Speed,the speed in which attacks are put together ,integer,the score which is between 1-00 to measure the team's attack speed
buildUpPlaySpeedClass,build Up Play Speed Class,the speed class,text,"commonsense reasoning: 
• Slow: 1-33
• Balanced: 34-66
• Fast: 66-100"
buildUpPlayDribbling,build Up Play Dribbling,the tendency/ frequency of dribbling,integer,
buildUpPlayDribblingClass,build Up Play Dribbling Class,the dribbling class,text,"commonsense reasoning: 
• Little: 1-33
• Normal: 34-66
• Lots: 66-100"
buildUpPlayPassing,build Up Play Passing,affects passing distance and support from teammates,integer,
buildUpPlayPassingClass,build Up Play Passing Class,the passing class,text,"commonsense reasoning: 
• Short: 1-33
• Mixed: 34-66
• Long: 66-100"
buildUpPlayPositioningClass,build Up Play Positioning Class,A team's freedom of movement in the 1st two thirds of the pitch,text,Organised / Free Form
chanceCreationPassing,chance Creation Passing,Amount of risk in pass decision and run support,integer,
chanceCreationPassingClass,chance Creation Passing Class,the chance creation passing class,text,"commonsense reasoning: 
• Safe: 1-33
• Normal: 34-66
• Risky: 66-100"
chanceCreationCrossing,chance Creation Crossing,The tendency / frequency of crosses into the box,integer,
chanceCreationCrossingClass,chance Creation Crossing Class,the chance creation crossing class,text,"commonsense reasoning: 
• Little: 1-33
• Normal: 34-66
• Lots: 66-100"
chanceCreationShooting,chance Creation Shooting,The tendency / frequency of shots taken,integer,
chanceCreationShootingClass,chance Creation Shooting Class,the chance creation shooting class,text,"commonsense reasoning: 
• Little: 1-33
• Normal: 34-66
• Lots: 66-100"
chanceCreationPositioningClass,chance Creation Positioning Class,A team’s freedom of movement in the final third of the pitch,text,Organised / Free Form
defencePressure,defence Pressure,Affects how high up the pitch the team will start pressuring,integer,
defencePressureClass,defence Pressure Class,the defence pressure class,text,"commonsense reasoning: 
• Deep: 1-33
• Medium: 34-66
• High: 66-100"
defenceAggression,defence Aggression,Affect the team’s approach to tackling the ball possessor,integer,
defenceAggressionClass,defence Aggression Class,the defence aggression class,text,"commonsense reasoning: 
• Contain: 1-33
• Press: 34-66
• Double: 66-100"
defenceTeamWidth,defence Team Width,Affects how much the team will shift to the ball side,integer,
defenceTeamWidthClass,defence Team Width Class,the defence team width class,text,"commonsense reasoning: 
• Narrow: 1-33
• Normal: 34-66
• Wide: 66-100"
defenceDefenderLineClass,defence Defender Line Class,Affects the shape and strategy of the defence,text,Cover/ Offside Trap

Data profile of Team_Attributes.defenceTeamWidthClass (declared type TEXT): 1458 rows, 0 NULL, 3 distinct values, minimum 'Narrow', maximum 'Wide'; most frequent values: 'Normal' (1286), 'Wide' (111), 'Narrow' (61)
```

**Decision:** correct

**Reason (optional):**

---

## 85

**Statement:** County name

**About:** column County of table schools in database california_schools

**Evidence:**

```text
Source passage cited: column: County
description: County name
data format: text

Description file of table schools (schools.csv):
original_column_name,column_name,column_description,data_format,value_description
CDSCode,CDSCode,CDSCode,text,
NCESDist,National Center for Educational Statistics school district identification number,"This field represents the 7-digit National Center for Educational Statistics (NCES) school district identification number. The first 2 digits identify the state and the last 5 digits identify the school district. Combined, they make a unique 7-digit ID for each school district.",text,
NCESSchool,National Center for Educational Statistics school identification number,This field represents the 5-digit NCES school identification number. The NCESSchool combined with the NCESDist form a unique 12-digit ID for each school.,text,
StatusType,,This field identifies the status of the district. ,text,"Definitions of the valid status types are listed below:
·       Active: The district is in operation and providing instructional services.
·       Closed: The district is not in operation and no longer providing instructional services.
·       Merged: The district has combined with another district or districts.
·       Pending: The district has not opened for operation and instructional services yet, but plans to open within the next 9–12 months."
County,,County name,text,
District,,District,text,
School,,School,text,
Street,,Street,text,
StreetAbr,street address ,"The abbreviated street address of the school, district, or administrative authority’s physical location.",text,"The abbreviated street address of the school, district, or administrative authority’s physical location. Note: Some records (primarily records of closed or retired schools) may not have data in this field."
City,,City,text,
Zip,,Zip,text,
State,,State,text,
MailStreet,,MailStreet,text,"The unabbreviated mailing address of the school, district, or administrative authority. Note: 1) Some entities (primarily closed or retired schools) may not have data in this field; 2) Many active entities have not provided a mailing street address. For your convenience we have filled the unpopulated MailStreet cells with Street data."
MailStrAbr,mailing street address ,,text,"the abbreviated mailing street address of the school, district, or administrative authority.Note: Many active entities have not provided a mailing street address. For your convenience we have filled the unpopulated MailStrAbr cells with StreetAbr data."
MailCity,mailing city,,text,"The city associated with the mailing address of the school, district, or administrative authority. Note: Many entities have not provided a mailing address city. For your convenience we have filled the unpopulated MailCity cells with City data."
MailZip,mailing zip ,,text,"The zip code associated with the mailing address of the school, district, or administrative authority. Note: Many entities have not provided a mailing address zip code. For your convenience we have filled the unpopulated MailZip cells with Zip data."
MailState,mailing state,,text,The state within the mailing address. For your convenience we have filled the unpopulated MailState cells with State data.
Phone,,Phone,text,
Ext,extension,"The phone number extension of the school, district, or administrative authority.",text,"The phone number extension of the school, district, or administrative authority."
Website,,"The website address of the school, district, or administrative authority.",text,"The website address of the school, district, or administrative authority."
OpenDate,,The date the school opened.,date,
ClosedDate,,The date the school closed.,date,
Charter,,This field identifies a charter school. ,integer,"The field is coded as follows:

·       1 = The school is a charter

·       0 = The school is not a charter"
CharterNum,,"The charter school number,",text,4-digit number assigned to a charter school.
FundingType,,Indicates the charter school funding type,text,"Values are as follows:

·       Not in CS (California School) funding model

·       Locally funded

·       Directly funded"
DOC,District Ownership Code,District Ownership Code,text,"The District Ownership Code (DOC) is the numeric code used to identify the category of the Administrative Authority.
•       00 - County Office of Education
•       02 – State Board of Education
•       03 – Statewide Benefit Charter
•       31 – State Special Schools
•       34 – Non-school Location*
•       52 – Elementary School District
•       54 – Unified School District
•       56 – High School District
•       98 – Regional Occupational Center/Program (ROC/P)
commonsense evidence:
*Only the California Education Authority has been included in the non-school location category."
DOCType,The District Ownership Code Type,The District Ownership Code Type is the text description of the DOC category.,text,(See text values in DOC field description above)
SOC,School Ownership Code,The School Ownership Code is a numeric code used to identify the type of school.,text,"•      08 - Preschool      
•       09 – Special Education Schools (Public)
•      11 – Youth Authority Facilities (CEA)
•       13 – Opportunity Schools
•       14 – Juvenile Court Schools
•       15 – Other County or District Programs
•       31 – State Special Schools
•       60 – Elementary School (Public)
•       61 – Elementary School in 1 School District (Public)
•       62 – Intermediate/Middle Schools (Public)
•       63 – Alternative Schools of Choice
•       64 – Junior High Schools (Public)
•       65 – K-12 Schools (Public)
•       66 – High Schools (Public)
•       67 – High Schools in 1 School District (Public)
•       68 – Continuation High Schools
•       69 – District Community Day Schools
•       70 – Adult Education Centers
•       98 – Regional Occupational Center/Program (ROC/P)"
SOCType,School Ownership Code Type,The School Ownership Code Type is the text description of the type of school.,text,The School Ownership Code Type is the text description of the type of school.
EdOpsCode,Education Option Code,The Education Option Code is a short text description of the type of education offered.,text,"
•      ALTSOC – Alternative School of Choice
•      COMM – County Community School
•       COMMDAY – Community Day School
•       CON – Continuation School
•       JUV – Juvenile Court School
•       OPP – Opportunity School
•       YTH – Youth Authority School
•       SSS – State Special School
•       SPEC – Special Education School
•       TRAD – Traditional
•       ROP – Regional Occupational Program
•       HOMHOS – Home and Hospital
•       SPECON – District Consortia Special Education School"
EdOpsName,Educational Option Name,Educational Option Name,text,The Educational Option Name is the long text description of the type of education being offered.
EILCode,Educational Instruction Level Code,The Educational Instruction Level Code is a short text description of the institution's type relative to the grade range served.,text,"•       A – Adult
•       ELEM – Elementary
•       ELEMHIGH – Elementary-High Combination
•       HS – High School
•       INTMIDJR – Intermediate/Middle/Junior High
•       PS – Preschool
•       UG – Ungraded"
EILName,Educational Instruction Level Name ,The Educational Instruction Level Name is the long text description of the institution’s type relative to the grade range served.,text,The Educational Instruction Level Name is the long text description of the institution’s type relative to the grade range served.
GSoffered,grade span offered,"The grade span offered is the lowest grade and the highest grade offered or supported by the school, district, or administrative authority. This field might differ from the grade span served as reported in the most recent certified California Longitudinal Pupil Achievement (CALPADS) Fall 1 data collection.",text,"For example XYZ School might display the following data:

GSoffered = P–Adult

GSserved = K–12"
GSserved,grade span served.,It is the lowest grade and the highest grade of student enrollment as reported in the most recent certified CALPADS Fall 1 data collection. Only K–12 enrollment is reported through CALPADS. This field may differ from the grade span offered.,text,"commonsense evidence:

1.     Only K–12 enrollment is reported through CALPADS

2.     Note: Special programs at independent study, alternative education, and special education schools will often exceed the typical grade span for schools of that type"
Virtual,,"This field identifies the type of virtual instruction offered by the school. Virtual instruction is instruction in which students and teachers are separated by time and/or location, and interaction occurs via computers and/or telecommunications technologies. ",text,"The field is coded as follows:

·       F = Exclusively Virtual – The school has no physical building where students meet with each other or with teachers, all instruction is virtual.

·       V = Primarily Virtual – The school focuses on a systematic program of virtual instruction but includes some physical meetings among students or with teachers.

·       C = Primarily Classroom – The school offers virtual courses but virtual instruction is not the primary means of instruction.

·       N = Not Virtual – The school does not offer any virtual instruction.

·       P = Partial Virtual – The school offers some, but not all, instruction through virtual instruction. Note: This value was retired and replaced with the Primarily Virtual and Primarily Classroom values beginning with the 2016–17 school year."
Magnet,,This field identifies whether a school is a magnet school and/or provides a magnet program. ,integer,"The field is coded as follows:

·       1 = Magnet - The school is a magnet school and/or offers a magnet program.

·       0 = Not Magnet - The school is not a magnet school and/or does not offer a magnet program.

commonsense evidence:

Note: Preschools and adult education centers do not contain a magnet school indicator."
Latitude,,"The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the equator measured north to south.",real,"The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the equator measured north to south."
Longitude,,"The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the prime meridian (Greenwich, England) measured from west to east.",real,"The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the prime meridian (Greenwich, England) measured from west to east."
AdmFName1,administrator's first name,administrator's first name,text,"The superintendent’s or principal’s first name.

commonsense evidence:

Only active and pending districts and schools will display administrator information, if applicable."
AdmLName1,administrator's last name,administrator's last name,text,"The superintendent’s or principal’s last name.

commonsense evidence:
Only active and pending districts and schools will display administrator information, if applicable."
AdmEmail1,administrator's email address,administrator's email address,text,"The superintendent’s or principal’s email address.

commonsense evidence:

Only active and pending districts and schools will display administrator information, if applicable."
AdmFName2,,,text,SAME as 1
AdmLName2,,,text,
AdmEmail2,,,text,
AdmFName3,,,text,not useful
AdmLName3,,,text,not useful
AdmEmail3,,,text,not useful
LastUpdate,,,date,when is this record updated last time

Data profile of schools.County (declared type TEXT): 17686 rows, 0 NULL, 58 distinct values, minimum 'Alameda', maximum 'Yuba'; most frequent values: 'Los Angeles' (3636), 'San Diego' (1139), 'Orange' (886), 'San Bernardino' (861), 'Santa Clara' (780), 'Alameda' (761), 'Riverside' (743), 'Sacramento' (622), 'Fresno' (620), 'Contra Costa' (465), 'Kern' (443), 'San Joaquin' (427)
```

**Decision:** correct

**Reason (optional):**

---

## 86

**Statement:** A card set (such as an expansion, core set, or promo) in the card game database, identified by a unique code and described by its size, release date, and various flags.

**About:** concept 'set' in database card_games

**Evidence:**

```text
Source passage cited: column: code
description: The set code for the set.
data format: text

Description file of table sets (sets.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,unique id identifying this set,integer,
baseSetSize,base Set Size,The number of cards in the set.,integer,
block,,The block name the set was in.,text,
booster,,A breakdown of possibilities and weights of cards in a booster pack.,text,
code,,The set code for the set.,text,
isFoilOnly,is Foil Only,If the set is only available in foil.,integer,
isForeignOnly,is Foreign Only,If the set is available only outside the United States of America.,integer,
isNonFoilOnly,is Non Foil Only,If the set is only available in non-foil.,integer,
isOnlineOnly,is Online Only,If the set is only available in online game variations.,integer,
isPartialPreview,is Partial Preview,If the set is still in preview (spoiled). Preview sets do not have complete data.,integer,
keyruneCode,keyrune Code,The matching Keyrune code for set image icons.,text,
mcmId,magic card market id,The Magic Card Marketset identifier.,integer,
mcmIdExtras,magic card market ID Extras,The split Magic Card Market set identifier if a set is printed in two sets. This identifier represents the second set's identifier.,integer,
mcmName,magic card market name ,,text,
mtgoCode,magic the gathering online code,The set code for the set as it appears on Magic: The Gathering Online,text,"commonsense evidence:
if the value is null or empty, then it doesn't appear on Magic: The Gathering Online"
name,,The name of the set.,text,
parentCode,parent Code,"The parent set code for set variations like promotions, guild kits, etc.",text,
releaseDate,release Date,The release date in ISO 8601 format for the set.,date,
tcgplayerGroupId,tcg player Group Id,The group identifier of the set on TCGplayer,integer,
totalSetSize,total Set Size,"The total number of cards in the set, including promotional and related supplemental products but excluding Alchemy modifications - however those cards are included in the set itself.",integer,
type,,The expansion type of the set.,text,"""alchemy"", ""archenemy"", ""arsenal"", ""box"", ""commander"", ""core"", ""draft_innovation"", ""duel_deck"", ""expansion"", ""from_the_vault"", ""funny"", ""masterpiece"", ""masters"", ""memorabilia"", ""planechase"", ""premium_deck"", ""promo"", ""spellbook"", ""starter"", ""token"", ""treasure_chest"", ""vanguard"""

Description file of table cards (cards.csv):
original_column_name,column_name,column_description,data_format,value_description
id,unique id number identifying the cards,,integer,
artist,,The name of the artist that illustrated the card art.,text,
asciiName,ascii Name,The ASCII(opens new window) (Basic/128) code formatted card name with no special unicode characters.,text,
availability,,A list of the card's available printing types.,text,"""arena"", ""dreamcast"", ""mtgo"", ""paper"", ""shandalar"""
borderColor,border Color,The color of the card border.,text,"""black"", ""borderless"", ""gold"", ""silver"", ""white"""
cardKingdomFoilId,card Kingdom Foil Id,card Kingdom Foil Id,text,"commonsense evidence:
cardKingdomFoilId, when paired with cardKingdomId that is not Null, is incredibly powerful. "
cardKingdomId,card Kingdom Id,card Kingdom Id,text,A list of all the colors in the color indicator
colorIdentity,color Identity,"A list of all the colors found in manaCost, colorIndicator, and text",text,
colorIndicator,color Indicator,A list of all the colors in the color indicator (The symbol prefixed to a card's types).,text,
colors,,A list of all the colors in manaCost and colorIndicator. ,text,"Some cards may not have values, such as cards with ""Devoid"" in its text."
convertedManaCost,converted Mana Cost,The converted mana cost of the card. Use the manaValue property.,real,"if value is higher, it means that this card cost more converted mana "
duelDeck,duel Deck,The indicator for which duel deck the card is in.,text,
edhrecRank,rec Rank in edh,The card rank on EDHRec,integer,
faceConvertedManaCost,face Converted Mana Cost,The converted mana cost or mana value for the face for either half or part of the card. ,real,"if value is higher, it means that this card cost more converted mana for the face"
faceName,face Name,The name on the face of the card.,text,
flavorName,flavor Name,The promotional card name printed above the true card name on special cards that has no game function.,text,The promotional card name printed above the true card name on special cards that has no game function.
flavorText,flavor Text,The italicized text found below the rules text that has no game function.,text,The italicized text found below the rules text that has no game function.
frameEffects,frame Effects,The visual frame effects.,text,"""colorshifted"", ""companion"", ""compasslanddfc"", ""devoid"", ""draft"", ""etched"", ""extendedart"", ""fullart"", ""inverted"", ""legendary"", ""lesson"", ""miracle"", ""mooneldrazidfc"", ""nyxtouched"", ""originpwdfc"", ""showcase"", ""snow"", ""sunmoondfc"", ""textless"", ""tombstone"", ""waxingandwaningmoondfc"""
frameVersion,frame Version,The version of the card frame style.,text,"""1993"", ""1997"", ""2003"", ""2015"", ""future"""
hand,,The starting maximum hand size total modifier. ,text,"A + or - character precedes an integer. 
commonsense evidence:
positive maximum hand size: +1, +2, ....
negative maximum hand size: -1, ....
neural maximum hand size: 0...."
hasAlternativeDeckLimit,has Alternative Deck Limit,If the card allows a value other than 4 copies in a deck.,integer,0: disallow 1: allow
hasContentWarning,has Content Warning,If the card marked by Wizards of the Coast (opens new window) for having sensitive content. See this official article (opens new window) for more information.,integer,"0: doesn't have 1: has sensitve content or Wizards of the Coast
commonsense evidence:
Cards with this property may have missing or degraded properties and values. "
hasFoil,has Foil,If the card can be found in foil,integer,0: cannot be found 1: can be found
hasNonFoil,has Non Foil,If the card can be found in non-foil,integer,0: cannot be found 1: can be found
isAlternative,is Alternative,If the card is an alternate variation to an original printing,integer,0: is not 1: is
isFullArt,is Full Art,If the card has full artwork.,integer,"0: doesn't have, 1: has full artwork"
isOnlineOnly,is Online Only,If the card is only available in online game variations.,integer,0: is not 1: is
isOversized,is Oversized,If the card is oversized.,integer,0: is not 1: is
isPromo,is Promotion,If the card is a promotional printing.,integer,0: is not 1: is
isReprint,is Reprint,If the card has been reprinted.,integer,0: has not 1: has not been
isReserved,is Reserved,If the card is on the Magic: The Gathering Reserved List (opens new window),integer,"If the card is on the Magic, it will appear in The Gathering Reserved List"
isStarter,is Starter,If the card is found in a starter deck such as Planeswalker/Brawl decks.,integer,0: is not 1: is
isStorySpotlight,is Story Spotlight,If the card is a Story Spotlight card.,integer,0: is not 1: is
isTextless,is Text less,If the card does not have a text box.,integer,"commonsense evidence:
0: has a text box;
1: doesn't have a text box;"
isTimeshifted,is Time shifted,If the card is time shifted,integer,"commonsense evidence:
If the card is ""timeshifted"", a feature of certain sets where a card will have a different frameVersion."
keywords,,A list of keywords found on the card.,text,
layout,,"The type of card layout. For a token card, this will be ""token""",text,
leadershipSkills,leadership Skills,A list of formats the card is legal to be a commander in,text,
life,,The starting life total modifier. A plus or minus character precedes an integer.,text,
loyalty,,The starting loyalty value of the card.,text,"Used only on cards with ""Planeswalker"" in its types. empty means unkown"
manaCost,mana Cost ,The mana cost of the card wrapped in brackets for each value.,text,"commonsense evidence:
manaCost is unconverted mana cost"
mcmId,,,text,NOT USEFUL
mcmMetaId,,,text,NOT USEFUL
mtgArenaId,,,text,NOT USEFUL
mtgjsonV4Id,,,text,NOT USEFUL
mtgoFoilId,,,text,NOT USEFUL
mtgoId,,,text,NOT USEFUL
multiverseId,,,text,NOT USEFUL
name,,The name of the card.,text,"Cards with multiple faces, like ""Split"" and ""Meld"" cards are given a delimiter."
number,,The number of the card,text,
originalReleaseDate,,original Release Date,text,"The original release date in ISO 8601(opens new window) format for a promotional card printed outside of a cycle window, such as Secret Lair Drop promotions."
originalText,,original Text,text,The text on the card as originally printed.
originalType,,original Type,text,The type of the card as originally printed. Includes any supertypes and subtypes.
otherFaceIds,,other Face Ids,text,"A list of card UUID's to this card's counterparts, such as transformed or melded faces."
power,,The power of the card.,text,"commonsense evidence:
∞ means infinite power
null or * refers to unknown power"
printings,,"A list of set printing codes the card was printed in, formatted in uppercase.",text,
promoTypes,promo Types,A list of promotional types for a card.,text,"""arenaleague"", ""boosterfun"", ""boxtopper"", ""brawldeck"", ""bundle"", ""buyabox"", ""convention"", ""datestamped"", ""draculaseries"", ""draftweekend"", ""duels"", ""event"", ""fnm"", ""gameday"", ""gateway"", ""giftbox"", ""gilded"", ""godzillaseries"", ""instore"", ""intropack"", ""jpwalker"", ""judgegift"", ""league"", ""mediainsert"", ""neonink"", ""openhouse"", ""planeswalkerstamped"", ""playerrewards"", ""playpromo"", ""premiereshop"", ""prerelease"", ""promopack"", ""release"", ""setpromo"", ""stamped"", ""textured"", ""themepack"", ""thick"", ""tourney"", ""wizardsplaynetwork"""
purchaseUrls,purchase Urls,Links that navigate to websites where the card can be purchased.,text,
rarity,,The card printing rarity.,text,
scryfallId,,,text,NOT USEFUL
scryfallIllustrationId,,,text,NOT USEFUL
scryfallOracleId,,,text,NOT USEFUL
setCode,Set Code,The set printing code that the card is from.,text,
side,,The identifier of the card side. ,text,"Used on cards with multiple faces on the same card.
commonsense evidence:
if this value is empty, then it means this card doesn't have multiple faces on the same card."
subtypes,,A list of card subtypes found after em-dash.,text,
supertypes,super types,A list of card supertypes found before em-dash.,text,"commonsense evidence:
list of all types should be the union of subtypes and supertypes"
tcgplayerProductId,tcg player ProductId,,text,
text,,The rules text of the card.,text,
toughness,,The toughness of the card.,text,
type,,"The type of the card as visible, including any supertypes and subtypes.",text,"""Artifact"", ""Card"", ""Conspiracy"", ""Creature"", ""Dragon"", ""Dungeon"", ""Eaturecray"", ""Elemental"", ""Elite"", ""Emblem"", ""Enchantment"", ""Ever"", ""Goblin"", ""Hero"", ""Instant"", ""Jaguar"", ""Knights"", ""Land"", ""Phenomenon"", ""Plane"", ""Planeswalker"", ""Scariest"", ""Scheme"", ""See"", ""Sorcery"", ""Sticker"", ""Summon"", ""Token"", ""Tribal"", ""Vanguard"", ""Wolf"", ""You’ll"", ""instant"""
types,,"A list of all card types of the card, including Un‑sets and gameplay variants.",text,
uuid,,The universal unique identifier (v5) generated by MTGJSON. Each entry is unique.,text,NOT USEFUL
variations,,,text,
watermark,,The name of the watermark on the card.,text,

Description file of table set_translations (set_translations.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,unique id identifying this set,integer,
language,,language of this card,text,
setCode,set code,the set code for this set,text,
translation,,translation of this card,text,

Declared schema of table sets:
CREATE TABLE "sets"
(
    id               INTEGER           not null
        primary key autoincrement,
    baseSetSize      INTEGER,
    block            TEXT,
    booster          TEXT,
    code             TEXT              not null
        unique,
    isFoilOnly       INTEGER default 0 not null,
    isForeignOnly    INTEGER default 0 not null,
    isNonFoilOnly    INTEGER default 0 not null,
    isOnlineOnly     INTEGER default 0 not null,
    isPartialPreview INTEGER default 0 not null,
    keyruneCode      TEXT,
    mcmId            INTEGER,
    mcmIdExtras      INTEGER,
    mcmName          TEXT,
    mtgoCode         TEXT,
    name             TEXT,
    parentCode       TEXT,
    releaseDate      DATE,
    tcgplayerGroupId INTEGER,
    totalSetSize     INTEGER,
    type             TEXT
)
5 sample rows of table sets (id, baseSetSize, block, booster, code, isFoilOnly, isForeignOnly, isNonFoilOnly, isOnlineOnly, isPartialPreview, keyruneCode, mcmId, mcmIdExtras, mcmName, mtgoCode, name, parentCode, releaseDate, tcgplayerGroupId, totalSetSize, first 20 of 21 columns):
('1', '383', 'Core Set', "{'default': {'boosters': [{'contents': {", '10E', '0', '0', '0', '0', '0', '10E', '74', NULL, 'Tenth Edition', '10E', 'Tenth Edition', NULL, '2007-07-13', '1', '508')
('2', '302', 'Core Set', "{'default': {'boosters': [{'contents': {", '2ED', '0', '0', '1', '0', '0', '2ED', NULL, NULL, NULL, NULL, 'Unlimited Edition', NULL, '1993-12-01', '115', '302')
('3', '332', NULL, "{'default': {'boosters': [{'contents': {", '2XM', '0', '0', '0', '0', '0', '2XM', '3204', '3209', 'Double Masters', '2XM', 'Double Masters', NULL, '2020-08-07', '2655', '384')
('4', '306', 'Core Set', "{'default': {'boosters': [{'contents': {", '3ED', '0', '0', '1', '0', '0', '3ED', NULL, NULL, NULL, NULL, 'Revised Edition', NULL, '1994-04-01', '97', '306')
('5', '378', NULL, NULL, '4BB', '0', '1', '0', '0', '0', '4ED', NULL, NULL, NULL, NULL, 'Fourth Edition Foreign Black Border', NULL, '1995-04-01', NULL, '378')

Declared schema of table cards:
CREATE TABLE "cards"
(
    id                      INTEGER           not null
        primary key autoincrement,
    artist                  TEXT,
    asciiName               TEXT,
    availability            TEXT,
    borderColor             TEXT,
    cardKingdomFoilId       TEXT,
    cardKingdomId           TEXT,
    colorIdentity           TEXT,
    colorIndicator          TEXT,
    colors                  TEXT,
    convertedManaCost       REAL,
    duelDeck                TEXT,
    edhrecRank              INTEGER,
    faceConvertedManaCost   REAL,
    faceName                TEXT,
    flavorName              TEXT,
    flavorText              TEXT,
    frameEffects            TEXT,
    frameVersion            TEXT,
    hand                    TEXT,
    hasAlternativeDeckLimit INTEGER default 0 not null,
    hasContentWarning       INTEGER default 0 not null,
    hasFoil                 INTEGER default 0 not null,
    hasNonFoil              INTEGER default 0 not null,
    isAlternative           INTEGER default 0 not null,
    isFullArt               INTEGER default 0 not null,
    isOnlineOnly            INTEGER default 0 not null,
    isOversized             INTEGER default 0 not null,
    isPromo                 INTEGER default 0 not null,
    isReprint               INTEGER default 0 not null,
    isReserved              INTEGER default 0 not null,
    isStarter               INTEGER default 0 not null,
    isStorySpotlight        INTEGER default 0 not null,
    isTextless              INTEGER default 0 not null,
    isTimeshifted           INTEGER default 0 not null,
    keywords                TEXT,
    layout                  TEXT,
    leadershipSkills        TEXT,
    life                    TEXT,
    loyalty                 TEXT,
    manaCost                TEXT,
    mcmId                   TEXT,
    mcmMetaId               TEXT,
    mtgArenaId              TEXT,
    mtgjsonV4Id             TEXT,
    mtgoFoilId              TEXT,
    mtgoId                  TEXT,
    multiverseId            TEXT,
    name                    TEXT,
    number                  TEXT,
    originalReleaseDate     TEXT,
    originalText            TEXT,
    originalType            TEXT,
    otherFaceIds            TEXT,
    power                   TEXT,
    printings               TEXT,
    promoTypes              TEXT,
    purchaseUrls            TEXT,
    rarity                  TEXT,
    scryfallId              TEXT,
    scryfallIllustrationId  TEXT,
    scryfallOracleId        TEXT,
    setCode                 TEXT,
    side                    TEXT,
    subtypes                TEXT,
    supertypes              TEXT,
    tcgplayerProductId      TEXT,
    text                    TEXT,
    toughness               TEXT,
    type                    TEXT,
    types                   TEXT,
    uuid                    TEXT              not null
        unique,
    variations              TEXT,
    watermark               TEXT
)
5 sample rows of table cards (id, artist, asciiName, availability, borderColor, cardKingdomFoilId, cardKingdomId, colorIdentity, colorIndicator, colors, convertedManaCost, duelDeck, edhrecRank, faceConvertedManaCost, faceName, flavorName, flavorText, frameEffects, frameVersion, hand, first 20 of 74 columns):
('1', 'Pete Venters', NULL, 'mtgo,paper', 'black', NULL, '122719', 'W', NULL, 'W', '7.0', NULL, '15650', NULL, NULL, NULL, NULL, NULL, '2003', NULL)
('2', 'Volkan Baǵa', NULL, 'mtgo,paper', 'black', NULL, '122720', 'W', NULL, 'W', '5.0', NULL, '12702', NULL, NULL, NULL, 'Every tear shed is a drop of immortality', NULL, '2003', NULL)
('3', 'Justin Sweet', NULL, 'mtgo,paper', 'black', NULL, '122725', 'W', NULL, 'W', '4.0', NULL, '11081', NULL, NULL, NULL, NULL, NULL, '2003', NULL)
('4', 'Matthew D. Wilson', NULL, 'mtgo,paper', 'black', '123094', '122726', 'W', NULL, 'W', '4.0', NULL, '12901', NULL, NULL, NULL, 'The perfect antidote for a tightly packe', NULL, '2003', NULL)
('5', 'Rebecca Guay', NULL, 'mtgo,paper', 'black', '123095', '122727', 'W', NULL, 'W', '1.0', NULL, '3988', NULL, NULL, NULL, 'Life is measured in inches. To a healer,', NULL, '2003', NULL)

Data profile of cards.setCode (declared type TEXT): 56822 rows, 0 NULL, 536 distinct values, minimum '10E', maximum 'ZNR'; most frequent values: 'MB1' (1700), 'PRM' (1362), 'PSAL' (725), 'CMR' (720), '10E' (508), 'JMP' (496), '5ED' (459), 'ELD' (457), 'ZNR' (445), 'KHM' (438), 'M21' (397), 'IKO' (388)

Data profile of set_translations.setCode (declared type TEXT): 1210 rows, 0 NULL, 121 distinct values, minimum '10E', maximum 'WTH'; most frequent values: 'WTH' (10), 'WAR' (10), 'V16' (10), 'V15' (10), 'V14' (10), 'V13' (10), 'V12' (10), 'V11' (10), 'V10' (10), 'V09' (10), 'USG' (10), 'ULG' (10)

Data profile of sets.name (declared type TEXT): 551 rows, 0 NULL, 551 distinct values, minimum '15th Anniversary Cards', maximum 'Zendikar Rising Substitute Cards'; most frequent values: 'Zendikar Rising Substitute Cards' (1), 'Zendikar Rising Promos' (1), 'Zendikar Rising Minigames' (1), 'Zendikar Rising Expeditions' (1), 'Zendikar Rising Commander' (1), 'Zendikar Rising Art Series' (1), 'Zendikar Rising' (1), 'Zendikar Promos' (1), 'Zendikar Expeditions' (1), 'Zendikar' (1), 'XLN Treasure Chest' (1), 'XLN Standard Showdown' (1)
```

**Decision:** correct

**Reason (optional):**

---

## 87

**Statement:** degree of thrombosis

**About:** column Thrombosis of table Examination in database thrombosis_prediction

**Evidence:**

```text
Source passage cited: column: Thrombosis
description: degree of thrombosis
data format: integer
value description: 0: negative (no thrombosis)
1: positive (the most severe one)
2: positive (severe)3: positive (mild)

Description file of table Examination (Examination.csv):
original_column_name,column_name,column_description,data_format,value_description
ID,,identification of the patient,integer,
Examination Date,,Examination Date,date ,
aCL IgG,anti-Cardiolipin antibody (IgG) ,anti-Cardiolipin antibody (IgG) concentration,real,
aCL IgM,anti-Cardiolipin antibody (IgM) ,anti-Cardiolipin antibody (IgM) concentration,real,
ANA,anti-nucleus antibody ,anti-nucleus antibody concentration,integer,
ANA Pattern,pattern observed in the sheet of ANA examination,pattern observed in the sheet of ANA examination,text,
aCL IgA,anti-Cardiolipin antibody (IgA) concentration,anti-Cardiolipin antibody (IgA) concentration,integer,
Diagnosis,,disease names,text,
KCT,measure of degree of coagulation,measure of degree of coagulation,text,"+: positive

-: negative"
RVVT,measure of degree of coagulation,measure of degree of coagulation,text,"+: positive

-: negative"
LAC,measure of degree of coagulation,measure of degree of coagulation,text,"+: positive

-: negative"
Symptoms,,other symptoms observed,text,
Thrombosis,,degree of thrombosis,integer,"0: negative (no thrombosis)
1: positive (the most severe one)
2: positive (severe)3: positive (mild)"

Data profile of Examination.Thrombosis (declared type INTEGER): 106 rows, 0 NULL, 4 distinct values, minimum '0', maximum '3'; most frequent values: '0' (94), '1' (8), '2' (3), '3' (1)
```

**Decision:** correct

**Reason (optional):**

---

## 88

**Statement:** Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. AnswerCount is a count of answers per post, so summing over posts gives the total number of answers.

**About:** column AnswerCount of table posts in database codebase_community

**Evidence:**

```text
Source passage cited: CREATE TABLE posts
(
    Id                    INTEGER          not null UNIQUE
        primary key,
    PostTypeId            INTEGER          null,
    AcceptedAnswerId      INTEGER          null,
    CreaionDate           DATETIME     null,
    Score                 INTEGER          null,
    ViewCount             INTEGER          null,
    Body                  TEXT     null,
    OwnerUserId           INTEGER          null,
    LasActivityDate       DATETIME     null,
    Title                 TEXT null,
    Tags                  TEXT null,
    AnswerCount           INTEGER          null,
    CommentCount          INTEGER          null,
    FavoriteCount         INTEGER          null,
    LastEditorUserId      INTEGER          null,
    LastEditDate          DATETIME     null,
    CommunityOwnedDate    DATETIME    null,
    ParentId              INTEGER          null,
    ClosedDate            DATETIME     null,
    OwnerDisplayName      TEXT null,
    LastEditorDisplayName TEXT null,
        foreign key (LastEditorUserId) references users (Id)
            on update cascade on delete cascade,
        foreign key (OwnerUserId) references users (Id)
            on update cascade on delete cascade,
        foreign key (ParentId) references posts (Id)
            on update cascade on delete cascade
)

Description file of table posts (posts.csv):
original_column_name,column_name,column_description,data_format,value_description
Id,,the post id,integer,
PostTypeId,Post Type Id,the id of the post type,integer,
AcceptedAnswerId,Accepted Answer Id,the accepted answer id of the post ,integer,
CreaionDate,Creation Date,the creation date of the post,datetime,
Score,,the score of the post,integer,
ViewCount,View Count,the view count of the post,integer,"commonsense evidence:
Higher view count means the post has higher popularity"
Body,,the body of the post,text,
OwnerUserId,Owner User Id,the id of the owner user,integer,
LasActivityDate,Last Activity Date,the last activity date,datetime,
Title,,the title of the post,text,
Tags,,the tag of the post,text,
AnswerCount,Answer Count,the total number of answers of the post,integer,
CommentCount,Comment Count,the total number of comments of the post,integer,
FavoriteCount,Favorite Count,the total number of favorites of the post,integer,"commonsense evidence:
more favorite count refers to more valuable posts. "
LastEditorUserId,Last Editor User Id,the id of the last editor,integer,
LastEditDate,Last Edit Date,the last edit date,datetime,
CommunityOwnedDate,Community Owned Date,the community owned date,datetime,
ParentId,ParentId,the id of the parent post,integer,"commonsense evidence:
If the parent id is null, the post is the root post. Otherwise, the post is the child post of other post. "
ClosedDate,Closed Date,the closed date of the post,data_format,"commonsense evidence:
if ClosedDate is null or empty, it means this post is not well-finished
if CloseDate is not null or empty, it means this post has well-finished."
OwnerDisplayName,Owner Display Name,the display name of the post owner,text,
LastEditorDisplayName,Last Editor Display Name,the display name of the last editor,text,

Data profile of posts.AnswerCount (declared type INTEGER): 91966 rows, 49054 NULL, 31 distinct values, minimum '0', maximum '136'; most frequent values: '1' (17869), '0' (13911), '2' (7280), '3' (2351), '4' (818), '5' (295), '6' (148), '7' (76), '8' (63), '10' (18), '9' (17), '11' (12)
```

**Decision:** correct

**Reason (optional):**

---

## 89

**Statement:** Stored code POPLATEK PO OBRATU means issuance after transaction in account.frequency.

**About:** valueentry 'issuance after transaction' in database financial

**Evidence:**

```text
Source passage cited: column: frequency
expanded name: frequency
description: frequency of the acount
data format: text
value description: "POPLATEK MESICNE" stands for monthly issuance
"POPLATEK TYDNE" stands for weekly issuance
"POPLATEK PO OBRATU" stands for issuance after transaction

Description file of table account (account.csv):
original_column_name,column_name,column_description,data_format,value_description,
account_id,account id,the id of the account,integer,,
district_id,location of branch,location of branch,integer ,,
frequency,frequency,frequency of the acount,text,,"""POPLATEK MESICNE"" stands for monthly issuance
""POPLATEK TYDNE"" stands for weekly issuance
""POPLATEK PO OBRATU"" stands for issuance after transaction"
date,date,the creation date of the account,date,in the form YYMMDD,

Data profile of account.frequency (declared type TEXT): 4500 rows, 0 NULL, 3 distinct values, minimum 'POPLATEK MESICNE', maximum 'POPLATEK TYDNE'; most frequent values: 'POPLATEK MESICNE' (4167), 'POPLATEK TYDNE' (240), 'POPLATEK PO OBRATU' (93)
```

**Decision:** correct

**Reason (optional):**

---

## 90

**Statement:** Betting odds for a home win from bookmaker PS.

**About:** column PSH of table Match in database european_football_2

**Evidence:**

```text
Source passage cited: CREATE TABLE "Match"
(
    id               INTEGER
        primary key autoincrement,
    country_id       INTEGER
        references Country,
    league_id        INTEGER
        references League,
    season           TEXT,
    stage            INTEGER,
    date             TEXT,
    match_api_id     INTEGER
        unique,
    home_team_api_id INTEGER
        references Team (team_api_id),
    away_team_api_id INTEGER
        references Team (team_api_id),
    home_team_goal   INTEGER,
    away_team_goal   INTEGER,
    home_player_X1   INTEGER,
    home_player_X2   INTEGER,
    home_player_X3   INTEGER,
    home_player_X4   INTEGER,
    home_player_X5   INTEGER,
    home_player_X6   INTEGER,
    home_player_X7   INTEGER,
    home_player_X8   INTEGER,
    home_player_X9   INTEGER,
    home_player_X10  INTEGER,
    home_player_X11  INTEGER,
    away_player_X1   INTEGER,
    away_player_X2   INTEGER,
    away_player_X3   INTEGER,
    away_player_X4   INTEGER,
    away_player_X5   INTEGER,
    away_player_X6   INTEGER,
    away_player_X7   INTEGER,
    away_player_X8   INTEGER,
    away_player_X9   INTEGER,
    away_player_X10  INTEGER,
    away_player_X11  INTEGER,
    home_player_Y1   INTEGER,
    home_player_Y2   INTEGER,
    home_player_Y3   INTEGER,
    home_player_Y4   INTEGER,
    home_player_Y5   INTEGER,
    home_player_Y6   INTEGER,
    home_player_Y7   INTEGER,
    home_player_Y8   INTEGER,
    home_player_Y9   INTEGER,
    home_player_Y10  INTEGER,
    home_player_Y11  INTEGER,
    away_player_Y1   INTEGER,
    away_player_Y2   INTEGER,
    away_player_Y3   INTEGER,
    away_player_Y4   INTEGER,
    away_player_Y5   INTEGER,
    away_player_Y6   INTEGER,
    away_player_Y7   INTEGER,
    away_player_Y8   INTEGER,
    away_player_Y9   INTEGER,
    away_player_Y10  INTEGER,
    away_player_Y11  INTEGER,
    home_player_1    INTEGER
        references Player (player_api_id),
    home_player_2    INTEGER
        references Player (player_api_id),
    home_player_3    INTEGER
        references Player (player_api_id),
    home_player_4    INTEGER
        references Player (player_api_id),
    home_player_5    INTEGER
        references Player (player_api_id),
    home_player_6    INTEGER
        references Player (player_api_id),
    home_player_7    INTEGER
        references Player (player_api_id),
    home_player_8    INTEGER
        references Player (player_api_id),
    home_player_9    INTEGER
        references Player (player_api_id),
    home_player_10   INTEGER
        references Player (player_api_id),
    home_player_11   INTEGER
        references Player (player_api_id),
    away_player_1    INTEGER
        references Player (player_api_id),
    away_player_2    INTEGER
        references Player (player_api_id),
    away_player_3    INTEGER
        references Player (player_api_id),
    away_player_4    INTEGER
        references Player (player_api_id),
    away_player_5    INTEGER
        references Player (player_api_id),
    away_player_6    INTEGER
        references Player (player_api_id),
    away_player_7    INTEGER
        references Player (player_api_id),
    away_player_8    INTEGER
        references Player (player_api_id),
    away_player_9    INTEGER
        references Player (player_api_id),
    away_player_10   INTEGER
        references Player (player_api_id),
    away_player_11   INTEGER
        references Player (player_api_id),
    goal             TEXT,
    shoton           TEXT,
    shotoff          TEXT,
    foulcommit       TEXT,
    card             TEXT,
    "cross"          TEXT,
    corner           TEXT,
    possession       TEXT,
    B365H            REAL,
    B365D            REAL,
    B365A            REAL,
    BWH              REAL,
    BWD              REAL,
    BWA              REAL,
    IWH              REAL,
    IWD              REAL,
    IWA              REAL,
    LBH              REAL,
    LBD              REAL,
    LBA              REAL,
    PSH              REAL,
    PSD              REAL,
    PSA              REAL,
    WHH              REAL,
    WHD              REAL,
    WHA              REAL,
    SJH              REAL,
    SJD              REAL,
    SJA              REAL,
    VCH              REAL,
    VCD              REAL,
    VCA              REAL,
    GBH              REAL,
    GBD              REAL,
    GBA              REAL,
    BSH              REAL,
    BSD              REAL,
    BSA              REAL
)

Description file of table Match (Match.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,the unique id for matches,integer,
country_id,country id,country id,integer,
league_id,league id,league id,integer,
season,,the season of the match,text,
stage,,the stage of the match,integer,
date,,the date of the match,text,e.g. 2008-08-17 00:00:00
match_api_id,match api id,the id of the match api,integer,
home_team_api_id,home team api id,the id of the home team api,integer,
away_team_api_id,away team api id,the id of the away team api,integer,
home_team_goal,home team goal,the goal of the home team,integer,
away_team_goal,away team goal,the goal of the away team,integer,
home_player_X1,,,,
home_player_X2,,,,
home_player_X3,,,,
home_player_X4,,,,
home_player_X5,,,,
home_player_X6,,,,
home_player_X7,,,,
home_player_X8,,,,
home_player_X9,,,,
home_player_X10,,,,
home_player_X11,,,,
away_player_X1,,,,
away_player_X2,,,,
away_player_X3,,,,
away_player_X4,,,,
away_player_X5,,,,
away_player_X6,,,,
away_player_X7,,,,
away_player_X8,,,,
away_player_X9,,,,
away_player_X10,,,,
away_player_X11,,,,
home_player_Y1,,,,
home_player_Y2,,,,
home_player_Y3,,,,
home_player_Y4,,,,
home_player_Y5,,,,
home_player_Y6,,,,
home_player_Y7,,,,
home_player_Y8,,,,
home_player_Y9,,,,
home_player_Y10,,,,
home_player_Y11,,,,
away_player_Y1,,,,
away_player_Y2,,,,
away_player_Y3,,,,
away_player_Y4,,,,
away_player_Y5,,,,
away_player_Y6,,,,
away_player_Y7,,,,
away_player_Y8,,,,
away_player_Y9,,,,
away_player_Y10,,,,
away_player_Y11,,,,
home_player_1,,,,
home_player_2,,,,
home_player_3,,,,
home_player_4,,,,
home_player_5,,,,
home_player_6,,,,
home_player_7,,,,
home_player_8,,,,
home_player_9,,,,
home_player_10,,,,
home_player_11,,,,
away_player_1,,,,
away_player_2,,,,
away_player_3,,,,
away_player_4,,,,
away_player_5,,,,
away_player_6,,,,
away_player_7,,,,
away_player_8,,,,
away_player_9,,,,
away_player_10,,,,
away_player_11,,,,
goal,,the goal of the match,text,
shoton,shot on,the shot on goal of the match,text,"commonsense reasoning: 
A shot on goal is a shot that enters the goal or would have entered the goal if it had not been blocked by the goalkeeper or another defensive player.
"
shotoff,shot off,"the shot off goal of the match, which is the opposite of shot on",text,
foulcommit,foul commit,the fouls occurred in the match,text,
card,,the cards given in the match,text,
cross,,Balls sent into the opposition team's area from a wide position in the match,text,
corner,,Ball goes out of play for a corner kick in the match,text,
possession,,The duration from a player taking over the ball in the match,text,
B365H,,,,
B365D,,,,
B365A,,,,
BWH,,,,
BWD,,,,
BWA,,,,
IWH,,,,
IWD,,,,
IWA,,,,
LBH,,,,
LBD,,,,
LBA,,,,
PSH,,,,
PSD,,,,
PSA,,,,
WHH,,,,
WHD,,,,
WHA,,,,
SJH,,,,
SJD,,,,
SJA,,,,
VCH,,,,
VCD,,,,
VCA,,,,
GBH,,,,
GBD,,,,
GBA,,,,
BSH,,,,
BSD,,,,
BSA,,,,

Data profile of Match.PSH (declared type REAL): 25979 rows, 14811 NULL, 948 distinct values, minimum '1.04', maximum '36.0'; most frequent values: '1.93' (95), '1.83' (92), '1.85' (89), '1.88' (83), '1.79' (82), '2.1' (77), '1.47' (77), '2.01' (75), '2.08' (72), '1.65' (72), '2.06' (71), '2.18' (70)
```

**Decision:** unverifiable

**Reason (optional):** no information in evidence

---

## 91

**Statement:** The posts table stores all posts made in the community, including questions and answers. Each post has an identifier, a type, content, authorship, timestamps, and various counts such as score, views, answers, comments, and favorites. Posts can be linked to parent posts (for answers) and to users as owners or editors.

**About:** table 'posts' in database codebase_community

**Evidence:**

```text
Source passage cited: CREATE TABLE posts
(
    Id                    INTEGER          not null UNIQUE
        primary key,
    PostTypeId            INTEGER          null,
    AcceptedAnswerId      INTEGER          null,
    CreaionDate           DATETIME     null,
    Score                 INTEGER          null,
    ViewCount             INTEGER          null,
    Body                  TEXT     null,
    OwnerUserId           INTEGER          null,
    LasActivityDate       DATETIME     null,
    Title                 TEXT null,
    Tags                  TEXT null,
    AnswerCount           INTEGER          null,
    CommentCount          INTEGER          null,
    FavoriteCount         INTEGER          null,
    LastEditorUserId      INTEGER          null,
    LastEditDate          DATETIME     null,
    CommunityOwnedDate    DATETIME    null,
    ParentId              INTEGER          null,
    ClosedDate            DATETIME     null,
    OwnerDisplayName      TEXT null,
    LastEditorDisplayName TEXT null,
        foreign key (LastEditorUserId) references users (Id)
            on update cascade on delete cascade,
        foreign key (OwnerUserId) references users (Id)
            on update cascade on delete cascade,
        foreign key (ParentId) references posts (Id)
            on update cascade on delete cascade
)

Description file of table posts (posts.csv):
original_column_name,column_name,column_description,data_format,value_description
Id,,the post id,integer,
PostTypeId,Post Type Id,the id of the post type,integer,
AcceptedAnswerId,Accepted Answer Id,the accepted answer id of the post ,integer,
CreaionDate,Creation Date,the creation date of the post,datetime,
Score,,the score of the post,integer,
ViewCount,View Count,the view count of the post,integer,"commonsense evidence:
Higher view count means the post has higher popularity"
Body,,the body of the post,text,
OwnerUserId,Owner User Id,the id of the owner user,integer,
LasActivityDate,Last Activity Date,the last activity date,datetime,
Title,,the title of the post,text,
Tags,,the tag of the post,text,
AnswerCount,Answer Count,the total number of answers of the post,integer,
CommentCount,Comment Count,the total number of comments of the post,integer,
FavoriteCount,Favorite Count,the total number of favorites of the post,integer,"commonsense evidence:
more favorite count refers to more valuable posts. "
LastEditorUserId,Last Editor User Id,the id of the last editor,integer,
LastEditDate,Last Edit Date,the last edit date,datetime,
CommunityOwnedDate,Community Owned Date,the community owned date,datetime,
ParentId,ParentId,the id of the parent post,integer,"commonsense evidence:
If the parent id is null, the post is the root post. Otherwise, the post is the child post of other post. "
ClosedDate,Closed Date,the closed date of the post,data_format,"commonsense evidence:
if ClosedDate is null or empty, it means this post is not well-finished
if CloseDate is not null or empty, it means this post has well-finished."
OwnerDisplayName,Owner Display Name,the display name of the post owner,text,
LastEditorDisplayName,Last Editor Display Name,the display name of the last editor,text,

Declared schema of table posts:
CREATE TABLE posts
(
    Id                    INTEGER          not null UNIQUE
        primary key,
    PostTypeId            INTEGER          null,
    AcceptedAnswerId      INTEGER          null,
    CreaionDate           DATETIME     null,
    Score                 INTEGER          null,
    ViewCount             INTEGER          null,
    Body                  TEXT     null,
    OwnerUserId           INTEGER          null,
    LasActivityDate       DATETIME     null,
    Title                 TEXT null,
    Tags                  TEXT null,
    AnswerCount           INTEGER          null,
    CommentCount          INTEGER          null,
    FavoriteCount         INTEGER          null,
    LastEditorUserId      INTEGER          null,
    LastEditDate          DATETIME     null,
    CommunityOwnedDate    DATETIME    null,
    ParentId              INTEGER          null,
    ClosedDate            DATETIME     null,
    OwnerDisplayName      TEXT null,
    LastEditorDisplayName TEXT null,
        foreign key (LastEditorUserId) references users (Id)
            on update cascade on delete cascade,
        foreign key (OwnerUserId) references users (Id)
            on update cascade on delete cascade,
        foreign key (ParentId) references posts (Id)
            on update cascade on delete cascade
)
5 sample rows of table posts (Id, PostTypeId, AcceptedAnswerId, CreaionDate, Score, ViewCount, Body, OwnerUserId, LasActivityDate, Title, Tags, AnswerCount, CommentCount, FavoriteCount, LastEditorUserId, LastEditDate, CommunityOwnedDate, ParentId, ClosedDate, OwnerDisplayName, first 20 of 21 columns):
('1', '1', '15', '2010-07-19 19:12:12.0', '23', '1278', '<p>How should I elicit prior distributio', '8', '2010-09-15 21:08:26.0', 'Eliciting priors from experts', '<bayesian><prior><elicitation>', '5', '1', '14', NULL, NULL, NULL, NULL, NULL, NULL)
('2', '1', '59', '2010-07-19 19:12:57.0', '22', '8198', '<p>In many different statistical methods', '24', '2012-11-12 09:21:54.0', 'What is normality?', '<distributions><normality>', '7', '1', '8', '88', '2010-08-07 17:56:44.0', NULL, NULL, NULL, NULL)
('3', '1', '5', '2010-07-19 19:13:28.0', '54', '3613', '<p>What are some valuable Statistical An', '18', '2013-05-27 14:48:36.0', 'What are some valuable Statistical Analy', '<software><open-source>', '19', '4', '36', '183', '2011-02-12 05:50:03.0', '2010-07-19 19:13:28.0', NULL, NULL, NULL)
('4', '1', '135', '2010-07-19 19:13:31.0', '13', '5224', '<p>I have two groups of data.  Each with', '23', '2010-09-08 03:00:19.0', 'Assessing the significance of difference', '<distributions><statistical-significance', '5', '2', '2', NULL, NULL, NULL, NULL, NULL, NULL)
('5', '2', NULL, '2010-07-19 19:14:43.0', '81', NULL, '<p>The R-project</p>\n\n<p><a href="http:/', '23', '2010-07-19 19:21:15.0', NULL, NULL, NULL, '3', NULL, '23', '2010-07-19 19:21:15.0', '2010-07-19 19:14:43.0', '3', NULL, NULL)
```

**Decision:** correct

**Reason (optional):**

---

## 92

**Statement:** Stored code o means oxygen in atom.element.

**About:** valueentry 'oxygen' in database toxicology

**Evidence:**

```text
Source passage cited: column: element
description: the element of the toxicology
data format: text
value description: • cl: chlorine
• c: carbon
• h: hydrogen
• o: oxygen
• s: sulfur
• n: nitrogen
• p: phosphorus
• na: sodium
• br: bromine
• f: fluorine
• i: iodine
• sn: Tin
• pb: lead
• te: tellurium
• ca: Calcium

Description file of table atom (atom.csv):
original_column_name,column_name,column_description,data_format,value_description
atom_id,atom id,the unique id of atoms,text,
molecule_id,molecule id,identifying the molecule to which the atom belongs,text,"commonsense evidence:
TRXXX_i represents ith atom of molecule TRXXX"
element,,the element of the toxicology ,text,"• cl: chlorine
• c: carbon
• h: hydrogen
• o: oxygen
• s: sulfur
• n: nitrogen
• p: phosphorus
• na: sodium
• br: bromine
• f: fluorine
• i: iodine
• sn: Tin
• pb: lead
• te: tellurium
• ca: Calcium"

Data profile of atom.element (declared type TEXT): 9111 rows, 0 NULL, 18 distinct values, minimum 'br', maximum 'zn'; most frequent values: 'h' (4034), 'c' (3433), 'o' (737), 'n' (373), 'cl' (317), 's' (94), 'br' (46), 'na' (32), 'p' (23), 'f' (10), 'i' (3), 'sn' (2)
```

**Decision:** correct

**Reason (optional):**

---

## 93

**Statement:** The city of the physical location of the school, district, or administrative authority.

**About:** column City of table schools in database california_schools

**Evidence:**

```text
Source passage cited: CREATE TABLE schools
(
    CDSCode     TEXT not null
        primary key,
    NCESDist    TEXT  null,
    NCESSchool  TEXT  null,
    StatusType  TEXT  not null,
    County      TEXT not null,
    District    TEXT not null,
    School      TEXT null,
    Street      TEXT null,
    StreetAbr   TEXT null,
    City        TEXT null,
    Zip         TEXT null,
    State       TEXT  null,
    MailStreet  TEXT null,
    MailStrAbr  TEXT null,
    MailCity    TEXT null,
    MailZip     TEXT null,
    MailState   TEXT  null,
    Phone       TEXT null,
    Ext         TEXT  null,
    Website     TEXT null,
    OpenDate    DATE        null,
    ClosedDate  DATE        null,
    Charter     INTEGER    null,
    CharterNum  TEXT  null,
    FundingType TEXT null,
    DOC         TEXT  not null,
    DOCType     TEXT not null,
    SOC         TEXT  null,
    SOCType     TEXT null,
    EdOpsCode   TEXT  null,
    EdOpsName   TEXT null,
    EILCode     TEXT  null,
    EILName     TEXT null,
    GSoffered   TEXT null,
    GSserved    TEXT  null,
    Virtual     TEXT  null,
    Magnet      INTEGER   null,
    Latitude    REAL      null,
    Longitude   REAL      null,
    AdmFName1   TEXT null,
    AdmLName1   TEXT null,
    AdmEmail1   TEXT null,
    AdmFName2   TEXT null,
    AdmLName2   TEXT null,
    AdmEmail2   TEXT null,
    AdmFName3   TEXT  null,
    AdmLName3   TEXT null,
    AdmEmail3   TEXT null,
    LastUpdate  DATE        not null
)

Description file of table schools (schools.csv):
original_column_name,column_name,column_description,data_format,value_description
CDSCode,CDSCode,CDSCode,text,
NCESDist,National Center for Educational Statistics school district identification number,"This field represents the 7-digit National Center for Educational Statistics (NCES) school district identification number. The first 2 digits identify the state and the last 5 digits identify the school district. Combined, they make a unique 7-digit ID for each school district.",text,
NCESSchool,National Center for Educational Statistics school identification number,This field represents the 5-digit NCES school identification number. The NCESSchool combined with the NCESDist form a unique 12-digit ID for each school.,text,
StatusType,,This field identifies the status of the district. ,text,"Definitions of the valid status types are listed below:
·       Active: The district is in operation and providing instructional services.
·       Closed: The district is not in operation and no longer providing instructional services.
·       Merged: The district has combined with another district or districts.
·       Pending: The district has not opened for operation and instructional services yet, but plans to open within the next 9–12 months."
County,,County name,text,
District,,District,text,
School,,School,text,
Street,,Street,text,
StreetAbr,street address ,"The abbreviated street address of the school, district, or administrative authority’s physical location.",text,"The abbreviated street address of the school, district, or administrative authority’s physical location. Note: Some records (primarily records of closed or retired schools) may not have data in this field."
City,,City,text,
Zip,,Zip,text,
State,,State,text,
MailStreet,,MailStreet,text,"The unabbreviated mailing address of the school, district, or administrative authority. Note: 1) Some entities (primarily closed or retired schools) may not have data in this field; 2) Many active entities have not provided a mailing street address. For your convenience we have filled the unpopulated MailStreet cells with Street data."
MailStrAbr,mailing street address ,,text,"the abbreviated mailing street address of the school, district, or administrative authority.Note: Many active entities have not provided a mailing street address. For your convenience we have filled the unpopulated MailStrAbr cells with StreetAbr data."
MailCity,mailing city,,text,"The city associated with the mailing address of the school, district, or administrative authority. Note: Many entities have not provided a mailing address city. For your convenience we have filled the unpopulated MailCity cells with City data."
MailZip,mailing zip ,,text,"The zip code associated with the mailing address of the school, district, or administrative authority. Note: Many entities have not provided a mailing address zip code. For your convenience we have filled the unpopulated MailZip cells with Zip data."
MailState,mailing state,,text,The state within the mailing address. For your convenience we have filled the unpopulated MailState cells with State data.
Phone,,Phone,text,
Ext,extension,"The phone number extension of the school, district, or administrative authority.",text,"The phone number extension of the school, district, or administrative authority."
Website,,"The website address of the school, district, or administrative authority.",text,"The website address of the school, district, or administrative authority."
OpenDate,,The date the school opened.,date,
ClosedDate,,The date the school closed.,date,
Charter,,This field identifies a charter school. ,integer,"The field is coded as follows:

·       1 = The school is a charter

·       0 = The school is not a charter"
CharterNum,,"The charter school number,",text,4-digit number assigned to a charter school.
FundingType,,Indicates the charter school funding type,text,"Values are as follows:

·       Not in CS (California School) funding model

·       Locally funded

·       Directly funded"
DOC,District Ownership Code,District Ownership Code,text,"The District Ownership Code (DOC) is the numeric code used to identify the category of the Administrative Authority.
•       00 - County Office of Education
•       02 – State Board of Education
•       03 – Statewide Benefit Charter
•       31 – State Special Schools
•       34 – Non-school Location*
•       52 – Elementary School District
•       54 – Unified School District
•       56 – High School District
•       98 – Regional Occupational Center/Program (ROC/P)
commonsense evidence:
*Only the California Education Authority has been included in the non-school location category."
DOCType,The District Ownership Code Type,The District Ownership Code Type is the text description of the DOC category.,text,(See text values in DOC field description above)
SOC,School Ownership Code,The School Ownership Code is a numeric code used to identify the type of school.,text,"•      08 - Preschool      
•       09 – Special Education Schools (Public)
•      11 – Youth Authority Facilities (CEA)
•       13 – Opportunity Schools
•       14 – Juvenile Court Schools
•       15 – Other County or District Programs
•       31 – State Special Schools
•       60 – Elementary School (Public)
•       61 – Elementary School in 1 School District (Public)
•       62 – Intermediate/Middle Schools (Public)
•       63 – Alternative Schools of Choice
•       64 – Junior High Schools (Public)
•       65 – K-12 Schools (Public)
•       66 – High Schools (Public)
•       67 – High Schools in 1 School District (Public)
•       68 – Continuation High Schools
•       69 – District Community Day Schools
•       70 – Adult Education Centers
•       98 – Regional Occupational Center/Program (ROC/P)"
SOCType,School Ownership Code Type,The School Ownership Code Type is the text description of the type of school.,text,The School Ownership Code Type is the text description of the type of school.
EdOpsCode,Education Option Code,The Education Option Code is a short text description of the type of education offered.,text,"
•      ALTSOC – Alternative School of Choice
•      COMM – County Community School
•       COMMDAY – Community Day School
•       CON – Continuation School
•       JUV – Juvenile Court School
•       OPP – Opportunity School
•       YTH – Youth Authority School
•       SSS – State Special School
•       SPEC – Special Education School
•       TRAD – Traditional
•       ROP – Regional Occupational Program
•       HOMHOS – Home and Hospital
•       SPECON – District Consortia Special Education School"
EdOpsName,Educational Option Name,Educational Option Name,text,The Educational Option Name is the long text description of the type of education being offered.
EILCode,Educational Instruction Level Code,The Educational Instruction Level Code is a short text description of the institution's type relative to the grade range served.,text,"•       A – Adult
•       ELEM – Elementary
•       ELEMHIGH – Elementary-High Combination
•       HS – High School
•       INTMIDJR – Intermediate/Middle/Junior High
•       PS – Preschool
•       UG – Ungraded"
EILName,Educational Instruction Level Name ,The Educational Instruction Level Name is the long text description of the institution’s type relative to the grade range served.,text,The Educational Instruction Level Name is the long text description of the institution’s type relative to the grade range served.
GSoffered,grade span offered,"The grade span offered is the lowest grade and the highest grade offered or supported by the school, district, or administrative authority. This field might differ from the grade span served as reported in the most recent certified California Longitudinal Pupil Achievement (CALPADS) Fall 1 data collection.",text,"For example XYZ School might display the following data:

GSoffered = P–Adult

GSserved = K–12"
GSserved,grade span served.,It is the lowest grade and the highest grade of student enrollment as reported in the most recent certified CALPADS Fall 1 data collection. Only K–12 enrollment is reported through CALPADS. This field may differ from the grade span offered.,text,"commonsense evidence:

1.     Only K–12 enrollment is reported through CALPADS

2.     Note: Special programs at independent study, alternative education, and special education schools will often exceed the typical grade span for schools of that type"
Virtual,,"This field identifies the type of virtual instruction offered by the school. Virtual instruction is instruction in which students and teachers are separated by time and/or location, and interaction occurs via computers and/or telecommunications technologies. ",text,"The field is coded as follows:

·       F = Exclusively Virtual – The school has no physical building where students meet with each other or with teachers, all instruction is virtual.

·       V = Primarily Virtual – The school focuses on a systematic program of virtual instruction but includes some physical meetings among students or with teachers.

·       C = Primarily Classroom – The school offers virtual courses but virtual instruction is not the primary means of instruction.

·       N = Not Virtual – The school does not offer any virtual instruction.

·       P = Partial Virtual – The school offers some, but not all, instruction through virtual instruction. Note: This value was retired and replaced with the Primarily Virtual and Primarily Classroom values beginning with the 2016–17 school year."
Magnet,,This field identifies whether a school is a magnet school and/or provides a magnet program. ,integer,"The field is coded as follows:

·       1 = Magnet - The school is a magnet school and/or offers a magnet program.

·       0 = Not Magnet - The school is not a magnet school and/or does not offer a magnet program.

commonsense evidence:

Note: Preschools and adult education centers do not contain a magnet school indicator."
Latitude,,"The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the equator measured north to south.",real,"The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the equator measured north to south."
Longitude,,"The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the prime meridian (Greenwich, England) measured from west to east.",real,"The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the prime meridian (Greenwich, England) measured from west to east."
AdmFName1,administrator's first name,administrator's first name,text,"The superintendent’s or principal’s first name.

commonsense evidence:

Only active and pending districts and schools will display administrator information, if applicable."
AdmLName1,administrator's last name,administrator's last name,text,"The superintendent’s or principal’s last name.

commonsense evidence:
Only active and pending districts and schools will display administrator information, if applicable."
AdmEmail1,administrator's email address,administrator's email address,text,"The superintendent’s or principal’s email address.

commonsense evidence:

Only active and pending districts and schools will display administrator information, if applicable."
AdmFName2,,,text,SAME as 1
AdmLName2,,,text,
AdmEmail2,,,text,
AdmFName3,,,text,not useful
AdmLName3,,,text,not useful
AdmEmail3,,,text,not useful
LastUpdate,,,date,when is this record updated last time

Data profile of schools.City (declared type TEXT): 17686 rows, 293 NULL, 1165 distinct values, minimum 'Acampo', maximum 'Zenia'; most frequent values: 'Los Angeles' (837), 'San Diego' (427), 'San Jose' (407), 'Sacramento' (334), 'Fresno' (277), 'Oakland' (254), 'San Francisco' (253), 'Bakersfield' (203), 'Stockton' (198), 'Riverside' (122), 'Santa Ana' (121), 'San Bernardino' (119)
```

**Decision:** correct

**Reason (optional):**

---

## 94

**Statement:** Stored code 0 means cannot be found in cards.hasNonFoil.

**About:** valueentry 'cannot be found' in database card_games

**Evidence:**

```text
Source passage cited: column: hasNonFoil
expanded name: has Non Foil
description: If the card can be found in non-foil
data format: integer
value description: 0: cannot be found 1: can be found

Description file of table cards (cards.csv):
original_column_name,column_name,column_description,data_format,value_description
id,unique id number identifying the cards,,integer,
artist,,The name of the artist that illustrated the card art.,text,
asciiName,ascii Name,The ASCII(opens new window) (Basic/128) code formatted card name with no special unicode characters.,text,
availability,,A list of the card's available printing types.,text,"""arena"", ""dreamcast"", ""mtgo"", ""paper"", ""shandalar"""
borderColor,border Color,The color of the card border.,text,"""black"", ""borderless"", ""gold"", ""silver"", ""white"""
cardKingdomFoilId,card Kingdom Foil Id,card Kingdom Foil Id,text,"commonsense evidence:
cardKingdomFoilId, when paired with cardKingdomId that is not Null, is incredibly powerful. "
cardKingdomId,card Kingdom Id,card Kingdom Id,text,A list of all the colors in the color indicator
colorIdentity,color Identity,"A list of all the colors found in manaCost, colorIndicator, and text",text,
colorIndicator,color Indicator,A list of all the colors in the color indicator (The symbol prefixed to a card's types).,text,
colors,,A list of all the colors in manaCost and colorIndicator. ,text,"Some cards may not have values, such as cards with ""Devoid"" in its text."
convertedManaCost,converted Mana Cost,The converted mana cost of the card. Use the manaValue property.,real,"if value is higher, it means that this card cost more converted mana "
duelDeck,duel Deck,The indicator for which duel deck the card is in.,text,
edhrecRank,rec Rank in edh,The card rank on EDHRec,integer,
faceConvertedManaCost,face Converted Mana Cost,The converted mana cost or mana value for the face for either half or part of the card. ,real,"if value is higher, it means that this card cost more converted mana for the face"
faceName,face Name,The name on the face of the card.,text,
flavorName,flavor Name,The promotional card name printed above the true card name on special cards that has no game function.,text,The promotional card name printed above the true card name on special cards that has no game function.
flavorText,flavor Text,The italicized text found below the rules text that has no game function.,text,The italicized text found below the rules text that has no game function.
frameEffects,frame Effects,The visual frame effects.,text,"""colorshifted"", ""companion"", ""compasslanddfc"", ""devoid"", ""draft"", ""etched"", ""extendedart"", ""fullart"", ""inverted"", ""legendary"", ""lesson"", ""miracle"", ""mooneldrazidfc"", ""nyxtouched"", ""originpwdfc"", ""showcase"", ""snow"", ""sunmoondfc"", ""textless"", ""tombstone"", ""waxingandwaningmoondfc"""
frameVersion,frame Version,The version of the card frame style.,text,"""1993"", ""1997"", ""2003"", ""2015"", ""future"""
hand,,The starting maximum hand size total modifier. ,text,"A + or - character precedes an integer. 
commonsense evidence:
positive maximum hand size: +1, +2, ....
negative maximum hand size: -1, ....
neural maximum hand size: 0...."
hasAlternativeDeckLimit,has Alternative Deck Limit,If the card allows a value other than 4 copies in a deck.,integer,0: disallow 1: allow
hasContentWarning,has Content Warning,If the card marked by Wizards of the Coast (opens new window) for having sensitive content. See this official article (opens new window) for more information.,integer,"0: doesn't have 1: has sensitve content or Wizards of the Coast
commonsense evidence:
Cards with this property may have missing or degraded properties and values. "
hasFoil,has Foil,If the card can be found in foil,integer,0: cannot be found 1: can be found
hasNonFoil,has Non Foil,If the card can be found in non-foil,integer,0: cannot be found 1: can be found
isAlternative,is Alternative,If the card is an alternate variation to an original printing,integer,0: is not 1: is
isFullArt,is Full Art,If the card has full artwork.,integer,"0: doesn't have, 1: has full artwork"
isOnlineOnly,is Online Only,If the card is only available in online game variations.,integer,0: is not 1: is
isOversized,is Oversized,If the card is oversized.,integer,0: is not 1: is
isPromo,is Promotion,If the card is a promotional printing.,integer,0: is not 1: is
isReprint,is Reprint,If the card has been reprinted.,integer,0: has not 1: has not been
isReserved,is Reserved,If the card is on the Magic: The Gathering Reserved List (opens new window),integer,"If the card is on the Magic, it will appear in The Gathering Reserved List"
isStarter,is Starter,If the card is found in a starter deck such as Planeswalker/Brawl decks.,integer,0: is not 1: is
isStorySpotlight,is Story Spotlight,If the card is a Story Spotlight card.,integer,0: is not 1: is
isTextless,is Text less,If the card does not have a text box.,integer,"commonsense evidence:
0: has a text box;
1: doesn't have a text box;"
isTimeshifted,is Time shifted,If the card is time shifted,integer,"commonsense evidence:
If the card is ""timeshifted"", a feature of certain sets where a card will have a different frameVersion."
keywords,,A list of keywords found on the card.,text,
layout,,"The type of card layout. For a token card, this will be ""token""",text,
leadershipSkills,leadership Skills,A list of formats the card is legal to be a commander in,text,
life,,The starting life total modifier. A plus or minus character precedes an integer.,text,
loyalty,,The starting loyalty value of the card.,text,"Used only on cards with ""Planeswalker"" in its types. empty means unkown"
manaCost,mana Cost ,The mana cost of the card wrapped in brackets for each value.,text,"commonsense evidence:
manaCost is unconverted mana cost"
mcmId,,,text,NOT USEFUL
mcmMetaId,,,text,NOT USEFUL
mtgArenaId,,,text,NOT USEFUL
mtgjsonV4Id,,,text,NOT USEFUL
mtgoFoilId,,,text,NOT USEFUL
mtgoId,,,text,NOT USEFUL
multiverseId,,,text,NOT USEFUL
name,,The name of the card.,text,"Cards with multiple faces, like ""Split"" and ""Meld"" cards are given a delimiter."
number,,The number of the card,text,
originalReleaseDate,,original Release Date,text,"The original release date in ISO 8601(opens new window) format for a promotional card printed outside of a cycle window, such as Secret Lair Drop promotions."
originalText,,original Text,text,The text on the card as originally printed.
originalType,,original Type,text,The type of the card as originally printed. Includes any supertypes and subtypes.
otherFaceIds,,other Face Ids,text,"A list of card UUID's to this card's counterparts, such as transformed or melded faces."
power,,The power of the card.,text,"commonsense evidence:
∞ means infinite power
null or * refers to unknown power"
printings,,"A list of set printing codes the card was printed in, formatted in uppercase.",text,
promoTypes,promo Types,A list of promotional types for a card.,text,"""arenaleague"", ""boosterfun"", ""boxtopper"", ""brawldeck"", ""bundle"", ""buyabox"", ""convention"", ""datestamped"", ""draculaseries"", ""draftweekend"", ""duels"", ""event"", ""fnm"", ""gameday"", ""gateway"", ""giftbox"", ""gilded"", ""godzillaseries"", ""instore"", ""intropack"", ""jpwalker"", ""judgegift"", ""league"", ""mediainsert"", ""neonink"", ""openhouse"", ""planeswalkerstamped"", ""playerrewards"", ""playpromo"", ""premiereshop"", ""prerelease"", ""promopack"", ""release"", ""setpromo"", ""stamped"", ""textured"", ""themepack"", ""thick"", ""tourney"", ""wizardsplaynetwork"""
purchaseUrls,purchase Urls,Links that navigate to websites where the card can be purchased.,text,
rarity,,The card printing rarity.,text,
scryfallId,,,text,NOT USEFUL
scryfallIllustrationId,,,text,NOT USEFUL
scryfallOracleId,,,text,NOT USEFUL
setCode,Set Code,The set printing code that the card is from.,text,
side,,The identifier of the card side. ,text,"Used on cards with multiple faces on the same card.
commonsense evidence:
if this value is empty, then it means this card doesn't have multiple faces on the same card."
subtypes,,A list of card subtypes found after em-dash.,text,
supertypes,super types,A list of card supertypes found before em-dash.,text,"commonsense evidence:
list of all types should be the union of subtypes and supertypes"
tcgplayerProductId,tcg player ProductId,,text,
text,,The rules text of the card.,text,
toughness,,The toughness of the card.,text,
type,,"The type of the card as visible, including any supertypes and subtypes.",text,"""Artifact"", ""Card"", ""Conspiracy"", ""Creature"", ""Dragon"", ""Dungeon"", ""Eaturecray"", ""Elemental"", ""Elite"", ""Emblem"", ""Enchantment"", ""Ever"", ""Goblin"", ""Hero"", ""Instant"", ""Jaguar"", ""Knights"", ""Land"", ""Phenomenon"", ""Plane"", ""Planeswalker"", ""Scariest"", ""Scheme"", ""See"", ""Sorcery"", ""Sticker"", ""Summon"", ""Token"", ""Tribal"", ""Vanguard"", ""Wolf"", ""You’ll"", ""instant"""
types,,"A list of all card types of the card, including Un‑sets and gameplay variants.",text,
uuid,,The universal unique identifier (v5) generated by MTGJSON. Each entry is unique.,text,NOT USEFUL
variations,,,text,
watermark,,The name of the watermark on the card.,text,

Data profile of cards.hasNonFoil (declared type INTEGER): 56822 rows, 0 NULL, 2 distinct values, minimum '0', maximum '1'; most frequent values: '1' (51413), '0' (5409)
```

**Decision:** correct

**Reason (optional):**

---

## 95

**Statement:** The monthly payments for the loan, as indicated by the expanded name.

**About:** column payments of table loan in database financial

**Evidence:**

```text
Source passage cited: column: payments
expanded name: monthly payments
description: monthly payments
data format: real
value description: unit：month

Description file of table loan (loan.csv):
original_column_name,column_name,column_description,data_format,value_description
loan_id,,the id number identifying the loan data,integer,
account_id,,the id number identifying the account,integer,
date,,the date when the loan is approved,date,
amount,,approved amount,integer,unit：US dollar
duration,,loan duration,integer,unit：month
payments,monthly payments,monthly payments,real,unit：month
status,,repayment status,text,"'A' stands for contract finished, no problems;
'B' stands for contract finished, loan not paid;
'C' stands for running contract, OK so far;
'D' stands for running contract, client in debt"

Data profile of loan.payments (declared type REAL): 682 rows, 0 NULL, 577 distinct values, minimum '304.0', maximum '9910.0'; most frequent values: '3151.0' (4), '2523.0' (4), '7370.0' (3), '6484.0' (3), '5354.0' (3), '4845.0' (3), '4537.0' (3), '4363.0' (3), '3874.0' (3), '3698.0' (3), '3017.0' (3), '2779.0' (3)
```

**Decision:** correct

**Reason (optional):**

---

## 96

**Statement:** Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Volleys is a skill score on a scale, not a quantity that can be summed across players or rows.

**About:** column volleys of table Player_Attributes in database european_football_2

**Evidence:**

```text
Source passage cited: CREATE TABLE "Player_Attributes" (
	`id`	INTEGER PRIMARY KEY AUTOINCREMENT,
	`player_fifa_api_id`	INTEGER,
	`player_api_id`	INTEGER,
	`date`	TEXT,
	`overall_rating`	INTEGER,
	`potential`	INTEGER,
	`preferred_foot`	TEXT,
	`attacking_work_rate`	TEXT,
	`defensive_work_rate`	TEXT,
	`crossing`	INTEGER,
	`finishing`	INTEGER,
	`heading_accuracy`	INTEGER,
	`short_passing`	INTEGER,
	`volleys`	INTEGER,
	`dribbling`	INTEGER,
	`curve`	INTEGER,
	`free_kick_accuracy`	INTEGER,
	`long_passing`	INTEGER,
	`ball_control`	INTEGER,
	`acceleration`	INTEGER,
	`sprint_speed`	INTEGER,
	`agility`	INTEGER,
	`reactions`	INTEGER,
	`balance`	INTEGER,
	`shot_power`	INTEGER,
	`jumping`	INTEGER,
	`stamina`	INTEGER,
	`strength`	INTEGER,
	`long_shots`	INTEGER,
	`aggression`	INTEGER,
	`interceptions`	INTEGER,
	`positioning`	INTEGER,
	`vision`	INTEGER,
	`penalties`	INTEGER,
	`marking`	INTEGER,
	`standing_tackle`	INTEGER,
	`sliding_tackle`	INTEGER,
	`gk_diving`	INTEGER,
	`gk_handling`	INTEGER,
	`gk_kicking`	INTEGER,
	`gk_positioning`	INTEGER,
	`gk_reflexes`	INTEGER,
	FOREIGN KEY(`player_fifa_api_id`) REFERENCES `Player`(`player_fifa_api_id`),
	FOREIGN KEY(`player_api_id`) REFERENCES `Player`(`player_api_id`)
)

Description file of table Player_Attributes (Player_Attributes.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,the unique id for players,integer,
player_fifa_api_id,player federation international football association api id,the id of the player fifa api,integer,
player_api_id,player api id,the id of the player api,integer,
date,,date,text,e.g. 2016-02-18 00:00:00
overall_rating,,the overall rating of the player,integer,"commonsense reasoning: 
The rating is between 0-100 which is calculated by FIFA.
 Higher overall rating means the player has a stronger overall strength."
potential,,potential of the player,integer,"commonsense reasoning: 
The potential score is between 0-100 which is calculated by FIFA.
 Higher potential score means that the player has more potential"
preferred_foot,preferred foot,the player's preferred foot when attacking,text,right/ left
attacking_work_rate,attacking work rate,the player's attacking work rate,text,"commonsense reasoning: 
• high: implies that the player is going to be in all of your attack moves
• medium: implies that the player will select the attack actions he will join in
• low: remain in his position while the team attacks "
defensive_work_rate,,the player's defensive work rate,text,"commonsense reasoning: 
• high: remain in his position and defense while the team attacks 
• medium: implies that the player will select the defensive actions he will join in
• low: implies that the player is going to be in all of your attack moves instead of defensing"
crossing,,the player's crossing score ,integer,"commonsense reasoning: 
Cross is a long pass into the opponent's goal towards the header of sixth-yard teammate.
 The crossing score is between 0-100 which measures the tendency/frequency of crosses in the box.
 Higher potential score means that the player performs better in crossing actions. "
finishing,,the player's finishing rate,integer,0-100 which is calculated by FIFA
heading_accuracy,heading accuracy,the player's heading accuracy,integer,0-100 which is calculated by FIFA
short_passing,short passing,the player's short passing score,integer,0-100 which is calculated by FIFA
volleys,,the player's volley score,integer,0-100 which is calculated by FIFA
dribbling,,the player's dribbling score,integer,0-100 which is calculated by FIFA
curve,,the player's curve score,integer,0-100 which is calculated by FIFA
free_kick_accuracy,free kick accuracy,the player's free kick accuracy,integer,0-100 which is calculated by FIFA
long_passing,long passing,the player's long passing score,integer,0-100 which is calculated by FIFA
ball_control,ball control,the player's ball control score,integer,0-100 which is calculated by FIFA
acceleration,,the player's acceleration score,integer,0-100 which is calculated by FIFA
sprint_speed,sprint speed,"the player's sprint speed
",integer,0-100 which is calculated by FIFA
agility,,the player's agility,integer,0-100 which is calculated by FIFA
reactions,,the player's reactions score,integer,0-100 which is calculated by FIFA
balance,,the player's balance score,integer,0-100 which is calculated by FIFA
shot_power,shot power,the player's shot power,integer,0-100 which is calculated by FIFA
jumping,,the player's jumping score,integer,0-100 which is calculated by FIFA
stamina,,the player's stamina score,integer,0-100 which is calculated by FIFA
strength,,the player's strength score,integer,0-100 which is calculated by FIFA
long_shots,long shots,the player's long shots score,integer,0-100 which is calculated by FIFA
aggression,,the player's aggression score,integer,0-100 which is calculated by FIFA
interceptions,,the player's interceptions score,integer,0-100 which is calculated by FIFA
positioning,,"the player's 
positioning score
",integer,0-100 which is calculated by FIFA
vision,,"the player's vision score
",integer,0-100 which is calculated by FIFA
penalties,,"the player's penalties score
",integer,0-100 which is calculated by FIFA
marking,,the player's markingscore,integer,0-100 which is calculated by FIFA
standing_tackle,standing tackle,the player's standing tackle score,integer,0-100 which is calculated by FIFA
sliding_tackle,sliding tackle,the player's sliding tackle score,integer,0-100 which is calculated by FIFA
gk_diving,goalkeep diving,the player's goalkeep diving score,integer,0-100 which is calculated by FIFA
gk_handling,goalkeep handling,the player's goalkeep diving score,integer,0-100 which is calculated by FIFA
gk_kicking,goalkeep kicking,the player's goalkeep kicking score,integer,0-100 which is calculated by FIFA
gk_positioning,goalkeep positioning,the player's goalkeep positioning score,integer,0-100 which is calculated by FIFA
gk_reflexes,goalkeep reflexes,the player's goalkeep reflexes score,integer,0-100 which is calculated by FIFA

Data profile of Player_Attributes.volleys (declared type INTEGER): 183978 rows, 2713 NULL, 93 distinct values, minimum '1', maximum '93'; most frequent values: '25' (7239), '59' (4722), '58' (4387), '60' (4331), '64' (4239), '56' (4198), '63' (4144), '68' (4034), '57' (3917), '66' (3804), '65' (3791), '67' (3786)
```

**Decision:** correct

**Reason (optional):**

---

## 97

**Statement:** Documented rule: Normal range: 150 < N < 450

**About:** rule 'Normal range for fibrinogen' in database thrombosis_prediction

**Evidence:**

```text
Source passage cited: column: FG
expanded name: fibrinogen
description: fibrinogen
data format: real
value description: Commonsense evidence:

Normal range: 150 < N < 450

Description file of table Laboratory (Laboratory.csv):
original_column_name,column_name,column_description,data_format,value_description
ID,,identification of the patient,integer,
Date,,Date of the laboratory tests (YYMMDD),date,
GOT,AST glutamic oxaloacetic transaminase,AST glutamic oxaloacetic transaminase,integer,"Commonsense evidence:

Normal range: N < 60"
GPT,ALT glutamic pyruvic transaminase,ALT glutamic pyruvic transaminase,integer,"Commonsense evidence:

Normal range: N < 60"
LDH,lactate dehydrogenase,lactate dehydrogenase,integer,"Commonsense evidence:

Normal range: N < 500"
ALP,alkaliphophatase,alkaliphophatase,integer,"Commonsense evidence:

Normal range: N < 300"
TP,total protein,total protein,real,"Commonsense evidence:

Normal range: 6.0 < N < 8.5"
ALB,albumin,albumin,real,"Commonsense evidence:

Normal range: 3.5 < N < 5.5"
UA,uric acid,uric acid,real,"Commonsense evidence:

Normal range: N > 8.0 (Male)N > 6.5 (Female)"
UN,urea nitrogen,urea nitrogen,integer,"Commonsense evidence:

Normal range: N < 30"
CRE,creatinine,creatinine,real,"Commonsense evidence:

Normal range: N < 1.5"
T-BIL,total bilirubin,total bilirubin,real,"Commonsense evidence:

Normal range: N < 2.0"
T-CHO,total cholesterol,total cholesterol,integer,"Commonsense evidence:
Normal range: N < 250"
TG,triglyceride,triglyceride,integer,"Commonsense evidence:

Normal range: N < 200"
CPK,creatinine phosphokinase,creatinine phosphokinase,integer,"Commonsense evidence:
Normal range: N < 250"
GLU,blood glucose,blood glucose,integer,"Commonsense evidence:
Normal range: N < 180"
WBC,White blood cell,White blood cell,real,"Commonsense evidence:
Normal range: 3.5 < N < 9.0"
RBC,Red blood cell,Red blood cell,real,"Commonsense evidence:

Normal range: 3.5 < N < 6.0"
HGB,Hemoglobin,Hemoglobin,real,"Commonsense evidence:

Normal range: 10 < N < 17"
HCT,Hematoclit,Hematoclit,real,"Commonsense evidence:
Normal range: 29 < N < 52"
PLT,platelet,platelet,integer,"Commonsense evidence:

Normal range: 100 < N < 400"
PT,prothrombin time,prothrombin time,real,"Commonsense evidence:

Normal range: N < 14"
APTT,activated partial prothrombin time,activated partial prothrombin time,integer,"Commonsense evidence:

Normal range: N < 45"
FG,fibrinogen,fibrinogen,real,"Commonsense evidence:

Normal range: 150 < N < 450"
PIC,,,,
TAT,,,,
TAT2,,,,
U-PRO,proteinuria,proteinuria,text,"Commonsense evidence:

Normal range: 0 < N < 30"
IGG,Ig G,Ig G,integer,"Commonsense evidence:

Normal range: 900 < N < 2000"
IGA,Ig A,Ig A,integer,"Commonsense evidence:

Normal range: 80 < N < 500"
IGM,Ig M,Ig M,integer,"Commonsense evidence:

Normal range: 40 < N < 400"
CRP,C-reactive protein,C-reactive protein,text,"Commonsense evidence:

Normal range: N= -, +-, or N < 1.0"
RA,Rhuematoid Factor,Rhuematoid Factor,text,"Commonsense evidence:

Normal range: N= -, +-"
RF,RAHA,RAHA,text,"Commonsense evidence:

Normal range: N < 20"
C3,complement 3,complement 3,integer,"Commonsense evidence:

Normal range: N > 35"
C4,complement 4,complement 4,integer,"Commonsense evidence:

Normal range: N > 10"
RNP,anti-ribonuclear protein,anti-ribonuclear protein,text,"Commonsense evidence:

Normal range: N= -, +-"
SM,anti-SM,anti-SM,text,"Commonsense evidence:

Normal range: N= -, +-"
SC170,anti-scl70,anti-scl70,text,"Commonsense evidence:

Normal range: N= -, +-"
SSA,anti-SSA,anti-SSA,text,"Commonsense evidence:

Normal range: N= -, +-"
SSB,anti-SSB,anti-SSB,text,"Commonsense evidence:

Normal range: N= -, +-"
CENTROMEA,anti-centromere,anti-centromere,text,"Commonsense evidence:

Normal range: N= -, +-"
DNA,anti-DNA,anti-DNA,text,"Commonsense evidence:

Normal range: N < 8"
DNA-II,anti-DNA,anti-DNA,integer,"Commonsense evidence:

Normal range: N < 8"

Data profile of Laboratory.FG (declared type REAL): 13908 rows, 13453 NULL, 279 distinct values, minimum '23.8', maximum '106.5'; most frequent values: '45.7' (4), '45.3' (4), '39.5' (4), '38.8' (4), '38.4' (4), '38.2' (4), '36.3' (4), '35.6' (4), '34.4' (4), '26.4' (4), '50.8' (3), '49.9' (3)
```

**Decision:** correct

**Reason (optional):** weird that data is all less, but similar to description

---

## 98

**Statement:** The name of the school, if the record represents a school; may be null for district or administrative authority records.

**About:** column School of table schools in database california_schools

**Evidence:**

```text
Source passage cited: CREATE TABLE schools
(
    CDSCode     TEXT not null
        primary key,
    NCESDist    TEXT  null,
    NCESSchool  TEXT  null,
    StatusType  TEXT  not null,
    County      TEXT not null,
    District    TEXT not null,
    School      TEXT null,
    Street      TEXT null,
    StreetAbr   TEXT null,
    City        TEXT null,
    Zip         TEXT null,
    State       TEXT  null,
    MailStreet  TEXT null,
    MailStrAbr  TEXT null,
    MailCity    TEXT null,
    MailZip     TEXT null,
    MailState   TEXT  null,
    Phone       TEXT null,
    Ext         TEXT  null,
    Website     TEXT null,
    OpenDate    DATE        null,
    ClosedDate  DATE        null,
    Charter     INTEGER    null,
    CharterNum  TEXT  null,
    FundingType TEXT null,
    DOC         TEXT  not null,
    DOCType     TEXT not null,
    SOC         TEXT  null,
    SOCType     TEXT null,
    EdOpsCode   TEXT  null,
    EdOpsName   TEXT null,
    EILCode     TEXT  null,
    EILName     TEXT null,
    GSoffered   TEXT null,
    GSserved    TEXT  null,
    Virtual     TEXT  null,
    Magnet      INTEGER   null,
    Latitude    REAL      null,
    Longitude   REAL      null,
    AdmFName1   TEXT null,
    AdmLName1   TEXT null,
    AdmEmail1   TEXT null,
    AdmFName2   TEXT null,
    AdmLName2   TEXT null,
    AdmEmail2   TEXT null,
    AdmFName3   TEXT  null,
    AdmLName3   TEXT null,
    AdmEmail3   TEXT null,
    LastUpdate  DATE        not null
)

Description file of table schools (schools.csv):
original_column_name,column_name,column_description,data_format,value_description
CDSCode,CDSCode,CDSCode,text,
NCESDist,National Center for Educational Statistics school district identification number,"This field represents the 7-digit National Center for Educational Statistics (NCES) school district identification number. The first 2 digits identify the state and the last 5 digits identify the school district. Combined, they make a unique 7-digit ID for each school district.",text,
NCESSchool,National Center for Educational Statistics school identification number,This field represents the 5-digit NCES school identification number. The NCESSchool combined with the NCESDist form a unique 12-digit ID for each school.,text,
StatusType,,This field identifies the status of the district. ,text,"Definitions of the valid status types are listed below:
·       Active: The district is in operation and providing instructional services.
·       Closed: The district is not in operation and no longer providing instructional services.
·       Merged: The district has combined with another district or districts.
·       Pending: The district has not opened for operation and instructional services yet, but plans to open within the next 9–12 months."
County,,County name,text,
District,,District,text,
School,,School,text,
Street,,Street,text,
StreetAbr,street address ,"The abbreviated street address of the school, district, or administrative authority’s physical location.",text,"The abbreviated street address of the school, district, or administrative authority’s physical location. Note: Some records (primarily records of closed or retired schools) may not have data in this field."
City,,City,text,
Zip,,Zip,text,
State,,State,text,
MailStreet,,MailStreet,text,"The unabbreviated mailing address of the school, district, or administrative authority. Note: 1) Some entities (primarily closed or retired schools) may not have data in this field; 2) Many active entities have not provided a mailing street address. For your convenience we have filled the unpopulated MailStreet cells with Street data."
MailStrAbr,mailing street address ,,text,"the abbreviated mailing street address of the school, district, or administrative authority.Note: Many active entities have not provided a mailing street address. For your convenience we have filled the unpopulated MailStrAbr cells with StreetAbr data."
MailCity,mailing city,,text,"The city associated with the mailing address of the school, district, or administrative authority. Note: Many entities have not provided a mailing address city. For your convenience we have filled the unpopulated MailCity cells with City data."
MailZip,mailing zip ,,text,"The zip code associated with the mailing address of the school, district, or administrative authority. Note: Many entities have not provided a mailing address zip code. For your convenience we have filled the unpopulated MailZip cells with Zip data."
MailState,mailing state,,text,The state within the mailing address. For your convenience we have filled the unpopulated MailState cells with State data.
Phone,,Phone,text,
Ext,extension,"The phone number extension of the school, district, or administrative authority.",text,"The phone number extension of the school, district, or administrative authority."
Website,,"The website address of the school, district, or administrative authority.",text,"The website address of the school, district, or administrative authority."
OpenDate,,The date the school opened.,date,
ClosedDate,,The date the school closed.,date,
Charter,,This field identifies a charter school. ,integer,"The field is coded as follows:

·       1 = The school is a charter

·       0 = The school is not a charter"
CharterNum,,"The charter school number,",text,4-digit number assigned to a charter school.
FundingType,,Indicates the charter school funding type,text,"Values are as follows:

·       Not in CS (California School) funding model

·       Locally funded

·       Directly funded"
DOC,District Ownership Code,District Ownership Code,text,"The District Ownership Code (DOC) is the numeric code used to identify the category of the Administrative Authority.
•       00 - County Office of Education
•       02 – State Board of Education
•       03 – Statewide Benefit Charter
•       31 – State Special Schools
•       34 – Non-school Location*
•       52 – Elementary School District
•       54 – Unified School District
•       56 – High School District
•       98 – Regional Occupational Center/Program (ROC/P)
commonsense evidence:
*Only the California Education Authority has been included in the non-school location category."
DOCType,The District Ownership Code Type,The District Ownership Code Type is the text description of the DOC category.,text,(See text values in DOC field description above)
SOC,School Ownership Code,The School Ownership Code is a numeric code used to identify the type of school.,text,"•      08 - Preschool      
•       09 – Special Education Schools (Public)
•      11 – Youth Authority Facilities (CEA)
•       13 – Opportunity Schools
•       14 – Juvenile Court Schools
•       15 – Other County or District Programs
•       31 – State Special Schools
•       60 – Elementary School (Public)
•       61 – Elementary School in 1 School District (Public)
•       62 – Intermediate/Middle Schools (Public)
•       63 – Alternative Schools of Choice
•       64 – Junior High Schools (Public)
•       65 – K-12 Schools (Public)
•       66 – High Schools (Public)
•       67 – High Schools in 1 School District (Public)
•       68 – Continuation High Schools
•       69 – District Community Day Schools
•       70 – Adult Education Centers
•       98 – Regional Occupational Center/Program (ROC/P)"
SOCType,School Ownership Code Type,The School Ownership Code Type is the text description of the type of school.,text,The School Ownership Code Type is the text description of the type of school.
EdOpsCode,Education Option Code,The Education Option Code is a short text description of the type of education offered.,text,"
•      ALTSOC – Alternative School of Choice
•      COMM – County Community School
•       COMMDAY – Community Day School
•       CON – Continuation School
•       JUV – Juvenile Court School
•       OPP – Opportunity School
•       YTH – Youth Authority School
•       SSS – State Special School
•       SPEC – Special Education School
•       TRAD – Traditional
•       ROP – Regional Occupational Program
•       HOMHOS – Home and Hospital
•       SPECON – District Consortia Special Education School"
EdOpsName,Educational Option Name,Educational Option Name,text,The Educational Option Name is the long text description of the type of education being offered.
EILCode,Educational Instruction Level Code,The Educational Instruction Level Code is a short text description of the institution's type relative to the grade range served.,text,"•       A – Adult
•       ELEM – Elementary
•       ELEMHIGH – Elementary-High Combination
•       HS – High School
•       INTMIDJR – Intermediate/Middle/Junior High
•       PS – Preschool
•       UG – Ungraded"
EILName,Educational Instruction Level Name ,The Educational Instruction Level Name is the long text description of the institution’s type relative to the grade range served.,text,The Educational Instruction Level Name is the long text description of the institution’s type relative to the grade range served.
GSoffered,grade span offered,"The grade span offered is the lowest grade and the highest grade offered or supported by the school, district, or administrative authority. This field might differ from the grade span served as reported in the most recent certified California Longitudinal Pupil Achievement (CALPADS) Fall 1 data collection.",text,"For example XYZ School might display the following data:

GSoffered = P–Adult

GSserved = K–12"
GSserved,grade span served.,It is the lowest grade and the highest grade of student enrollment as reported in the most recent certified CALPADS Fall 1 data collection. Only K–12 enrollment is reported through CALPADS. This field may differ from the grade span offered.,text,"commonsense evidence:

1.     Only K–12 enrollment is reported through CALPADS

2.     Note: Special programs at independent study, alternative education, and special education schools will often exceed the typical grade span for schools of that type"
Virtual,,"This field identifies the type of virtual instruction offered by the school. Virtual instruction is instruction in which students and teachers are separated by time and/or location, and interaction occurs via computers and/or telecommunications technologies. ",text,"The field is coded as follows:

·       F = Exclusively Virtual – The school has no physical building where students meet with each other or with teachers, all instruction is virtual.

·       V = Primarily Virtual – The school focuses on a systematic program of virtual instruction but includes some physical meetings among students or with teachers.

·       C = Primarily Classroom – The school offers virtual courses but virtual instruction is not the primary means of instruction.

·       N = Not Virtual – The school does not offer any virtual instruction.

·       P = Partial Virtual – The school offers some, but not all, instruction through virtual instruction. Note: This value was retired and replaced with the Primarily Virtual and Primarily Classroom values beginning with the 2016–17 school year."
Magnet,,This field identifies whether a school is a magnet school and/or provides a magnet program. ,integer,"The field is coded as follows:

·       1 = Magnet - The school is a magnet school and/or offers a magnet program.

·       0 = Not Magnet - The school is not a magnet school and/or does not offer a magnet program.

commonsense evidence:

Note: Preschools and adult education centers do not contain a magnet school indicator."
Latitude,,"The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the equator measured north to south.",real,"The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the equator measured north to south."
Longitude,,"The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the prime meridian (Greenwich, England) measured from west to east.",real,"The angular distance (expressed in degrees) between the location of the school, district, or administrative authority and the prime meridian (Greenwich, England) measured from west to east."
AdmFName1,administrator's first name,administrator's first name,text,"The superintendent’s or principal’s first name.

commonsense evidence:

Only active and pending districts and schools will display administrator information, if applicable."
AdmLName1,administrator's last name,administrator's last name,text,"The superintendent’s or principal’s last name.

commonsense evidence:
Only active and pending districts and schools will display administrator information, if applicable."
AdmEmail1,administrator's email address,administrator's email address,text,"The superintendent’s or principal’s email address.

commonsense evidence:

Only active and pending districts and schools will display administrator information, if applicable."
AdmFName2,,,text,SAME as 1
AdmLName2,,,text,
AdmEmail2,,,text,
AdmFName3,,,text,not useful
AdmLName3,,,text,not useful
AdmEmail3,,,text,not useful
LastUpdate,,,date,when is this record updated last time

Data profile of schools.School (declared type TEXT): 17686 rows, 1369 NULL, 13875 distinct values, minimum "'3R' Middle", maximum 'one.Charter'; most frequent values: 'Washington Elementary' (48), 'Lincoln Elementary' (48), 'Jefferson Elementary' (33), 'Roosevelt Elementary' (25), 'Franklin Elementary' (25), 'McKinley Elementary' (23), 'Wilson Elementary' (20), 'Madison Elementary' (18), 'Monte Vista Elementary' (15), 'Grant Elementary' (15), 'Garfield Elementary' (15), 'Fremont Elementary' (14)
```

**Decision:** correct

**Reason (optional):**

---

## 99

**Statement:** Aggregation: non-additive; a SUM over rows adds no meaningful quantity; a rank within `raceId`. Position is a rank within each race and summing it is not meaningful.

**About:** column position of table constructorStandings in database formula_1

**Evidence:**

```text
Source passage cited: CREATE TABLE constructorStandings
(
    constructorStandingsId INTEGER
        primary key autoincrement,
    raceId                 INTEGER default 0 not null,
    constructorId          INTEGER default 0 not null,
    points                 REAL   default 0 not null,
    position               INTEGER,
    positionText           TEXT,
    wins                   INTEGER default 0 not null,
    foreign key (raceId) references races(raceId),
    foreign key (constructorId) references constructors(constructorId)
)

Description file of table constructorStandings (constructorStandings.csv):
original_column_name,column_name,column_description,data_format,value_description
constructorStandingsId ,constructor Standings Id ,unique identification of the constructor standing records ,integer ,
raceId ,race id ,id number identifying which races ,integer ,
constructorId ,constructor id ,id number identifying which id ,integer ,
points,,how many points acquired in each race ,,
position ,,position or track of circuits ,integer ,
positionText ,position text ,,text,"same with position, not quite useful "
wins ,,wins ,integer ,

Data profile of constructorStandings.position (declared type INTEGER): 11836 rows, 0 NULL, 22 distinct values, minimum '1', maximum '22'; most frequent values: '3' (906), '2' (906), '1' (906), '6' (905), '5' (905), '4' (905), '7' (901), '8' (889), '9' (875), '10' (839), '11' (723), '12' (497)
```

**Decision:** correct

**Reason (optional):**

---

## 100

**Statement:** The date of birth of the client.

**About:** column birth_date of table client in database financial

**Evidence:**

```text
Source passage cited: CREATE TABLE client
(
    client_id   INTEGER        not null
        primary key,
    gender      TEXT not null,
    birth_date  DATE       not null,
    district_id INTEGER        not null,
    foreign key (district_id) references district (district_id)
)

Description file of table client (client.csv):
original_column_name,column_name,column_description,data_format,value_description
client_id,,the unique number,integer,
gender,,,text,"F：female 
M：male "
birth_date,,birth date,date,
district_id,location of branch,location of branch,integer,

Data profile of client.birth_date (declared type DATE): 5369 rows, 0 NULL, 4738 distinct values, minimum '1911-08-20', maximum '1987-09-27'; most frequent values: '1971-02-28' (4), '1970-10-07' (4), '1965-07-25' (4), '1952-08-26' (4), '1947-07-13' (4), '1980-09-09' (3), '1980-07-04' (3), '1979-12-25' (3), '1979-12-07' (3), '1978-12-15' (3), '1978-07-09' (3), '1977-09-29' (3)
```

**Decision:** correct

**Reason (optional):**

---

## 101

**Statement:** the id number identifying the loan data

**About:** column loan_id of table loan in database financial

**Evidence:**

```text
Source passage cited: column: loan_id
description: the id number identifying the loan data
data format: integer

Description file of table loan (loan.csv):
original_column_name,column_name,column_description,data_format,value_description
loan_id,,the id number identifying the loan data,integer,
account_id,,the id number identifying the account,integer,
date,,the date when the loan is approved,date,
amount,,approved amount,integer,unit：US dollar
duration,,loan duration,integer,unit：month
payments,monthly payments,monthly payments,real,unit：month
status,,repayment status,text,"'A' stands for contract finished, no problems;
'B' stands for contract finished, loan not paid;
'C' stands for running contract, OK so far;
'D' stands for running contract, client in debt"

Data profile of loan.loan_id (declared type INTEGER): 682 rows, 0 NULL, 682 distinct values, minimum '4959', maximum '7308'; most frequent values: '4959' (1), '4961' (1), '4962' (1), '4967' (1), '4968' (1), '4973' (1), '4986' (1), '4988' (1), '4989' (1), '4990' (1), '4996' (1), '5002' (1)
```

**Decision:** correct

**Reason (optional):**

---

## 102

**Statement:** Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Ball control is a skill score on a scale, not a quantity that can be summed across players or rows.

**About:** column ball_control of table Player_Attributes in database european_football_2

**Evidence:**

```text
Source passage cited: CREATE TABLE "Player_Attributes" (
	`id`	INTEGER PRIMARY KEY AUTOINCREMENT,
	`player_fifa_api_id`	INTEGER,
	`player_api_id`	INTEGER,
	`date`	TEXT,
	`overall_rating`	INTEGER,
	`potential`	INTEGER,
	`preferred_foot`	TEXT,
	`attacking_work_rate`	TEXT,
	`defensive_work_rate`	TEXT,
	`crossing`	INTEGER,
	`finishing`	INTEGER,
	`heading_accuracy`	INTEGER,
	`short_passing`	INTEGER,
	`volleys`	INTEGER,
	`dribbling`	INTEGER,
	`curve`	INTEGER,
	`free_kick_accuracy`	INTEGER,
	`long_passing`	INTEGER,
	`ball_control`	INTEGER,
	`acceleration`	INTEGER,
	`sprint_speed`	INTEGER,
	`agility`	INTEGER,
	`reactions`	INTEGER,
	`balance`	INTEGER,
	`shot_power`	INTEGER,
	`jumping`	INTEGER,
	`stamina`	INTEGER,
	`strength`	INTEGER,
	`long_shots`	INTEGER,
	`aggression`	INTEGER,
	`interceptions`	INTEGER,
	`positioning`	INTEGER,
	`vision`	INTEGER,
	`penalties`	INTEGER,
	`marking`	INTEGER,
	`standing_tackle`	INTEGER,
	`sliding_tackle`	INTEGER,
	`gk_diving`	INTEGER,
	`gk_handling`	INTEGER,
	`gk_kicking`	INTEGER,
	`gk_positioning`	INTEGER,
	`gk_reflexes`	INTEGER,
	FOREIGN KEY(`player_fifa_api_id`) REFERENCES `Player`(`player_fifa_api_id`),
	FOREIGN KEY(`player_api_id`) REFERENCES `Player`(`player_api_id`)
)

Description file of table Player_Attributes (Player_Attributes.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,the unique id for players,integer,
player_fifa_api_id,player federation international football association api id,the id of the player fifa api,integer,
player_api_id,player api id,the id of the player api,integer,
date,,date,text,e.g. 2016-02-18 00:00:00
overall_rating,,the overall rating of the player,integer,"commonsense reasoning: 
The rating is between 0-100 which is calculated by FIFA.
 Higher overall rating means the player has a stronger overall strength."
potential,,potential of the player,integer,"commonsense reasoning: 
The potential score is between 0-100 which is calculated by FIFA.
 Higher potential score means that the player has more potential"
preferred_foot,preferred foot,the player's preferred foot when attacking,text,right/ left
attacking_work_rate,attacking work rate,the player's attacking work rate,text,"commonsense reasoning: 
• high: implies that the player is going to be in all of your attack moves
• medium: implies that the player will select the attack actions he will join in
• low: remain in his position while the team attacks "
defensive_work_rate,,the player's defensive work rate,text,"commonsense reasoning: 
• high: remain in his position and defense while the team attacks 
• medium: implies that the player will select the defensive actions he will join in
• low: implies that the player is going to be in all of your attack moves instead of defensing"
crossing,,the player's crossing score ,integer,"commonsense reasoning: 
Cross is a long pass into the opponent's goal towards the header of sixth-yard teammate.
 The crossing score is between 0-100 which measures the tendency/frequency of crosses in the box.
 Higher potential score means that the player performs better in crossing actions. "
finishing,,the player's finishing rate,integer,0-100 which is calculated by FIFA
heading_accuracy,heading accuracy,the player's heading accuracy,integer,0-100 which is calculated by FIFA
short_passing,short passing,the player's short passing score,integer,0-100 which is calculated by FIFA
volleys,,the player's volley score,integer,0-100 which is calculated by FIFA
dribbling,,the player's dribbling score,integer,0-100 which is calculated by FIFA
curve,,the player's curve score,integer,0-100 which is calculated by FIFA
free_kick_accuracy,free kick accuracy,the player's free kick accuracy,integer,0-100 which is calculated by FIFA
long_passing,long passing,the player's long passing score,integer,0-100 which is calculated by FIFA
ball_control,ball control,the player's ball control score,integer,0-100 which is calculated by FIFA
acceleration,,the player's acceleration score,integer,0-100 which is calculated by FIFA
sprint_speed,sprint speed,"the player's sprint speed
",integer,0-100 which is calculated by FIFA
agility,,the player's agility,integer,0-100 which is calculated by FIFA
reactions,,the player's reactions score,integer,0-100 which is calculated by FIFA
balance,,the player's balance score,integer,0-100 which is calculated by FIFA
shot_power,shot power,the player's shot power,integer,0-100 which is calculated by FIFA
jumping,,the player's jumping score,integer,0-100 which is calculated by FIFA
stamina,,the player's stamina score,integer,0-100 which is calculated by FIFA
strength,,the player's strength score,integer,0-100 which is calculated by FIFA
long_shots,long shots,the player's long shots score,integer,0-100 which is calculated by FIFA
aggression,,the player's aggression score,integer,0-100 which is calculated by FIFA
interceptions,,the player's interceptions score,integer,0-100 which is calculated by FIFA
positioning,,"the player's 
positioning score
",integer,0-100 which is calculated by FIFA
vision,,"the player's vision score
",integer,0-100 which is calculated by FIFA
penalties,,"the player's penalties score
",integer,0-100 which is calculated by FIFA
marking,,the player's markingscore,integer,0-100 which is calculated by FIFA
standing_tackle,standing tackle,the player's standing tackle score,integer,0-100 which is calculated by FIFA
sliding_tackle,sliding tackle,the player's sliding tackle score,integer,0-100 which is calculated by FIFA
gk_diving,goalkeep diving,the player's goalkeep diving score,integer,0-100 which is calculated by FIFA
gk_handling,goalkeep handling,the player's goalkeep diving score,integer,0-100 which is calculated by FIFA
gk_kicking,goalkeep kicking,the player's goalkeep kicking score,integer,0-100 which is calculated by FIFA
gk_positioning,goalkeep positioning,the player's goalkeep positioning score,integer,0-100 which is calculated by FIFA
gk_reflexes,goalkeep reflexes,the player's goalkeep reflexes score,integer,0-100 which is calculated by FIFA

Data profile of Player_Attributes.ball_control (declared type INTEGER): 183978 rows, 836 NULL, 93 distinct values, minimum '5', maximum '97'; most frequent values: '68' (7464), '74' (7113), '73' (7080), '66' (7001), '72' (6903), '67' (6852), '70' (6774), '64' (6754), '65' (6523), '71' (6477), '63' (6136), '69' (5993)
```

**Decision:** correct

**Reason (optional):**

---

## 103

**Statement:** Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Weight is a physical attribute of each superhero; summing weights across different characters is not meaningful because each row is a distinct entity.

**About:** column weight_kg of table superhero in database superhero

**Evidence:**

```text
Source passage cited: CREATE TABLE superhero
(
    id             INTEGER not null
            primary key,
    superhero_name TEXT default NULL,
    full_name      TEXT default NULL,
    gender_id      INTEGER          default NULL,
    eye_colour_id  INTEGER          default NULL,
    hair_colour_id INTEGER          default NULL,
    skin_colour_id INTEGER          default NULL,
    race_id        INTEGER          default NULL,
    publisher_id   INTEGER          default NULL,
    alignment_id   INTEGER          default NULL,
    height_cm      INTEGER          default NULL,
    weight_kg      INTEGER          default NULL,
    foreign key (alignment_id) references alignment(id),
    foreign key (eye_colour_id) references colour(id),
    foreign key (gender_id) references gender(id),
    foreign key (hair_colour_id) references colour(id),
    foreign key (publisher_id) references publisher(id),
    foreign key (race_id) references race(id),
    foreign key (skin_colour_id) references colour(id)
)

Description file of table superhero (superhero.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,the unique identifier of the superhero,integer,
superhero_name,superhero name,the name of the superhero,text,
full_name,full name,the full name of the superhero,text,"commonsense evidence:
The full name of a person typically consists of their given name, also known as their first name or personal name, and their surname, also known as their last name or family name. For example, if someone's given name is ""John"" and their surname is ""Smith,"" their full name would be ""John Smith."""
gender_id,gender id,the id of the superhero's gender,integer,
eye_colour_id,eye colour id,the id of the superhero's eye color,integer,
hair_colour_id,hair colour id,the id of the superhero's hair color,integer,
skin_colour_id,skin colour id,the id of the superhero's skin color,integer,
race_id,race id,the id of the superhero's race,integer,
publisher_id,publisher id,the id of the publisher,integer,
alignment_id,alignment id,the id of the superhero's alignment,integer,
height_cm,height cm,the height of the superhero,integer,"commonsense evidence:
The unit of height is centimeter. If the height_cm is NULL or 0, it means the height of the superhero is missing. "
weight_kg,weight kg,the weight of the superhero,integer,"commonsense evidence:
The unit of weight is kilogram. If the weight_kg is NULL or 0, it means the weight of the superhero is missing."

Data profile of superhero.weight_kg (declared type INTEGER): 750 rows, 64 NULL, 140 distinct values, minimum '0', maximum '90000000'; most frequent values: '0' (172), '79' (24), '54' (23), '90' (22), '81' (22), '52' (16), '86' (15), '59' (15), '101' (14), '61' (13), '77' (12), '63' (12)
```

**Decision:** correct

**Reason (optional):**

---

## 104

**Statement:** A single row represents one ZIP code and its associated geographic attributes (type, city, county, state, and state abbreviation).

**About:** table 'zip_code' in database student_club

**Evidence:**

```text
Source passage cited: CREATE TABLE zip_code
(
    zip_code    INTEGER
        constraint zip_code_pk
            primary key,
    type        TEXT,
    city        TEXT,
    county      TEXT,
    state       TEXT,
    short_state TEXT
)

Description file of table zip_code (Zip_Code.csv):
original_column_name,column_name,column_description,data_format,value_description
zip_code,zip code,The ZIP code itself. A five-digit number identifying a US post office.,integer,
type,,The kind of ZIP code,text,"commonsense evidence: 
� Standard: the normal codes with which most people are familiar 
� PO Box: zip codes have post office boxes 
� Unique: zip codes that are assigned to individual organizations."
city,,The city to which the ZIP pertains,text,
county,,The county to which the ZIP pertains,text,
state,,The name of the state to which the ZIP pertains,text,
short_state,short state,The abbreviation of the state to which the ZIP pertains,text,

Declared schema of table zip_code:
CREATE TABLE zip_code
(
    zip_code    INTEGER
        constraint zip_code_pk
            primary key,
    type        TEXT,
    city        TEXT,
    county      TEXT,
    state       TEXT,
    short_state TEXT
)
5 sample rows of table zip_code (zip_code, type, city, county, state, short_state):
('501', 'Unique', 'Holtsville', 'Suffolk County', 'New York', 'NY')
('544', 'Unique', 'Holtsville', 'Suffolk County', 'New York', 'NY')
('601', 'Standard', 'Adjuntas', 'Adjuntas Municipio', 'Puerto Rico', 'PR')
('602', 'Standard', 'Aguada', 'Aguada Municipio', 'Puerto Rico', 'PR')
('603', 'Standard', 'Aguadilla', 'Aguadilla Municipio', 'Puerto Rico', 'PR')
```

**Decision:** correct

**Reason (optional):**

---

## 105

**Statement:** the id of the away team api

**About:** column away_team_api_id of table Match in database european_football_2

**Evidence:**

```text
Source passage cited: column: away_team_api_id
expanded name: away team api id
description: the id of the away team api
data format: integer

Description file of table Match (Match.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,the unique id for matches,integer,
country_id,country id,country id,integer,
league_id,league id,league id,integer,
season,,the season of the match,text,
stage,,the stage of the match,integer,
date,,the date of the match,text,e.g. 2008-08-17 00:00:00
match_api_id,match api id,the id of the match api,integer,
home_team_api_id,home team api id,the id of the home team api,integer,
away_team_api_id,away team api id,the id of the away team api,integer,
home_team_goal,home team goal,the goal of the home team,integer,
away_team_goal,away team goal,the goal of the away team,integer,
home_player_X1,,,,
home_player_X2,,,,
home_player_X3,,,,
home_player_X4,,,,
home_player_X5,,,,
home_player_X6,,,,
home_player_X7,,,,
home_player_X8,,,,
home_player_X9,,,,
home_player_X10,,,,
home_player_X11,,,,
away_player_X1,,,,
away_player_X2,,,,
away_player_X3,,,,
away_player_X4,,,,
away_player_X5,,,,
away_player_X6,,,,
away_player_X7,,,,
away_player_X8,,,,
away_player_X9,,,,
away_player_X10,,,,
away_player_X11,,,,
home_player_Y1,,,,
home_player_Y2,,,,
home_player_Y3,,,,
home_player_Y4,,,,
home_player_Y5,,,,
home_player_Y6,,,,
home_player_Y7,,,,
home_player_Y8,,,,
home_player_Y9,,,,
home_player_Y10,,,,
home_player_Y11,,,,
away_player_Y1,,,,
away_player_Y2,,,,
away_player_Y3,,,,
away_player_Y4,,,,
away_player_Y5,,,,
away_player_Y6,,,,
away_player_Y7,,,,
away_player_Y8,,,,
away_player_Y9,,,,
away_player_Y10,,,,
away_player_Y11,,,,
home_player_1,,,,
home_player_2,,,,
home_player_3,,,,
home_player_4,,,,
home_player_5,,,,
home_player_6,,,,
home_player_7,,,,
home_player_8,,,,
home_player_9,,,,
home_player_10,,,,
home_player_11,,,,
away_player_1,,,,
away_player_2,,,,
away_player_3,,,,
away_player_4,,,,
away_player_5,,,,
away_player_6,,,,
away_player_7,,,,
away_player_8,,,,
away_player_9,,,,
away_player_10,,,,
away_player_11,,,,
goal,,the goal of the match,text,
shoton,shot on,the shot on goal of the match,text,"commonsense reasoning: 
A shot on goal is a shot that enters the goal or would have entered the goal if it had not been blocked by the goalkeeper or another defensive player.
"
shotoff,shot off,"the shot off goal of the match, which is the opposite of shot on",text,
foulcommit,foul commit,the fouls occurred in the match,text,
card,,the cards given in the match,text,
cross,,Balls sent into the opposition team's area from a wide position in the match,text,
corner,,Ball goes out of play for a corner kick in the match,text,
possession,,The duration from a player taking over the ball in the match,text,
B365H,,,,
B365D,,,,
B365A,,,,
BWH,,,,
BWD,,,,
BWA,,,,
IWH,,,,
IWD,,,,
IWA,,,,
LBH,,,,
LBD,,,,
LBA,,,,
PSH,,,,
PSD,,,,
PSA,,,,
WHH,,,,
WHD,,,,
WHA,,,,
SJH,,,,
SJD,,,,
SJA,,,,
VCH,,,,
VCD,,,,
VCA,,,,
GBH,,,,
GBD,,,,
GBA,,,,
BSH,,,,
BSD,,,,
BSA,,,,

Data profile of Match.away_team_api_id (declared type INTEGER): 25979 rows, 0 NULL, 299 distinct values, minimum '1601', maximum '274581'; most frequent values: '9927' (153), '10267' (152), '10260' (152), '10252' (152), '10194' (152), '9941' (152), '9938' (152), '9925' (152), '9906' (152), '9864' (152), '9853' (152), '9851' (152)
```

**Decision:** correct

**Reason (optional):**

---

## 106

**Statement:** full name of circuit

**About:** column name of table circuits in database formula_1

**Evidence:**

```text
Source passage cited: column: name
description: full name of circuit
data format: text

Description file of table circuits (circuits.csv):
original_column_name,column_name,column_description,data_format,value_description
circuitId,circuit Id ,unique identification number of the circuit ,integer ,
circuitRef,circuit reference name ,circuit reference name ,text,
name ,,full name of circuit ,text,
location  ,,location of circuit ,text,
country ,,country of circuit ,text,
lat ,latitude  ,latitude of location of circuit ,real,
lng ,longitude  ,longitude of location of circuit ,real,"commonsense evidence: 
Location coordinates: (lat, lng)"
alt ,,,integer ,not useful 
url ,,url ,text,

Data profile of circuits.name (declared type TEXT): 72 rows, 0 NULL, 72 distinct values, minimum 'A1-Ring', maximum 'Zolder'; most frequent values: 'Zolder' (1), 'Zeltweg' (1), 'Yas Marina Circuit' (1), 'Watkins Glen' (1), 'Valencia Street Circuit' (1), 'Suzuka Circuit' (1), 'Sochi Autodrom' (1), 'Silverstone Circuit' (1), 'Shanghai International Circuit' (1), 'Sepang International Circuit' (1), 'Sebring International Raceway' (1), 'Scandinavian Raceway' (1)
```

**Decision:** correct

**Reason (optional):**

---

## 107

**Statement:** Aggregation: non-additive; a SUM over rows adds no meaningful quantity. It is a tactical attribute score on a fixed scale, so summing over rows is not meaningful.

**About:** column chanceCreationCrossing of table Team_Attributes in database european_football_2

**Evidence:**

```text
Source passage cited: CREATE TABLE `Team_Attributes` (
	`id`	INTEGER PRIMARY KEY AUTOINCREMENT,
	`team_fifa_api_id`	INTEGER,
	`team_api_id`	INTEGER,
	`date`	TEXT,
	`buildUpPlaySpeed`	INTEGER,
	`buildUpPlaySpeedClass`	TEXT,
	`buildUpPlayDribbling`	INTEGER,
	`buildUpPlayDribblingClass`	TEXT,
	`buildUpPlayPassing`	INTEGER,
	`buildUpPlayPassingClass`	TEXT,
	`buildUpPlayPositioningClass`	TEXT,
	`chanceCreationPassing`	INTEGER,
	`chanceCreationPassingClass`	TEXT,
	`chanceCreationCrossing`	INTEGER,
	`chanceCreationCrossingClass`	TEXT,
	`chanceCreationShooting`	INTEGER,
	`chanceCreationShootingClass`	TEXT,
	`chanceCreationPositioningClass`	TEXT,
	`defencePressure`	INTEGER,
	`defencePressureClass`	TEXT,
	`defenceAggression`	INTEGER,
	`defenceAggressionClass`	TEXT,
	`defenceTeamWidth`	INTEGER,
	`defenceTeamWidthClass`	TEXT,
	`defenceDefenderLineClass`	TEXT,
	FOREIGN KEY(`team_fifa_api_id`) REFERENCES `Team`(`team_fifa_api_id`),
	FOREIGN KEY(`team_api_id`) REFERENCES `Team`(`team_api_id`)
)

Description file of table Team_Attributes (Team_Attributes.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,the unique id for teams,integer,
team_fifa_api_id,team federation international football association api id,the id of the team fifa api,integer,
team_api_id,team api id,the id of the team api,integer,
date,,Date,text,e.g. 2010-02-22 00:00:00
buildUpPlaySpeed,build Up Play Speed,the speed in which attacks are put together ,integer,the score which is between 1-00 to measure the team's attack speed
buildUpPlaySpeedClass,build Up Play Speed Class,the speed class,text,"commonsense reasoning: 
• Slow: 1-33
• Balanced: 34-66
• Fast: 66-100"
buildUpPlayDribbling,build Up Play Dribbling,the tendency/ frequency of dribbling,integer,
buildUpPlayDribblingClass,build Up Play Dribbling Class,the dribbling class,text,"commonsense reasoning: 
• Little: 1-33
• Normal: 34-66
• Lots: 66-100"
buildUpPlayPassing,build Up Play Passing,affects passing distance and support from teammates,integer,
buildUpPlayPassingClass,build Up Play Passing Class,the passing class,text,"commonsense reasoning: 
• Short: 1-33
• Mixed: 34-66
• Long: 66-100"
buildUpPlayPositioningClass,build Up Play Positioning Class,A team's freedom of movement in the 1st two thirds of the pitch,text,Organised / Free Form
chanceCreationPassing,chance Creation Passing,Amount of risk in pass decision and run support,integer,
chanceCreationPassingClass,chance Creation Passing Class,the chance creation passing class,text,"commonsense reasoning: 
• Safe: 1-33
• Normal: 34-66
• Risky: 66-100"
chanceCreationCrossing,chance Creation Crossing,The tendency / frequency of crosses into the box,integer,
chanceCreationCrossingClass,chance Creation Crossing Class,the chance creation crossing class,text,"commonsense reasoning: 
• Little: 1-33
• Normal: 34-66
• Lots: 66-100"
chanceCreationShooting,chance Creation Shooting,The tendency / frequency of shots taken,integer,
chanceCreationShootingClass,chance Creation Shooting Class,the chance creation shooting class,text,"commonsense reasoning: 
• Little: 1-33
• Normal: 34-66
• Lots: 66-100"
chanceCreationPositioningClass,chance Creation Positioning Class,A team’s freedom of movement in the final third of the pitch,text,Organised / Free Form
defencePressure,defence Pressure,Affects how high up the pitch the team will start pressuring,integer,
defencePressureClass,defence Pressure Class,the defence pressure class,text,"commonsense reasoning: 
• Deep: 1-33
• Medium: 34-66
• High: 66-100"
defenceAggression,defence Aggression,Affect the team’s approach to tackling the ball possessor,integer,
defenceAggressionClass,defence Aggression Class,the defence aggression class,text,"commonsense reasoning: 
• Contain: 1-33
• Press: 34-66
• Double: 66-100"
defenceTeamWidth,defence Team Width,Affects how much the team will shift to the ball side,integer,
defenceTeamWidthClass,defence Team Width Class,the defence team width class,text,"commonsense reasoning: 
• Narrow: 1-33
• Normal: 34-66
• Wide: 66-100"
defenceDefenderLineClass,defence Defender Line Class,Affects the shape and strategy of the defence,text,Cover/ Offside Trap

Data profile of Team_Attributes.chanceCreationCrossing (declared type INTEGER): 1458 rows, 0 NULL, 56 distinct values, minimum '20', maximum '80'; most frequent values: '50' (113), '70' (78), '52' (77), '53' (69), '65' (67), '54' (63), '60' (61), '55' (51), '40' (48), '66' (43), '48' (41), '45' (40)
```

**Decision:** correct

**Reason (optional):**

---

## 108

**Statement:** The race table lists distinct race categories for superheroes. Each row pairs a unique identifier with a race name. The race column contains text values such as Alien, Alpha, Amazon, and Android, and also includes a dash ('-') as a value.

**About:** table 'race' in database superhero

**Evidence:**

```text
Source passage cited: CREATE TABLE race
(
    id   INTEGER not null
            primary key,
    race TEXT default NULL
)

Description file of table race (race.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,the unique identifier of the race,integer,
race,,the race of the superhero,text,"commonsense evidence:
In the context of superheroes, a superhero's race would refer to the particular group of people that the superhero belongs to base on these physical characteristics"

Declared schema of table race:
CREATE TABLE race
(
    id   INTEGER not null
            primary key,
    race TEXT default NULL
)
5 sample rows of table race (id, race):
('1', '-')
('2', 'Alien')
('3', 'Alpha')
('4', 'Amazon')
('5', 'Android')
```

**Decision:** correct

**Reason (optional):**

---

## 109

**Statement:** Each row represents one racing circuit, identified by a unique circuitId, with its reference name, full name, location, country, coordinates, and a Wikipedia URL.

**About:** table 'circuits' in database formula_1

**Evidence:**

```text
Source passage cited: CREATE TABLE circuits
(
    circuitId  INTEGER
        primary key autoincrement,
    circuitRef TEXT default '' not null,
    name       TEXT default '' not null,
    location   TEXT,
    country    TEXT,
    lat        REAL,
    lng        REAL,
    alt        INTEGER,
    url        TEXT default '' not null
        unique
)

Description file of table circuits (circuits.csv):
original_column_name,column_name,column_description,data_format,value_description
circuitId,circuit Id ,unique identification number of the circuit ,integer ,
circuitRef,circuit reference name ,circuit reference name ,text,
name ,,full name of circuit ,text,
location  ,,location of circuit ,text,
country ,,country of circuit ,text,
lat ,latitude  ,latitude of location of circuit ,real,
lng ,longitude  ,longitude of location of circuit ,real,"commonsense evidence: 
Location coordinates: (lat, lng)"
alt ,,,integer ,not useful 
url ,,url ,text,

Declared schema of table circuits:
CREATE TABLE circuits
(
    circuitId  INTEGER
        primary key autoincrement,
    circuitRef TEXT default '' not null,
    name       TEXT default '' not null,
    location   TEXT,
    country    TEXT,
    lat        REAL,
    lng        REAL,
    alt        INTEGER,
    url        TEXT default '' not null
        unique
)
5 sample rows of table circuits (circuitId, circuitRef, name, location, country, lat, lng, alt, url):
('2', 'sepang', 'Sepang International Circuit', 'Kuala Lumpur', 'Malaysia', '2.76083', '101.738', NULL, 'http://en.wikipedia.org/wiki/Sepang_Inte')
('3', 'bahrain', 'Bahrain International Circuit', 'Sakhir', 'Bahrain', '26.0325', '50.5106', NULL, 'http://en.wikipedia.org/wiki/Bahrain_Int')
('4', 'catalunya', 'Circuit de Barcelona-Catalunya', 'Montmeló', 'Spain', '41.57', '2.26111', NULL, 'http://en.wikipedia.org/wiki/Circuit_de_')
('5', 'istanbul', 'Istanbul Park', 'Istanbul', 'Turkey', '40.9517', '29.405', NULL, 'http://en.wikipedia.org/wiki/Istanbul_Pa')
('6', 'monaco', 'Circuit de Monaco', 'Monte-Carlo', 'Monaco', '43.7347', '7.42056', NULL, 'http://en.wikipedia.org/wiki/Circuit_de_')
```

**Decision:** correct

**Reason (optional):**

---

## 110

**Statement:** A superhero character with a name, physical attributes, and references to lookup tables.

**About:** concept 'superhero' in database superhero

**Evidence:**

```text
Source passage cited: column: id
description: the unique identifier of the superhero
data format: integer

Description file of table superhero (superhero.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,the unique identifier of the superhero,integer,
superhero_name,superhero name,the name of the superhero,text,
full_name,full name,the full name of the superhero,text,"commonsense evidence:
The full name of a person typically consists of their given name, also known as their first name or personal name, and their surname, also known as their last name or family name. For example, if someone's given name is ""John"" and their surname is ""Smith,"" their full name would be ""John Smith."""
gender_id,gender id,the id of the superhero's gender,integer,
eye_colour_id,eye colour id,the id of the superhero's eye color,integer,
hair_colour_id,hair colour id,the id of the superhero's hair color,integer,
skin_colour_id,skin colour id,the id of the superhero's skin color,integer,
race_id,race id,the id of the superhero's race,integer,
publisher_id,publisher id,the id of the publisher,integer,
alignment_id,alignment id,the id of the superhero's alignment,integer,
height_cm,height cm,the height of the superhero,integer,"commonsense evidence:
The unit of height is centimeter. If the height_cm is NULL or 0, it means the height of the superhero is missing. "
weight_kg,weight kg,the weight of the superhero,integer,"commonsense evidence:
The unit of weight is kilogram. If the weight_kg is NULL or 0, it means the weight of the superhero is missing."

Description file of table hero_attribute (hero_attribute.csv):
original_column_name,column_name,column_description,data_format,value_description
hero_id,hero id,"the id of the hero
Maps to superhero(id)",,
attribute_id,attribute id,"the id of the attribute
Maps to attribute(id)",,
attribute_value,attribute value,the attribute value,,"commonsense evidence:
If a superhero has a higher attribute value on a particular attribute, it means that they are more skilled or powerful in that area compared to other superheroes. For example, if a superhero has a higher attribute value for strength, they may be able to lift heavier objects or deliver more powerful punches than other superheroes."

Description file of table hero_power (hero_power.csv):
original_column_name,column_name,column_description,data_format,value_description
hero_id,hero id,"the id of the hero
Maps to superhero(id)",integer,
power_id,power id,"the id of the power
Maps to superpower(id)",integer,"commonsense evidence:
In general, a superhero's attributes provide the foundation for their abilities and help to define who they are, while their powers are the specific abilities that they use to fight crime and protect others."

Declared schema of table superhero:
CREATE TABLE superhero
(
    id             INTEGER not null
            primary key,
    superhero_name TEXT default NULL,
    full_name      TEXT default NULL,
    gender_id      INTEGER          default NULL,
    eye_colour_id  INTEGER          default NULL,
    hair_colour_id INTEGER          default NULL,
    skin_colour_id INTEGER          default NULL,
    race_id        INTEGER          default NULL,
    publisher_id   INTEGER          default NULL,
    alignment_id   INTEGER          default NULL,
    height_cm      INTEGER          default NULL,
    weight_kg      INTEGER          default NULL,
    foreign key (alignment_id) references alignment(id),
    foreign key (eye_colour_id) references colour(id),
    foreign key (gender_id) references gender(id),
    foreign key (hair_colour_id) references colour(id),
    foreign key (publisher_id) references publisher(id),
    foreign key (race_id) references race(id),
    foreign key (skin_colour_id) references colour(id)
)
5 sample rows of table superhero (id, superhero_name, full_name, gender_id, eye_colour_id, hair_colour_id, skin_colour_id, race_id, publisher_id, alignment_id, height_cm, weight_kg):
('1', '3-D Man', 'Charles Chandler', '1', '9', '13', '1', '1', '13', '1', '188', '90')
('2', 'A-Bomb', 'Richard Milhouse Jones', '1', '33', '1', '1', '24', '13', '1', '203', '441')
('3', 'Abe Sapien', 'Abraham Sapien', '1', '7', '1', '7', '33', '3', '1', '191', '65')
('4', 'Abin Sur', '-', '1', '7', '1', '23', '55', '4', '1', '185', '90')
('5', 'Abomination', 'Emil Blonsky', '1', '14', '1', '1', '28', '13', '2', '203', '441')

Declared schema of table hero_attribute:
CREATE TABLE hero_attribute
(
    hero_id         INTEGER default NULL,
    attribute_id    INTEGER default NULL,
    attribute_value INTEGER default NULL,
    foreign key (attribute_id) references attribute(id),
    foreign key (hero_id) references superhero(id)
)
5 sample rows of table hero_attribute (hero_id, attribute_id, attribute_value):
('1', '1', '80')
('2', '1', '75')
('3', '1', '95')
('4', '1', '80')
('5', '1', '85')

Data profile of hero_attribute.hero_id (declared type INTEGER): 3738 rows, 0 NULL, 623 distinct values, minimum '1', maximum '756'; most frequent values: '756' (6), '754' (6), '753' (6), '752' (6), '749' (6), '748' (6), '747' (6), '745' (6), '744' (6), '743' (6), '742' (6), '741' (6)

Data profile of hero_power.hero_id (declared type INTEGER): 5825 rows, 0 NULL, 652 distinct values, minimum '1', maximum '756'; most frequent values: '637' (49), '21' (44), '447' (35), '424' (35), '441' (34), '676' (33), '161' (33), '160' (33), '673' (32), '279' (32), '679' (31), '518' (31)

Data profile of superhero.full_name (declared type TEXT): 750 rows, 122 NULL, 483 distinct values, minimum '-', maximum 'Zebediah Killgrave'; most frequent values: '-' (125), 'Richard John Grayson' (3), 'Bartholomew Allen II' (3), 'Wallace Rudolph West' (2), 'Timothy Jackson Drake' (2), 'Tabitha Smith' (2), 'Sharon Ventura' (2), 'Nathaniel Christopher Adam' (2), 'MacDonald Gargan' (2), 'Liam' (2), 'Jean Grey-Summers' (2), 'Jason Peter Todd' (2)

Data profile of superhero.superhero_name (declared type TEXT): 750 rows, 0 NULL, 743 distinct values, minimum '3-D Man', maximum 'Zoom'; most frequent values: 'Atlas' (4), 'Chameleon' (2), 'Captain Marvel' (2), 'Ares' (2), 'Angel' (2), 'Zoom' (1), 'Zatanna' (1), 'Yoda' (1), 'Ymir' (1), 'Yellowjacket II' (1), 'Yellowjacket' (1), 'Yellow Claw' (1)
```

**Decision:** correct

**Reason (optional):**

---

## 111

**Statement:** A short reference name for the constructor, as indicated by its expanded name 'Constructor Reference name'.

**About:** column constructorRef of table constructors in database formula_1

**Evidence:**

```text
Source passage cited: column: constructorRef
expanded name: Constructor Reference name
description: Constructor Reference name
data format: text

Description file of table constructors (constructors.csv):
original_column_name,column_name,column_description,data_format,value_description
constructorId ,constructor Id ,the unique identification number identifying constructors ,integer ,
constructorRef ,Constructor Reference name ,Constructor Reference name ,text,
name ,,full name of the constructor ,text,
nationality ,,nationality of the constructor ,text,
url ,,the introduction website of the constructor ,text,"commonsense evidence: 
How to find out the detailed introduction of the constructor: through its url"
wins ,,wins ,integer ,

Data profile of constructors.constructorRef (declared type TEXT): 208 rows, 0 NULL, 208 distinct values, minimum 'adams', maximum 'zakspeed'; most frequent values: 'zakspeed' (1), 'wolf' (1), 'williams' (1), 'wetteroth' (1), 'watson' (1), 'virgin' (1), 'vhristensen' (1), 'veritas' (1), 'vanwall' (1), 'tyrrell' (1), 'turner' (1), 'trojan' (1)
```

**Decision:** correct

**Reason (optional):**

---

## 112

**Statement:** Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. C3 is a laboratory test result value, a quantity that can be summed over rows of the same test.

**About:** column C3 of table Laboratory in database thrombosis_prediction

**Evidence:**

```text
Source passage cited: CREATE TABLE Laboratory
(
    ID        INTEGER  default 0            not null,
    Date      DATE default '0000-00-00' not null,
    GOT       INTEGER                       null,
    GPT       INTEGER                        null,
    LDH       INTEGER                        null,
    ALP       INTEGER                        null,
    TP        REAL             null,
    ALB       REAL             null,
    UA        REAL             null,
    UN        INTEGER                       null,
    CRE       REAL             null,
    `T-BIL`   REAL             null,
    `T-CHO`   INTEGER                       null,
    TG        INTEGER                       null,
    CPK       INTEGER                       null,
    GLU       INTEGER                       null,
    WBC       REAL             null,
    RBC       REAL             null,
    HGB       REAL             null,
    HCT       REAL             null,
    PLT       INTEGER                       null,
    PT        REAL             null,
    APTT      INTEGER                       null,
    FG        REAL             null,
    PIC       INTEGER                       null,
    TAT       INTEGER                       null,
    TAT2      INTEGER                       null,
    `U-PRO`   TEXT              null,
    IGG       INTEGER                       null,
    IGA       INTEGER                       null,
    IGM       INTEGER                       null,
    CRP       TEXT              null,
    RA        TEXT              null,
    RF        TEXT              null,
    C3        INTEGER                       null,
    C4        INTEGER                       null,
    RNP       TEXT              null,
    SM        TEXT              null,
    SC170     TEXT              null,
    SSA       TEXT              null,
    SSB       TEXT              null,
    CENTROMEA TEXT              null,
    DNA       TEXT              null,
    `DNA-II`  INTEGER                       null,
    primary key (ID, Date),
        foreign key (ID) references Patient (ID)
            on update cascade on delete cascade
)

Description file of table Laboratory (Laboratory.csv):
original_column_name,column_name,column_description,data_format,value_description
ID,,identification of the patient,integer,
Date,,Date of the laboratory tests (YYMMDD),date,
GOT,AST glutamic oxaloacetic transaminase,AST glutamic oxaloacetic transaminase,integer,"Commonsense evidence:

Normal range: N < 60"
GPT,ALT glutamic pyruvic transaminase,ALT glutamic pyruvic transaminase,integer,"Commonsense evidence:

Normal range: N < 60"
LDH,lactate dehydrogenase,lactate dehydrogenase,integer,"Commonsense evidence:

Normal range: N < 500"
ALP,alkaliphophatase,alkaliphophatase,integer,"Commonsense evidence:

Normal range: N < 300"
TP,total protein,total protein,real,"Commonsense evidence:

Normal range: 6.0 < N < 8.5"
ALB,albumin,albumin,real,"Commonsense evidence:

Normal range: 3.5 < N < 5.5"
UA,uric acid,uric acid,real,"Commonsense evidence:

Normal range: N > 8.0 (Male)N > 6.5 (Female)"
UN,urea nitrogen,urea nitrogen,integer,"Commonsense evidence:

Normal range: N < 30"
CRE,creatinine,creatinine,real,"Commonsense evidence:

Normal range: N < 1.5"
T-BIL,total bilirubin,total bilirubin,real,"Commonsense evidence:

Normal range: N < 2.0"
T-CHO,total cholesterol,total cholesterol,integer,"Commonsense evidence:
Normal range: N < 250"
TG,triglyceride,triglyceride,integer,"Commonsense evidence:

Normal range: N < 200"
CPK,creatinine phosphokinase,creatinine phosphokinase,integer,"Commonsense evidence:
Normal range: N < 250"
GLU,blood glucose,blood glucose,integer,"Commonsense evidence:
Normal range: N < 180"
WBC,White blood cell,White blood cell,real,"Commonsense evidence:
Normal range: 3.5 < N < 9.0"
RBC,Red blood cell,Red blood cell,real,"Commonsense evidence:

Normal range: 3.5 < N < 6.0"
HGB,Hemoglobin,Hemoglobin,real,"Commonsense evidence:

Normal range: 10 < N < 17"
HCT,Hematoclit,Hematoclit,real,"Commonsense evidence:
Normal range: 29 < N < 52"
PLT,platelet,platelet,integer,"Commonsense evidence:

Normal range: 100 < N < 400"
PT,prothrombin time,prothrombin time,real,"Commonsense evidence:

Normal range: N < 14"
APTT,activated partial prothrombin time,activated partial prothrombin time,integer,"Commonsense evidence:

Normal range: N < 45"
FG,fibrinogen,fibrinogen,real,"Commonsense evidence:

Normal range: 150 < N < 450"
PIC,,,,
TAT,,,,
TAT2,,,,
U-PRO,proteinuria,proteinuria,text,"Commonsense evidence:

Normal range: 0 < N < 30"
IGG,Ig G,Ig G,integer,"Commonsense evidence:

Normal range: 900 < N < 2000"
IGA,Ig A,Ig A,integer,"Commonsense evidence:

Normal range: 80 < N < 500"
IGM,Ig M,Ig M,integer,"Commonsense evidence:

Normal range: 40 < N < 400"
CRP,C-reactive protein,C-reactive protein,text,"Commonsense evidence:

Normal range: N= -, +-, or N < 1.0"
RA,Rhuematoid Factor,Rhuematoid Factor,text,"Commonsense evidence:

Normal range: N= -, +-"
RF,RAHA,RAHA,text,"Commonsense evidence:

Normal range: N < 20"
C3,complement 3,complement 3,integer,"Commonsense evidence:

Normal range: N > 35"
C4,complement 4,complement 4,integer,"Commonsense evidence:

Normal range: N > 10"
RNP,anti-ribonuclear protein,anti-ribonuclear protein,text,"Commonsense evidence:

Normal range: N= -, +-"
SM,anti-SM,anti-SM,text,"Commonsense evidence:

Normal range: N= -, +-"
SC170,anti-scl70,anti-scl70,text,"Commonsense evidence:

Normal range: N= -, +-"
SSA,anti-SSA,anti-SSA,text,"Commonsense evidence:

Normal range: N= -, +-"
SSB,anti-SSB,anti-SSB,text,"Commonsense evidence:

Normal range: N= -, +-"
CENTROMEA,anti-centromere,anti-centromere,text,"Commonsense evidence:

Normal range: N= -, +-"
DNA,anti-DNA,anti-DNA,text,"Commonsense evidence:

Normal range: N < 8"
DNA-II,anti-DNA,anti-DNA,integer,"Commonsense evidence:

Normal range: N < 8"

Data profile of Laboratory.C3 (declared type INTEGER): 13908 rows, 8447 NULL, 151 distinct values, minimum '15', maximum '196'; most frequent values: '72' (123), '59' (122), '52' (119), '57' (117), '67' (114), '61' (114), '55' (114), '58' (109), '69' (107), '64' (107), '65' (106), '76' (104)
```

**Decision:** Wrong

**Reason (optional):** Sum values from different persons doesnt make sense

---

## 113

**Statement:** Urea nitrogen; normal range is less than 30.

**About:** column UN of table Laboratory in database thrombosis_prediction

**Evidence:**

```text
Source passage cited: column: UN
expanded name: urea nitrogen
description: urea nitrogen
data format: integer
value description: Commonsense evidence:

Normal range: N < 30

Description file of table Laboratory (Laboratory.csv):
original_column_name,column_name,column_description,data_format,value_description
ID,,identification of the patient,integer,
Date,,Date of the laboratory tests (YYMMDD),date,
GOT,AST glutamic oxaloacetic transaminase,AST glutamic oxaloacetic transaminase,integer,"Commonsense evidence:

Normal range: N < 60"
GPT,ALT glutamic pyruvic transaminase,ALT glutamic pyruvic transaminase,integer,"Commonsense evidence:

Normal range: N < 60"
LDH,lactate dehydrogenase,lactate dehydrogenase,integer,"Commonsense evidence:

Normal range: N < 500"
ALP,alkaliphophatase,alkaliphophatase,integer,"Commonsense evidence:

Normal range: N < 300"
TP,total protein,total protein,real,"Commonsense evidence:

Normal range: 6.0 < N < 8.5"
ALB,albumin,albumin,real,"Commonsense evidence:

Normal range: 3.5 < N < 5.5"
UA,uric acid,uric acid,real,"Commonsense evidence:

Normal range: N > 8.0 (Male)N > 6.5 (Female)"
UN,urea nitrogen,urea nitrogen,integer,"Commonsense evidence:

Normal range: N < 30"
CRE,creatinine,creatinine,real,"Commonsense evidence:

Normal range: N < 1.5"
T-BIL,total bilirubin,total bilirubin,real,"Commonsense evidence:

Normal range: N < 2.0"
T-CHO,total cholesterol,total cholesterol,integer,"Commonsense evidence:
Normal range: N < 250"
TG,triglyceride,triglyceride,integer,"Commonsense evidence:

Normal range: N < 200"
CPK,creatinine phosphokinase,creatinine phosphokinase,integer,"Commonsense evidence:
Normal range: N < 250"
GLU,blood glucose,blood glucose,integer,"Commonsense evidence:
Normal range: N < 180"
WBC,White blood cell,White blood cell,real,"Commonsense evidence:
Normal range: 3.5 < N < 9.0"
RBC,Red blood cell,Red blood cell,real,"Commonsense evidence:

Normal range: 3.5 < N < 6.0"
HGB,Hemoglobin,Hemoglobin,real,"Commonsense evidence:

Normal range: 10 < N < 17"
HCT,Hematoclit,Hematoclit,real,"Commonsense evidence:
Normal range: 29 < N < 52"
PLT,platelet,platelet,integer,"Commonsense evidence:

Normal range: 100 < N < 400"
PT,prothrombin time,prothrombin time,real,"Commonsense evidence:

Normal range: N < 14"
APTT,activated partial prothrombin time,activated partial prothrombin time,integer,"Commonsense evidence:

Normal range: N < 45"
FG,fibrinogen,fibrinogen,real,"Commonsense evidence:

Normal range: 150 < N < 450"
PIC,,,,
TAT,,,,
TAT2,,,,
U-PRO,proteinuria,proteinuria,text,"Commonsense evidence:

Normal range: 0 < N < 30"
IGG,Ig G,Ig G,integer,"Commonsense evidence:

Normal range: 900 < N < 2000"
IGA,Ig A,Ig A,integer,"Commonsense evidence:

Normal range: 80 < N < 500"
IGM,Ig M,Ig M,integer,"Commonsense evidence:

Normal range: 40 < N < 400"
CRP,C-reactive protein,C-reactive protein,text,"Commonsense evidence:

Normal range: N= -, +-, or N < 1.0"
RA,Rhuematoid Factor,Rhuematoid Factor,text,"Commonsense evidence:

Normal range: N= -, +-"
RF,RAHA,RAHA,text,"Commonsense evidence:

Normal range: N < 20"
C3,complement 3,complement 3,integer,"Commonsense evidence:

Normal range: N > 35"
C4,complement 4,complement 4,integer,"Commonsense evidence:

Normal range: N > 10"
RNP,anti-ribonuclear protein,anti-ribonuclear protein,text,"Commonsense evidence:

Normal range: N= -, +-"
SM,anti-SM,anti-SM,text,"Commonsense evidence:

Normal range: N= -, +-"
SC170,anti-scl70,anti-scl70,text,"Commonsense evidence:

Normal range: N= -, +-"
SSA,anti-SSA,anti-SSA,text,"Commonsense evidence:

Normal range: N= -, +-"
SSB,anti-SSB,anti-SSB,text,"Commonsense evidence:

Normal range: N= -, +-"
CENTROMEA,anti-centromere,anti-centromere,text,"Commonsense evidence:

Normal range: N= -, +-"
DNA,anti-DNA,anti-DNA,text,"Commonsense evidence:

Normal range: N < 8"
DNA-II,anti-DNA,anti-DNA,integer,"Commonsense evidence:

Normal range: N < 8"

Data profile of Laboratory.UN (declared type INTEGER): 13908 rows, 2670 NULL, 108 distinct values, minimum '0', maximum '152'; most frequent values: '13' (1112), '12' (1112), '14' (1050), '11' (1001), '15' (941), '10' (831), '16' (814), '17' (682), '9' (583), '18' (507), '19' (401), '8' (349)
```

**Decision:** correct

**Reason (optional):**

---

## 114

**Statement:** translation of this card

**About:** column translation of table set_translations in database card_games

**Evidence:**

```text
Source passage cited: column: translation
description: translation of this card
data format: text

Description file of table set_translations (set_translations.csv):
original_column_name,column_name,column_description,data_format,value_description
id,,unique id identifying this set,integer,
language,,language of this card,text,
setCode,set code,the set code for this set,text,
translation,,translation of this card,text,

Data profile of set_translations.translation (declared type TEXT): 1210 rows, 231 NULL, 504 distinct values, minimum '2010 Hauptset', maximum '합일'; most frequent values: 'Venser vs. Koth' (10), 'Tempest Remastered' (10), 'Speed vs. Cunning' (10), 'Sorin vs. Tibalt' (10), 'Premium Deck Series: Fire & Lightning' (10), 'Planechase Anthology' (10), 'Planechase (2012 Edition)' (10), 'Phyrexia vs. The Coalition' (10), 'Modern Masters 2015 Edition' (10), 'Modern Masters' (10), 'Magic: the Gathering Commander' (10), 'Knights vs. Dragons' (10)
```

**Decision:** Wrong

**Reason (optional):** its about sets not cards

---

## 115

**Statement:** Each row represents the laboratory test results for a specific patient on a specific date.

**About:** table 'Laboratory' in database thrombosis_prediction

**Evidence:**

```text
Source passage cited: CREATE TABLE Laboratory
(
    ID        INTEGER  default 0            not null,
    Date      DATE default '0000-00-00' not null,
    GOT       INTEGER                       null,
    GPT       INTEGER                        null,
    LDH       INTEGER                        null,
    ALP       INTEGER                        null,
    TP        REAL             null,
    ALB       REAL             null,
    UA        REAL             null,
    UN        INTEGER                       null,
    CRE       REAL             null,
    `T-BIL`   REAL             null,
    `T-CHO`   INTEGER                       null,
    TG        INTEGER                       null,
    CPK       INTEGER                       null,
    GLU       INTEGER                       null,
    WBC       REAL             null,
    RBC       REAL             null,
    HGB       REAL             null,
    HCT       REAL             null,
    PLT       INTEGER                       null,
    PT        REAL             null,
    APTT      INTEGER                       null,
    FG        REAL             null,
    PIC       INTEGER                       null,
    TAT       INTEGER                       null,
    TAT2      INTEGER                       null,
    `U-PRO`   TEXT              null,
    IGG       INTEGER                       null,
    IGA       INTEGER                       null,
    IGM       INTEGER                       null,
    CRP       TEXT              null,
    RA        TEXT              null,
    RF        TEXT              null,
    C3        INTEGER                       null,
    C4        INTEGER                       null,
    RNP       TEXT              null,
    SM        TEXT              null,
    SC170     TEXT              null,
    SSA       TEXT              null,
    SSB       TEXT              null,
    CENTROMEA TEXT              null,
    DNA       TEXT              null,
    `DNA-II`  INTEGER                       null,
    primary key (ID, Date),
        foreign key (ID) references Patient (ID)
            on update cascade on delete cascade
)

Description file of table Laboratory (Laboratory.csv):
original_column_name,column_name,column_description,data_format,value_description
ID,,identification of the patient,integer,
Date,,Date of the laboratory tests (YYMMDD),date,
GOT,AST glutamic oxaloacetic transaminase,AST glutamic oxaloacetic transaminase,integer,"Commonsense evidence:

Normal range: N < 60"
GPT,ALT glutamic pyruvic transaminase,ALT glutamic pyruvic transaminase,integer,"Commonsense evidence:

Normal range: N < 60"
LDH,lactate dehydrogenase,lactate dehydrogenase,integer,"Commonsense evidence:

Normal range: N < 500"
ALP,alkaliphophatase,alkaliphophatase,integer,"Commonsense evidence:

Normal range: N < 300"
TP,total protein,total protein,real,"Commonsense evidence:

Normal range: 6.0 < N < 8.5"
ALB,albumin,albumin,real,"Commonsense evidence:

Normal range: 3.5 < N < 5.5"
UA,uric acid,uric acid,real,"Commonsense evidence:

Normal range: N > 8.0 (Male)N > 6.5 (Female)"
UN,urea nitrogen,urea nitrogen,integer,"Commonsense evidence:

Normal range: N < 30"
CRE,creatinine,creatinine,real,"Commonsense evidence:

Normal range: N < 1.5"
T-BIL,total bilirubin,total bilirubin,real,"Commonsense evidence:

Normal range: N < 2.0"
T-CHO,total cholesterol,total cholesterol,integer,"Commonsense evidence:
Normal range: N < 250"
TG,triglyceride,triglyceride,integer,"Commonsense evidence:

Normal range: N < 200"
CPK,creatinine phosphokinase,creatinine phosphokinase,integer,"Commonsense evidence:
Normal range: N < 250"
GLU,blood glucose,blood glucose,integer,"Commonsense evidence:
Normal range: N < 180"
WBC,White blood cell,White blood cell,real,"Commonsense evidence:
Normal range: 3.5 < N < 9.0"
RBC,Red blood cell,Red blood cell,real,"Commonsense evidence:

Normal range: 3.5 < N < 6.0"
HGB,Hemoglobin,Hemoglobin,real,"Commonsense evidence:

Normal range: 10 < N < 17"
HCT,Hematoclit,Hematoclit,real,"Commonsense evidence:
Normal range: 29 < N < 52"
PLT,platelet,platelet,integer,"Commonsense evidence:

Normal range: 100 < N < 400"
PT,prothrombin time,prothrombin time,real,"Commonsense evidence:

Normal range: N < 14"
APTT,activated partial prothrombin time,activated partial prothrombin time,integer,"Commonsense evidence:

Normal range: N < 45"
FG,fibrinogen,fibrinogen,real,"Commonsense evidence:

Normal range: 150 < N < 450"
PIC,,,,
TAT,,,,
TAT2,,,,
U-PRO,proteinuria,proteinuria,text,"Commonsense evidence:

Normal range: 0 < N < 30"
IGG,Ig G,Ig G,integer,"Commonsense evidence:

Normal range: 900 < N < 2000"
IGA,Ig A,Ig A,integer,"Commonsense evidence:

Normal range: 80 < N < 500"
IGM,Ig M,Ig M,integer,"Commonsense evidence:

Normal range: 40 < N < 400"
CRP,C-reactive protein,C-reactive protein,text,"Commonsense evidence:

Normal range: N= -, +-, or N < 1.0"
RA,Rhuematoid Factor,Rhuematoid Factor,text,"Commonsense evidence:

Normal range: N= -, +-"
RF,RAHA,RAHA,text,"Commonsense evidence:

Normal range: N < 20"
C3,complement 3,complement 3,integer,"Commonsense evidence:

Normal range: N > 35"
C4,complement 4,complement 4,integer,"Commonsense evidence:

Normal range: N > 10"
RNP,anti-ribonuclear protein,anti-ribonuclear protein,text,"Commonsense evidence:

Normal range: N= -, +-"
SM,anti-SM,anti-SM,text,"Commonsense evidence:

Normal range: N= -, +-"
SC170,anti-scl70,anti-scl70,text,"Commonsense evidence:

Normal range: N= -, +-"
SSA,anti-SSA,anti-SSA,text,"Commonsense evidence:

Normal range: N= -, +-"
SSB,anti-SSB,anti-SSB,text,"Commonsense evidence:

Normal range: N= -, +-"
CENTROMEA,anti-centromere,anti-centromere,text,"Commonsense evidence:

Normal range: N= -, +-"
DNA,anti-DNA,anti-DNA,text,"Commonsense evidence:

Normal range: N < 8"
DNA-II,anti-DNA,anti-DNA,integer,"Commonsense evidence:

Normal range: N < 8"

Declared schema of table Laboratory:
CREATE TABLE Laboratory
(
    ID        INTEGER  default 0            not null,
    Date      DATE default '0000-00-00' not null,
    GOT       INTEGER                       null,
    GPT       INTEGER                        null,
    LDH       INTEGER                        null,
    ALP       INTEGER                        null,
    TP        REAL             null,
    ALB       REAL             null,
    UA        REAL             null,
    UN        INTEGER                       null,
    CRE       REAL             null,
    `T-BIL`   REAL             null,
    `T-CHO`   INTEGER                       null,
    TG        INTEGER                       null,
    CPK       INTEGER                       null,
    GLU       INTEGER                       null,
    WBC       REAL             null,
    RBC       REAL             null,
    HGB       REAL             null,
    HCT       REAL             null,
    PLT       INTEGER                       null,
    PT        REAL             null,
    APTT      INTEGER                       null,
    FG        REAL             null,
    PIC       INTEGER                       null,
    TAT       INTEGER                       null,
    TAT2      INTEGER                       null,
    `U-PRO`   TEXT              null,
    IGG       INTEGER                       null,
    IGA       INTEGER                       null,
    IGM       INTEGER                       null,
    CRP       TEXT              null,
    RA        TEXT              null,
    RF        TEXT              null,
    C3        INTEGER                       null,
    C4        INTEGER                       null,
    RNP       TEXT              null,
    SM        TEXT              null,
    SC170     TEXT              null,
    SSA       TEXT              null,
    SSB       TEXT              null,
    CENTROMEA TEXT              null,
    DNA       TEXT              null,
    `DNA-II`  INTEGER                       null,
    primary key (ID, Date),
        foreign key (ID) references Patient (ID)
            on update cascade on delete cascade
)
5 sample rows of table Laboratory (ID, Date, GOT, GPT, LDH, ALP, TP, ALB, UA, UN, CRE, T-BIL, T-CHO, TG, CPK, GLU, WBC, RBC, HGB, HCT, first 20 of 44 columns):
('27654', '1991-09-11', '34', '36', '567', '166', '4.5', '3.3', '3.8', '29', '0.8', '0.3', '165', NULL, '9', NULL, '5.0', '2.6', '6.4', '20.3')
('27654', '1991-09-17', '29', '31', '579', '154', '5.1', '3.4', '4.2', '36', '0.8', NULL, NULL, NULL, NULL, NULL, '10.4', '2.9', '6.7', '21.6')
('27654', '1991-09-19', '26', '22', '684', '138', '5.5', '3.6', '4.9', '34', '0.9', NULL, NULL, NULL, NULL, '88', '10.5', '3.4', '7.9', '24.7')
('27654', '1991-09-20', '23', '18', '552', '131', '4.2', '2.9', '4.8', '22', '0.7', '0.2', '134', NULL, '10', NULL, '10.3', '2.6', '6.1', '19.3')
('27654', '1991-09-21', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, '14.3', '3.2', '7.2', '23.4')
```

**Decision:** correct

**Reason (optional):**

---

## 116

**Statement:** the attribute value

**About:** column attribute_value of table hero_attribute in database superhero

**Evidence:**

```text
Source passage cited: column: attribute_value
expanded name: attribute value
description: the attribute value
value description: commonsense evidence:
If a superhero has a higher attribute value on a particular attribute, it means that they are more skilled or powerful in that area compared to other superheroes. For example, if a superhero has a higher attribute value for strength, they may be able to lift heavier objects or deliver more powerful punches than other superheroes.

Description file of table hero_attribute (hero_attribute.csv):
original_column_name,column_name,column_description,data_format,value_description
hero_id,hero id,"the id of the hero
Maps to superhero(id)",,
attribute_id,attribute id,"the id of the attribute
Maps to attribute(id)",,
attribute_value,attribute value,the attribute value,,"commonsense evidence:
If a superhero has a higher attribute value on a particular attribute, it means that they are more skilled or powerful in that area compared to other superheroes. For example, if a superhero has a higher attribute value for strength, they may be able to lift heavier objects or deliver more powerful punches than other superheroes."

Data profile of hero_attribute.attribute_value (declared type INTEGER): 3738 rows, 0 NULL, 20 distinct values, minimum '5', maximum '100'; most frequent values: '35' (406), '25' (400), '85' (280), '100' (279), '50' (243), '15' (222), '10' (222), '80' (216), '30' (172), '45' (160), '75' (150), '95' (141)
```

**Decision:** correct

**Reason (optional):**

---

## 117

**Statement:** Documented rule: Normal range: N < 45

**About:** rule 'APTT normal range' in database thrombosis_prediction

**Evidence:**

```text
Source passage cited: column: APTT
expanded name: activated partial prothrombin time
description: activated partial prothrombin time
data format: integer
value description: Commonsense evidence:

Normal range: N < 45

Description file of table Laboratory (Laboratory.csv):
original_column_name,column_name,column_description,data_format,value_description
ID,,identification of the patient,integer,
Date,,Date of the laboratory tests (YYMMDD),date,
GOT,AST glutamic oxaloacetic transaminase,AST glutamic oxaloacetic transaminase,integer,"Commonsense evidence:

Normal range: N < 60"
GPT,ALT glutamic pyruvic transaminase,ALT glutamic pyruvic transaminase,integer,"Commonsense evidence:

Normal range: N < 60"
LDH,lactate dehydrogenase,lactate dehydrogenase,integer,"Commonsense evidence:

Normal range: N < 500"
ALP,alkaliphophatase,alkaliphophatase,integer,"Commonsense evidence:

Normal range: N < 300"
TP,total protein,total protein,real,"Commonsense evidence:

Normal range: 6.0 < N < 8.5"
ALB,albumin,albumin,real,"Commonsense evidence:

Normal range: 3.5 < N < 5.5"
UA,uric acid,uric acid,real,"Commonsense evidence:

Normal range: N > 8.0 (Male)N > 6.5 (Female)"
UN,urea nitrogen,urea nitrogen,integer,"Commonsense evidence:

Normal range: N < 30"
CRE,creatinine,creatinine,real,"Commonsense evidence:

Normal range: N < 1.5"
T-BIL,total bilirubin,total bilirubin,real,"Commonsense evidence:

Normal range: N < 2.0"
T-CHO,total cholesterol,total cholesterol,integer,"Commonsense evidence:
Normal range: N < 250"
TG,triglyceride,triglyceride,integer,"Commonsense evidence:

Normal range: N < 200"
CPK,creatinine phosphokinase,creatinine phosphokinase,integer,"Commonsense evidence:
Normal range: N < 250"
GLU,blood glucose,blood glucose,integer,"Commonsense evidence:
Normal range: N < 180"
WBC,White blood cell,White blood cell,real,"Commonsense evidence:
Normal range: 3.5 < N < 9.0"
RBC,Red blood cell,Red blood cell,real,"Commonsense evidence:

Normal range: 3.5 < N < 6.0"
HGB,Hemoglobin,Hemoglobin,real,"Commonsense evidence:

Normal range: 10 < N < 17"
HCT,Hematoclit,Hematoclit,real,"Commonsense evidence:
Normal range: 29 < N < 52"
PLT,platelet,platelet,integer,"Commonsense evidence:

Normal range: 100 < N < 400"
PT,prothrombin time,prothrombin time,real,"Commonsense evidence:

Normal range: N < 14"
APTT,activated partial prothrombin time,activated partial prothrombin time,integer,"Commonsense evidence:

Normal range: N < 45"
FG,fibrinogen,fibrinogen,real,"Commonsense evidence:

Normal range: 150 < N < 450"
PIC,,,,
TAT,,,,
TAT2,,,,
U-PRO,proteinuria,proteinuria,text,"Commonsense evidence:

Normal range: 0 < N < 30"
IGG,Ig G,Ig G,integer,"Commonsense evidence:

Normal range: 900 < N < 2000"
IGA,Ig A,Ig A,integer,"Commonsense evidence:

Normal range: 80 < N < 500"
IGM,Ig M,Ig M,integer,"Commonsense evidence:

Normal range: 40 < N < 400"
CRP,C-reactive protein,C-reactive protein,text,"Commonsense evidence:

Normal range: N= -, +-, or N < 1.0"
RA,Rhuematoid Factor,Rhuematoid Factor,text,"Commonsense evidence:

Normal range: N= -, +-"
RF,RAHA,RAHA,text,"Commonsense evidence:

Normal range: N < 20"
C3,complement 3,complement 3,integer,"Commonsense evidence:

Normal range: N > 35"
C4,complement 4,complement 4,integer,"Commonsense evidence:

Normal range: N > 10"
RNP,anti-ribonuclear protein,anti-ribonuclear protein,text,"Commonsense evidence:

Normal range: N= -, +-"
SM,anti-SM,anti-SM,text,"Commonsense evidence:

Normal range: N= -, +-"
SC170,anti-scl70,anti-scl70,text,"Commonsense evidence:

Normal range: N= -, +-"
SSA,anti-SSA,anti-SSA,text,"Commonsense evidence:

Normal range: N= -, +-"
SSB,anti-SSB,anti-SSB,text,"Commonsense evidence:

Normal range: N= -, +-"
CENTROMEA,anti-centromere,anti-centromere,text,"Commonsense evidence:

Normal range: N= -, +-"
DNA,anti-DNA,anti-DNA,text,"Commonsense evidence:

Normal range: N < 8"
DNA-II,anti-DNA,anti-DNA,integer,"Commonsense evidence:

Normal range: N < 8"

Data profile of Laboratory.APTT (declared type INTEGER): 13908 rows, 13857 NULL, 27 distinct values, minimum '57', maximum '146'; most frequent values: '95' (7), '96' (6), '93' (4), '107' (3), '99' (3), '88' (3), '111' (2), '109' (2), '101' (2), '86' (2), '146' (1), '143' (1)
```

**Decision:** correct

**Reason (optional):** no value below 45 is weird but matches description

---

## 118

**Statement:** The district_id identifies the location of the branch associated with the account, as indicated by its expanded name.

**About:** column district_id of table account in database financial

**Evidence:**

```text
Source passage cited: column: district_id
expanded name: location of branch
description: location of branch
data format: integer

Description file of table account (account.csv):
original_column_name,column_name,column_description,data_format,value_description,
account_id,account id,the id of the account,integer,,
district_id,location of branch,location of branch,integer ,,
frequency,frequency,frequency of the acount,text,,"""POPLATEK MESICNE"" stands for monthly issuance
""POPLATEK TYDNE"" stands for weekly issuance
""POPLATEK PO OBRATU"" stands for issuance after transaction"
date,date,the creation date of the account,date,in the form YYMMDD,

Data profile of account.district_id (declared type INTEGER): 4500 rows, 0 NULL, 77 distinct values, minimum '1', maximum '77'; most frequent values: '1' (554), '70' (152), '74' (135), '54' (128), '64' (92), '72' (88), '68' (83), '5' (65), '46' (59), '59' (57), '52' (57), '36' (57)
```

**Decision:** correct

**Reason (optional):**

---

## 119

**Statement:** The identification number identifying the constructor (team) that the driver drove for during that qualifying session.

**About:** column constructorId of table qualifying in database formula_1

**Evidence:**

```text
Source passage cited: CREATE TABLE qualifying
(
    qualifyId     INTEGER
        primary key autoincrement,
    raceId        INTEGER default 0 not null,
    driverId      INTEGER default 0 not null,
    constructorId INTEGER default 0 not null,
    number        INTEGER default 0 not null,
    position      INTEGER,
    q1            TEXT,
    q2            TEXT,
    q3            TEXT,
    foreign key (raceId) references races(raceId),
    foreign key (driverId) references drivers(driverId),
    foreign key (constructorId) references constructors(constructorId)
)

Description file of table qualifying (qualifying.csv):
original_column_name,column_name,column_description,data_format,value_description
qualifyId ,qualify Id ,the unique identification number identifying qualifying ,integer ,"How does F1 Sprint qualifying work? Sprint qualifying is essentially a short-form Grand Prix – a race that is one-third the number of laps of the main event on Sunday. However, the drivers are battling for positions on the grid for the start of Sunday's race. "
raceId ,race Id ,the identification number identifying each race ,integer ,
driverId ,driver Id,the identification number identifying each driver ,integer ,
constructorId ,constructor id ,constructor Id ,integer ,
number ,,number ,integer ,
position ,,position or track of circuit ,integer ,
q1 ,qualifying 1 ,time in qualifying 1 ,text,"in minutes / seconds / ... 
commonsense evidence: 
Q1 lap times determine pole position and the order of the front 10 positions on the grid. The slowest driver in Q1 starts 10th, the next starts ninth and so on. 
All 20 F1 drivers participate in the first period, called Q1, with each trying to set the fastest time possible. Those in the top 15 move on to the next period of qualifying, called Q2. The five slowest drivers are eliminated and will start the race in the last five positions on the grid. "
q2 ,qualifying 2 ,time in qualifying 2 ,text,"in minutes / seconds / ... 
commonsense evidence: 
only top 15 in the q1 has the record of q2 
Q2 is slightly shorter but follows the same format. Drivers try to put down their best times to move on to Q1 as one of the 10 fastest cars. The five outside of the top 10 are eliminated and start the race from 11th to 15th based on their best lap time. "
q3 ,qualifying 3 ,time in qualifying 3 ,text,"in minutes / seconds / ... 
commonsense evidence: 
only top 10 in the q2 has the record of q3 "

Data profile of qualifying.constructorId (declared type INTEGER): 6967 rows, 0 NULL, 41 distinct values, minimum '1', maximum '210'; most frequent values: '6' (638), '3' (637), '1' (635), '15' (502), '9' (450), '5' (415), '4' (370), '10' (349), '131' (283), '7' (236), '18' (222), '17' (221)
```

**Decision:** correct

**Reason (optional):**

---

## 120

**Statement:** The table contains per-lap timing data for drivers in races, with each row identified by the combination of race, driver, and lap number. It stores the driver's position during that lap and the lap time both as a text string and in milliseconds.

**About:** table 'lapTimes' in database formula_1

**Evidence:**

```text
Source passage cited: CREATE TABLE lapTimes
(
    raceId       INTEGER not null,
    driverId     INTEGER not null,
    lap          INTEGER not null,
    position     INTEGER,
    time         TEXT,
    milliseconds INTEGER,
    primary key (raceId, driverId, lap),
    foreign key (raceId) references races(raceId),
    foreign key (driverId) references drivers(driverId)
)

Description file of table lapTimes (lapTimes.csv):
original_column_name,column_name,column_description,data_format,value_description
raceId ,race ID ,the identification number identifying race,integer ,
driverId ,driver ID ,the identification number identifying each driver ,integer ,
lap ,,lap number ,integer ,
position ,,position or track of circuits  ,integer ,
time ,,lap time  ,text,in minutes / seconds / ... 
milliseconds ,,milliseconds ,integer ,

Declared schema of table lapTimes:
CREATE TABLE lapTimes
(
    raceId       INTEGER not null,
    driverId     INTEGER not null,
    lap          INTEGER not null,
    position     INTEGER,
    time         TEXT,
    milliseconds INTEGER,
    primary key (raceId, driverId, lap),
    foreign key (raceId) references races(raceId),
    foreign key (driverId) references drivers(driverId)
)
5 sample rows of table lapTimes (raceId, driverId, lap, position, time, milliseconds):
('2', '1', '1', '10', '1:52.965', '112965')
('2', '1', '2', '10', '1:41.865', '101865')
('2', '1', '3', '10', '1:40.869', '100869')
('2', '1', '4', '11', '1:42.006', '102006')
('2', '1', '5', '11', '1:40.427', '100427')
```

**Decision:** correct

**Reason (optional):**
