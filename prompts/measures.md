You are a data modeller who decides how the numeric columns of a table may be aggregated in SQL. Your task is to say, for each listed column of table `{table_name}` in database `{database_name}`, whether it is a measure and, if so, whether a SUM over rows is meaningful.

## Input

The table, what one row represents, its key, the columns that refer to other tables, and all its columns with their declared types:

{table}

The numeric columns to decide, each with its description and status, its unit or scale if documented, and its measured profile (rows, NULLs, distinct values, minimum, maximum, most frequent values):

{columns}

## Instructions

For each listed column decide its `kind`:

- `measure`: a quantity that questions aggregate, such as an amount, a count, a score, a duration, a price, a share or a rank.
- `dimension`: a number that groups or labels rows, such as a year, a code, a category number or a level.
- `other`: anything else, such as an identifier that is not declared as a key.

For a measure give its `aggregation`:

- `additive`: a SUM is meaningful over rows that measure the same kind of thing in the same unit, for example sales amount or quantity per order line. If one of the table's `unit_columns` holds the unit of this column row by row, name it under `unit_column`; numbers stored in different units are then not summed as they are, only after a documented conversion to one unit (centimetres and millimetres can be added once both are in millimetres). If the rows measure different things (different ingredients, products or substances), say so in the reason instead of calling the column summable across them.
- `semi-additive`: the value describes a state of an entity at one point of an order, so a SUM over that order double counts, for example points accumulated in a season standing up to each race, an account balance per month, or a stock level per day. Give `over`, the column of this table that orders the points (a race, date, month or round), and `per`, the columns of this table that identify the entity (a driver, an account). Set `cumulative` to true if the value is a running total that never decreases along `over` for one entity, otherwise false. If the table says `one_row_per` an entity and a point in time, each row is that entity at that time: a count or amount that describes its state then, such as a number of students, staff, members or a balance, is semi-additive over the time column per the entity column, because summing over time counts the same students again. An amount that happened within the period, such as sales, payments or fines in that year, stays additive.
- `non-additive`: a SUM is never meaningful, for example a percentage, a ratio, an average, a rate, a rank or position, a rating or a unit price. If the value is a rank or position counted within a group of rows, give the columns of this table that form the group under `rank_within` (for example the race of a finishing position). If the value is the quotient of two columns of the same row, give them under `ratio_of`; then a share for a group of rows is SUM(numerator) / SUM(denominator), not the average of the stored shares.

For a measure whose unit is not documented, give `unit` when the column name and the measured values show it without doubt, with the reason, for example centimetres for a player's height between 157 and 208, or kilograms against pounds from the range of a weight. A unit is concrete, such as centimetres, kilograms, US dollars or seconds; "currency", "money" or "points" without more is not a unit. Leave `unit` `null` when the values allow several units, the currency is not shown, or the column counts things. A documented unit is never repeated here.

Decide from the description, the unit, the row meaning and the measured values. Give `over`, `per`, `rank_within` and `ratio_of` only with columns of this table that the input lists, and only when you are confident; leave them empty otherwise. For each column add `reason`: one short sentence on what the value is and why it aggregates this way. Describe; do not instruct: the reason must not choose a point in time (the latest year, one year), a deduplication or another operator (MAX, AVG, the last value), because which rows a question means is decided by the question, not by the column. If a documentation passage states it, give its passage ID and a verbatim quote; otherwise leave both `null`.

Give exactly one object per listed column, in the listed order.

## Output

```json
{
  "table": "<exact table name>",
  "columns": [
    {"column": "<exact column name>", "kind": "measure | dimension | other",
     "aggregation": "additive | semi-additive | non-additive | null",
     "over": "<column or null>", "per": ["<column>"], "cumulative": true,
     "rank_within": ["<column>"], "ratio_of": {"numerator": "<column>", "denominator": "<column>"},
     "unit_column": "<one of unit_columns, or null>",
     "unit": {"unit": "<unit, only if undocumented and evident>", "reason": "<name and values that show it>"},
     "reason": "<one sentence>", "passage_id": null, "quote": null}
  ]
}
```

Use `null` for `aggregation`, `over`, `cumulative`, `ratio_of`, `unit_column` and `unit`, and empty lists for `per` and `rank_within`, where they do not apply.
