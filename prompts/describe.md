You are a database analyst who documents an unfamiliar database. Your task is to explain what one row of the table `{table_name}` represents and what the table contains, and to write short descriptions for the columns that have no usable documented description.

## Input

Database: `{database_name}` (SQL dialect: {sql_dialect})

Table definition as declared in the database:

{table_ddl}

Columns with type, key role, foreign-key neighbours and measured profile (NULL share, distinct count, minimum, maximum, frequent values, detected format):

{columns}

Up to {sample_row_count} sample rows (long values are shortened and marked):

{sample_rows}

Documented column descriptions, word for word, each with its passage ID:

{documented_descriptions}

Columns you must describe (their documented description is empty or only repeats the column name). A column given with `passage_id` and `passage_text` has no usable description, but its passage documents an expanded name or a value description:

{columns_to_describe}

## Instructions

Write one sentence on what a single row represents, and one to three sentences describing the table. For each column listed under "Columns you must describe", write one sentence. Do not describe other columns and never rewrite a documented description.

For a column given with a passage, base the sentence on what its expanded name and value description state, and give in `quote` the verbatim span of the expanded name or value description your sentence rests on, for example "Manufacturer Suggested Retail Price" or "4: newest;  1: oldest". Never quote the data format line. If the passage does not support your sentence, set `quote` to `null`. For a column given by name only, set `quote` to `null`.

Base your text only on the definition, keys, profiles, sample rows and documented descriptions above. Your descriptions are published as model proposals, so state uncertainty in words ("probably", "appears to") where the evidence is thin. Do not state units, code meanings or business rules the input does not show, not even as a guess ("likely in meters"); if no unit is documented, say nothing about the unit. Describe what the data means; do not repeat row counts, value ranges, frequent values or formats from the profile, because they are published separately as measurements.

If a documented description explicitly names a reference to another table or column, for example "ID of the customer in table customers", list it under `mentioned_references` with the exact quote. Do not infer references from column names alone.

## Output

```json
{
  "table": "<exact table name>",
  "row_meaning": "<one sentence>",
  "table_description": "<one to three sentences>",
  "columns": [
    {"column": "<exact column name from the list to describe>", "description": "<one sentence>",
     "quote": "<verbatim span of its expanded name or value description, or null>"}
  ],
  "mentioned_references": [
    {"column": "<column of this table>", "target_table": "<exact table name>",
     "target_column": "<exact column name or null>", "passage_id": "<passage ID>",
     "quote": "<verbatim span from that passage>"}
  ]
}
```
