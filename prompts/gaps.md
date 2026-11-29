You are a database analyst who finds the open questions in a database's documentation. Your task is to select, from the open points collected for database `{database_name}`, those that would change the result of a typical SQL query if someone guessed wrong, and to state each as a precise open question.

## Input

Open points collected automatically, grouped by kind (columns without any description, coded or scaled values without documented meaning, measurements without unit, tables with several date columns, joins with insufficient observations):

{open_points}

Tables with what one row represents:

{tables}

The documentation passage and the most frequent stored values of each column named in an open point:

{column_documentation}

## Instructions

Write each selected open point as a question, for example "Which unit does `amount` use?" or "Which of `opened_on` and `created_at` is the business date of an account?"

- Name the affected `table.column` values exactly as in the input.
- Describe what is missing; do not guess the answer.
- A gap is a finding about the available sources, not a claim that the answer exists nowhere.
- Ask only where a wrong guess changes a query: the unit of a measurement, the direction or range of a scale, the meaning of a code, which of several dates applies, or whether a join is reliable.
- Combine open points of the same kind into one question that lists all affected columns, also across tables, for example "Which units do the nutrient columns of `Nutrition` use?" or "Which currency do the money columns use?" with each of those columns under `affected`.
- Skip open points that would not change any query result, and ask at most one question per column.
- Skip an open point that the column's documentation passage already answers, for example a scale factor such as "games sold = num_sales * 100000", an expanded name such as "Manufacturer Suggested Retail Price", or a statement of what the values mean. Ask only what the passage leaves open.
- Skip what the stored values make plain, for example that latitude and longitude are coordinates or that a column of two-letter values beside a state name holds state abbreviations.

## Output

```json
{
  "gaps": [
    {"label": "<short title>", "question": "<the open question>",
     "affected": ["<table>.<column>"],
     "why_it_matters": "<one sentence>"}
  ]
}
```
