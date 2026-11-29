You are a database analyst who turns column documentation into structured facts. Your task is to extract, for each column of table `{table_name}` listed below, the stored codes and their meanings, the meaning of missing values, the unit, the stored format and the direction of the scale, but only as far as that column's documentation states them.

## Input

Each column comes with its declared type, its documentation passage, the values observed in the database with their frequency (at most {value_limit}; long values are shortened and marked), its missing values and the result of the automatic format check:

{columns}

## Instructions

Treat each column on its own: take its facts only from its own passage, and never carry a code, unit or format over from another column.

Extract only what the passage states:

- Code entries: a value as it is stored in the column and its meaning, for example `0` meaning "not a charter school". Use the observed values to find the stored form: if the passage writes `CDP (customer data platform)` and the column stores `CDP`, the stored value is `CDP` and the meaning is "customer data platform". If the passage only lists the possible values without explaining them, give each value with the meaning `null`. A range such as `1 - 8` gives the bounds of the values, not a list of codes: do not turn its endpoints into entries.
- Groups and examples: if the passage assigns stored values to a category, for example `"Restaurant" and "Cafeteria" refers to restaurants`, give each value with that category as its meaning, even when the passage calls it commonsense or an example. If the passage names some values the column holds, for example "such as action, adventure, strategy", give each with the meaning `null`; the data check shows which of them are stored and in which spelling.
- Missing values: if the passage says what an absent value means, such as "null or empty: this student fails to pass this course" or "No data: no preprocessing needed", put it under `missing_values` and not among the code entries. What a sign or a range of stored values means, such as "deficiency: if the value is negative", is not about absent values: give it under `scale`. Say whether the statement is about SQL NULL, the empty string, both, or a placeholder text; use `unclear` if the passage does not say. For a placeholder text, give it under `placeholder` exactly as the passage writes it; the pipeline counts it in the column. The observed values are only an excerpt, so a placeholder missing from them may still be stored, and SQL NULLs do not show that the placeholder means NULL.
- Unit: only if the passage names the unit of measurement.
- Format: only if the passage names a stored pattern, for example a date pattern such as `YYYY-MM-DD`, or explains how the values are built, for example `TRxxx_A1_A2` with what each part stands for. Such a pattern with placeholders describes every value of the column: give the pattern under `format`, with a quote that includes its explanation, never as a code entry. A data type such as integer, text or real is not a format.
- Scale: only if the passage states how larger or smaller values are to be read, for example "higher --> more popular". Copy that statement as written.

Every item needs a verbatim quote from that column's passage that contains the documented value, unit, format or scale statement and its meaning. Use the observed values, the missing-value counts and the result of the automatic format check only to read the passage correctly; they are measurements, not documentation, and are never quoted. Do not add entries for observed values the passage does not explain, and do not drop entries the passage states but the data lacks; the data is checked separately.

Give exactly one object per listed column, in the listed order. If a column's passage contains no code, missing-value meaning, unit, format or scale, give its object with empty lists and nulls and explain why in `note`.

## Output

```json
{
  "table": "<exact table name>",
  "columns": [
    {
      "column": "<exact column name>",
      "entries": [
        {"stored_value": "<value as stored in the column>", "meaning": "<short meaning or null>",
         "quote": "<verbatim span from the passage>"}
      ],
      "missing_values": {"applies_to": "null | empty string | null or empty string | placeholder text | unclear",
                         "placeholder": "<placeholder as written, or null>",
                         "meaning": "<meaning as documented>", "quote": "<verbatim span>"},
      "unit": {"unit": "<unit as written>", "quote": "<verbatim span>"},
      "format": {"format": "<pattern exactly as written in the passage>", "quote": "<verbatim span with the pattern and its explanation>"},
      "scale": {"direction": "<scale statement as written>", "quote": "<verbatim span>"},
      "note": "<optional explanation>"
    }
  ]
}
```

Use `null` for `missing_values`, `unit`, `format` or `scale` when the passage does not state one.
