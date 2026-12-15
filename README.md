# TNPSC Group 4 Prep (CCSE-IV)

Free, open study kit for **TNPSC Group 4** (also useful for Group 3, which uses the same 300-mark paper): official syllabus & blueprint, solved past papers with reasoning, a question-by-question trend analysis, and timed mock tests in **Tamil and English**.

**Live site:** https://gopinathkarthikeyan-i.github.io/tnpsc-group4-prep/

## What's inside
| Section | What you get |
|---|---|
| Syllabus | Scheme (200 Q / 300 marks / 3 h), Part A and Part B unit-wise question counts, topic summary |
| Trends | Unit-wise question counts for 2022, 2024, 2025 and predictions for the next paper |
| Study notes | Zero-to-hero chapter notes from the official study material (🌱 start → 📘 learn → 🧠 remember → 🎯 exam view → 🏆 practice → 📌 recap → ✅ coverage), imported from `data/inbox/` |
| Ask (chatbot) | 💬 on every page: searches notes, facts, past papers and the aptitude guide; with a free Gemini key it writes a short cited answer from those passages only |
| Aptitude guide | 32 interactive step-by-step lessons across all 8 topics (story, guess, play, spot the rule, try, trap, boss question) plus 8 bilingual topic guides (number basics, SI/CI, ratio, HCF-LCM incl. polynomials, time & work, mensuration, series, dice) — concepts, 3 ways to solve, step-by-step examples, interactive toys, real TNPSC questions, star quizzes and cheat sheets, with 200 computed practice questions |
| Practice | Every question with the answer and a short reason; filter by year, part, unit |
| Mock test | Real 2025 paper (timed, OMR-style scoring with the Part-A 60-mark gate), Part A/B only, Fresh sets, quick 50-mix, aptitude sprint; history saved in your browser |
| Revision | One-page high-yield notes: Thirukkural, TN freedom/reform timeline, excavations, Polity numbers, technical terms, aptitude formulas |

## Exam facts
- Part A – Tamil Eligibility-cum-Scoring Test: 100 Q, 150 marks. **Score ≥ 60 or Part B is not evaluated.**
- Part B – General Studies 75 Q + Aptitude & Mental Ability 25 Q: 150 marks. Overall minimum 90/300. No negative marks; shade (E) if you don't know.
- Group 4 2026: 20 Dec 2026 · Group 4 2027: notification 22 Sep 2027, exam 11 Dec 2027 (TNPSC annual planner, tentative).

## Status
| Paper | Status |
|---|---|
| Group 4 2025 Part A + Part B | ✅ all 200 answered, **verified against TNPSC final key** (186/200 matched first time; 14 corrected) |
| Fresh Set 1 | ✅ 91 new questions (51 GS bilingual, 40 Tamil) on predicted topics |
| Group 4 2024 Part A + Part B | ✅ all 200 answered, **verified against TNPSC final key** (196/200 matched; 4 corrected) |
| Elimination logic + source | ✅ on all 600 past-paper questions (2022, 2024, 2025), plus a Logic page |
| Group 4 2022 | ✅ full paper (200 Q) with official key, explanations & elimination notes |
| Patterns page + question generator | ✅ format × unit stats, setter templates, fact-table generator |
| PDF study assistant | ✅ upload a PDF → summarise, ask, generate questions (free, your own Gemini key) |
| Books page | ✅ official textbook & TNPSC links, book-to-unit map |
| Group 4 2019 paper | ⏳ to be added (official key saved) · Group 3 skipped for now |

## Repo layout
```
index.html, assets/        → GitHub Pages site (no build step needed to view)
assets/data/bank.json      → generated question bank
data/src/*.py              → source questions (edit these), tags for analysis
data/build.py              → regenerates assets/data/*.json
docs/                      → strategy, analysis notes, bulk-generation guide
```
Add or fix questions in `data/src/`, then run `python3 data/build.py` and commit.

## Disclaimer
Not affiliated with TNPSC. Answers are prepared with care; verify disputed ones (⚠) against the official final answer key on tnpsc.gov.in.

Maintained by **Gopinath Karthikeyan** · part of WinOps Academy learning tracks.
