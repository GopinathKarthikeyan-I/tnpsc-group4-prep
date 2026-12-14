from qgen import B, Q, inr, fmt, Fr
import itertools, random

TOPIC = dict(
id='dice', icon='🎲', toy='dice',
title=B('Dice — faces, views & probability','பகடை — முகங்கள், தோற்றங்கள், நிகழ்தகவு'),
tag=B('Opposite faces and two-dice chances','எதிர் முகங்கள், இரு பகடை வாய்ப்புகள்'),
why=B('Dice came twice in 2022 (probability + opposite face) and twice in 2025 (four views + two-dice probability). Two skills cover all of it: <b>who can never be opposite</b> and <b>count the 36 outcomes</b>.',
      'பகடை 2022-இல் இரண்டு முறை (நிகழ்தகவு + எதிர் முகம்), 2025-இல் இரண்டு முறை (நான்கு தோற்றங்கள் + இரு பகடை நிகழ்தகவு) வந்தது. இரண்டு திறன்கள் போதும்: <b>எது ஒருபோதும் எதிரே இருக்காது</b>, <b>36 விளைவுகளை எண்ணுதல்</b>.'),
sections=[
 dict(h=B('1. A die has 3 pairs of opposite faces','1. பகடையில் 3 ஜோடி எதிர் முகங்கள்'),
  body=B("""<p>A cube has 6 faces. Each face touches 4 others and is <b>opposite exactly one</b>. In any single view you see 3 faces — they all touch each other, so <b>no two faces in the same view are opposite</b>.</p>
<div class="tip">💡 On a standard die, opposite faces add up to 7: 1–6, 2–5, 3–4. Use this only when the question says “standard die”.</div>""",
  """<p>கனசதுரத்துக்கு 6 முகங்கள். ஒவ்வொன்றும் 4 முகங்களைத் தொடும்; <b>சரியாக ஒன்றுக்கு எதிரே</b> இருக்கும். ஒரு தோற்றத்தில் 3 முகங்கள் தெரியும் — அவை ஒன்றையொன்று தொடுகின்றன; எனவே <b>ஒரே தோற்றத்தில் உள்ள இரண்டு முகங்கள் எதிரெதிர் அல்ல</b>.</p>
<div class="tip">💡 நிலையான பகடையில் எதிர் முகங்களின் கூட்டல் 7: 1–6, 2–5, 3–4. “நிலையான பகடை” என்று சொன்னால் மட்டும் பயன்படுத்துங்கள்.</div>""")),
 dict(h=B('2. Several views → elimination','2. பல தோற்றங்கள் → நீக்குதல்'),
  body=B("""<p>To find the face opposite X: list every face seen <b>together with X</b> in any view. Those are its neighbours. The one face never seen with X is opposite.</p>
<div class="eg">2025 Q151 views: (2, 3, 5), (1, 2, 3), (3, 4, 5), (6, 2, 5). Faces seen with 2: 3, 5, 1, 6. Missing: <b>4</b> → 4 is opposite 2.</div>""",
  """<p>X-க்கு எதிர் முகத்தைக் காண: எந்தத் தோற்றத்திலாவது <b>X-உடன் சேர்ந்து</b> தெரியும் முகங்களைப் பட்டியலிடு. அவை அண்டை முகங்கள். X-உடன் ஒருபோதும் தெரியாத முகமே எதிர்.</p>
<div class="eg">2025 வினா 151: (2, 3, 5), (1, 2, 3), (3, 4, 5), (6, 2, 5). 2-உடன் தெரிந்தவை: 3, 5, 1, 6. இல்லாதது: <b>4</b> → 2-க்கு எதிரே 4.</div>""")),
 dict(h=B('3. Two views with one common face','3. ஒரு பொது முகத்துடன் இரண்டு தோற்றங்கள்'),
  body=B("""<p>When only two views are given and they share one number, start from the common face and go <b>clockwise</b> in both views. The faces that come in the same position are opposite.</p>
<div class="eg">View 1: top 2, then 3, 5 clockwise. View 2: top 2, then 4, 6 clockwise. Same positions → 3 opposite 4, 5 opposite 6, and so 2 is opposite the remaining face 1.</div>
<p>When the paper is a <b>net</b> (flat cross): in a straight line of three squares, the 1st and 3rd are opposite. Play with this in 🎮 Fold the dice.</p>""",
  """<p>இரண்டு தோற்றங்கள் மட்டும், ஒரு பொது எண்ணுடன் இருந்தால்: பொது முகத்திலிருந்து இரண்டிலும் <b>கடிகாரச் சுற்றில்</b> செல்லுங்கள். ஒரே இடத்தில் வரும் முகங்கள் எதிரெதிர்.</p>
<div class="eg">தோற்றம் 1: மேல் 2, பிறகு 3, 5. தோற்றம் 2: மேல் 2, பிறகு 4, 6. ஒரே இடம் → 3–4, 5–6 எதிர்; மீதமுள்ள 1, 2-க்கு எதிர்.</div>
<p>காகிதம் <b>வலை</b> (தட்டையான சிலுவை) வடிவில் இருந்தால்: ஒரே நேர்கோட்டில் மூன்று சதுரங்களில் 1ஆவதும் 3ஆவதும் எதிரெதிர். 🎮 பகுதியில் மடித்துப் பாருங்கள்.</p>""")),
 dict(h=B('4. Two dice: the 6 × 6 grid','4. இரண்டு பகடை: 6 × 6 அட்டவணை'),
  body=B("""<p>Two dice give <b>36</b> equally likely outcomes. Draw the grid or remember the sum counts:</p>
<table class="t mini"><tr><th>Sum</th><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td><td>7</td><td>8</td><td>9</td><td>10</td><td>11</td><td>12</td></tr><tr><th>Ways</th><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td></tr></table>
<div class="eg">Doublet or sum 4: doublets 6 + (1,3), (3,1) = 8 → 8/36 = <b>2/9</b>. (2,2) is both a doublet and a sum 4 — count it once!</div>""",
  """<p>இரண்டு பகடைகள் <b>36</b> சம வாய்ப்பு விளைவுகளைத் தரும். அட்டவணை வரையுங்கள் அல்லது கூட்டல் எண்ணிக்கையை நினைவில் வையுங்கள்:</p>
<table class="t mini"><tr><th>கூட்டல்</th><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td><td>7</td><td>8</td><td>9</td><td>10</td><td>11</td><td>12</td></tr><tr><th>வழிகள்</th><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td></tr></table>
<div class="eg">இரட்டை அல்லது கூட்டல் 4: இரட்டை 6 + (1,3), (3,1) = 8 → 8/36 = <b>2/9</b>. (2,2) இரண்டிலும் உள்ளது — ஒருமுறை மட்டும் எண்ணுங்கள்!</div>"""))],
formulas=[
 dict(f='P = favourable ÷ total', d=B('Probability','நிகழ்தகவு')),
 dict(f='1 die: 6 outcomes · 2 dice: 36', d=B('Total outcomes','மொத்த விளைவுகள்')),
 dict(f='P(A or B) = P(A) + P(B) − P(A and B)', d=B('Do not double count','இருமுறை எண்ணாதே')),
 dict(f='Sum s (2–7): s − 1 ways', d=B('Ways to get sum s','கூட்டல் s பெற வழிகள்')),
 dict(f='Standard die: opposite sum = 7', d=B('1–6, 2–5, 3–4','1–6, 2–5, 3–4')),
 dict(f='Never together ⇒ opposite', d=B('Rule for many views','பல தோற்ற விதி'))],
ways=[
 dict(q=B('Views of one die: (2, 3, 5), (1, 2, 3), (3, 4, 5), (6, 2, 5). Which face is opposite 2?','ஒரு பகடையின் தோற்றங்கள்: (2, 3, 5), (1, 2, 3), (3, 4, 5), (6, 2, 5). 2-க்கு எதிர் முகம்?'), ans=B('4','4'),
  ways=[dict(name=B('Neighbour list','அண்டைப் பட்டியல்'), steps=B('<p>With 2 we see 3, 5, 1, 6.</p><p>The only face never with 2 is 4.</p>','<p>2-உடன்: 3, 5, 1, 6.</p><p>ஒருபோதும் இல்லாதது 4.</p>')),
        dict(name=B('Eliminate options','விடைகளை நீக்கு'), steps=B('<p>Options 3, 5, 6 all appear in a view with 2 → cannot be opposite. Only 4 left.</p>','<p>3, 5, 6 அனைத்தும் 2-உடன் தெரிகின்றன → எதிர் அல்ல. 4 மட்டும்.</p>')),
        dict(name=B('Pair up all faces','எல்லா ஜோடிகளையும் காண்'), steps=B('<p>Neighbours of 3: 2, 5, 1, 4 → 3 opposite 6. Neighbours of 5: 2, 3, 4, 6 → 5 opposite 1. Left pair: 2–4.</p>','<p>3 ↔ 6, 5 ↔ 1 → மீதி 2 ↔ 4.</p>'))]),
 dict(q=B('Two dice are rolled. Probability of a doublet or a sum of 4?','இரண்டு பகடைகள் உருட்டப்படுகின்றன. இரட்டை அல்லது கூட்டல் 4 வர நிகழ்தகவு?'), ans=B('2/9','2/9'),
  ways=[dict(name=B('List them','பட்டியலிடு'), steps=B('<p>(1,1) (2,2) (3,3) (4,4) (5,5) (6,6) (1,3) (3,1) = 8.</p><p>8/36 = 2/9.</p>','<p>8 விளைவுகள் → 8/36 = 2/9.</p>')),
        dict(name=B('Formula','சூத்திரம்'), steps=B('<p>P(D) = 6/36, P(S4) = 3/36, P(both) = 1/36.</p><p>6 + 3 − 1 = 8 → 2/9.</p>','<p>6 + 3 − 1 = 8 → 2/9.</p>')),
        dict(name=B('Bounds','எல்லை'), steps=B('<p>Doublets alone = 1/6 ≈ 0.17. Answer must be a bit more → 2/9 ≈ 0.22 (1/9 is less, 3/9 too big).</p>','<p>இரட்டை மட்டும் 1/6 ≈ 0.17. விடை சற்று அதிகம் → 2/9.</p>'))]),
 dict(q=B('A die is shown in two positions: (top 2, sides 3, 5) and (top 2, sides 4, 6), both read clockwise. Which number is opposite 3?','ஒரு பகடையின் இரண்டு நிலைகள்: (மேல் 2, பக்கங்கள் 3, 5), (மேல் 2, பக்கங்கள் 4, 6) — இரண்டும் கடிகாரச் சுற்று. 3-க்கு எதிரே?'), ans=B('4','4'),
  ways=[dict(name=B('Clockwise rule','கடிகாரச் சுற்று விதி'), steps=B('<p>Common face 2. After it: 3, 5 and 4, 6.</p><p>Same positions → 3 ↔ 4.</p>','<p>பொது 2 → 3, 5 / 4, 6 → 3 ↔ 4.</p>')),
        dict(name=B('Neighbours','அண்டை'), steps=B('<p>3 touches 2 and 5 (view 1). 3 is not 2, 5, itself… candidates 1, 4, 6.</p><p>The clockwise rule picks 4.</p>','<p>3-இன் அண்டை: 2, 5. வேட்பாளர்கள் 1, 4, 6 → விதிப்படி 4.</p>')),
        dict(name=B('Check with the net','வலையுடன் சோதி'), steps=B('<p>Draw a cross net with 2 in the centre, 3 and 4 on opposite arms — folding confirms 3 faces 4.</p>','<p>2 நடுவில் உள்ள சிலுவை வலை வரைந்து மடித்தால் 3 ↔ 4.</p>'))])],
examples=[
 dict(q=B('On a standard die, which face is opposite 5?','நிலையான பகடையில் 5-க்கு எதிரே?'), steps=[B('Opposite faces add to 7','எதிர் முகங்களின் கூட்டல் 7'),B('7 − 5','7 − 5')], ans=B('2','2')),
 dict(q=B('One die: probability of an even number?','ஒரு பகடை: இரட்டை எண் வர நிகழ்தகவு?'), steps=[B('Even: 2, 4, 6 → 3 of 6','இரட்டை: 2, 4, 6 → 6-இல் 3')], ans=B('1/2','1/2')),
 dict(q=B('Two dice: probability that the sum is 7?','இரண்டு பகடை: கூட்டல் 7 வர நிகழ்தகவு?'), steps=[B('(1,6)(2,5)(3,4)(4,3)(5,2)(6,1) = 6','6 வழிகள்'),B('6/36','6/36')], ans=B('1/6','1/6')),
 dict(q=B('Two dice: probability that the product is 4 or the difference is 5?','இரண்டு பகடை: பெருக்கல் 4 அல்லது வித்தியாசம் 5 வர நிகழ்தகவு?'), steps=[B('Product 4: (1,4) (4,1) (2,2) = 3','பெருக்கல் 4: 3 வழிகள்'),B('Difference 5: (1,6) (6,1) = 2','வித்தியாசம் 5: 2 வழிகள்'),B('No overlap → 5/36','பொதுவானது இல்லை → 5/36')], ans=B('5/36','5/36')),
 dict(q=B('Two dice: probability that the sum is at least 10?','இரண்டு பகடை: கூட்டல் குறைந்தது 10 வர நிகழ்தகவு?'), steps=[B('Sum 10: 3, 11: 2, 12: 1 → 6','10: 3, 11: 2, 12: 1 → 6'),B('6/36','6/36')], ans=B('1/6','1/6'))],
past=['G4-2022-124','G4-2022-173','G4-2025-151','G4-2025-200'],
traps=[B('Count overlaps once: (2,2) is both a doublet and a sum 4.','பொதுவானவற்றை ஒருமுறை எண்ணுங்கள்: (2,2) இரட்டையும் கூட்டல் 4-உம்.'),
 B('(1,3) and (3,1) are different outcomes with two dice.','இரண்டு பகடையில் (1,3), (3,1) வெவ்வேறு விளைவுகள்.'),
 B('“Sum 7 opposite” applies only to a standard die — not to dice with custom numbers.','“எதிர் கூட்டல் 7” நிலையான பகடைக்கு மட்டுமே.'),
 B('Two faces in the same view are never opposite.','ஒரே தோற்றத்தில் உள்ள இரண்டு முகங்கள் ஒருபோதும் எதிரெதிர் அல்ல.'),
 B('Simplify the fraction: 8/36 = 2/9; options often show only the simplified form.','பின்னத்தைச் சுருக்குங்கள்: 8/36 = 2/9.')],
cheat=[B('Never seen together with X → opposite X.','X-உடன் ஒருபோதும் தெரியாதது → X-க்கு எதிர்.'),
 B('Two views, one common face → clockwise positions match → opposite.','இரண்டு தோற்றம், ஒரு பொது முகம் → கடிகாரச் சுற்று இடங்கள் → எதிர்.'),
 B('Net: 1st and 3rd in a straight line are opposite.','வலை: நேர்கோட்டில் 1ஆவதும் 3ஆவதும் எதிர்.'),
 B('Two dice: 36 outcomes; sum s has min(s − 1, 13 − s) ways.','இரண்டு பகடை: 36 விளைவுகள்; கூட்டல் s-க்கு min(s − 1, 13 − s) வழிகள்.'),
 B('Doublets: 6/36 = 1/6.','இரட்டைகள்: 6/36 = 1/6.'),
 B('P(A or B) = P(A) + P(B) − P(both).','P(A அல்லது B) = P(A) + P(B) − P(இரண்டும்).')])

OUT = list(itertools.product(range(1, 7), repeat=2))
def prob(f): return Fr(sum(1 for a, b in OUT if f(a, b)), 36)
def pf(x): return f'{x.numerator}/{x.denominator}'

def views_question(g, rng, lvl=2):
    """Random die (3 opposite pairs); pick 3–4 corner views so exactly one face is never seen with X."""
    nums = list(range(1, 7)); rng.shuffle(nums)
    pairs = [(nums[0], nums[1]), (nums[2], nums[3]), (nums[4], nums[5])]
    opp = {a: b for a, b in pairs} | {b: a for a, b in pairs}
    corners = [c for c in itertools.product(*pairs)]
    for _ in range(500):
        vs = rng.sample(corners, rng.choice([3, 4]))
        x = rng.choice(nums)
        seen = {f for v in vs if x in v for f in v} - {x}
        if len(seen) == 4 and all(x in v or True for v in vs) and sum(1 for v in vs if x in v) >= 2:
            ans = opp[x]
            wrong = [f for f in nums if f not in (x, ans)]; rng.shuffle(wrong)
            vt = '; '.join('(' + ', '.join(map(str, v)) + ')' for v in vs)
            g.add('R', f'The visible faces in different views of the same die are {vt}. Which number is opposite {x}?',
                  f'ஒரே பகடையின் வெவ்வேறு தோற்றங்களில் தெரியும் முகங்கள் {vt}. {x}-க்கு எதிரே உள்ள எண்?',
                  str(ans), [str(w) for w in wrong[:3]],
                  f'Faces seen with {x}: {", ".join(map(str, sorted(seen)))} → the only one never seen with {x} is {ans}.',
                  f'{x}-உடன் தெரிந்தவை: {", ".join(map(str, sorted(seen)))} → ஒருபோதும் தெரியாதது {ans}.',
                  'Any option that appears in the same view as the asked face is a neighbour, not the opposite.',
                  'கேட்ட முகத்துடன் ஒரே தோற்றத்தில் உள்ள விடை அண்டை முகம், எதிர் அல்ல.', lvl=lvl)
            return
    raise RuntimeError('no view set')

def questions():
    g = Q('dice', 808); rng = random.Random(8080)
    for f in [5, 3, 1]:
        g.add('R', f'On a standard die, which number is opposite {f}?', f'நிலையான பகடையில் {f}-க்கு எதிரே உள்ள எண்?', str(7-f), [str(x) for x in [1,2,3,4,5,6] if x not in (f, 7-f)][:3],
              f'Opposite faces add to 7 → 7 − {f} = {7-f}.', f'எதிர் முகங்களின் கூட்டல் 7 → {7-f}.')
    for _ in range(7): views_question(g, rng)
    g.add('R', 'Views of a die: (2, 3, 5), (1, 2, 3), (3, 4, 5), (6, 2, 5). Which face is opposite 2?', 'பகடையின் தோற்றங்கள்: (2, 3, 5), (1, 2, 3), (3, 4, 5), (6, 2, 5). 2-க்கு எதிர் முகம்?',
          '4', ['5', '6', '3'], 'With 2: 3, 5, 1, 6 → opposite 4.', '2-உடன்: 3, 5, 1, 6 → எதிர் 4.', lvl=2)
    P = lambda name, ta, f, lvl=1, e='', et='': (g.add('A', f'Two dice are rolled together. The probability that {name} is', f'இரண்டு பகடைகள் ஒன்றாக உருட்டப்படுகின்றன. {ta} நிகழ்தகவு',
            pf(prob(f)), [pf(x) for x in alt(prob(f))], f'{int(prob(f)*36)} favourable of 36 → {pf(prob(f))}.', f'36-இல் {int(prob(f)*36)} சாதகம் → {pf(prob(f))}.', e, et, lvl=lvl))
    def alt(p):
        c = [p + Fr(1, 36), p - Fr(1, 36) if p > Fr(1, 36) else p + Fr(1, 12), p * 2 if p * 2 <= 1 else p / 2, Fr(1, 6), Fr(1, 9), Fr(1, 12), Fr(5, 36)]
        out = []
        for x in c:
            if x != p and x not in out and 0 < x <= 1: out.append(x)
        return out[:3]
    P('the sum is 7', 'கூட்டல் 7 வர', lambda a, b: a + b == 7)
    P('the sum is 8', 'கூட்டல் 8 வர', lambda a, b: a + b == 8)
    P('a doublet appears', 'இரட்டை வர', lambda a, b: a == b)
    P('the sum is at least 10', 'கூட்டல் குறைந்தது 10 வர', lambda a, b: a + b >= 10, 2)
    P('a doublet or a sum of 4 appears', 'இரட்டை அல்லது கூட்டல் 4 வர', lambda a, b: a == b or a + b == 4, 3, '(2,2) is in both groups — counting it twice gives the trap 1/4 (9/36).', '(2,2) இரண்டிலும் உள்ளது — இருமுறை எண்ணினால் பொறி.')
    P('the product is 4 or the difference is 5', 'பெருக்கல் 4 அல்லது வித்தியாசம் 5 வர', lambda a, b: a * b == 4 or abs(a - b) == 5, 3)
    P('the sum is a prime number', 'கூட்டல் பகா எண்ணாக வர', lambda a, b: a + b in (2, 3, 5, 7, 11), 3)
    P('both show even numbers', 'இரண்டும் இரட்டை எண் காட்ட', lambda a, b: a % 2 == 0 and b % 2 == 0, 2)
    g.add('A', 'A die is thrown once. The probability of getting a number greater than 4 is', 'ஒரு பகடை ஒருமுறை உருட்டப்படுகிறது. 4-ஐ விடப் பெரிய எண் வர நிகழ்தகவு', '1/3', ['1/2', '2/3', '1/6'],
          '5 and 6 → 2/6 = 1/3.', '5, 6 → 2/6 = 1/3.', '“Greater than 4” excludes 4.', '“4-ஐ விடப் பெரிய” என்பதில் 4 இல்லை.')
    g.add('A', 'A die is thrown once. The probability of getting an even number is', 'ஒரு பகடை ஒருமுறை உருட்டப்படுகிறது. இரட்டை எண் வர நிகழ்தகவு', '1/2', ['1/3', '1/6', '2/3'], '2, 4, 6 → 3/6.', '2, 4, 6 → 3/6.')
    g.add('A', 'Total number of outcomes when two dice are rolled is', 'இரண்டு பகடைகள் உருட்டும்போது மொத்த விளைவுகள்', '36', ['12', '18', '6'], '6 × 6 = 36.', '6 × 6 = 36.', '12 adds instead of multiplying.', '12 என்பது கூட்டல் — பெருக்க வேண்டும்.')
    return g.rows
