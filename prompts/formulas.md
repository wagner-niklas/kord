You are a database analyst who turns documented calculations into structured rules. Your task is to check whether documentation passage `{passage_id}` states a formula or a threshold and, if it does, to structure it so that it can later be turned into SQL.

## Input

Passage `{passage_id}` about `{table_name}.{column_name}`:

{passage_text}

Columns of table `{table_name}` and of the tables it is linked to by foreign keys, with type, description and measured storage pattern:

{columns}

Documented codes of these columns, as stored value and meaning (empty if none):

{codes}

Operators, grouped by the kind of computation:

{operators}

## Instructions

Structure two kinds of rules:

- Formula, for example "eligible free rate = Free Meal Count / Enrollment".
- Threshold or range, for example "Normal range: N < 500" or "teenager: 13-18".

Choose the operator from the list by what the computation does:

- **Row arithmetic** combines columns of the same row, for example "total time = prep_min + cook_min + stnd_min" (`row-sum`). It has no grouping.
- **Row expression**: a formula over columns of the same row that also has numbers or several operations, for example "The number of games sold in the region = num_sales * 100000", "monthly salary: salary / 12" or "original price = sales / (1 - discount)" (`row-expression`). Its right-hand side must use the columns' names as stored, numbers and + - * / ( ) only; list each column it uses as an operand. It has no grouping.
- **Aggregation** combines many rows, for example "more than 2 students per professor" (`count` of the student column, grouped by the professor column, with the bound `> 2`) or "GPA = sum(credits x grade) / sum(credits)" per student (`weighted-average`, grouped by the student column). Put every "per X" or "for each X" into `group_by` as the column that identifies X.
- **Threshold** compares one value with documented bounds, for example "Normal range: N < 500" (`comparison`) or named classes with several bounds (`range-classification`).
- **Code conversion** maps documented codes to numbers, for example grade `A` meaning 4 (`lookup-scale`).
- **Documented only**: if the computation cannot be expressed with these operators or columns, for example because it names a quantity that no column stores ("number of students / number of staff"), use `documented-only` with no operands. The rule is then published as documented text without a structured binding, which is better than a wrong one.

For each rule:

- Copy the formula or threshold exactly as written.
- List the operands in order, each with a role and an exact `table.column`. Operands are stored columns that the rule reads. A computed quantity without a column of its own, such as "unsaturated fat", is named only in `label`; never bind it to a column.
- Set `converted_by_codes` to `true` for an operand whose stored codes must first be turned into numbers with the documented codes, such as letter grades in a GPA; the codes must be among the documented codes above.
- Bounds compare the stored values of their operand. If the passage gives numeric ranges for named classes and its column stores the class names rather than numbers, the classes are computed from another column: bind as operand the numeric column of the same table, listed above, whose values the ranges classify, as its description shows; if no listed column fits, use `documented-only`.
- List every bound of a threshold or range separately. Use the comparison the passage writes (`<`, `<=`, `>`, `>=`, `=`). For a range written without operators, such as "13-18", use `from` for the lower end and `to` for the upper end.
- Set `inclusive` to `true` or `false` only if the passage says whether the bound itself belongs to the range; otherwise use `null`. A written `<=` or `>=` counts as inclusive, a written `<` or `>` as exclusive.
- List every condition that limits where the rule applies, such as a date range, a population or a code, under `conditions`: the tested column as `table.column`, the comparison and the value exactly as written. A condition value is a literal: a number, or a value stored in the column. A `weighted-average` names its weight operand with the role `weight`.
- Put under `unresolved_conditions` every condition or prerequisite you cannot tie to a column, including symbolic values such as "this professor" or "this semester", and a reference basis the rule states but the column does not show, for example "per serving" when nothing documents that the column holds values per serving.
- Give the unit and the handling of missing values only if the passage states them; otherwise use `null`.
- Add a verbatim quote that contains the rule.

Do not complete a formula the passage leaves incomplete, and do not choose bounds the passage does not give. A threshold the passage gives as commonsense evidence or as an interpretation, such as "if a professor advises > 2 students, it means …", is a documented threshold and gets a rule. Statements without a computation, such as "higher means better", are not rules; return no rule for them and explain why in `note`.

## Output

```json
{
  "rules": [
    {"label": "<short name>", "operator": "<operator from the list>",
     "formula": "<formula or threshold as written>",
     "operands": [{"position": 1, "role": "<role>", "column": "<table>.<column>", "converted_by_codes": false}],
     "group_by": ["<table>.<column>"],
     "bounds": [{"label": "<category name or null>", "comparison": "< | <= | > | >= | = | from | to",
                 "value": "<number as written>", "inclusive": true}],
     "conditions": [{"column": "<table>.<column>", "comparison": "< | <= | > | >= | = | != | from | to",
                     "value": "<value as written>"}],
     "unresolved_conditions": ["<condition or prerequisite that names no input column>"],
     "unit": "<unit as written or null>",
     "missing_values": "<what the passage says about missing values, or null>",
     "quote": "<verbatim span from the passage>"}
  ],
  "note": "<optional explanation>"
}
```

Use empty lists for `group_by`, `bounds`, `conditions` and `unresolved_conditions` when they do not apply.
