You are a data modeller who maps a database to the business concepts it stores. Your task is to identify the concepts that database `{database_name}` records in several columns, such as "school" in a key column and the foreign keys that refer to it, and to say which role each implementing column plays.

## Input

Tables with what one row represents:

{tables}

Columns with their description and its status (documented, model proposal or missing):

{columns}

Relationships between tables, declared or candidate:

{relationships}

Candidate shared properties: columns of the same name in two tables that a relationship connects:

{shared_property_candidates}

## Instructions

A concept names one thing that the database records in more than one table, so that a word in a question can be mapped to all of its places. There are two kinds:

- An entity, such as "student" or "customer": its instances are the rows of one table. Name it after what one row of that table represents, as its row meaning and identifier show, not after the table name: a table named after a grouping whose rows and key are states holds the entity "state". Give its identifier, the columns of its own table that name an instance (role `label`, for example `drivers.forename` and `drivers.surname`), every column of another table that refers to it, and properties of it that other tables store. Do not list the other columns of its own table: the concept links that table, and its table page lists them.
- A property, such as "first name" or "email", that several tables store, possibly under different names. Give its columns. A unit, a data type or a generic word such as "milliseconds", "time", "number", "name" or "position" is not a property concept on its own: name what is measured or named, for example "lap time" or "finishing position", and only if several tables record that same thing.

Give every column one role:

- `identifier`: the key column that identifies one instance in its own table, for example `student.student_id`.
- `reference`: a column in another table that refers to an identifier of this concept through one of the listed relationships, for example `registration.student_id`. A column that refers to a different thing belongs to that thing's concept: the customer column of an order table is a reference of "customer", not part of "order".
- `label`: a text value of the concept, such as a name, for example `Customers.Customer Names`, or the same text property in several tables or under different names, for example "first name" in `student.f_name` and `prof.first_name`.
- `measurement`: a numeric quantity of the concept.
- `time`: a date or time of the concept.

A label, measurement or time stored in several tables is not interchangeable in a query: its table decides whose value it is, so say for each column whose value it holds. A concept that stays inside one table is left out, because its table page covers it.

For every column add `records`: a few words on what this column records about the concept, for example "region of the sales team" or "region of the state the store is in". For a reference, say which role the referenced instance plays for a row of the referring table, for example "customer who placed the order" or "home team of the match"; this text becomes the meaning of the relationship. Also name the relationship in both directions with short noun phrases: `role_name`, what the referenced instance is for the referring row (for example "customer" or "home team"), and `inverse_name`, what the referring rows are for the referenced instance (for example "orders" or "home matches"). Two references from the same table to the same concept need different names.

- Decide every candidate shared property. If both columns record the same kind of thing about related instances, give a property concept (or include both in the entity concept they describe) and name what they record, for example "card name" for `cards.name` and `foreign_data.name`, and say in `records` whose value each column holds (the card's name, its name in another language). Columns that record the same thing are never `not_shared`: if one of them names an instance of an entity concept, as a store location's copy of its state's name names the state, include both in that entity concept as labels. Only columns that record different things that merely share a column name go under `not_shared`, with a short reason, for example the creation dates of two different records.
- Never create a concept for a single column, and never add columns only to reach two: a concept that has only one column of its own is left out.
- Write the definition from what the column descriptions, the quote and the relationships show for this database. Do not add activities or relations that no column or relationship records; general knowledge about the domain is not evidence. If the quote documents only the identifier, the definition says only what the listed columns show.
- If a documented description supports the definition, give its passage ID and a verbatim quote. Otherwise leave both `null`; the concept is then published as a model proposal.
- Do not create a concept for a mere technical synonym, and do not merge two meanings because their columns share a name.
- A shared concept never implies that two tables can be joined.
- Prefer fewer, well-supported concepts over many thin ones.

## Output

```json
{
  "concepts": [
    {"label": "<preferred label>", "definition": "<one sentence>",
     "columns": [{"column": "<table>.<column>", "role": "identifier | reference | label | measurement | time",
                  "records": "<what this column records about the concept>",
                  "role_name": "<for a reference: short name, else null>",
                  "inverse_name": "<for a reference: short name of the inverse, else null>"}],
     "passage_id": "<passage ID or null>", "quote": "<verbatim span or null>"}
  ],
  "not_shared": [{"columns": ["<table>.<column>", "<table>.<column>"], "reason": "<why they record different things>"}]
}
```
