"""Study notes + chatbot search index, called from build.py.

data/notes/<topic>/<part>_notes.md|_facts.csv|_mcq.jsonl  (+ index.md)  →
  assets/data/notes/index.json, assets/data/notes/<topic>.json, assets/data/q-notes.json
and assets/data/search.json (notes, facts, past-paper questions, aptitude guide) for the chatbot.
Markdown is converted here with every piece of text HTML-escaped first, so imported files cannot inject markup.
"""
import csv, glob, html, json, os, re

ROOT = os.path.dirname(os.path.abspath(__file__))
BOOKS = {  # booktag → display name; std<class> prefixes are named automatically
    'govtamil': {'en': 'Govt study material — General Tamil', 'ta': 'அரசு கல்விப் பொருள் — பொதுத்தமிழ்'},
    'govgs': {'en': 'Govt study material — General Studies', 'ta': 'அரசு கல்விப் பொருள் — பொது அறிவு'},
    'govmaths': {'en': 'Govt study material — Aptitude & Maths', 'ta': 'அரசு கல்விப் பொருள் — திறனறிவு'},
    'refbook': {'en': 'Reference book', 'ta': 'பார்வை நூல்'},
}
SEC = [('🌱', 'start'), ('📘', 'learn'), ('🧠', 'memory'), ('🎯', 'exam'), ('✅', 'coverage'), ('📌', 'recap')]

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<i>\1</i>', t)
    t = re.sub(r'`([^`]+)`', r'<code>\1</code>', t)
    return t

def md2html(md, anchors=None, prefix='s'):
    """Small, safe markdown: ###/#### headings, lists (ul/ol/checkbox), tables, paragraphs, bold/italic/code."""
    out, para, lst, tbl = [], [], None, []
    def flush_p():
        nonlocal para
        if para: out.append('<p>' + '<br>'.join(inline(x) for x in para) + '</p>'); para = []
    def flush_l():
        nonlocal lst
        if lst: out.append(f'<{lst[0]}{" class=cov" if lst[2] else ""}>' + ''.join(lst[1]) + f'</{lst[0]}>'); lst = None
    def flush_t():
        nonlocal tbl
        if tbl:
            rows = [[c.strip() for c in r.strip().strip('|').split('|')] for r in tbl]
            rows = [r for r in rows if not all(re.fullmatch(r':?-{2,}:?', c) for c in r if c)]
            if rows and len(rows[0]) == 3 and re.search(r'பிரித்து|split', rows[0][1], re.I):
                out.append(word_cards(rows[1:])); tbl = []; return
            if rows:
                h = '<tr>' + ''.join(f'<th>{inline(c)}</th>' for c in rows[0]) + '</tr>'
                b = ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>' for r in rows[1:])
                out.append(f'<div class="tw"><table class="t nt">{h}{b}</table></div>')
            tbl = []
    lines = md.split('\n')
    for li, line in enumerate(lines):
        s = line.rstrip()
        if s.lstrip().startswith('|'):
            flush_p(); flush_l(); tbl.append(s); continue
        flush_t()
        if not s.strip():
            flush_p()
            nxt = next((x for x in lines[li + 1:] if x.strip()), '')
            if not (lst and re.match(r'^\s*(?:[-*]|\d+[.)])\s+', nxt)): flush_l()
            continue
        m = re.match(r'^(#{3,4})\s+(.*)', s)
        if m:
            flush_p(); flush_l(); lv = len(m[1]); title = m[2].strip()
            if lv == 3 and anchors is not None:
                aid = f'{prefix}{len(anchors) + 1}'; anchors.append({'id': aid, 'title': title})
                out.append(f'<h3 id="{aid}">{inline(title)}</h3>')
            else: out.append(f'<h{lv}>{inline(title)}</h{lv}>')
            continue
        m = re.match(r'^\s*(?:[-*]|(\d+)[.)])\s+(.*)', s)
        if m:
            flush_p(); kind = 'ol' if m[1] else 'ul'; body = m[2]
            cb = re.match(r'\[([ xX])\]\s*(.*)', body); check = bool(cb)
            item = (('✅ ' if cb[1].lower() == 'x' else '⬜ ') + inline(cb[2])) if cb else inline(body)
            if not lst or lst[0] != kind: flush_l(); lst = [kind, [], check]
            lst[1].append(f'<li>{item}</li>'); continue
        flush_l(); para.append(s.strip())
    flush_p(); flush_l(); flush_t()
    return '\n'.join(group_sections(boxes(out)) if anchors is not None else boxes(out))

BOX = [('spot', r'எப்படிக் கண்டறிவது|how to (?:identify|spot)', '🔍'), ('example', r'படிப்படியான சான்று|worked example', '✍️'),
       ('mistake', r'பொதுவான தவறு|common mistake', '⚠️'), ('note', r'மூல நூல் குறிப்பு|அச்சுக் குறிப்பு|source note', 'ℹ️')]

def boxes(blocks):
    """Wrap 'how to spot' / 'worked example' (+ the list after it) / 'common mistake' / source notes in coloured boxes."""
    res, i = [], 0
    while i < len(blocks):
        b = blocks[i]; kind = next(((k, ic) for k, rx, ic in BOX if re.match(r'<p><b>(?:' + rx + ')', b, re.I)), None)
        if not kind: res.append(b); i += 1; continue
        k, ic = kind; body = [b.replace('<p><b>', f'<p><b>{ic} ', 1)]
        if k in ('spot', 'example') and re.fullmatch(r'<p><b>[^<]*</b>(?:\s*[—:–-]?\s*[^<]{0,80})?</p>', body[0]):
            while i + 1 < len(blocks) and (blocks[i + 1].startswith(('<ol', '<ul')) or (blocks[i + 1].startswith('<p>') and not blocks[i + 1].startswith('<p><b>'))):
                body.append(blocks[i + 1]); i += 1
                if body[-1].startswith(('<ol', '<ul')): break
        res.append(f'<div class="nbox {k}">' + ''.join(body) + '</div>'); i += 1
    return res

def group_sections(blocks):
    """One <section> per ### heading so the page can show a single section at a time."""
    res, cur, pre = [], None, []
    def close():
        if cur is not None:
            kind = 'words' if any('class="wgrid"' in x for x in cur[1]) else 'concept'
            res.append(f'<section class="nsec" data-s="{cur[0]}" data-k="{kind}">' + '\n'.join(cur[1]) + '</section>')
    for b in blocks:
        m = re.match(r'<h3 id="(s\d+)">', b)
        if m: close(); cur = (m[1], [b] + pre); pre = []
        elif cur is None: pre.append(b)
        else: cur[1].append(b)
    close()
    return res + pre

def word_cards(rows):
    """Joined word | split | page table → cards grouped by page (page shown once per group)."""
    out, last = ['<div class="wgrid">'], None
    for r in rows:
        if len(r) < 3 or not r[0]: continue
        pm = re.match(r'(?:p\.|ப\.)?\s*([\d–-]+)\s*(.*)', r[2]); pg, note = (pm[1], pm[2].strip(' ()')) if pm else (r[2], '')
        if pg != last: out.append(f'<div class="wpg">ப. / p. {inline(pg)}</div>'); last = pg
        split = inline(r[1]).replace(' + ', ' <i>+</i> ')
        out.append(f'<div class="wc{" odd" if note else ""}"><b class="wj">{inline(r[0])}</b><span class="ws">{split}</span>'
                   + (f'<span class="wn">{inline(note)}</span>' if note else '') + '</div>')
    return ''.join(out) + '</div>'

def split_sections(md):
    title, cur, secs = '', None, {}
    for line in md.split('\n'):
        if line.startswith('# ') and not title: title = line[2:].strip(); continue
        if line.startswith('## '):
            h = line[3:].strip(); cur = next((k for e, k in SEC if e in h), 'other:' + h); secs.setdefault(cur, []); continue
        if cur: secs[cur].append(line)
    return title, {k: '\n'.join(v).strip() for k, v in secs.items()}

def plain(h): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()

def part_key(p):
    m = re.search(r'(\d+)', p); return int(m[1]) if m else 0

def book_of(topic):
    tag = topic.split('_')[0]
    if tag in BOOKS: return tag, BOOKS[tag]
    m = re.match(r'std(\d+)', tag)
    if m:
        subj = topic.split('_')[1] if '_' in topic else ''
        return f'{tag}_{subj}', {'en': f'Std {m[1]} {subj.title()}', 'ta': f'{m[1]}ஆம் வகுப்பு {subj}'}
    return tag, {'en': tag, 'ta': tag}

def run(OUT, bank):
    ndir = os.path.join(ROOT, 'notes'); os.makedirs(f'{OUT}/notes', exist_ok=True)
    idx, qs, words, kurals = [], [], [], {}
    for d in sorted(glob.glob(os.path.join(ndir, '*'))):
        if not os.path.isdir(d): continue
        topic = os.path.basename(d)
        parts = sorted({re.sub(r'_(notes\.md|facts\.csv|mcq\.jsonl|pyq\.jsonl|words\.csv|kural\.csv)$', '', os.path.basename(f)) for f in glob.glob(f'{d}/*_*.*') if not f.endswith('index.md')}, key=part_key)
        title, merged, anchors, facts, tq, pyq = '', {k: [] for _, k in SEC}, [], [], [], []
        for p in parts:
            nf = f'{d}/{p}_notes.md'
            if os.path.exists(nf):
                t, secs = split_sections(open(nf, encoding='utf-8').read())
                title = title or t
                for _, k in SEC:
                    if secs.get(k) and secs[k] != '—': merged[k].append(secs[k] if k != 'learn' else secs[k])
            ff = f'{d}/{p}_facts.csv'
            if os.path.exists(ff):
                for r in list(csv.reader(open(ff, encoding='utf-8')))[1:]:
                    if len(r) == 5: facts.append(dict(type=r[0], item=r[1], answer=r[2], detail=r[3], page=r[4]))
            for kind, store in (('pyq', pyq),):
                pf = f'{d}/{p}_{kind}.jsonl'
                if os.path.exists(pf): store += [json.loads(l) for l in open(pf, encoding='utf-8') if l.strip()]
            wf = f'{d}/{p}_words.csv'
            if os.path.exists(wf):
                for r in list(csv.reader(open(wf, encoding='utf-8')))[1:]:
                    if len(r) == 5: words.append(dict(type=r[0], word=r[1], answer=r[2], detail=r[3], page=r[4], topic=topic))
            kf = f'{d}/{p}_kural.csv'
            if os.path.exists(kf):
                for r in list(csv.reader(open(kf, encoding='utf-8')))[1:]:
                    if len(r) == 10 and r[0].isdigit():
                        kurals[int(r[0])] = dict(n=int(r[0]), paal=r[1], an=int(r[2]) if r[2].isdigit() else (int(r[0]) - 1) // 10 + 1, adh=r[3], l1=r[4], l2=r[5], mta=r[6], men=r[7], kw=r[8], page=r[9])
            mf = f'{d}/{p}_mcq.jsonl'
            if os.path.exists(mf):
                for l in open(mf, encoding='utf-8'):
                    if l.strip(): tq.append(json.loads(l))
        ix = f'{d}/index.md'
        if os.path.exists(ix):  # whole-topic exam + recap replace the per-part ones
            _, secs = split_sections(open(ix, encoding='utf-8').read())
            for k in ('exam', 'recap'):
                if secs.get(k): merged[k] = [secs[k]]
        has_notes = bool(title or any(merged.values()))
        bk, bname = book_of(topic)
        m = re.match(r'.*?(?:Unit|Topic|அலகு)\s*(\d+)\s*[:：]\s*(.*)', title)
        short = m[2].strip() if m else (title or topic)
        num = int(m[1]) if m else (int(re.search(r'_(\d+)', topic)[1]) if re.search(r'_(\d+)', topic) else 0)
        page = {'id': topic, 'book': bk, 'bookname': bname, 'title': title, 'short': short, 'num': num, 'parts': parts}
        for _, k in SEC:
            page[k] = '\n'.join(md2html(x, anchors if k == 'learn' else None, 's') for x in merged[k])
        page['toc'] = anchors; page['facts'] = facts
        # questions → bank format
        for i, q in enumerate(tq, 1):
            en = bool(q.get('q_en'))
            b = dict(id=f'SN-{topic}-{i}', src='Study notes', part=q['part'], unit=q['unit'], tp='sn:' + topic,
                     q=q['q_en'] if en else q['q_ta'], o=q['opts_en'] if en else q['opts_ta'], a=q['answer'],
                     x=q.get('explanation', ''), e=q.get('elimination', ''), s=q.get('source', ''), lvl=q.get('lvl', 2), sec=q.get('sec', ''))
            if en and q.get('q_ta'): b['qt'] = q['q_ta']
            if en and q.get('opts_ta'): b['ot'] = q['opts_ta']
            qs.append(b)
        for i, q in enumerate(pyq, 1):
            en = bool(q.get('q_en'))
            b = dict(id=f'PYQ-{topic}-{i}', src='Past TNPSC (book)', part=q['part'], unit=q['unit'], tp='sn:' + topic, pyq=str(q.get('year', '')),
                     exam=q.get('exam', ''), q=q['q_en'] if en else q['q_ta'], o=q['opts_en'] if en else q['opts_ta'], a=q['answer'],
                     x=q.get('explanation', ''), e=q.get('elimination', ''), s=q.get('source', ''), lvl=3, sec=q.get('sec', ''))
            if en and q.get('q_ta'): b['qt'] = q['q_ta']
            if en and q.get('opts_ta'): b['ot'] = q['opts_ta']
            qs.append(b)
        page['nq'] = len(tq); page['npyq'] = len(pyq)
        if not has_notes: continue
        json.dump(page, open(f'{OUT}/notes/{topic}.json', 'w'), ensure_ascii=False, separators=(',', ':'))
        idx.append({k: page[k] for k in ('id', 'book', 'bookname', 'title', 'short', 'num')} | {'nq': len(tq), 'npyq': len(pyq), 'nf': len(facts), 'ns': len(anchors), 'parts': len(parts)})
    json.dump(idx, open(f'{OUT}/notes/index.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    with open(f'{OUT}/q-notes.json', 'w') as f:
        f.write('[\n' + ',\n'.join(json.dumps(x, ensure_ascii=False, separators=(',', ':')) for x in qs) + '\n]\n')
    words.sort(key=lambda w: (w['type'], w['word']))
    json.dump(words, open(f'{OUT}/words.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    json.dump([kurals[k] for k in sorted(kurals)], open(f'{OUT}/kural.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    print('Words:', len(words), '· Kurals:', len(kurals), '· Book PYQs:', sum(1 for q in qs if q.get('pyq')))
    build_search(OUT, bank + qs, idx, words, [kurals[k] for k in sorted(kurals)])
    return len(idx), len(qs)

def build_search(OUT, bank, idx, words=(), kurals=()):
    docs = []
    def add(kind, title, text, link, **kw):
        text = re.sub(r'\s+', ' ', text).strip()
        if text: docs.append(dict(k=kind, t=title, x=text[:900], l=link, **kw))
    for n in idx:
        p = json.load(open(f"{OUT}/notes/{n['id']}.json"))
        name = p['short']
        add('note', f"{name} — start", plain(p['start']), f"#notes?t={p['id']}&v=start")
        # one chunk per ### sub-section of the full explanation
        chunks = re.split(r'(?=<h3 id="s\d+">)', p['learn'])
        for c in chunks:
            m = re.match(r'<h3 id="(s\d+)">(.*?)</h3>', c)
            if m: add('note', f"{name} › {plain(m[2])}", plain(c[m.end():]), f"#notes?t={p['id']}&v=learn&s={m[1]}")
        for k, lab in (('memory', 'memory aids'), ('exam', 'how TNPSC asks'), ('recap', 'recap')):
            if p[k]: add('note', f"{name} — {lab}", plain(p[k]), f"#notes?t={p['id']}&v={k}")
        for f in p['facts']:
            add('fact', (f"{f['item']} → {f['answer']}")[:70], f"{f['item']} — {f['answer']}. {f['detail']} (p.{f['page']})", f"#notes?t={p['id']}&v=memory")
    for q in bank:
        if not q.get('a') or q['src'] == 'Aptitude Guide': continue
        ai = 'ABCD'.index(q['a']); ans = q['o'][ai]
        if q.get('ot'): ans += f" / {q['ot'][ai]}"
        txt = ' '.join(filter(None, [q['q'], q.get('qt', ''), 'Answer: ' + str(ans), q.get('x', ''), q.get('e', '')]))
        if q.get('pyq'): add('pyq', f"TNPSC {q.get('exam') or ''} {q['pyq']} · {q.get('sec') or q['tp'][3:]}".strip(), txt, '', id=q['id'])
        elif q['src'] == 'Study notes': add('sq', f"{q.get('sec') or q['tp'][3:]} · Q{q['id'].split('-')[-1]}", txt, '', id=q['id'])
        else: add('q', f"{q['src'].replace('G4-', 'Group 4 ')} · Q{q['id'].split('-')[-1]}", txt, '', id=q['id'])
    for f in sorted(glob.glob(f'{OUT}/learn/*.json')):
        if f.endswith('index.json'): continue
        t = json.load(open(f)); tid = t['id']
        for lang in ('en', 'ta'):
            for s in t['sections']:
                add('apt', f"{t['title'][lang]} › {plain(s['h'][lang])}", plain(s['body'][lang]), f"#learn?t={tid}&v=learn")
        add('apt', f"{t['title']['en']} — formulas", ' · '.join(f"{x['f']} — {x['d']['en']} / {x['d']['ta']}" for x in t['formulas']), f"#learn?t={tid}&v=cheat")
    for w in words:
        add('word', f"{w['word']} → {w['answer']}"[:70], f"{w['word']} — {w['answer']}. {w['detail']} ({w['type']}, p.{w['page']})", f"#words?t={w['type']}&q={w['word']}")
    for k in kurals:
        add('kural', f"குறள் {k['n']} · {k['adh']}", f"{k['l1']} {k['l2']} — {k['mta']} {k['men']} {k['kw']}", f"#kural?n={k['n']}")
    json.dump(docs, open(f'{OUT}/search.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    print('Search index:', len(docs), 'chunks,', os.path.getsize(f'{OUT}/search.json') // 1024, 'KB')
