# How TNPSC builds Group 4 questions

Measured on the 400 questions of Group 4 2024 + 2025, verified against TNPSC's final answer keys.

**Part B (GS + aptitude):** Direct 116 · Multi-statement 37 · Assertion–Reason 25 · Match 15 · Order 6 · Wrong-pair 1.
**Part A (Tamil):** Direct 146 · Match 20 · Wrong/odd-one-out 14 · Assertion–Reason 11 · Multi 6 · Order 3.

Assertion–Reason and multi-statement questions concentrate in Economy/TN development, TN history and Polity.

## The setter's templates
1. Textbook line → statement (one swapped year/name makes it false).
2. Policy note / Economic Survey → data statement.
3. Pair tables → match-the-following / find the wrong pair.
4. Timeline → arrange chronologically (anchor first and last).
5. Cause and effect → Assertion–Reason.
6. Thirukkural: chapter counts, meanings, chapter names, translators.
7. Part A rules: one planted grammar error; marabu (sounds, young ones); English→Tamil terms.
8. Passage + 3 direct questions.

## Generator
`data/src/facts.py` holds verified fact tables. The site's **Patterns** page turns them into new questions in formats 3, 4 and 5 (direct, match, wrong pair, which-statements-true, chronology). Add rows to a table to grow the generator; keep only stable, verifiable facts.
