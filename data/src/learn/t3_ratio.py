from qgen import B, Q, inr, fmt, Fr
from math import gcd

TOPIC = dict(
id='ratio', icon='⚖️', toy='ratio',
title=B('Ratio & Proportion','விகிதம் & விகித சமம்'),
tag=B('Sharing, comparing, mixing','பங்கிடுதல், ஒப்பிடுதல், கலத்தல்'),
why=B('Ratio questions appeared 3 times in 2022, twice in 2024 and 4 times in 2025 — including “divide ₹2,602 so that…” and “pens in ratio ⅓ : ¼ : ⅕ : ⅙”. One idea solves them all: <b>parts</b>.',
      'விகித வினாக்கள் 2022-இல் 3, 2024-இல் 2, 2025-இல் 4 முறை வந்தன — “₹2,602-ஐப் பிரி…”, “⅓ : ¼ : ⅕ : ⅙ விகிதத்தில் பேனாக்கள்” உட்பட. ஒரே யோசனை அனைத்தையும் தீர்க்கும்: <b>பங்குகள்</b>.'),
sections=[
 dict(h=B('1. A ratio is a recipe','1. விகிதம் என்பது ஒரு சமையல் குறிப்பு'),
  body=B("""<p>For tea, Amma mixes milk and water in the ratio <b>3 : 1</b>. That means for every 3 cups of milk, 1 cup of water — whether she makes 4 cups or 40 cups.</p>
<p>A ratio a : b compares two quantities of the <b>same kind and unit</b>. It does not tell the actual amounts, only the <b>parts</b>.</p>
<div class="eg">Simplify like a fraction: 24 : 36 → divide by HCF 12 → <b>2 : 3</b>. Convert units first: 50 paise : ₹2 = 50 : 200 = 1 : 4.</div>""",
  """<p>தேநீருக்கு அம்மா பாலும் தண்ணீரும் <b>3 : 1</b> விகிதத்தில் கலக்கிறார். அதாவது 3 கப் பாலுக்கு 1 கப் தண்ணீர் — 4 கப் செய்தாலும் 40 கப் செய்தாலும்.</p>
<p>a : b என்ற விகிதம் <b>ஒரே வகை, ஒரே அலகு</b> உள்ள இரண்டு அளவுகளை ஒப்பிடுகிறது. உண்மையான அளவைச் சொல்லாது; <b>பங்குகளை</b> மட்டுமே சொல்லும்.</p>
<div class="eg">பின்னம் போலச் சுருக்குங்கள்: 24 : 36 → மீ.பொ.வ 12-ஆல் வகு → <b>2 : 3</b>. முதலில் அலகை மாற்றுங்கள்: 50 பைசா : ₹2 = 50 : 200 = 1 : 4.</div>""")),
 dict(h=B('2. Dividing an amount — the “parts” method','2. ஒரு தொகையைப் பிரித்தல் — “பங்கு” முறை'),
  body=B("""<p>Share ₹36 among A, B, C in 2 : 3 : 4.</p>
<div class="eg">Total parts = 2 + 3 + 4 = 9 → one part = 36 ÷ 9 = ₹4 → A = 8, B = 12, C = 16.</div>
<p>That is the whole method. Play with it in the 🎮 tab.</p>
<div class="tip">💡 Elimination: every share must be a multiple of “one part”. If one part is ₹4, no share can be ₹10.</div>""",
  """<p>₹36-ஐ A, B, C-க்கு 2 : 3 : 4 விகிதத்தில் பங்கிடுக.</p>
<div class="eg">மொத்தப் பங்கு = 2 + 3 + 4 = 9 → ஒரு பங்கு = 36 ÷ 9 = ₹4 → A = 8, B = 12, C = 16.</div>
<p>அவ்வளவுதான் முறை. 🎮 பகுதியில் விளையாடிப் பாருங்கள்.</p>
<div class="tip">💡 நீக்கும் முறை: ஒவ்வொரு பங்கும் “ஒரு பங்கின்” மடங்காக இருக்க வேண்டும். ஒரு பங்கு ₹4 என்றால் ₹10 என்ற பங்கு சாத்தியமில்லை.</div>""")),
 dict(h=B('3. Joining ratios: a : b and b : c','3. விகிதங்களை இணைத்தல்: a : b, b : c'),
  body=B("""<p>a : b = 2 : 3 and b : c = 4 : 5. Make the common term (b) equal: multiply the first by 4 and the second by 3.</p>
<div class="eg">a : b = 8 : 12, b : c = 12 : 15 → <b>a : b : c = 8 : 12 : 15</b>.</div>
<p>If b is already equal (2025: a : b = 3 : 7, b : c = 7 : 6), just join: a : b : c = 3 : 7 : 6 → c : a = <b>6 : 3 = 2 : 1</b>.</p>
<p><b>Fractions as ratio</b> (⅓ : ¼ : ⅕ : ⅙): multiply all by the LCM of denominators (60) → 20 : 15 : 12 : 10. Minimum total = 57.</p>""",
  """<p>a : b = 2 : 3, b : c = 4 : 5. பொது உறுப்பை (b) சமமாக்குங்கள்: முதலாவதை 4-ஆலும் இரண்டாவதை 3-ஆலும் பெருக்குங்கள்.</p>
<div class="eg">a : b = 8 : 12, b : c = 12 : 15 → <b>a : b : c = 8 : 12 : 15</b>.</div>
<p>b ஏற்கெனவே சமம் என்றால் (2025: a : b = 3 : 7, b : c = 7 : 6) நேரடியாக இணையுங்கள்: 3 : 7 : 6 → c : a = <b>6 : 3 = 2 : 1</b>.</p>
<p><b>பின்ன விகிதம்</b> (⅓ : ¼ : ⅕ : ⅙): பகுதிகளின் மீ.சி.ம (60)-ஆல் பெருக்கு → 20 : 15 : 12 : 10. குறைந்தபட்ச மொத்தம் = 57.</p>""")),
 dict(h=B('4. Proportion — two equal ratios','4. விகித சமம் — இரண்டு சம விகிதங்கள்'),
  body=B("""<p>a : b = c : d means <b>a × d = b × c</b> (product of extremes = product of means).</p>
<div class="eg">2, 5, x, 20 are in proportion → 2 × 20 = 5 × x → x = 8.</div>
<ul><li><b>Mean proportional</b> of a and b = √(ab). Of 4 and 9 → 6.</li><li><b>Third proportional</b> of a, b: a : b = b : x → x = b²/a.</li><li><b>Fourth proportional</b> of a, b, c: x = bc/a.</li></ul>""",
  """<p>a : b = c : d என்றால் <b>a × d = b × c</b> (கடைசி உறுப்புகளின் பெருக்கல் = நடு உறுப்புகளின் பெருக்கல்).</p>
<div class="eg">2, 5, x, 20 விகித சமத்தில் → 2 × 20 = 5 × x → x = 8.</div>
<ul><li><b>சராசரி விகித சமம்</b> (a, b) = √(ab). 4, 9 → 6.</li><li><b>மூன்றாம் விகித சமம்</b>: a : b = b : x → x = b²/a.</li><li><b>நான்காம் விகித சமம்</b> (a, b, c): x = bc/a.</li></ul>""")),
 dict(h=B('5. Ratio tricks with algebra','5. இயற்கணித விகிதத் தந்திரங்கள்'),
  body=B("""<p>If x : y = 2 : 1, just put x = 2, y = 1 in any expression. (x² − y²) : (x² + y²) = 3 : 5.</p>
<p>If (3x + 4y) : (4x + 6y) = 22 : 32 → cross-multiply: 32(3x + 4y) = 22(4x + 6y) → 96x + 128y = 88x + 132y → 8x = 4y → x : y = <b>1 : 2</b>. Or test options: x = 1, y = 2 → 11 : 16 = 22 : 32 ✓.</p>""",
  """<p>x : y = 2 : 1 என்றால் எந்தக் கோவையிலும் x = 2, y = 1 வையுங்கள். (x² − y²) : (x² + y²) = 3 : 5.</p>
<p>(3x + 4y) : (4x + 6y) = 22 : 32 → குறுக்குப் பெருக்கல்: 96x + 128y = 88x + 132y → 8x = 4y → x : y = <b>1 : 2</b>. அல்லது விடைகளைச் சோதியுங்கள்: x = 1, y = 2 → 11 : 16 = 22 : 32 ✓.</p>"""))],
formulas=[
 dict(f='Share = total × part ÷ sum of parts', d=B('Dividing in a given ratio','கொடுத்த விகிதத்தில் பங்கிடுதல்')),
 dict(f='a : b = c : d ⇔ ad = bc', d=B('Proportion','விகித சமம்')),
 dict(f='√(ab)', d=B('Mean proportional of a and b','a, b-இன் சராசரி விகித சமம்')),
 dict(f='b² / a', d=B('Third proportional of a, b','a, b-இன் மூன்றாம் விகித சமம்')),
 dict(f='bc / a', d=B('Fourth proportional of a, b, c','a, b, c-இன் நான்காம் விகித சமம்')),
 dict(f='a:b = p:q, b:c = r:s → pr : qr : qs', d=B('Combining two ratios','இரண்டு விகிதங்களை இணைத்தல்')),
 dict(f='1/a : 1/b : 1/c → × LCM(a,b,c)', d=B('Fraction ratios to whole numbers','பின்ன விகிதத்தை முழு எண்களாக'))],
ways=[
 dict(q=B('a : b = 3 : 7 and b : c = 7 : 6. Find c : a.','a : b = 3 : 7, b : c = 7 : 6. c : a காண்க.'), ans=B('2 : 1','2 : 1'),
  ways=[dict(name=B('Join the chain','சங்கிலியாக இணை'), steps=B('<p>b is 7 in both → a : b : c = 3 : 7 : 6.</p><p>c : a = 6 : 3 = 2 : 1.</p>','<p>இரண்டிலும் b = 7 → a : b : c = 3 : 7 : 6.</p><p>c : a = 6 : 3 = 2 : 1.</p>')),
        dict(name=B('Multiply fractions','பின்னங்களைப் பெருக்கு'), steps=B('<p>c/a = (b/a) × (c/b) = (7/3) × (6/7) = 6/3 = 2.</p>','<p>c/a = (b/a) × (c/b) = (7/3) × (6/7) = 2.</p>')),
        dict(name=B('Pick numbers','எண்களை வை'), steps=B('<p>Let b = 7 → a = 3, c = 6 → c : a = 2 : 1.</p>','<p>b = 7 என்க → a = 3, c = 6 → c : a = 2 : 1.</p>'))]),
 dict(q=B('Divide ₹2,602 between A and B so that A\'s amount after 6 years equals B\'s amount after 8 years at 4% compound interest.','4% கூட்டுவட்டியில் A-இன் 6 ஆண்டுத் தொகையும் B-இன் 8 ஆண்டுத் தொகையும் சமமாகும்படி ₹2,602-ஐ A, B-க்குப் பிரி.'), ans=B('A = ₹1,352, B = ₹1,250','A = ₹1,352, B = ₹1,250'),
  ways=[dict(name=B('Turn it into a ratio','விகிதமாக மாற்று'), steps=B('<p>A(1.04)⁶ = B(1.04)⁸ → A/B = 1.04² = 1.0816 = 676/625.</p><p>Parts 676 + 625 = 1,301 → one part = 2,602 ÷ 1,301 = 2 → A = 1,352, B = 1,250.</p>','<p>A(1.04)⁶ = B(1.04)⁸ → A/B = 1.04² = 676/625.</p><p>பங்குகள் 1,301 → ஒரு பங்கு = 2 → A = 1,352, B = 1,250.</p>')),
        dict(name=B('Check options','விடைகளைச் சோதி'), steps=B('<p>Need A ÷ B = 1.0816. 1,352 ÷ 1,250 = 1.0816 ✓. (1,302 ÷ 1,300 is almost 1 — too close.)</p>','<p>A ÷ B = 1.0816 வேண்டும். 1,352 ÷ 1,250 = 1.0816 ✓.</p>')),
        dict(name=B('Logic first','முதலில் தர்க்கம்'), steps=B('<p>A grows for fewer years, so A must start <b>bigger</b> — by about 8% (two years of 4%). Kill any option with A ≤ B or a tiny gap.</p>','<p>A குறைந்த ஆண்டுகள் வளர்வதால் A <b>பெரிய</b> தொகையுடன் தொடங்க வேண்டும் — சுமார் 8% அதிகம். A ≤ B அல்லது சிறிய இடைவெளி உள்ள விடைகளை நீக்கு.</p>'))]),
 dict(q=B('If (3x + 4y) : (4x + 6y) = 22 : 32, find x : y.','(3x + 4y) : (4x + 6y) = 22 : 32 எனில் x : y?'), ans=B('1 : 2','1 : 2'),
  ways=[dict(name=B('Cross-multiply','குறுக்குப் பெருக்கல்'), steps=B('<p>96x + 128y = 88x + 132y → 8x = 4y → x : y = 1 : 2.</p>','<p>96x + 128y = 88x + 132y → 8x = 4y → x : y = 1 : 2.</p>')),
        dict(name=B('Divide by y','y-ஆல் வகு'), steps=B('<p>Let t = x/y: (3t + 4)/(4t + 6) = 11/16 → 48t + 64 = 44t + 66 → t = ½.</p>','<p>t = x/y: (3t + 4)/(4t + 6) = 11/16 → t = ½.</p>')),
        dict(name=B('Test options','விடைகளைச் சோதி'), steps=B('<p>x = 1, y = 2 → 11 : 16 = 22 : 32 ✓ — done in 10 seconds.</p>','<p>x = 1, y = 2 → 11 : 16 = 22 : 32 ✓ — 10 விநாடியில்.</p>'))])],
examples=[
 dict(q=B('Simplify 45 : 60.','45 : 60-ஐச் சுருக்குக.'), steps=[B('HCF of 45 and 60 = 15','45, 60-இன் மீ.பொ.வ = 15'),B('45 ÷ 15 : 60 ÷ 15','45 ÷ 15 : 60 ÷ 15')], ans=B('3 : 4','3 : 4')),
 dict(q=B('Divide ₹1,200 in the ratio 3 : 5.','₹1,200-ஐ 3 : 5 விகிதத்தில் பிரி.'), steps=[B('Parts = 8 → one part = 150','பங்குகள் = 8 → ஒரு பங்கு = 150'),B('3 × 150 and 5 × 150','3 × 150, 5 × 150')], ans=B('₹450 and ₹750','₹450, ₹750')),
 dict(q=B('2, 5, x, 20 are in proportion. Find x.','2, 5, x, 20 விகித சமம். x = ?'), steps=[B('2 × 20 = 5 × x','2 × 20 = 5 × x'),B('x = 40 ÷ 5','x = 40 ÷ 5')], ans=B('8','8')),
 dict(q=B('Mean proportional of 9 and 16.','9, 16-இன் சராசரி விகித சமம்.'), steps=[B('√(9 × 16) = √144','√(9 × 16) = √144')], ans=B('12','12')),
 dict(q=B('Pens divided in the ratio ⅓ : ¼ : ⅕ : ⅙. Minimum number of pens?','பேனாக்கள் ⅓ : ¼ : ⅕ : ⅙ விகிதத்தில். குறைந்தபட்சம் எத்தனை?'), steps=[B('LCM(3, 4, 5, 6) = 60','மீ.சி.ம(3, 4, 5, 6) = 60'),B('20 : 15 : 12 : 10','20 : 15 : 12 : 10'),B('Sum = 57','கூட்டல் = 57')], ans=B('57','57')),
 dict(q=B('x : y = 2 : 1. Find (x² − y²) : (x² + y²).','x : y = 2 : 1. (x² − y²) : (x² + y²)?'), steps=[B('Put x = 2, y = 1','x = 2, y = 1 வை'),B('(4 − 1) : (4 + 1)','(4 − 1) : (4 + 1)')], ans=B('3 : 5','3 : 5')),
 dict(q=B('94 is split so that ⅕ of the first part : ⅛ of the second = 3 : 4. First part?','94-ஐப் பிரிக்க, முதல் பகுதியின் ⅕ : இரண்டாவதன் ⅛ = 3 : 4. முதல் பகுதி?'), steps=[B('x/5 : (94 − x)/8 = 3 : 4','x/5 : (94 − x)/8 = 3 : 4'),B('4x/5 = 3(94 − x)/8 → 32x = 15(94 − x)','4x/5 = 3(94 − x)/8 → 32x = 15(94 − x)'),B('47x = 1410 → x = 30','47x = 1410 → x = 30'),B('Check: 30/5 = 6, 64/8 = 8 → 6 : 8 = 3 : 4 ✓','சரிபார்: 6 : 8 = 3 : 4 ✓')], ans=B('30','30'))],
past=['G4-2025-141','G4-2025-143','G4-2025-190','G4-2025-191','G4-2025-147','G4-2024-138','G4-2024-144','G4-2022-127','G4-2022-178'],
traps=[B('Ratio of A : B is not the same as B : A — read the order asked (c : a vs a : c).','A : B என்பதும் B : A என்பதும் ஒன்றல்ல — கேட்கப்பட்ட வரிசையைப் படியுங்கள் (c : a vs a : c).'),
 B('Convert to the same unit before comparing (paise and rupees, minutes and hours).','ஒப்பிடும் முன் ஒரே அலகுக்கு மாற்றுங்கள் (பைசா–ரூபாய், நிமிடம்–மணி).'),
 B('Ratio ⅓ : ¼ does NOT mean 3 : 4 — it is 4 : 3.','⅓ : ¼ என்றால் 3 : 4 அல்ல — அது 4 : 3.'),
 B('Adding the same number to both terms changes the ratio.','இரண்டு உறுப்புகளுடனும் ஒரே எண்ணைக் கூட்டினால் விகிதம் மாறும்.'),
 B('In “minimum number”, the answer is the sum of the simplest whole-number ratio.','“குறைந்தபட்ச எண்ணிக்கை”க்கு எளிய முழு எண் விகிதத்தின் கூட்டலே விடை.')],
cheat=[B('One part = total ÷ sum of parts.','ஒரு பங்கு = மொத்தம் ÷ பங்குகளின் கூட்டல்.'),
 B('a : b = c : d ⇒ ad = bc.','a : b = c : d ⇒ ad = bc.'),
 B('Mean prop √(ab) · third b²/a · fourth bc/a.','சராசரி √(ab) · மூன்றாம் b²/a · நான்காம் bc/a.'),
 B('Chain: make the common term equal, then join.','சங்கிலி: பொது உறுப்பைச் சமமாக்கி இணை.'),
 B('Fraction ratios: × LCM of denominators.','பின்ன விகிதம்: பகுதிகளின் மீ.சி.ம-ஆல் பெருக்கு.'),
 B('x : y given? Substitute x, y directly.','x : y தெரிந்தால் நேரடியாக மதிப்பை வை.'),
 B('Equation-ratio? Test the options — fastest.','சமன்பாட்டு விகிதமா? விடைகளைச் சோதி — வேகமானது.')])

def questions():
    g = Q('ratio', 303)
    for a, b in [(45, 60), (24, 36), (84, 126)]:
        h = gcd(a, b)
        g.add('A', f'Simplest form of {a} : {b} is', f'{a} : {b}-இன் எளிய வடிவம்', f'{a//h} : {b//h}', [f'{b//h} : {a//h}', f'{a//h+1} : {b//h+1}', f'{a//3} : {b//3}' if a%3==0 and a//3!=a//h else f'{a//h*2} : {b//h*3}'],
              f'HCF = {h} → {a//h} : {b//h}.', f'மீ.பொ.வ = {h} → {a//h} : {b//h}.')
    for tot, rs in [(1200, (3, 5)), (36, (2, 3, 4)), (5400, (4, 5, 6))]:
        s = sum(rs); u = tot // s; sh = [r*u for r in rs]
        who = ['A', 'B', 'C'][:len(rs)]
        g.add('A', f'₹{inr(tot)} is divided among {", ".join(who)} in the ratio {" : ".join(map(str,rs))}. {who[-1]}\'s share is',
              f'₹{inr(tot)} {", ".join(who)} இடையே {" : ".join(map(str,rs))} விகிதத்தில் பிரிக்கப்படுகிறது. {who[-1]}-இன் பங்கு',
              f'₹{inr(sh[-1])}', [f'₹{inr(sh[0])}', f'₹{inr(tot//len(rs)) if tot//len(rs) not in sh else inr(sh[-1]+u)}', f'₹{inr(rs[-1]*tot//(s+1))}'],
              f'Parts = {s}, one part = {u} → {rs[-1]} × {u} = {sh[-1]}.', f'பங்குகள் = {s}, ஒரு பங்கு = {u} → {rs[-1]} × {u} = {sh[-1]}.',
              f'Every share must be a multiple of one part ({u}).', f'ஒவ்வொரு பங்கும் ஒரு பங்கின் ({u}) மடங்கு.')
    for a, b, c in [(2, 5, 20), (3, 7, 21), (4, 9, 36)]:
        x = Fr(a*c, b) if False else None
    for a, b, d in [(2, 5, 20), (3, 7, 28), (4, 9, 18)]:
        x = Fr(a*d, b)
        g.add('A', f'{a}, {b}, x, {d} are in proportion. x = ?', f'{a}, {b}, x, {d} விகித சமத்தில் உள்ளன. x = ?', fmt(x), [fmt(x+2), fmt(Fr(b*d, a)), fmt(x*2)],
              f'{a} × {d} = {b} × x → x = {a*d}/{b} = {fmt(x)}.', f'{a} × {d} = {b} × x → x = {fmt(x)}.', 'Product of extremes = product of means.', 'வெளி உறுப்புகளின் பெருக்கல் = நடு உறுப்புகளின் பெருக்கல்.')
    for a, b in [(9, 16), (4, 25)]:
        m = int((a*b)**0.5)
        g.add('A', f'The mean proportional between {a} and {b} is', f'{a}, {b}-இன் சராசரி விகித சமம்', str(m), [str((a+b)//2 if (a+b)%2==0 else (a+b)/2), str(m+2), str(a*b)],
              f'√({a} × {b}) = √{a*b} = {m}.', f'√({a} × {b}) = {m}.', 'Mean proportional is a geometric mean, not (a + b)/2.', 'சராசரி விகித சமம் பெருக்குச் சராசரி; (a + b)/2 அல்ல.')
    g.add('A', 'The third proportional to 4 and 6 is', '4, 6-இன் மூன்றாம் விகித சமம்', '9', ['8', '12', '24'], '4 : 6 = 6 : x → x = 36/4 = 9.', '4 : 6 = 6 : x → x = 9.', lvl=2)
    g.add('A', 'The fourth proportional to 3, 5 and 12 is', '3, 5, 12-இன் நான்காம் விகித சமம்', '20', ['15', '36', '7.2'], '3 : 5 = 12 : x → x = 60/3 = 20.', '3 : 5 = 12 : x → x = 20.', lvl=2)
    for (p, q), (r, s) in [((2, 3), (4, 5)), ((3, 4), (6, 5)), ((5, 6), (8, 9))]:
        A_, B_, C_ = p*r, q*r, q*s; h = gcd(gcd(A_, B_), C_); A_, B_, C_ = A_//h, B_//h, C_//h
        g.add('A', f'a : b = {p} : {q} and b : c = {r} : {s}. Then a : b : c is', f'a : b = {p} : {q}, b : c = {r} : {s} எனில் a : b : c',
              f'{A_} : {B_} : {C_}', [f'{p} : {q} : {s}', f'{C_} : {B_} : {A_}', f'{p*s} : {q*r} : {q*s}'],
              f'Make b equal: ({p}×{r}) : ({q}×{r}) and ({q}×{r}) : ({q}×{s}) → {A_} : {B_} : {C_}.', f'b-ஐச் சமமாக்கு → {A_} : {B_} : {C_}.', lvl=2)
    g.add('A', 'a : b = 3 : 7 and b : c = 7 : 6. Find c : a.', 'a : b = 3 : 7, b : c = 7 : 6. c : a = ?', '2 : 1', ['1 : 2', '6 : 7', '7 : 3'], 'a : b : c = 3 : 7 : 6 → c : a = 6 : 3 = 2 : 1.', 'a : b : c = 3 : 7 : 6 → c : a = 2 : 1.',
          'Order matters — 1 : 2 is a : c.', 'வரிசை முக்கியம் — 1 : 2 என்பது a : c.', lvl=2)
    for den, extra in [((3, 4, 5, 6), 'pens'), ((2, 3, 4), 'sweets')]:
        L = 1
        for d in den: L = L*d//gcd(L, d)
        parts = [L//d for d in den]; h = 0
        for x in parts: h = gcd(h, x)
        parts = [x//h for x in parts]; tot = sum(parts)
        fr = ' : '.join(f'1/{d}' for d in den)
        g.add('A', f'Some {extra} are divided in the ratio {fr}. The minimum number of {extra} is', f'சில {"பேனாக்கள்" if extra=="pens" else "இனிப்புகள்"} {fr} விகிதத்தில் பிரிக்கப்படுகின்றன. குறைந்தபட்ச எண்ணிக்கை',
              str(tot), [str(sum(den)), str(L), str(tot*2)], f'× LCM {L} → {" : ".join(map(str,parts))} → sum {tot}.', f'மீ.சி.ம {L}-ஆல் பெருக்கு → {" : ".join(map(str,parts))} → கூட்டல் {tot}.',
              f'{sum(den)} just adds the denominators — the ratio of 1/a terms is reversed.', f'{sum(den)} பகுதிகளின் கூட்டல் மட்டுமே — பொறி.', lvl=3)
    g.add('A', 'x : y = 2 : 1. Then (x² − y²) : (x² + y²) is', 'x : y = 2 : 1 எனில் (x² − y²) : (x² + y²)', '3 : 5', ['5 : 3', '1 : 3', '3 : 1'], 'Put x = 2, y = 1 → 3 : 5.', 'x = 2, y = 1 → 3 : 5.',
          '(x² − y²) < (x² + y²) always, so the ratio is less than 1 — 5 : 3 and 3 : 1 die.', '(x² − y²) < (x² + y²), எனவே விகிதம் 1-ஐ விடக் குறைவு.', lvl=2)
    g.add('A', 'If (3x + 4y) : (4x + 6y) = 22 : 32, then x : y is', '(3x + 4y) : (4x + 6y) = 22 : 32 எனில் x : y', '1 : 2', ['2 : 1', '2 : 3', '3 : 4'], '96x + 128y = 88x + 132y → 8x = 4y → 1 : 2.', '8x = 4y → x : y = 1 : 2.',
          'Test x = 1, y = 2: 11 : 16 = 22 : 32 ✓.', 'x = 1, y = 2 வைத்தால் 11 : 16 = 22 : 32 ✓.', lvl=3)
    g.add('A', '94 is divided into two parts so that ⅕ of the first and ⅛ of the second are in the ratio 3 : 4. The first part is', '94-ஐ இரண்டு பகுதிகளாகப் பிரிக்க, முதல் பகுதியின் ⅕-உம் இரண்டாவதன் ⅛-உம் 3 : 4 விகிதத்தில். முதல் பகுதி',
          '30', ['28', '36', '40'], '4x/5 = 3(94 − x)/8 → 47x = 1410 → x = 30.', '47x = 1410 → x = 30.', 'Back-solve: 30/5 = 6, 64/8 = 8 → 6 : 8 = 3 : 4 ✓.', 'பின்னோக்கி: 6 : 8 = 3 : 4 ✓.', lvl=3)
    g.add('A', 'Milk and water are in the ratio 3 : 1 in 40 litres. How much water must be added to make it 1 : 1?', '40 லிட்டரில் பால் : தண்ணீர் = 3 : 1. 1 : 1 ஆக்க எத்தனை லிட்டர் தண்ணீர் சேர்க்க வேண்டும்?',
          '20 litres', ['10 litres', '30 litres', '40 litres'], 'Milk 30, water 10 → water must become 30 → add 20.', 'பால் 30, தண்ணீர் 10 → தண்ணீர் 30 ஆக வேண்டும் → 20 சேர்.',
          'Milk stays 30 — only water changes.', 'பால் 30 மாறாது — தண்ணீர் மட்டுமே மாறும்.', ot=['20 லிட்டர்','10 லிட்டர்','30 லிட்டர்','40 லிட்டர்'], lvl=2)
    g.add('A', 'The ratio of the ages of A and B is 4 : 5. After 5 years it will be 5 : 6. A\'s present age is', 'A, B வயது விகிதம் 4 : 5. 5 ஆண்டு கழித்து 5 : 6. A-இன் தற்போதைய வயது',
          '20', ['25', '16', '24'], '(4k + 5)/(5k + 5) = 5/6 → 24k + 30 = 25k + 25 → k = 5 → A = 20.', 'k = 5 → A = 20.', 'A must be a multiple of 4 → 25 dies; check 20: (25, 30) = 5 : 6 ✓.', 'A 4-இன் மடங்கு; 20 → (25, 30) = 5 : 6 ✓.', lvl=3)
    g.add('A', 'The ratio 4^3.5 : 2^5 is the same as', '4^3.5 : 2^5 என்ற விகிதம்', '4 : 1', ['2 : 1', '7 : 5', '7 : 10'], '4^3.5 = 2^7 = 128; 128 : 32 = 4 : 1.', '4^3.5 = 2^7 → 128 : 32 = 4 : 1.', lvl=2)
    g.add('A', 'Incomes of A and B are in the ratio 3 : 2 and expenses 5 : 3. Each saves ₹1,000. A\'s income is', 'A, B வருமான விகிதம் 3 : 2, செலவு விகிதம் 5 : 3. இருவரும் ₹1,000 சேமிக்கின்றனர். A-இன் வருமானம்',
          '₹6,000', ['₹4,000', '₹5,000', '₹3,000'], '3x − 5y = 1000, 2x − 3y = 1000 → y = 1000, x = 2000 → A = 6,000.', '3x − 5y = 1000, 2x − 3y = 1000 → x = 2000 → A = 6,000.',
          'Check 6,000: B = 4,000; expenses 5,000 and 3,000 → 5 : 3 ✓.', 'சரிபார்: B = 4,000; செலவு 5,000, 3,000 → 5 : 3 ✓.', lvl=3)
    return g.rows
