"""Builds assets/data/*.json from data/src/*.py. Run: python3 data/build.py"""
import json, sys, os, collections
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
import facts, corrections, pa2025, gs2025, pa2024, gs2024, gs2022, pa2022, fresh1, tags, notes_gs2025, notes_gs2024, notes_pa2025, notes_pa2024
OUT = os.path.join(os.path.dirname(__file__), '..', 'assets', 'data'); os.makedirs(OUT, exist_ok=True)
L = 'ABCD'
def pa(rows, src):
    return [dict(id=f"{src}-{r[0]}", src=src, part='A', unit=r[1], q=r[2], o=r[3], a=r[4], x=r[5]) for r in rows]
def gs(rows, src):
    return [dict(id=f"{src}-{r[0]}", src=src, part='B', unit=r[1], q=r[2], o=r[3], a=r[4], x=r[5]) for r in rows]
bank = []
bank += pa(pa2025.Q, 'G4-2025') + gs(gs2025.Q, 'G4-2025') + pa(pa2024.Q, 'G4-2024') + gs(gs2024.Q, 'G4-2024') + pa(pa2022.Q, 'G4-2022') + gs(gs2022.Q, 'G4-2022')
for i, r in enumerate(fresh1.GS, 1):
    bank.append(dict(id=f"F1-B{i}", src='Fresh-1', part='B', unit=r[0], q=r[1], o=r[2], qt=r[3], ot=r[4], a=r[5], x=r[6]))
for i, r in enumerate(fresh1.PA, 1):
    bank.append(dict(id=f"F1-A{i}", src='Fresh-1', part='A', unit=r[0], q=r[1], o=r[2], a=r[3], x=r[4]))
NOTES = {**notes_gs2025.N, **notes_gs2024.N, **notes_pa2025.N, **notes_pa2024.N, **gs2022.N, **pa2022.N}
for b in bank:
    if b['id'] in NOTES:
        e, s = NOTES[b['id']]
        if e: b['e'] = e
        if s: b['s'] = s

# ---- official TNPSC final keys + corrections ----
import re as _re
KEYS = {}
for y in ('2025','2024','2022'):
    toks = open(os.path.join(os.path.dirname(__file__),'keys',f'g4_{y}.txt')).read().split('\n',1)[1].split()
    for i,t in enumerate(toks,1): KEYS[f'G4-{y}-{i}'] = t
for b in bank:
    if b['id'] in corrections.C:
        for k,v in corrections.C[b['id']].items():
            if k=='e' and not v: b.pop('e',None)
            else: b[k]=v
    t = KEYS.get(b['id'])
    if not t: continue
    if t == 'ALL':
        b['k'] = 'all'
    else:
        acc = t.split('/')
        if b['a'] not in acc: b['a'] = acc[0]
        b['k'] = 'multi:'+t if len(acc)>1 else 'official'
    # answer is now verified: drop 'please verify' caveats
    for f in ('x','e'):
        if b.get(f):
            s = _re.sub(r'\s*⚠[^.।]*?(verify|சரிபார்க்கவும்|final key|விடைக்குறிப்பு)[^.]*\.?', '', b[f]).strip()
            s = _re.sub(r'\s*⚠\s*(verify|சரிபார்க்கவும்)\.?$', '', s).strip()
            if b.get('k')=='official': s = _re.sub(r'\s*⚠\s*(memorise\.?)?\s*$', lambda m: (' Memorise.' if m.group(1) else ''), s).strip()
            if s != b[f]: b[f] = s
for b in bank:
    assert b['a'] in (None, *L), b['id']; assert len(b['o']) == 4, b['id']

parts = collections.OrderedDict()
for b in bank: parts.setdefault(f"{b['src']}-{b['part']}".lower(), []).append(b)
for k, v in parts.items():
    with open(f'{OUT}/q-{k}.json', 'w') as f: f.write('[\n' + ',\n'.join(json.dumps(x, ensure_ascii=False, separators=(',', ':')) for x in v) + '\n]\n')
# ---- Aptitude Guide: bilingual topic pages + 200 generated, computed practice questions ----
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src', 'learn'))
import importlib
LT = ['t1_basics', 't2_sici', 't3_ratio', 't4_hcf', 't5_work', 't6_mens', 't7_series', 't8_dice']
os.makedirs(f'{OUT}/learn', exist_ok=True); idx = []; guide = []
ids = {b['id'] for b in bank}
for m in LT:
    mod = importlib.import_module(m); t = mod.TOPIC; qs = mod.questions()
    for pid in t['past']: assert pid in ids, (m, pid)
    for q in qs: assert q['a'] in L and len(q['o']) == 4
    guide += qs
    import lessons as _ls, lessons2 as _ls2
    _ALL = {**_ls.LESSONS, **_ls2.LESSONS2}
    _UN = {'days': {'en': 'days', 'ta': 'நாள்'}, 'h': {'en': 'hours', 'ta': 'மணி'}, 'cm': {'en': 'cm', 'ta': 'செ.மீ'}, 'cm²': {'en': 'cm²', 'ta': 'செ.மீ²'},
           'm': {'en': 'm', 'ta': 'மீ'}, 'm³': {'en': 'm³', 'ta': 'மீ³'}, 'L': {'en': 'litres', 'ta': 'லிட்டர்'}}
    if t['id'] in _ALL:
        t['lessons'] = _ALL[t['id']]
        for les in t['lessons']:
            for c in les['cards']:
                if isinstance(c.get('unit'), str) and c['unit'] in _UN: c['unit'] = _UN[c['unit']]
        allids = ids | {q['id'] for q in guide}
        for les in t['lessons']:
            for c in les['cards']:
                if c['type'] == 'boss': assert c['id'] in allids, c['id']
                if 'a' in c: assert 0 <= c['a'] < len(c['opts']), c
    json.dump(t, open(f"{OUT}/learn/{t['id']}.json", 'w'), ensure_ascii=False, separators=(',', ':'))
    idx.append(dict(id=t['id'], icon=t['icon'], title=t['title'], tag=t['tag'], nq=len(qs), nl=len(t.get('lessons', []))))
json.dump(idx, open(f'{OUT}/learn/index.json', 'w'), ensure_ascii=False, separators=(',', ':'))
with open(f'{OUT}/q-guide.json', 'w') as f: f.write('[\n' + ',\n'.join(json.dumps(x, ensure_ascii=False, separators=(',', ':')) for x in guide) + '\n]\n')
print('Aptitude Guide:', len(guide), 'questions;', collections.Counter(q['tp'] for q in guide))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import build_notes
nt, nq = build_notes.run(OUT, bank)
print('Study notes:', nt, 'topics,', nq, 'questions')
json.dump([f'q-{k}.json' for k in parts] + ['q-guide.json', 'q-notes.json'], open(f'{OUT}/manifest.json', 'w'))

# ---- pattern statistics (format x unit) from verified past papers + fact tables ----
def qformat(q):
    t = q['q']
    if '[A]' in t or ('கூற்று' in t and 'காரணம்' in t): return 'AR'
    if _re.search(r'[Cc]hronolog|[Aa]rrange|வரிசை', t): return 'ORDER'
    if _re.search(r'\(a\).*\(b\)', t) and _re.search(r'— *1\.|1\. ', t): return 'MATCH'
    if _re.search(r'\((i|1|I)\).*\((ii|2|II)\)', t) or _re.search(r'(^|\s)1\..*\s2\.', t): return 'MULTI'
    if _re.search(r'[Ii]ncorrect|[Ww]rong|தவறான|பொருந்தா|பிழை', t): return 'WRONG'
    return 'DIRECT'
pat = {}
for b in bank:
    if not b['src'].startswith('G4-'): continue
    f = qformat(b); y = b['src'][3:]
    pat.setdefault(b['part'], {}).setdefault(b['unit'], {}).setdefault(f, 0)
    pat[b['part']][b['unit']][f] += 1
json.dump(pat, open(f'{OUT}/patterns.json','w'), ensure_ascii=False, indent=1)
json.dump(facts.T, open(f'{OUT}/facts.json','w'), ensure_ascii=False, separators=(',',':'))
# stats
gsu = lambda d: dict(collections.Counter(d))
stats = dict(
  gs={'2022': gsu(q[1] for q in gs2022.Q), '2024': gsu(q[1] for q in gs2024.Q), '2025': gsu(q[1] for q in gs2025.Q)},
  gs_n={'2022': 100, '2024': 100, '2025': 100},
  pa_mix=dict(tags.PA_MIX, **{'2025': {}}),
  pa2025=gsu(q[1] for q in pa2025.Q))
def mix(m): return {"Grammar & usage": m.get('G',0)+m.get('W',0), "Vocabulary & idioms": m.get('V',0)+m.get('P',0),
  "Technical terms & comprehension": m.get('T',0)+m.get('R',0), "Literature & scholars": m.get('L',0)}
stats['pa_mix']['2024'] = mix(gsu(q[1] for q in pa2024.Q))
stats['pa_mix']['2022'] = mix(gsu(q[1] for q in pa2022.Q))
m = stats['pa2025']
stats['pa_mix']['2025'] = {"Grammar & usage": m.get('G',0)+m.get('W',0), "Vocabulary & idioms": m.get('V',0)+m.get('P',0),
  "Technical terms & comprehension": m.get('T',0)+m.get('R',0), "Literature & scholars": m.get('L',0)}
json.dump(stats, open(f'{OUT}/stats.json', 'w'), ensure_ascii=False, indent=1)
print(len(bank), 'questions;', collections.Counter((b['src'], b['part']) for b in bank)); print(json.dumps(stats['pa_mix']))

# ---- cache-busting: stamp each asset link in index.html with a short content hash ----
import hashlib, re
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_ix = os.path.join(_root, 'index.html'); _h = open(_ix, encoding='utf-8').read()
def _stamp(m):
    path = m.group(2); full = os.path.join(_root, path)
    if not os.path.exists(full): return m.group(0)
    v = hashlib.md5(open(full, 'rb').read()).hexdigest()[:8]
    return f'{m.group(1)}{path}?v={v}{m.group(3)}'
_h2 = re.sub(r'((?:src|href)=")(assets/[^"?]+\.(?:js|css))(?:\?v=[0-9a-f]+)?(")', _stamp, _h)
if _h2 != _h: open(_ix, 'w', encoding='utf-8').write(_h2)
print('Asset versions stamped')
