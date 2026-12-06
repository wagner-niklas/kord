# Statement audit

How often are the statements in the bundles correct? A stratified random sample of 120 statements from the BIRD Mini-Dev SQLite bundles was judged by a language model and, with the same sheet, by two people.

## Sample

The population is every `kord:Claim` of the Mini-Dev SQLite bundles whose evidence basis is `documented` (taken from a source passage, 1,114 statements) or `hypothesized` (proposed by the builder model, 585 statements). The sample draws 60 of each basis with seed 0 and at most three statements per table and basis. All 120 statements are in the published bundles with the same text.

Each statement is shown with what it is about and the evidence the builder had: the cited source passage, BIRD's description file of each table involved, a profile of each column involved and, for statements about a table or concept, its schema and sample rows. Raters do not see the evidence basis, how the statement was made or checked, or another rater's verdict. Verdicts are `correct`, `partly`, `wrong` and `unverifiable`. The rule and two worked examples are the same for the model and the people ([sheet.md](sheet.md)).

## Raters

- Model: Claude Opus 5.5 (`claude-opus-5-5`), one call per statement, prompt in [design.json](design.json).
- Two reviewers, each with a B.Sc. and experience with entity-relationship models (2 and 4 years). Both consented to take part and were not involved in the development of KORD or any other part of the project. They worked independently on the shuffled sheet and are anonymous here.

## Verdicts

| Rater | Basis | correct | partly | wrong | unverifiable |
|---|---|---:|---:|---:|---:|
| Model | documented | 57 | 1 | 2 | 0 |
| Model | hypothesized | 45 | 9 | 5 | 1 |
| Reviewer 1 | documented | 53 | 4 | 3 | 0 |
| Reviewer 1 | hypothesized | 47 | 4 | 5 | 4 |
| Reviewer 2 | documented | 55 | 2 | 3 | 0 |
| Reviewer 2 | hypothesized | 48 | 4 | 5 | 3 |

## Agreement

Cohen's kappa over the four verdicts, and over `correct` or `partly` against `wrong` or `unverifiable`. The interval is the 2.5th to 97.5th percentile of 10,000 bootstrap resamples of the 120 statements (seed 0).

| Raters | Items | Agreement | Kappa | Bootstrap 95 % CI | Kappa, correct or partly |
|---|---:|---:|---:|---|---:|
| Model and reviewer 1 | 120 | 90.0 % | 0.65 | 0.43 to 0.81 | 0.78 |
| Model and reviewer 2 | 120 | 90.0 % | 0.62 | 0.40 to 0.79 | 0.83 |
| Reviewer 1 and reviewer 2 | 120 | 93.3 % | 0.76 | 0.58 to 0.90 | 0.86 |

The model judged 7 statements wrong. Both reviewers judged all 7 wrong as well.

## Correct by label

Share of statements judged `correct`, by the labels the raters did not see. Lifecycle and extraction method are read from the bundle graphs. Every hypothesized statement is a candidate with extraction method `model-proposal`.

| Group | Items | Model | Reviewer 1 | Reviewer 2 |
|---|---:|---:|---:|---:|
| accepted | 42 | 95.2 % | 92.9 % | 92.9 % |
| candidate | 78 | 79.5 % | 78.2 % | 82.0 % |
| verbatim | 29 | 93.1 % | 89.7 % | 89.7 % |
| model-extraction | 31 | 96.8 % | 87.1 % | 93.5 % |

`agreement.json` also holds Wilson 95 % intervals for every share of `correct` and `wrong`.

## Files

| File | Content |
|---|---|
| `design.json` | sample design, population sizes, worked examples and the judge prompt |
| `verdicts.json` | the 120 statements with the evidence shown and the model's verdict and reason |
| `sheet.md` | the review sheet as issued to the reviewers |
| `review-key.json` | item number of the shuffled sheet to statement and model verdict |
| `reviews/review_1.md`, `reviews/review_2.md` | the returned sheets |
| `agreement.json` | verdict counts, shares with Wilson intervals, agreement with bootstrap intervals and the overlap of `wrong` verdicts, written by the command below |

Decisions are read leniently, so `unverifiably` counts as `unverifiable`. Each returned sheet must carry the statement of the key for every item.

## Reproduce

```bash
.venv/bin/python -m evaluation.statement_audit agreement --dir results/statement-audit
```

`run`, `summary` and `sheet` in `evaluation/statement_audit.py` drew the sample, ran the model judge and wrote the sheet (`--name bird-mini-dev-sqlite`, outputs under `work/statement-audit/`).
