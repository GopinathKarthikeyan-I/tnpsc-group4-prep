#!/usr/bin/env python3
"""Import ChatGPT-made study files from data/inbox/ into data/notes/.

Accepts .zip files and loose files named
  <topic>[_p<from>-<to>]_notes.md | _facts.csv | _mcq.jsonl     and   <topic>_index.md
Files are processed zips first, then loose files (so a loose, corrected file replaces the one from its zip).

It validates, cleans (e.g. blank lines inside markdown tables), stores under data/notes/<topic>/<part>_*.,
removes the imported inbox files and writes a short problem list to data/inbox/REPORT.md.
Run:  python3 -I data/import_notes.py      then   python3 -I data/build.py
"""
import csv, io, json, os, re, sys, zipfile, glob, datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
INBOX, NOTES = os.path.join(ROOT, 'inbox'), os.path.join(ROOT, 'notes')
NAME = re.compile(r'^(?P<topic>[a-z0-9]+(?:_[a-z0-9-]+)*?)(?:_(?P<part>(?:ppdf|pdf|p)\d+-(?:pdf)?\d+))?_(?P<kind>notes\.md|facts\.csv|mcq\.jsonl|pyq\.jsonl|words\.csv|kural\.csv|index\.md)$')
FACT_TYPES = {'author', 'year', 'place', 'person', 'term', 'article', 'scheme', 'kural', 'definition', 'other'}
KEYS = ['part', 'unit', 'q_en', 'q_ta', 'opts_en', 'opts_ta', 'answer', 'explanation', 'elimination', 'source']
UNITS = {'A': set('GWVTRPL'), 'B': set('SGHPETCAR')}
WORD_TYPES = {'term', 'synonym', 'antonym', 'oneletter', 'marabu', 'idiom', 'proverb', 'plural', 'sound', 'other'}
KURAL_HEAD = ['no', 'paal', 'adhikaram_no', 'adhikaram', 'line1', 'line2', 'meaning_ta', 'meaning_en', 'keywords', 'page']
BAD_CLUSTER = re.compile(r'(க்ப|ப்க|ம்க்|க்ந|ப்கு|்[க-ஹ]்[க-ஹ]்)')
report = []

def say(level, where, msg): report.append((level, where, msg))

def fix_md(t):
    t = t.replace('\r\n', '\n')
    lines = t.split('\n'); out = []
    for i, l in enumerate(lines):
        # drop blank lines sitting between two table rows
        if not l.strip() and out and out[-1].lstrip().startswith('|'):
            nxt = next((x for x in lines[i+1:] if x.strip()), '')
            if nxt.lstrip().startswith('|'): continue
        out.append(l)
    return '\n'.join(out).strip() + '\n'

def check_notes(t, where, n_mcq):
    heads = [l for l in t.splitlines() if l.startswith('## ')]
    for need in ['📘', '✅', '📌']:
        if not any(need in h for h in heads): say('warn', where, f'no "{need}" section')
    cov = [l for l in t.splitlines() if re.match(r'\s*-\s*\[[ xX]\]', l)]
    if not cov: say('warn', where, 'coverage checklist is empty')
    open_items = [l.strip() for l in cov if re.match(r'\s*-\s*\[ \]', l)]
    if open_items: say('warn', where, f'{len(open_items)} coverage items not ticked: ' + '; '.join(x[6:60] for x in open_items[:3]))
    refs = [int(x) for l in cov for x in re.findall(r'#(\d+)', l)]
    if n_mcq and refs and max(refs) > n_mcq: say('warn', where, f'coverage points to MCQ #{max(refs)} but file has {n_mcq}')
    if len(t) < 1500: say('warn', where, f'notes look short ({len(t)} chars)')

def check_facts(raw, where):
    rows = list(csv.reader(io.StringIO(raw)))
    if not rows or [c.strip().lower() for c in rows[0]] != ['type', 'item', 'answer', 'detail', 'page']:
        say('error', where, 'header must be: type,item,answer,detail,page'); return None
    good = [rows[0]]
    for i, r in enumerate(rows[1:], 2):
        if not any(c.strip() for c in r): continue
        if len(r) != 5: say('error', where, f'line {i}: {len(r)} columns (skipped)'); continue
        if r[0].strip() not in FACT_TYPES: say('warn', where, f'line {i}: unknown type "{r[0]}"')
        if not r[4].strip(): say('warn', where, f'line {i}: no page')
        good.append([c.strip() for c in r])
    s = io.StringIO(); csv.writer(s, lineterminator='\n').writerows(good); return s.getvalue()

def check_table(raw, where, head, row_check):
    rows = list(csv.reader(io.StringIO(raw)))
    if not rows or [c.strip().lower() for c in rows[0]] != head:
        say('error', where, 'header must be: ' + ','.join(head)); return None
    good = [head]
    for i, r in enumerate(rows[1:], 2):
        if not any(c.strip() for c in r): continue
        if len(r) != len(head): say('error', where, f'line {i}: {len(r)} columns, need {len(head)} (skipped)'); continue
        r = [c.strip() for c in r]
        if row_check(r, i) is False: continue
        good.append(r)
    s = io.StringIO(); csv.writer(s, lineterminator='\n').writerows(good); return s.getvalue()

def word_row(r, i, where):
    if r[0] not in WORD_TYPES: say('warn', where, f'line {i}: unknown type "{r[0]}"')
    if not r[1] or not r[2]: say('error', where, f'line {i}: word and answer are required (skipped)'); return False

def kural_row(r, i, where):
    if not r[0].isdigit() or not 1 <= int(r[0]) <= 1330: say('error', where, f'line {i}: kural no must be 1–1330 (skipped)'); return False
    if not r[4] or not r[5]: say('error', where, f'line {i}: both lines of kural {r[0]} are required (skipped)'); return False
    if r[2].isdigit() and int(r[2]) != (int(r[0]) - 1) // 10 + 1: say('warn', where, f'kural {r[0]}: adhikaram_no should be {(int(r[0]) - 1) // 10 + 1}')

def check_mcq(raw, where, seen, pyq=False):
    out = []
    for i, l in enumerate(raw.splitlines(), 1):
        if not l.strip(): continue
        try: q = json.loads(l)
        except Exception as e: say('error', where, f'#{i}: not valid JSON (skipped)'); continue
        miss = [k for k in KEYS if k not in q]
        if miss: say('error', where, f'#{i}: missing {miss} (skipped)'); continue
        part = q['part']; opts = q['opts_ta'] or q['opts_en']
        if part not in UNITS or q['unit'] not in UNITS[part]: say('error', where, f'#{i}: bad part/unit {part}/{q["unit"]} (skipped)'); continue
        if len(opts) != 4 or len(set(map(str, opts))) != 4: say('error', where, f'#{i}: needs 4 different options (skipped)'); continue
        if q['opts_en'] and len(q['opts_en']) != 4: say('error', where, f'#{i}: opts_en must have 4 options (skipped)'); continue
        if q['answer'] not in ('A', 'B', 'C', 'D'): say('error', where, f'#{i}: answer must be A–D (skipped)'); continue
        if not (q['q_ta'] or q['q_en']): say('error', where, f'#{i}: empty question (skipped)'); continue
        if pyq:
            if not str(q.get('year', '')).strip(): say('error', where, f'#{i}: year is required for past questions (skipped)'); continue
        else:
            if q.get('lvl') not in (1, 2, 3): say('warn', where, f'#{i}: lvl missing')
            if not q.get('sec'): say('warn', where, f'#{i}: sec missing')
        bad = [o for o in opts if BAD_CLUSTER.search(str(o))]
        if bad: say('warn', where, f'#{i}: odd spelling in options {bad}')
        if len(q['elimination']) < 40: say('warn', where, f'#{i}: elimination very short')
        if not re.search(r'p\.\s*(pdf)?\d', q['source']): say('warn', where, f'#{i}: no page in source')
        key = re.sub(r'\W', '', (q['q_ta'] or q['q_en']) + str(opts))
        if key in seen: say('warn', where, f'#{i}: duplicate of {seen[key]} (kept)')
        else: seen[key] = f'{where} #{i}'
        out.append(json.dumps(q, ensure_ascii=False))
    return '\n'.join(out) + '\n' if out else None

def main():
    os.makedirs(INBOX, exist_ok=True); os.makedirs(NOTES, exist_ok=True)
    items = []  # (name, bytes, origin)
    zips = sorted(glob.glob(os.path.join(INBOX, '*.zip')))
    for z in zips:
        with zipfile.ZipFile(z) as zf:
            for n in zf.namelist():
                b = os.path.basename(n)
                if b and not n.endswith('/') and not b.startswith('.'): items.append((b, zf.read(n), os.path.basename(z)))
    loose = [p for p in sorted(glob.glob(os.path.join(INBOX, '*')), key=os.path.getmtime)
             if os.path.isfile(p) and not p.endswith(('.zip', 'README.md', 'REPORT.md'))]
    for p in loose: items.append((os.path.basename(p), open(p, 'rb').read(), 'loose'))
    if not items: print('Inbox is empty.'); return 0
    seen = {}
    # existing questions, for duplicate checks
    for f in glob.glob(os.path.join(NOTES, '*', '*_mcq.jsonl')) + glob.glob(os.path.join(NOTES, '*', '*_pyq.jsonl')):
        for l in open(f, encoding='utf-8'):
            if l.strip():
                q = json.loads(l); seen[re.sub(r'\W', '', (q['q_ta'] or q['q_en']) + str(q['opts_ta'] or q['opts_en']))] = os.path.relpath(f, NOTES)
    staged = {}
    for name, data, origin in items:
        name = re.sub(r'^[0-9a-f]{8}-', '', name)   # chat-upload prefixes
        m = NAME.match(name)
        if not m: say('error', name, 'file name not recognised (skipped)'); continue
        try: text = data.decode('utf-8-sig')
        except UnicodeDecodeError: say('error', name, 'not UTF-8 text (skipped)'); continue
        staged[(m['topic'], m['part'] or 'all', m['kind'])] = (text, name)
    stored = 0
    # mcq first so notes can check coverage numbers
    order = sorted(staged, key=lambda k: {'mcq.jsonl': 0, 'pyq.jsonl': 0, 'facts.csv': 1, 'words.csv': 1, 'kural.csv': 1, 'notes.md': 2, 'index.md': 3}[k[2]])
    nmcq = {}
    for topic, part, kind in order:
        text, name = staged[(topic, part, kind)]; d = os.path.join(NOTES, topic); os.makedirs(d, exist_ok=True)
        if kind in ('mcq.jsonl', 'pyq.jsonl'):
            for p in glob.glob(os.path.join(d, f'{part}_{kind}')):  # re-import replaces: drop its own questions from dup map
                for l in open(p, encoding='utf-8'):
                    if l.strip():
                        q = json.loads(l); seen.pop(re.sub(r'\W', '', (q['q_ta'] or q['q_en']) + str(q['opts_ta'] or q['opts_en'])), None)
        if kind == 'mcq.jsonl':
            out = check_mcq(text, name, seen); nmcq[(topic, part)] = len(out.splitlines()) if out else 0
        elif kind == 'pyq.jsonl': out = check_mcq(text, name, seen, pyq=True)
        elif kind == 'facts.csv': out = check_facts(text, name)
        elif kind == 'words.csv': out = check_table(text, name, ['type', 'word', 'answer', 'detail', 'page'], lambda r, i: word_row(r, i, name))
        elif kind == 'kural.csv': out = check_table(text, name, KURAL_HEAD, lambda r, i: kural_row(r, i, name))
        elif kind == 'notes.md':
            out = fix_md(text)
            n = nmcq.get((topic, part))
            if n is None and os.path.exists(os.path.join(d, f'{part}_mcq.jsonl')):
                n = sum(1 for l in open(os.path.join(d, f'{part}_mcq.jsonl'), encoding='utf-8') if l.strip())
            check_notes(out, name, n)
        else: out = fix_md(text)
        if out is None: continue
        fn = os.path.join(d, ('index.md' if kind == 'index.md' else f'{part}_{kind}'))
        open(fn, 'w', encoding='utf-8').write(out); stored += 1
    for z in zips: os.remove(z)
    for p in loose: os.remove(p)
    errs = [r for r in report if r[0] == 'error']; warns = [r for r in report if r[0] == 'warn']
    lines = [f'# Import report — {datetime.datetime.now():%Y-%m-%d %H:%M}', '',
             f'Stored {stored} files from {len(zips)} zip(s) and {len(loose)} loose file(s). Errors: {len(errs)} · Warnings: {len(warns)}', '']
    for lvl, where, msg in errs + warns: lines.append(f'- {"❌" if lvl == "error" else "⚠️"} **{where}** — {msg}')
    open(os.path.join(INBOX, 'REPORT.md'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    print('\n'.join(lines))
    return 0

if __name__ == '__main__':
    sys.exit(main())
