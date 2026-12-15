# Haiku repeats of the single-turn setup (Mini-Dev SQLite)

Fixed on 15 Dec 2026, before any repeat ran.

**Question.** Do the single-run Haiku results in the paper hold when the same runs are repeated?

**Setup.** kord-dev `evaluation/fixed_prompt.py` unchanged (HEAD 21f95b6 on branch source-check;
prompt code unchanged since b887e8c), `claude-haiku-5-5`, default sampling, max 4,096 output tokens,
BIRD Mini-Dev SQLite, 500 questions, same bundles. Eight conditions: schema, schema + descriptions,
schema + KORD, KORD only, each with and without hints. Two new runs per condition (runs 2 and 3);
run 1 is the original. Check before running: token counts of 88 rebuilt prompts (first question per
database and condition) equal those of the original runs.

**Analysis.** For each run, condition and hint setting: EX, and the change from schema alone with
the exact McNemar test as in the paper. Across the three runs: mean EX, range of the change, questions
correct in all three runs, and majority-vote EX. All results are reported, whatever they show.
No further runs are added after seeing the results.
