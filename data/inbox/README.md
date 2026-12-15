# Inbox — drop ChatGPT study files here

1. Make the files in ChatGPT with the prompt in [`docs/CHATGPT-TEXTBOOK-PROMPT.md`](../../docs/CHATGPT-TEXTBOOK-PROMPT.md).
2. Upload the zips (or loose files) into this folder on GitHub: **Add file → Upload files**.
3. Run the import (or ask Claude: "inbox ready"):

```
python3 -I data/import_notes.py   # checks, cleans and files them under data/notes/
python3 -I data/build.py          # rebuilds the website data
```

The import writes `REPORT.md` here with only the problems (❌ skipped, ⚠️ imported with a warning).

## File names

```
<topic>[_p<from>-<to>]_notes.md
<topic>[_p<from>-<to>]_facts.csv
<topic>[_p<from>-<to>]_mcq.jsonl
<topic>_index.md                    (optional, after the last part of a split topic)
<topic>_pyq.jsonl                   real past-year TNPSC questions of the topic
<topic>_words.csv                   word lists (technical terms, opposites, idioms, proverbs …) → Word drills page
thirukkural[_p<a>-<b>]_kural.csv     one row per kural → Thirukkural page
```

`<topic>` = `std10_social_history_u3`, or for mixed / reference books `govtamil_01_punarchi`.
Parts of one topic (`_p1-9`, `_p10-18`, …) are joined into one Study notes chapter on the site.
A loose file uploaded later replaces the same file from an earlier zip (useful for corrected notes).
