from qgen import B, Q, inr, fmt, Fr
from math import gcd

def lcm(a, b): return a*b//gcd(a, b)

TOPIC = dict(
id='work', icon='🧱', toy='work',
title=B('Time & Work','காலமும் வேலையும்'),
tag=B('Workers, days, wages, pipes','பணியாளர்கள், நாட்கள், கூலி, குழாய்கள்'),
why=B('Work questions came in 2022 (farmers ploughing, Mukesh’s 2/7 of a job, a worker’s absent days), 2024 (men + women wages) and 2025 (P and Q, one leaves). Two tools are enough: <b>one-day work</b> and the <b>LCM “total units”</b> trick.',
      'வேலை வினாக்கள் 2022 (உழவர்கள், முகேஷின் 2/7 வேலை, தொழிலாளியின் வராத நாட்கள்), 2024 (ஆண்கள் + பெண்கள் கூலி), 2025 (P, Q — ஒருவர் விலகுதல்) ஆகியவற்றில் வந்தன. இரண்டு கருவிகள் போதும்: <b>ஒரு நாள் வேலை</b>, <b>மீ.சி.ம “மொத்த அலகு”</b> தந்திரம்.'),
sections=[
 dict(h=B('1. The one idea: work per day','1. ஒரே யோசனை: ஒரு நாள் வேலை'),
  body=B("""<p>If Ravi paints a wall in <b>5 days</b>, he paints <b>1/5</b> of it each day. If Sita takes 10 days, she does 1/10 a day.</p>
<div class="eg">Together per day = 1/5 + 1/10 = 3/10 → whole wall in 10/3 = <b>3⅓ days</b>.</div>
<p>Turn it around: if someone does 2/7 of a job in one day, the whole job takes 7/2 = <b>3½ days</b> (2022 Q181).</p>""",
  """<p>ரவி ஒரு சுவரை <b>5 நாளில்</b> வண்ணம் தீட்டினால், ஒரு நாளில் <b>1/5</b> பங்கு. சீதா 10 நாள் எடுத்தால் ஒரு நாளில் 1/10.</p>
<div class="eg">சேர்ந்து ஒரு நாளில் = 1/5 + 1/10 = 3/10 → முழுச் சுவர் 10/3 = <b>3⅓ நாள்</b>.</div>
<p>திருப்பிப் பாருங்கள்: ஒருவர் ஒரு நாளில் 2/7 வேலை செய்தால் முழு வேலைக்கு 7/2 = <b>3½ நாள்</b> (2022 வினா 181).</p>""")),
 dict(h=B('2. The LCM trick — no fractions at all','2. மீ.சி.ம தந்திரம் — பின்னமே இல்லை'),
  body=B("""<p>Pretend the job has <b>LCM of the days</b> units (bricks).</p>
<div class="eg">A: 12 days, B: 18 days → total = LCM = 36 bricks. A lays 3/day, B lays 2/day → together 5/day → 36/5 = <b>7.2 days</b>.</div>
<p>2025 Q140: P 20 days, Q 40 days → 40 units; P = 2, Q = 1 per day. They work together for some days, then Q leaves and P finishes. Every “someone leaves” question becomes simple addition of units.</p>
<div class="tip">💡 Two people shortcut: together = (A × B) ÷ (A + B). 12 and 18 → 216 ÷ 30 = 7.2.</div>""",
  """<p>வேலைக்கு <b>நாட்களின் மீ.சி.ம</b> அலகுகள் (செங்கற்கள்) என்று எடுத்துக்கொள்ளுங்கள்.</p>
<div class="eg">A: 12 நாள், B: 18 நாள் → மொத்தம் = மீ.சி.ம = 36 செங்கல். A நாளுக்கு 3, B நாளுக்கு 2 → சேர்ந்து 5 → 36/5 = <b>7.2 நாள்</b>.</div>
<p>2025 வினா 140: P 20 நாள், Q 40 நாள் → 40 அலகு; P = 2, Q = 1 நாளுக்கு. சில நாள் சேர்ந்து வேலை செய்து Q விலகுகிறார்; P முடிக்கிறார். “ஒருவர் விலகும்” எல்லா வினாக்களும் அலகுகளின் எளிய கூட்டலாகும்.</p>
<div class="tip">💡 இருவருக்கான குறுக்குவழி: சேர்ந்து = (A × B) ÷ (A + B). 12, 18 → 216 ÷ 30 = 7.2.</div>""")),
 dict(h=B('3. More workers, fewer days (man-days)','3. அதிகப் பணியாளர், குறைந்த நாள் (ஆள்-நாள்)'),
  body=B("""<p>Total work = workers × days (× hours) stays the same.</p>
<div class="eg">10 farmers plough in 21 days → 210 farmer-days. 14 farmers → 210 ÷ 14 = <b>15 days</b> (2022 Q129).</div>
<p>General rule: <b>M₁ × D₁ × H₁ / W₁ = M₂ × D₂ × H₂ / W₂</b> (M men, D days, H hours, W work).</p>""",
  """<p>மொத்த வேலை = பணியாளர் × நாட்கள் (× மணி) மாறாது.</p>
<div class="eg">10 உழவர்கள் 21 நாளில் உழுகிறார்கள் → 210 உழவர்-நாள். 14 உழவர்கள் → 210 ÷ 14 = <b>15 நாள்</b> (2022 வினா 129).</div>
<p>பொது விதி: <b>M₁ × D₁ × H₁ / W₁ = M₂ × D₂ × H₂ / W₂</b> (M ஆட்கள், D நாள், H மணி, W வேலை).</p>""")),
 dict(h=B('4. Wages follow work','4. கூலி வேலையைப் பின்தொடரும்'),
  body=B("""<p>Pay is shared in the ratio of <b>work done</b>, not days. If A does 3 units/day and B 2 units/day for the same days, pay is 3 : 2.</p>
<div class="eg">A worker earns ₹1,752 for full attendance but gets ₹1,387 after some absences. Daily wage divides both: 1,752 − 1,387 = 365 = 5 × 73 → wage ₹73 → worked 1,387 ÷ 73 = <b>19 days</b>.</div>""",
  """<p>கூலி <b>செய்த வேலையின்</b> விகிதத்தில் பகிரப்படும், நாட்களின் விகிதத்தில் அல்ல. அதே நாட்களுக்கு A நாளுக்கு 3 அலகு, B 2 அலகு என்றால் கூலி 3 : 2.</p>
<div class="eg">முழு வருகைக்கு ₹1,752; சில நாள் வராததால் ₹1,387. நாள் கூலி இரண்டையும் வகுக்கும்: 1,752 − 1,387 = 365 = 5 × 73 → கூலி ₹73 → வேலை செய்தது 1,387 ÷ 73 = <b>19 நாள்</b>.</div>""")),
 dict(h=B('5. Pipes and tanks = work with a minus sign','5. குழாய்களும் தொட்டியும் = கழித்தல் குறியுடன் வேலை'),
  body=B("""<p>A filling pipe does + work, a leak or emptying pipe does − work.</p>
<div class="eg">Pipe A fills in 6 h, pipe B empties in 12 h. Tank units = 12; A = +2/h, B = −1/h → net +1/h → <b>12 hours</b>.</div>""",
  """<p>நிரப்பும் குழாய் + வேலை, கசிவு / காலியாக்கும் குழாய் − வேலை.</p>
<div class="eg">குழாய் A 6 மணியில் நிரப்பும், B 12 மணியில் காலியாக்கும். தொட்டி = 12 அலகு; A = +2, B = −1 → நிகர +1/மணி → <b>12 மணி</b>.</div>"""))],
formulas=[
 dict(f='1 day work = 1 / days', d=B('Work rate','வேலை வீதம்')),
 dict(f='Together = AB / (A + B)', d=B('Two people together (days)','இருவர் சேர்ந்து (நாள்)')),
 dict(f='Total units = LCM(days)', d=B('LCM trick','மீ.சி.ம தந்திரம்')),
 dict(f='M₁D₁H₁/W₁ = M₂D₂H₂/W₂', d=B('Men–days–hours–work rule','ஆள்–நாள்–மணி–வேலை விதி')),
 dict(f='Wages ∝ work done', d=B('Sharing pay','கூலி பகிர்வு')),
 dict(f='Fill − Empty', d=B('Pipes: net rate','குழாய்: நிகர வீதம்')),
 dict(f='Days = 1 ÷ (fraction per day)', d=B('2/7 per day → 3½ days','நாளுக்கு 2/7 → 3½ நாள்'))],
ways=[
 dict(q=B('A can do a job in 12 days and B in 18 days. Together?','A ஒரு வேலையை 12 நாளில், B 18 நாளில் செய்வர். சேர்ந்து?'), ans=B('7.2 days (7⅕)','7.2 நாள் (7⅕)'),
  ways=[dict(name=B('Fractions','பின்னங்கள்'), steps=B('<p>1/12 + 1/18 = 3/36 + 2/36 = 5/36.</p><p>Days = 36/5 = 7.2.</p>','<p>1/12 + 1/18 = 5/36.</p><p>நாள் = 36/5 = 7.2.</p>')),
        dict(name=B('LCM units','மீ.சி.ம அலகு'), steps=B('<p>Work = 36 units. A 3/day, B 2/day → 5/day.</p><p>36 ÷ 5 = 7.2.</p>','<p>வேலை = 36 அலகு. A 3, B 2 → 5/நாள்.</p><p>36 ÷ 5 = 7.2.</p>')),
        dict(name=B('Shortcut + sense check','குறுக்குவழி + சரிபார்ப்பு'), steps=B('<p>AB/(A + B) = 216/30 = 7.2.</p><p>Check: together must be <b>less than 12</b> (the faster one alone) and more than half of 12 = 6.</p>','<p>AB/(A + B) = 216/30 = 7.2.</p><p>சரிபார்: சேர்ந்தால் 12-ஐ விடக் <b>குறைவு</b>, 6-ஐ விட அதிகம்.</p>'))]),
 dict(q=B('P and Q can do a work in 20 and 40 days. They start together; Q leaves 10 days before the work ends. Total days?','P, Q ஒரு வேலையை 20, 40 நாளில் செய்வர். சேர்ந்து தொடங்குகின்றனர்; வேலை முடிய 10 நாள் முன் Q விலகுகிறார். மொத்த நாள்?'), ans=B('16⅔ days','16⅔ நாள்'),
  ways=[dict(name=B('LCM units','மீ.சி.ம அலகு'), steps=B('<p>Work = 40 units; P = 2/day, Q = 1/day.</p><p>Last 10 days P alone = 20 units → first part together: 20 units ÷ 3 = 6⅔ days.</p><p>Total = 16⅔.</p>','<p>வேலை = 40 அலகு; P = 2, Q = 1.</p><p>கடைசி 10 நாள் P மட்டும் = 20 அலகு → மீதி 20 ÷ 3 = 6⅔ நாள்.</p><p>மொத்தம் = 16⅔.</p>')),
        dict(name=B('Equation','சமன்பாடு'), steps=B('<p>Let total = T. P works T days, Q works T − 10.</p><p>T/20 + (T − 10)/40 = 1 → 2T + T − 10 = 40 → T = 50/3 = 16⅔.</p>','<p>மொத்தம் T. P T நாள், Q T − 10 நாள்.</p><p>T/20 + (T − 10)/40 = 1 → T = 16⅔.</p>')),
        dict(name=B('Bounds','எல்லை'), steps=B('<p>P alone takes 20, both together take 13⅓. The answer must lie between them → kill options outside 13⅓–20.</p>','<p>P தனியாக 20, இருவரும் சேர்ந்து 13⅓. விடை இவற்றுக்கு இடையே.</p>'))]),
 dict(q=B('10 farmers plough a land in 21 days. How many days for 14 farmers?','10 உழவர்கள் 21 நாளில் உழுகின்றனர். 14 உழவர்களுக்கு எத்தனை நாள்?'), ans=B('15 days','15 நாள்'),
  ways=[dict(name=B('Man-days','ஆள்-நாள்'), steps=B('<p>10 × 21 = 210 farmer-days.</p><p>210 ÷ 14 = 15.</p>','<p>10 × 21 = 210.</p><p>210 ÷ 14 = 15.</p>')),
        dict(name=B('Inverse ratio','எதிர் விகிதம்'), steps=B('<p>Workers 10 → 14 (×7/5), so days × 5/7.</p><p>21 × 5/7 = 15.</p>','<p>ஆட்கள் 10 → 14, நாட்கள் × 5/7.</p><p>21 × 5/7 = 15.</p>')),
        dict(name=B('Eliminate','நீக்கு'), steps=B('<p>More farmers → fewer than 21 days, and 14 × days must equal 210 → days must divide 210 evenly: 15 ✓ (14 × 16 = 224 ✗).</p>','<p>அதிக ஆட்கள் → 21-ஐ விடக் குறைவு; 14 × நாள் = 210 → 15 ✓.</p>'))])],
examples=[
 dict(q=B('Mukesh does 2/7 of a work in one day. Days to finish?','முகேஷ் ஒரு நாளில் 2/7 வேலை செய்கிறார். முடிக்க எத்தனை நாள்?'), steps=[B('Days = 1 ÷ 2/7 = 7/2','நாள் = 1 ÷ 2/7 = 7/2')], ans=B('3½ days','3½ நாள்')),
 dict(q=B('A: 10 days, B: 15 days. Together?','A: 10 நாள், B: 15 நாள். சேர்ந்து?'), steps=[B('LCM = 30 units; A 3, B 2 per day','மீ.சி.ம = 30; A 3, B 2'),B('30 ÷ 5 = 6','30 ÷ 5 = 6')], ans=B('6 days','6 நாள்')),
 dict(q=B('A and B together take 6 days; A alone 10 days. B alone?','A, B சேர்ந்து 6 நாள்; A தனியாக 10 நாள். B தனியாக?'), steps=[B('Units = LCM(6, 10) = 30; together 5/day, A 3/day','அலகு = 30; சேர்ந்து 5, A 3'),B('B = 2/day → 30 ÷ 2','B = 2/நாள் → 30 ÷ 2')], ans=B('15 days','15 நாள்')),
 dict(q=B('12 men finish a job in 20 days working 8 hours a day. How many days for 16 men working 6 hours a day?','12 பேர் நாளுக்கு 8 மணி வேலை செய்து 20 நாளில் முடிக்கின்றனர். 16 பேர் நாளுக்கு 6 மணி வேலை செய்தால்?'), steps=[B('12 × 20 × 8 = 16 × D × 6','12 × 20 × 8 = 16 × D × 6'),B('1920 = 96 D','1920 = 96 D')], ans=B('20 days','20 நாள்')),
 dict(q=B('Pipe A fills a tank in 6 h, pipe B empties it in 12 h. Both open?','குழாய் A 6 மணியில் நிரப்பும், B 12 மணியில் காலியாக்கும். இரண்டும் திறந்தால்?'), steps=[B('Tank = 12 units; A +2, B −1','தொட்டி = 12; A +2, B −1'),B('Net +1 per hour','நிகர +1/மணி')], ans=B('12 hours','12 மணி')),
 dict(q=B('A worker paid ₹1,387 after absences would have earned ₹1,752 for all days. Days worked?','வராத நாட்களுக்குப் பிறகு ₹1,387; எல்லா நாளும் வந்திருந்தால் ₹1,752. வேலை செய்த நாட்கள்?'), steps=[B('Difference 365 = 5 × 73 → daily wage 73','வித்தியாசம் 365 = 5 × 73 → நாள் கூலி 73'),B('1,387 ÷ 73 = 19','1,387 ÷ 73 = 19')], ans=B('19 days','19 நாள்')),
 dict(q=B('A, B, C finish in 20, 30, 60 days. Together?','A, B, C 20, 30, 60 நாளில் முடிப்பர். சேர்ந்து?'), steps=[B('Units = 60; per day 3 + 2 + 1 = 6','அலகு = 60; நாளுக்கு 3 + 2 + 1 = 6'),B('60 ÷ 6','60 ÷ 6')], ans=B('10 days','10 நாள்'))],
past=['G4-2022-129','G4-2022-181','G4-2022-176','G4-2024-194','G4-2025-140'],
traps=[B('Do not add days! 12 + 18 is not “together”. Add the per-day work.','நாட்களைக் கூட்டாதீர்கள்! 12 + 18 “சேர்ந்து” அல்ல. ஒரு நாள் வேலையைக் கூட்டுங்கள்.'),
 B('Together is always less than the fastest person alone.','சேர்ந்து செய்யும் நாள் வேகமானவர் தனியாகச் செய்வதை விட எப்போதும் குறைவு.'),
 B('“Leaves before completion” vs “leaves after x days” — two different setups.','“முடிவதற்கு முன் விலகுதல்” vs “x நாள் கழித்து விலகுதல்” — இரண்டும் வேறு.'),
 B('Wages are shared by work done, not by days alone.','கூலி செய்த வேலையின்படி பகிரப்படும், நாட்களால் மட்டும் அல்ல.'),
 B('A leak works against filling — subtract it.','கசிவு நிரப்புதலுக்கு எதிர் — கழியுங்கள்.')],
cheat=[B('Per day = 1/days; days = 1/(per day).','நாள் வேலை = 1/நாள்; நாள் = 1/(நாள் வேலை).'),
 B('Total units = LCM of days → everyone gets whole numbers.','மொத்த அலகு = நாட்களின் மீ.சி.ம → அனைவருக்கும் முழு எண்.'),
 B('Two together: AB/(A + B).','இருவர் சேர்ந்து: AB/(A + B).'),
 B('Men × days × hours = constant (for the same work).','ஆள் × நாள் × மணி = மாறிலி (அதே வேலைக்கு).'),
 B('Pipes: filling +, emptying −.','குழாய்: நிரப்புதல் +, காலியாக்குதல் −.'),
 B('Wages ∝ units done.','கூலி ∝ செய்த அலகு.')])

def questions():
    g = Q('work', 505)
    D = lambda x: f'{fmt(x)} days'; Dt = lambda x: f'{fmt(x)} நாள்'
    def add(q, qt, right, wrong, x, xt, e='', et='', lvl=1):
        g.add('A', q, qt, D(right), [D(w) for w in wrong], x, xt, e, et, ot=[Dt(right)] + [Dt(w) for w in wrong], lvl=lvl)
    for a, b in [(12, 18), (10, 15), (20, 30), (6, 12)]:
        t = Fr(a*b, a+b); L = lcm(a, b)
        add(f'A can do a work in {a} days and B in {b} days. Together they finish it in', f'A ஒரு வேலையை {a} நாளில், B {b} நாளில் செய்வர். சேர்ந்து முடிக்க',
            t, [a+b, Fr(a+b, 2), t+2], f'Units {L}: A {L//a}/day, B {L//b}/day → {L} ÷ {L//a + L//b} = {fmt(t)}.', f'அலகு {L}: A {L//a}, B {L//b} → {L} ÷ {L//a + L//b} = {fmt(t)}.',
            f'Together must be less than {min(a,b)} days.', f'சேர்ந்தால் {min(a,b)} நாளை விடக் குறைவு.')
    for a, b, c in [(20, 30, 60), (10, 12, 15)]:
        L = lcm(lcm(a, b), c); r = L//a + L//b + L//c; t = Fr(L, r)
        add(f'A, B and C can finish a work in {a}, {b} and {c} days. Together they take', f'A, B, C ஒரு வேலையை {a}, {b}, {c} நாளில் முடிப்பர். சேர்ந்து',
            t, [Fr(a+b+c, 3), t*2 + 1, a], f'Units {L}; per day {L//a} + {L//b} + {L//c} = {r} → {fmt(t)}.', f'அலகு {L}; நாளுக்கு {r} → {fmt(t)}.', lvl=2)
    for tog, a in [(6, 10), (8, 24), (12, 20)]:
        L = lcm(tog, a); b = Fr(L, L//tog - L//a)
        add(f'A and B together do a work in {tog} days; A alone in {a} days. B alone takes', f'A, B சேர்ந்து {tog} நாள்; A தனியாக {a} நாள். B தனியாக',
            b, [a - tog, a + tog, b + 5], f'Units {L}: together {L//tog}/day, A {L//a}/day → B {L//tog - L//a}/day → {fmt(b)}.', f'அலகு {L}: B நாளுக்கு {L//tog - L//a} → {fmt(b)}.',
            f'B is slower than A (else together would be under {Fr(a,2)}), so B > {a}.', f'B, A-ஐ விட மெதுவானவர் → B > {a}.', lvl=2)
    for n, d in [(2, 7), (3, 8), (5, 12)]:
        add(f'A man does {n}/{d} of a work in one day. In how many days will he complete it?', f'ஒருவர் ஒரு நாளில் {n}/{d} வேலை செய்கிறார். முழு வேலைக்கு எத்தனை நாள்?',
            Fr(d, n), [Fr(d, n) + 1, d, Fr(d, n) + 2], f'1 ÷ {n}/{d} = {d}/{n} = {fmt(Fr(d,n))}.', f'1 ÷ {n}/{d} = {fmt(Fr(d,n))}.')
    for m1, d1, m2 in [(10, 21, 14), (12, 15, 9), (18, 20, 24)]:
        d2 = Fr(m1*d1, m2)
        add(f'{m1} workers finish a job in {d1} days. How many days will {m2} workers take?', f'{m1} பணியாளர்கள் {d1} நாளில் முடிக்கின்றனர். {m2} பேர் எத்தனை நாள் எடுப்பர்?',
            d2, [Fr(m2*d1, m1), d1 + (m1 - m2), d2 + 1], f'{m1} × {d1} = {m1*d1} worker-days ÷ {m2} = {fmt(d2)}.', f'{m1*d1} ஆள்-நாள் ÷ {m2} = {fmt(d2)}.',
            f'{"More" if m2>m1 else "Fewer"} workers → {"fewer" if m2>m1 else "more"} days than {d1}.', f'ஆட்கள் {"அதிகம்" if m2>m1 else "குறைவு"} → நாள் {"குறைவு" if m2>m1 else "அதிகம்"}.')
    add('12 men finish a job in 20 days working 8 hours a day. How many days will 16 men take working 6 hours a day?', '12 பேர் நாளுக்கு 8 மணி வேலை செய்து 20 நாளில் முடிக்கின்றனர். 16 பேர் நாளுக்கு 6 மணி வேலை செய்தால் எத்தனை நாள்?',
        20, [15, Fr(80, 3), 24], '12 × 20 × 8 = 16 × D × 6 → D = 1920/96 = 20.', '12 × 20 × 8 = 16 × D × 6 → D = 20.', lvl=3)
    add('P and Q can do a work in 20 and 40 days. They start together, and Q leaves 10 days before the work is completed. The work is completed in', 'P, Q ஒரு வேலையை 20, 40 நாளில் செய்வர். சேர்ந்து தொடங்கி, வேலை முடிய 10 நாள் முன் Q விலகுகிறார். வேலை முடியும் நாள்',
        Fr(50, 3), [15, 20, Fr(40, 3)], 'T/20 + (T − 10)/40 = 1 → 3T = 50 → 16⅔.', '3T = 50 → T = 16⅔.', 'Answer must be between together-time 13⅓ and P-alone 20.', 'விடை 13⅓-க்கும் 20-க்கும் இடையே.', lvl=3)
    add('A can do a work in 15 days and B in 10 days. They work together for 3 days, then A leaves. B finishes the rest in', 'A ஒரு வேலையை 15 நாளில், B 10 நாளில் செய்வர். 3 நாள் சேர்ந்து வேலை செய்தபின் A விலகுகிறார். மீதியை B முடிக்க',
        5, [6, 4, 7], 'Units 30: A 2, B 3 → 3 days × 5 = 15 → 15 left ÷ 3 = 5.', 'அலகு 30: 3 நாளில் 15 → மீதி 15 ÷ 3 = 5.', lvl=3)
    g.add('A', 'Pipe A fills a tank in 6 hours and pipe B empties it in 12 hours. If both are opened, the tank fills in', 'குழாய் A 6 மணியில் தொட்டியை நிரப்பும், B 12 மணியில் காலியாக்கும். இரண்டும் திறந்தால் நிரம்ப',
          '12 hours', ['4 hours', '18 hours', '9 hours'], 'Units 12: +2 − 1 = +1 per hour → 12 h.', 'அலகு 12: +2 − 1 = +1/மணி → 12 மணி.', '4 h would be if both filled — B empties, so slower than 6 h.', 'B காலியாக்குவதால் 6 மணியை விட அதிகம்.',
          ot=['12 மணி','4 மணி','18 மணி','9 மணி'], lvl=2)
    g.add('A', 'Two pipes fill a tank in 20 and 30 minutes. Both together fill it in', 'இரண்டு குழாய்கள் 20, 30 நிமிடத்தில் தொட்டியை நிரப்பும். சேர்ந்து', '12 minutes', ['25 minutes', '50 minutes', '10 minutes'],
          'Units 60: 3 + 2 = 5/min → 12.', 'அலகு 60: 3 + 2 = 5 → 12.', ot=['12 நிமிடம்','25 நிமிடம்','50 நிமிடம்','10 நிமிடம்'])
    g.add('A', 'A worker who remained absent for some days was paid ₹1,387. Had he worked all the days he would have got ₹1,752. How many days did he work?', 'சில நாள் வராத ஒரு தொழிலாளிக்கு ₹1,387 கிடைத்தது. எல்லா நாளும் வேலை செய்திருந்தால் ₹1,752. அவர் வேலை செய்த நாட்கள்?',
          '19', ['21', '24', '29'], '365 = 5 × 73 → wage ₹73 → 1,387 ÷ 73 = 19.', 'கூலி ₹73 → 1,387 ÷ 73 = 19.', 'Daily wage must divide both 1,387 and 1,752 → 73.', 'நாள் கூலி இரண்டையும் வகுக்கும் → 73.', lvl=3)
    g.add('A', 'A and B can do a job in 12 and 18 days. They earn ₹3,000 together for the job. A\'s share is', 'A, B ஒரு வேலையை 12, 18 நாளில் செய்வர். சேர்ந்து ₹3,000 பெறுகின்றனர். A-இன் பங்கு',
          '₹1,800', ['₹1,200', '₹1,500', '₹2,000'], 'Work ratio 3 : 2 (A is faster) → A = 3/5 × 3,000.', 'வேலை விகிதம் 3 : 2 → A = 1,800.', 'The faster worker earns more — ₹1,200 is the reversed ratio.', 'வேகமானவருக்கு அதிகம் — ₹1,200 தலைகீழ் விகிதம்.', lvl=2)
    return g.rows
