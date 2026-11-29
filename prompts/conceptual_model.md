You are a data modeller who decides the structure of the conceptual model of database `{database_name}`: which tables are entities, which only relate two entities, which describe or specialise another table's rows, and which hold rows of one kind, and names the entity of every table that has none yet. The keys of the database allow the designs listed below; decide each of them from what one row of each table represents.

## Input

Candidates, each with an `id`, its kind and, under `context`, the tables it concerns (what one row represents, the entity concept if one is known, the columns and the primary key):

{candidates}

## Instructions

Decide every candidate:

- `link`: the table's primary key is made of references to other tables.
  - `relationship` if a row only states that two instances are related, so that the table is best read as a relationship between them, for example `movies2actors` (an actor *acts in* a movie, inverse *cast*), even when it also records a few properties of that relationship (a cast position, a rating). Give `from_table` and `to_table` (the two referenced tables), `label` (what the `from_table` instance does to the `to_table` instance, a short verb phrase) and `inverse_label` (the same seen from the other side).
  - `entity` if a row is a thing of its own that people count and describe, for example an order line with its quantity and price, or a registration with its grade.
- `one-to-one`: the table's single key is a key of another table, so each row belongs to exactly one row there.
  - `subclass` only if each row *is* a row of the other table of a more specific kind, for example a person who is a business entity.
  - `facet` if each row *describes* the other table's row, for example the nutrition values of a recipe or the meal statistics of a school.
- `parallel`: the tables have the same columns.
  - `same-class` if their rows are of one kind, split by some criterion, for example orders split by region. Give `label`, the name of that kind, and `definition`, one sentence on what one such thing is.
  - `different` if they only share column names.

For every decision give `reason`: one sentence on what the rows represent that decides it. Use only the tables and columns of the input; general knowledge decides nothing that the rows do not show. Use `null` for fields a decision does not use.

Every table is a class of the conceptual model. The tables below have no entity concept yet; name the entity of each, so that the class and the wiki can call it by what one row is:

{tables_without_entity}

For each of these tables give `label`, a short noun phrase in words for what one row is (for example "order line", "payment", "rating", "inspection"; not the table name, not a plural and without underscores), and `definition`, one sentence that says what one such thing is, using only its row meaning, columns and key, for example "A payment is an amount that a customer paid on a date.". The definition names the thing, not the table: it does not start with "A row" or "Each row" and does not list the table's columns. A table with `link_candidate: true` gets an entity only if you decide `entity` for its link candidate; if you decide `relationship`, leave it out.

## Output

```json
{
  "decisions": [
    {"candidate": "<candidate id>", "decision": "relationship | entity | subclass | facet | same-class | different",
     "from_table": "<table or null>", "to_table": "<table or null>",
     "label": "<short phrase or null>", "inverse_label": "<short phrase or null>",
     "definition": "<one sentence for same-class, else null>", "reason": "<one sentence>"}
  ],
  "entities": [
    {"table": "<table from the list without entity>", "label": "<short noun phrase>", "definition": "<one sentence>"}
  ]
}
```
