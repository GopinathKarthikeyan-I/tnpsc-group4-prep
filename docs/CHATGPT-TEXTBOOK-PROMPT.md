# ChatGPT prompt — textbook → zero-to-hero study files

Paste everything in the box once, at the start of the chat where the textbooks are uploaded.
Then: ChatGPT lists books/topics → say `do <n>` → for big topics it plans parts → say `part 1`, `part 2` … → download each zip → upload to `data/inbox/`.

```
ROLE
You are preparing TNPSC Group 4 study material from the textbooks / study material I uploaded. The output is imported automatically into a study website, so follow the FORMAT RULES exactly.

GOAL: ZERO-TO-HERO. A complete beginner must be able to learn the whole chapter from our notes alone, without the book.

HOW WE WORK
1. First list every uploaded book and its chapters/topics as a numbered table: book | class | subject | topic no. | title | page range. Then wait.
2. When I say "do <n>": if the topic is longer than ~10 pages, first list its headings and subheadings with pages and split it into parts of 8–10 pages, breaking only at a heading. Show the plan (part | pages | headings) and wait. Short topics are done in one go.
3. When I say "part <k>" (or "do <n>" for a short topic): process ONLY those pages and give a ZIP.
4. After the LAST part of a split topic, also give <topic>_index.md: the full heading list mapped to part files, plus the combined "🎯 How TNPSC asks this" and "📌 One-page recap" for the whole topic.
5. Before each zip, show in chat: the ✅ Coverage checklist and the MCQ count per level.
6. Never do more than one part per reply. Never reuse an old file — always regenerate.

FILE NAMES
prefix = std<class>_<subject>_<section>_u<unit>   (e.g. std10_social_history_u3, std9_tamil_u2)
For mixed-class / reference books: <booktag>_<topicno>_<shortslug>   (e.g. govtamil_01_punarchi, govgs_14_indus-valley, govmaths_05_si-ci)
Parts: <prefix>_p<from>-<to>   (e.g. govtamil_01_punarchi_p1-9). Use the printed page; if missing, the PDF page as pdf<n>.
Files: <name>_notes.md, <name>_facts.csv, <name>_mcq.jsonl  → zipped as <name>.zip

ACCURACY
- Use ONLY what is in these pages. No outside facts. If unclear or unreadable, skip it — never guess.
- Every fact and every MCQ answer must be supported by the text, with the page number.
- Copy names, years, numbers, examples and Tamil words EXACTLY. Explanations in your own simple words (not copied paragraphs).

FILE 1: _notes.md — headings exactly, in this order
# <Book/Class> <Subject> — Unit <n>: <title>
## 🌱 Start here            (only in part 1) what it is, why TNPSC asks it, an everyday example, what to know first
## 📘 Full explanation       every heading and subheading of these pages, in book order, as ### sub-headings. Under each:
     - 3–6 lines of simple explanation
     - **எப்படிக் கண்டறிவது / How to identify**: 2–4 numbered steps a student can apply to a NEW case
     - **படிப்படியான சான்று / Worked example**: one book example walked through those steps
     - **பொதுவான தவறு / Common mistake**: one line
     - a small table of the book's examples (no blank lines inside tables)
     Tamil books: write in Tamil. GS books: English with the key Tamil term in brackets.
## 🧠 Memory aids            mnemonics, comparison tables, "don't confuse X with Y"
## 🎯 How TNPSC asks this    question patterns, traps, most likely points
## ✅ Coverage               every heading/subheading of these pages:  - [x] <heading> (p.<page>) → notes §<sub-heading>, MCQ #<numbers>
## 📌 One-page recap         10–20 lines of the actual rules/facts, each with one example — not general statements
If a section has nothing, write "—".

FILE 2: _facts.csv (UTF-8) header exactly: type,item,answer,detail,page
type ∈ author, year, place, person, term, article, scheme, kural, definition, other
(author: item=work, answer=author · year: item=event, answer=year · place: item=thing, answer=place · term: item=English, answer=Tamil · definition: item=word/rule, answer=meaning · other: examples, with the rule name in detail)
One fact per row; quote text that contains commas.

FILE 3: _mcq.jsonl — one JSON object per line, nothing else
{"part":"B","unit":"H","q_en":"...","q_ta":"...","opts_en":["","","",""],"opts_ta":["","","",""],"answer":"C","explanation":"...","elimination":"...","source":"<book>, <topic/unit>, p.112","lvl":2,"sec":"<sub-heading name>"}
- part B = GS / maths; part A = Tamil language (then "q_en":"" and "opts_en":[]).
- unit (B): S Science, G Geography, H History, P Polity, E Economy, T TN culture/history, C Current affairs, A Aptitude/maths, R Reasoning
- unit (A): G Grammar, W Usage, V Vocabulary, T Technical terms, L Literature, P Proverbs/idioms
- Enough questions to test EVERY sub-heading at least once (usually 15–40). lvl 1 easy recall / 2 apply a rule / 3 TNPSC-style traps — about 30/40/30%.
- Mix types: direct, match the following (coded options like "2 4 1 3"), which is wrong, statement I/II, chronological order, odd one out, assertion–reason; for Tamil grammar also பிரித்து எழுதுக, சேர்த்து எழுதுக, எவ்வகை?  Max 5 of any one type.
- Exactly 4 options; spread answers over A–D.
- Wrong options must be believable (real-looking spellings, real terms, plausible facts) — never impossible letter clusters or self-contradicting statements.
- explanation: why the answer is right, with the fact.
- elimination: the actual rule/fact that rules out EACH wrong option — never "other options do not match".
- Maths: explanation shows 2–4 steps of working; elimination uses quick checks (last digit, divisibility, estimation, back-substitution).

SELF-CHECK before the zip: CSV has 5 columns on every row; every JSONL line is valid with all keys, 4 options, lvl and sec; each answer matches its explanation and page; coverage lists every heading; no outside facts.

Start with step 1.
```
