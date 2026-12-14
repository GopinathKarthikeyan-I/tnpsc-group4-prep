from qgen import B, Q, inr, fmt, Fr
from math import gcd

def lcm(a, b): return a*b//gcd(a, b)

TOPIC = dict(
id='hcf', icon='🧩', toy='hcf',
title=B('HCF & LCM (with polynomials)','மீ.பொ.வ & மீ.சி.ம (பல்லுறுப்புக் கோவைகளுடன்)'),
tag=B('The most-asked aptitude topic','அதிகம் கேட்கப்படும் திறனறிவுத் தலைப்பு'),
why=B('HCF/LCM came 4 times in 2022, 5 times in 2024 and 4 times in 2025 — the single biggest aptitude topic. 2025 even asked the HCF of two cubic polynomials. Prime factors + one golden rule (HCF × LCM = product) solve nearly all of them.',
      'மீ.பொ.வ/மீ.சி.ம 2022-இல் 4, 2024-இல் 5, 2025-இல் 4 முறை — மிகப்பெரிய திறனறிவுத் தலைப்பு. 2025-இல் இரண்டு முப்படிக் கோவைகளின் மீ.பொ.வ கூடக் கேட்கப்பட்டது. பகாக் காரணிகளும் ஒரு பொன் விதியும் (மீ.பொ.வ × மீ.சி.ம = பெருக்கல்) ஏறக்குறைய எல்லாவற்றையும் தீர்க்கும்.'),
sections=[
 dict(h=B('1. HCF — the biggest common “cutter”','1. மீ.பொ.வ — மிகப்பெரிய பொது “வெட்டி”'),
  body=B("""<p>You have ribbons of 120 cm and 180 cm and want to cut both into <b>equal pieces with nothing left</b>, as long as possible. The longest piece length is the <b>Highest Common Factor</b> = 60 cm.</p>
<p><b>How to find it</b>: break each number into primes and take what is common.</p>
<div class="eg">120 = 2 × 2 × 2 × 3 × 5<br>180 = 2 × 2 × 3 × 3 × 5<br>Common: 2 × 2 × 3 × 5 = <b>60</b></div>
<div class="tip">💡 Words that mean HCF: <b>greatest, largest, maximum size, equal pieces, tins of equal capacity</b>.</div>""",
  """<p>120 செ.மீ, 180 செ.மீ நாடாக்களை <b>மீதமின்றி சம துண்டுகளாக</b>, முடிந்தவரை நீளமாக வெட்ட வேண்டும். மிக நீளமான துண்டு = <b>மீப்பெரு பொது வகுத்தி</b> = 60 செ.மீ.</p>
<p><b>கண்டுபிடிக்கும் வழி</b>: ஒவ்வொரு எண்ணையும் பகா எண்களாகப் பிரித்து பொதுவானவற்றை எடு.</p>
<div class="eg">120 = 2 × 2 × 2 × 3 × 5<br>180 = 2 × 2 × 3 × 3 × 5<br>பொது: 2 × 2 × 3 × 5 = <b>60</b></div>
<div class="tip">💡 மீ.பொ.வ-வைக் குறிக்கும் சொற்கள்: <b>மிகப்பெரிய, அதிகபட்ச அளவு, சம துண்டுகள், சம கொள்ளளவு உள்ள தகரங்கள்</b>.</div>""")),
 dict(h=B('2. LCM — the first time they meet again','2. மீ.சி.ம — மீண்டும் சந்திக்கும் முதல் நேரம்'),
  body=B("""<p>Three bells ring every 6, 8 and 12 minutes. They ring together now — when next? The <b>Least Common Multiple</b> of 6, 8, 12 = 24 minutes.</p>
<div class="eg">6 = 2 × 3 · 8 = 2³ · 12 = 2² × 3 → take the <b>highest power</b> of each prime: 2³ × 3 = <b>24</b>.</div>
<div class="tip">💡 Words that mean LCM: <b>least, smallest number divisible by, ring together again, meet again</b>.</div>""",
  """<p>மூன்று மணிகள் 6, 8, 12 நிமிடங்களுக்கு ஒருமுறை ஒலிக்கின்றன. இப்போது சேர்ந்து ஒலித்தால் மீண்டும் எப்போது? 6, 8, 12-இன் <b>மீச்சிறு பொது மடங்கு</b> = 24 நிமிடம்.</p>
<div class="eg">6 = 2 × 3 · 8 = 2³ · 12 = 2² × 3 → ஒவ்வொரு பகா எண்ணின் <b>அதிகபட்ச அடுக்கை</b> எடு: 2³ × 3 = <b>24</b>.</div>
<div class="tip">💡 மீ.சி.ம-வைக் குறிக்கும் சொற்கள்: <b>மிகச்சிறிய, வகுபடும் மிகச்சிறிய எண், மீண்டும் சேர்ந்து ஒலிக்கும், மீண்டும் சந்திக்கும்</b>.</div>""")),
 dict(h=B('3. The golden rule and its friends','3. பொன் விதியும் அதன் நண்பர்களும்'),
  body=B("""<p><b>HCF × LCM = product of the two numbers</b> (only for two numbers).</p>
<div class="eg">HCF 11, LCM 693, one number 77 → other = 11 × 693 ÷ 77 = <b>99</b>.</div>
<ul><li>If the numbers are in ratio a : b (a, b coprime) and HCF = h → numbers are ah and bh, LCM = abh. Ratio 3 : 4, HCF 4 → 12 and 16, LCM 48.</li>
<li>HCF always divides LCM. HCF ≤ smaller number; LCM ≥ bigger number.</li>
<li>Two coprime numbers (like 7 and 13): HCF = 1, LCM = product → HCF : LCM = 1 : 91.</li>
<li>Fractions: HCF = HCF(numerators)/LCM(denominators); LCM = LCM(numerators)/HCF(denominators).</li></ul>""",
  """<p><b>மீ.பொ.வ × மீ.சி.ம = இரண்டு எண்களின் பெருக்கல்</b> (இரண்டு எண்களுக்கு மட்டும்).</p>
<div class="eg">மீ.பொ.வ 11, மீ.சி.ம 693, ஓர் எண் 77 → மற்றது = 11 × 693 ÷ 77 = <b>99</b>.</div>
<ul><li>எண்கள் a : b விகிதத்தில் (a, b சார்பகா) மீ.பொ.வ = h → எண்கள் ah, bh; மீ.சி.ம = abh. 3 : 4, மீ.பொ.வ 4 → 12, 16; மீ.சி.ம 48.</li>
<li>மீ.பொ.வ எப்போதும் மீ.சி.ம-வை வகுக்கும். மீ.பொ.வ ≤ சிறிய எண்; மீ.சி.ம ≥ பெரிய எண்.</li>
<li>சார்பகா எண்கள் (7, 13): மீ.பொ.வ = 1, மீ.சி.ம = பெருக்கல் → 1 : 91.</li>
<li>பின்னங்கள்: மீ.பொ.வ = தொகுதிகளின் மீ.பொ.வ / பகுதிகளின் மீ.சி.ம; மீ.சி.ம = தொகுதிகளின் மீ.சி.ம / பகுதிகளின் மீ.பொ.வ.</li></ul>""")),
 dict(h=B('4. Remainder questions','4. மீதி வினாக்கள்'),
  body=B("""<ul><li><b>Same remainder r</b> when divided by a, b, c → number = k × LCM + r.</li>
<li><b>Greatest number</b> that divides x and y leaving remainders p and q → HCF(x − p, y − q).</li>
<li><b>Greatest 5-digit number</b> leaving remainder 2 when divided by 3, 5, 8, 12 → LCM = 120 → biggest multiple ≤ 99,999 is 99,960 → + 2 = <b>99,962</b>.</li>
<li>2025: x divisible by 13, leaves 6 when divided by 16, 24, 32 → x = 96k + 6 → try k: 102, 198, 294, <b>390 = 13 × 30</b> ✓.</li></ul>""",
  """<ul><li>a, b, c-ஆல் வகுக்க <b>அதே மீதி r</b> → எண் = k × மீ.சி.ம + r.</li>
<li>x, y-ஐ வகுத்து p, q மீதி தரும் <b>மிகப்பெரிய எண்</b> → மீ.பொ.வ(x − p, y − q).</li>
<li>3, 5, 8, 12-ஆல் வகுக்க மீதி 2 தரும் <b>மிகப்பெரிய 5 இலக்க எண்</b> → மீ.சி.ம 120 → 99,999-க்குள் மிகப்பெரிய மடங்கு 99,960 → + 2 = <b>99,962</b>.</li>
<li>2025: x 13-ஆல் வகுபடும், 16, 24, 32-ஆல் வகுக்க மீதி 6 → x = 96k + 6 → 102, 198, 294, <b>390 = 13 × 30</b> ✓.</li></ul>""")),
 dict(h=B('5. HCF and LCM of polynomials','5. பல்லுறுப்புக் கோவைகளின் மீ.பொ.வ, மீ.சி.ம'),
  body=B("""<p>Same idea — <b>factorise</b>, then common factors (HCF) or all factors with highest powers (LCM).</p>
<div class="eg">x² − 9 = (x − 3)(x + 3) · x² − 5x + 6 = (x − 2)(x − 3)<br>HCF = <b>(x − 3)</b> · LCM = (x − 3)(x + 3)(x − 2)</div>
<div class="eg">12x²y³ and 18x³y → HCF = 6x²y (smallest powers), LCM = 36x³y³ (biggest powers).</div>
<p><b>Shortcut for options</b> (2025 Q193): HCF of x³ + x² − x + 2 and 2x³ − 5x² + 5x − 3. Test each option's root in both: for x² − x + 1, divide … or try x = 2: first gives 12, second gives 3 — the common factor must divide both values for every x. The answer was <b>x² − x + 1</b>.</p>
<div class="tip">💡 Factor theorem: (x − a) is a factor if putting x = a gives 0. Try a = 1, −1, 2, −2 first.</div>""",
  """<p>அதே யோசனை — <b>காரணிப்படுத்து</b>, பிறகு பொதுக் காரணிகள் (மீ.பொ.வ) அல்லது அனைத்துக் காரணிகளும் அதிகபட்ச அடுக்குடன் (மீ.சி.ம).</p>
<div class="eg">x² − 9 = (x − 3)(x + 3) · x² − 5x + 6 = (x − 2)(x − 3)<br>மீ.பொ.வ = <b>(x − 3)</b> · மீ.சி.ம = (x − 3)(x + 3)(x − 2)</div>
<div class="eg">12x²y³, 18x³y → மீ.பொ.வ = 6x²y (சிறிய அடுக்கு), மீ.சி.ம = 36x³y³ (பெரிய அடுக்கு).</div>
<p><b>விடைகளுக்கான குறுக்குவழி</b> (2025 வினா 193): x³ + x² − x + 2, 2x³ − 5x² + 5x − 3-இன் மீ.பொ.வ. விடை <b>x² − x + 1</b>: இரண்டையும் அதனால் வகுத்தால் மீதி 0 (x + 2, 2x − 3).</p>
<div class="tip">💡 காரணித் தேற்றம்: x = a வைத்தால் 0 வந்தால் (x − a) ஒரு காரணி. முதலில் a = 1, −1, 2, −2 முயலுங்கள்.</div>"""))],
formulas=[
 dict(f='HCF × LCM = a × b', d=B('Golden rule (two numbers)','பொன் விதி (இரண்டு எண்கள்)')),
 dict(f='a : b, HCF h → ah, bh; LCM = abh', d=B('Numbers from ratio and HCF','விகிதமும் மீ.பொ.வ-வும் தெரிந்தால் எண்கள்')),
 dict(f='N = k·LCM + r', d=B('Same remainder r for every divisor','எல்லா வகுத்திக்கும் அதே மீதி r')),
 dict(f='HCF(x − p, y − q)', d=B('Greatest divisor leaving remainders p, q','p, q மீதி தரும் மிகப்பெரிய வகுத்தி')),
 dict(f='HCF(a/b, c/d) = HCF(a,c)/LCM(b,d)', d=B('HCF of fractions','பின்னங்களின் மீ.பொ.வ')),
 dict(f='LCM(a/b, c/d) = LCM(a,c)/HCF(b,d)', d=B('LCM of fractions','பின்னங்களின் மீ.சி.ம')),
 dict(f='HCF(xᵐ, xⁿ) = x^min · LCM = x^max', d=B('Monomials','ஓருறுப்புக் கோவைகள்'))],
ways=[
 dict(q=B('Find the HCF of 108 and 234.','108, 234-இன் மீ.பொ.வ காண்க.'), ans=B('18','18'),
  ways=[dict(name=B('Prime factors','பகாக் காரணிகள்'), steps=B('<p>108 = 2² × 3³; 234 = 2 × 3² × 13.</p><p>Common = 2 × 3² = 18.</p>','<p>108 = 2² × 3³; 234 = 2 × 3² × 13.</p><p>பொது = 2 × 3² = 18.</p>')),
        dict(name=B('Division (Euclid)','வகுத்தல் (யூக்ளிட்)'), steps=B('<p>234 = 2 × 108 + 18; 108 = 6 × 18 + 0.</p><p>Last divisor = 18.</p>','<p>234 = 2 × 108 + 18; 108 = 6 × 18 + 0.</p><p>கடைசி வகுத்தி = 18.</p>')),
        dict(name=B('Subtract','கழித்தல்'), steps=B('<p>HCF also divides the difference: 234 − 108 = 126, 126 − 108 = 18, and 18 divides 108 → 18.</p>','<p>மீ.பொ.வ வித்தியாசத்தையும் வகுக்கும்: 234 − 108 = 126, 126 − 108 = 18; 18, 108-ஐ வகுக்கும் → 18.</p>'))]),
 dict(q=B('HCF of two numbers is 11 and LCM is 693. One number is 77. Find the other.','மீ.பொ.வ 11, மீ.சி.ம 693. ஓர் எண் 77. மற்ற எண்?'), ans=B('99','99'),
  ways=[dict(name=B('Golden rule','பொன் விதி'), steps=B('<p>Other = 11 × 693 ÷ 77 = 7,623 ÷ 77 = 99.</p>','<p>மற்றது = 11 × 693 ÷ 77 = 99.</p>')),
        dict(name=B('Factor view','காரணிப் பார்வை'), steps=B('<p>77 = 11 × 7; 693 = 11 × 63 = 11 × 7 × 9.</p><p>Other must be 11 × 9 = 99.</p>','<p>77 = 11 × 7; 693 = 11 × 7 × 9.</p><p>மற்றது = 11 × 9 = 99.</p>')),
        dict(name=B('Eliminate','நீக்கு'), steps=B('<p>The other number must be a multiple of 11 and must divide 693 → only 99 (693 ÷ 99 = 7).</p>','<p>மற்ற எண் 11-இன் மடங்காகவும் 693-ஐ வகுப்பதாகவும் இருக்க வேண்டும் → 99 மட்டும்.</p>'))]),
 dict(q=B('Find the HCF of x² − 9 and x² − 5x + 6.','x² − 9, x² − 5x + 6-இன் மீ.பொ.வ காண்க.'), ans=B('x − 3','x − 3'),
  ways=[dict(name=B('Factorise','காரணிப்படுத்து'), steps=B('<p>(x − 3)(x + 3) and (x − 2)(x − 3).</p><p>Common = x − 3.</p>','<p>(x − 3)(x + 3), (x − 2)(x − 3).</p><p>பொது = x − 3.</p>')),
        dict(name=B('Factor theorem','காரணித் தேற்றம்'), steps=B('<p>Put x = 3: both give 0 → (x − 3) is common. x = −3 makes only the first zero; x = 2 only the second.</p>','<p>x = 3 வைத்தால் இரண்டும் 0 → (x − 3) பொது.</p>')),
        dict(name=B('Test options','விடைகளைச் சோதி'), steps=B('<p>For option (x + 3), put x = −3 in the second: 9 + 15 + 6 = 30 ≠ 0 → not a factor. Only (x − 3) survives.</p>','<p>(x + 3)-க்கு x = −3 இரண்டாவதில் வைத்தால் 30 ≠ 0 → காரணி அல்ல. (x − 3) மட்டும் நிலைக்கும்.</p>'))])],
examples=[
 dict(q=B('120 L and 180 L of oil must be filled in tins of equal size. Greatest tin size?','120 லி, 180 லி எண்ணெயைச் சம அளவுத் தகரங்களில் நிரப்ப வேண்டும். மிகப்பெரிய தகர அளவு?'), steps=[B('“Greatest equal” → HCF','“மிகப்பெரிய சம” → மீ.பொ.வ'),B('HCF(120, 180) = 60','மீ.பொ.வ(120, 180) = 60')], ans=B('60 litres','60 லிட்டர்')),
 dict(q=B('Bells ring every 6, 8 and 12 minutes. After how long do they ring together again?','மணிகள் 6, 8, 12 நிமிடத்துக்கு ஒருமுறை ஒலிக்கின்றன. மீண்டும் சேர்ந்து ஒலிக்க எவ்வளவு நேரம்?'), steps=[B('“Together again” → LCM','“மீண்டும் சேர்ந்து” → மீ.சி.ம'),B('LCM(6, 8, 12) = 24','மீ.சி.ம(6, 8, 12) = 24')], ans=B('24 minutes','24 நிமிடம்')),
 dict(q=B('Ratio of two numbers 3 : 4, HCF 4. LCM?','இரண்டு எண்களின் விகிதம் 3 : 4, மீ.பொ.வ 4. மீ.சி.ம?'), steps=[B('Numbers = 12 and 16','எண்கள் = 12, 16'),B('LCM = 3 × 4 × 4','மீ.சி.ம = 3 × 4 × 4')], ans=B('48','48')),
 dict(q=B('LCM is 6 times the HCF; HCF = 12; one number is 36. Other number?','மீ.சி.ம = 6 × மீ.பொ.வ; மீ.பொ.வ = 12; ஓர் எண் 36. மற்றது?'), steps=[B('LCM = 72','மீ.சி.ம = 72'),B('Other = 12 × 72 ÷ 36','மற்றது = 12 × 72 ÷ 36')], ans=B('24','24')),
 dict(q=B('Greatest 5-digit number that leaves remainder 2 when divided by 3, 5, 8 and 12.','3, 5, 8, 12-ஆல் வகுக்க மீதி 2 தரும் மிகப்பெரிய 5 இலக்க எண்.'), steps=[B('LCM = 120','மீ.சி.ம = 120'),B('99,999 ÷ 120 → 833 × 120 = 99,960','99,999 ÷ 120 → 833 × 120 = 99,960'),B('Add 2','2 கூட்டு')], ans=B('99,962','99,962')),
 dict(q=B('If HCF(p, q) = x and q = xy, LCM(p, q) = ?','மீ.பொ.வ(p, q) = x, q = xy எனில் மீ.சி.ம(p, q) = ?'), steps=[B('LCM = pq ÷ HCF','மீ.சி.ம = pq ÷ மீ.பொ.வ'),B('= p·xy ÷ x = py','= p·xy ÷ x = py')], ans=B('py','py')),
 dict(q=B('HCF of 12x²y³ and 18x³y.','12x²y³, 18x³y-இன் மீ.பொ.வ.'), steps=[B('HCF(12, 18) = 6','மீ.பொ.வ(12, 18) = 6'),B('Smallest powers: x², y','சிறிய அடுக்குகள்: x², y')], ans=B('6x²y','6x²y'))],
past=['G4-2025-144','G4-2025-145','G4-2025-192','G4-2025-193','G4-2024-145','G4-2024-176','G4-2024-188','G4-2024-189','G4-2024-198','G4-2024-140','G4-2022-122','G4-2022-126','G4-2022-177'],
traps=[B('HCF × LCM = product works for TWO numbers only.','மீ.பொ.வ × மீ.சி.ம = பெருக்கல் இரண்டு எண்களுக்கு மட்டுமே.'),
 B('HCF can never be bigger than the smaller number; LCM never smaller than the bigger one.','மீ.பொ.வ சிறிய எண்ணை விடப் பெரிதாக இருக்காது; மீ.சி.ம பெரிய எண்ணை விடச் சிறிதாக இருக்காது.'),
 B('“Greatest” in remainder questions: subtract the remainders first, then HCF.','மீதி வினாக்களில் “மிகப்பெரிய”: முதலில் மீதிகளைக் கழித்துப் பிறகு மீ.பொ.வ.'),
 B('For polynomials, the HCF is usually given in simplest (monic) form — check the sign.','பல்லுறுப்புக் கோவைகளுக்கு மீ.பொ.வ எளிய வடிவில் — குறியைச் சரிபாருங்கள்.'),
 B('LCM of fractions is NOT LCM of the denominators.','பின்னங்களின் மீ.சி.ம என்பது பகுதிகளின் மீ.சி.ம அல்ல.')],
cheat=[B('HCF = common primes, lowest power · LCM = all primes, highest power.','மீ.பொ.வ = பொதுப் பகா எண்கள், சிறிய அடுக்கு · மீ.சி.ம = அனைத்தும், பெரிய அடுக்கு.'),
 B('HCF × LCM = a × b.','மீ.பொ.வ × மீ.சி.ம = a × b.'),
 B('Ratio a : b, HCF h → LCM = abh.','விகிதம் a : b, மீ.பொ.வ h → மீ.சி.ம = abh.'),
 B('Same remainder r → k·LCM + r. Different remainders → HCF(x − p, y − q).','அதே மீதி r → k·மீ.சி.ம + r. வெவ்வேறு மீதி → மீ.பொ.வ(x − p, y − q).'),
 B('Coprime numbers: HCF 1, LCM = product.','சார்பகா எண்கள்: மீ.பொ.வ 1, மீ.சி.ம = பெருக்கல்.'),
 B('Euclid: keep dividing; last non-zero remainder is the HCF.','யூக்ளிட்: தொடர்ந்து வகு; கடைசி பூஜ்ஜியமற்ற மீதி = மீ.பொ.வ.'),
 B('Polynomials: factorise, or test option roots with x = a.','கோவைகள்: காரணிப்படுத்து அல்லது x = a வைத்து விடைகளைச் சோதி.')])

def questions():
    g = Q('hcf', 404)
    for a, b in [(108, 234), (120, 180), (84, 126), (391, 667)]:
        h = gcd(a, b)
        g.add('A', f'HCF of {a} and {b} is', f'{a}, {b}-இன் மீ.பொ.வ', str(h), [str(h*2), str(h//2) if h%2==0 else str(h+6), str(lcm(a,b))],
              f'Euclid: {b} = {b//a} × {a} + {b%a} … → {h}.', f'யூக்ளிட் முறை → {h}.', f'HCF must divide both {a} and {b} — test each option.', f'மீ.பொ.வ {a}, {b} இரண்டையும் வகுக்க வேண்டும் — ஒவ்வொரு விடையையும் சோதி.')
    for nums in [(6, 8, 12), (12, 15, 20), (18, 24, 36)]:
        L = 1
        for n in nums: L = lcm(L, n)
        g.add('A', f'LCM of {", ".join(map(str,nums))} is', f'{", ".join(map(str,nums))}-இன் மீ.சி.ம', str(L), [str(L*2), str(nums[0]*nums[1]*nums[2]), str(L//2) if L//2 >= max(nums) else str(L+max(nums))],
              f'Highest powers of each prime → {L}.', f'ஒவ்வொரு பகா எண்ணின் அதிகபட்ச அடுக்கு → {L}.', 'The LCM must be divisible by every number — the product is a common multiple but rarely the least.', 'மீ.சி.ம எல்லா எண்களாலும் வகுபட வேண்டும்.')
    for h, L, a in [(11, 693, 77), (12, 72, 36), (16, 160, 32)]:
        b = h*L//a
        g.add('A', f'The HCF of two numbers is {h} and their LCM is {L}. If one number is {a}, the other is', f'இரண்டு எண்களின் மீ.பொ.வ {h}, மீ.சி.ம {L}. ஓர் எண் {a} எனில் மற்றது',
              str(b), [str(b+h), str(L//h), str(a*2) if a*2!=b else str(b*2)], f'{h} × {L} ÷ {a} = {b}.', f'{h} × {L} ÷ {a} = {b}.',
              f'The other number must be a multiple of {h} and divide {L}.', f'மற்ற எண் {h}-இன் மடங்காகவும் {L}-ஐ வகுப்பதாகவும் இருக்க வேண்டும்.', lvl=2)
    for (p, q), h in [((3, 4), 4), ((2, 5), 7), ((5, 6), 3)]:
        g.add('A', f'Two numbers are in the ratio {p} : {q} and their HCF is {h}. Their LCM is', f'இரண்டு எண்கள் {p} : {q} விகிதத்தில், மீ.பொ.வ {h}. மீ.சி.ம',
              str(p*q*h), [str(p*q), str((p+q)*h), str(p*q*h*h)], f'Numbers {p*h}, {q*h} → LCM = {p}×{q}×{h} = {p*q*h}.', f'எண்கள் {p*h}, {q*h} → மீ.சி.ம = {p*q*h}.', lvl=2)
    for a, b in [(7, 13), (8, 15)]:
        g.add('A', f'The ratio of HCF to LCM of {a} and {b} is', f'{a}, {b}-இன் மீ.பொ.வ : மீ.சி.ம', f'1 : {a*b}', [f'{a} : {b}', f'1 : {a+b}', f'{a*b} : 1'],
              f'{a} and {b} are coprime → HCF 1, LCM {a*b}.', f'{a}, {b} சார்பகா → மீ.பொ.வ 1, மீ.சி.ம {a*b}.')
    g.add('A', 'The greatest 5-digit number which leaves remainder 2 when divided by 3, 5, 8 and 12 is', '3, 5, 8, 12-ஆல் வகுக்கும்போது மீதி 2 தரும் மிகப்பெரிய 5 இலக்க எண்',
          '99,962', ['99,972', '99,958', '99,960'], 'LCM 120 → 99,960 + 2.', 'மீ.சி.ம 120 → 99,960 + 2.', 'Number − 2 must end in 0 (divisible by 5) → only 99,962 or 99,972; 99,970 fails 3.', 'எண் − 2, 0-இல் முடிய வேண்டும் → 99,962 / 99,972; 99,970 3-ஆல் வகுபடாது.', lvl=3)
    g.add('A', 'The least number which is divisible by 13 and leaves remainder 6 when divided by 16, 24 and 32 is', '13-ஆல் வகுபடும், 16, 24, 32-ஆல் வகுக்க மீதி 6 தரும் மிகச்சிறிய எண்',
          '390', ['96', '102', '294'], 'x = 96k + 6 → 102, 198, 294, 390 = 13 × 30.', 'x = 96k + 6 → 390 = 13 × 30.', 'Only test multiples of 13: 390 = 13 × 30 ✓.', '13-இன் மடங்குகளை மட்டும் சோதி: 390 ✓.', lvl=3)
    g.add('A', 'The greatest number that divides 43 and 91 leaving remainders 7 in each case is', '43, 91-ஐ வகுக்கும்போது ஒவ்வொன்றிலும் மீதி 7 தரும் மிகப்பெரிய எண்',
          '12', ['7', '6', '24'], 'HCF(43 − 7, 91 − 7) = HCF(36, 84) = 12.', 'மீ.பொ.வ(36, 84) = 12.', 'The divisor must be bigger than the remainder 7 → 7 and 6 die.', 'வகுத்தி மீதியை (7) விடப் பெரியது → 7, 6 நீங்கும்.', lvl=2)
    g.add('A', 'LCM of two numbers is 6 times their HCF. If the HCF is 12 and one number is 36, the other is', 'இரண்டு எண்களின் மீ.சி.ம மீ.பொ.வ-வின் 6 மடங்கு. மீ.பொ.வ 12, ஓர் எண் 36 எனில் மற்றது',
          '24', ['72', '12', '48'], 'LCM = 72 → other = 12 × 72 ÷ 36 = 24.', 'மீ.சி.ம = 72 → மற்றது = 24.', lvl=2)
    g.add('A', 'If HCF of p and q is x and q = xy, the LCM of p and q is', 'p, q-இன் மீ.பொ.வ x, q = xy எனில் மீ.சி.ம', 'py', ['pq', 'xy', 'qy'], 'LCM = pq/HCF = p·xy/x = py.', 'மீ.சி.ம = pq/மீ.பொ.வ = py.', lvl=2)
    g.add('A', 'HCF of 12x²y³ and 18x³y is', '12x²y³, 18x³y-இன் மீ.பொ.வ', '6x²y', ['36x³y³', '6x³y³', '3x²y'], 'HCF(12, 18) = 6; lowest powers x², y.', 'மீ.பொ.வ(12, 18) = 6; சிறிய அடுக்குகள் x², y.', 'Highest powers would give the LCM — that is the trap.', 'பெரிய அடுக்குகள் மீ.சி.ம — அதுவே பொறி.', lvl=2)
    g.add('A', 'LCM of 12x²y³ and 18x³y is', '12x²y³, 18x³y-இன் மீ.சி.ம', '36x³y³', ['6x²y', '216x⁵y⁴', '36x²y'], 'LCM(12, 18) = 36; highest powers x³, y³.', 'மீ.சி.ம(12, 18) = 36; பெரிய அடுக்குகள் x³, y³.', lvl=2)
    g.add('A', 'HCF of x² − 9 and x² − 5x + 6 is', 'x² − 9, x² − 5x + 6-இன் மீ.பொ.வ', 'x − 3', ['x + 3', 'x − 2', '(x − 3)(x + 3)'], '(x − 3)(x + 3) and (x − 2)(x − 3) → x − 3.', '(x − 3)(x + 3), (x − 2)(x − 3) → x − 3.', 'Put x = 3: both become 0.', 'x = 3 வைத்தால் இரண்டும் 0.', lvl=2)
    g.add('A', 'LCM of x² − 1 and x² + 2x + 1 is', 'x² − 1, x² + 2x + 1-இன் மீ.சி.ம', '(x + 1)²(x − 1)', ['(x + 1)(x − 1)', 'x + 1', '(x + 1)²(x − 1)²'], '(x + 1)(x − 1) and (x + 1)² → (x + 1)²(x − 1).', '(x + 1)(x − 1), (x + 1)² → (x + 1)²(x − 1).', lvl=3)
    g.add('A', 'HCF of x³ + x² − x + 2 and 2x³ − 5x² + 5x − 3 is', 'x³ + x² − x + 2, 2x³ − 5x² + 5x − 3-இன் மீ.பொ.வ', 'x² − x + 1', ['x² + x + 1', 'x + 2', '2x − 3'],
          '(x + 2)(x² − x + 1) and (2x − 3)(x² − x + 1).', '(x + 2)(x² − x + 1), (2x − 3)(x² − x + 1).', 'x + 2 and 2x − 3 each divide only one polynomial (x = −2 makes only the first 0).', 'x + 2, 2x − 3 ஒவ்வொன்றும் ஒரு கோவையை மட்டுமே வகுக்கும்.', lvl=3)
    g.add('A', 'If HCF(108, 234) = 23x − 51, then x is', 'மீ.பொ.வ(108, 234) = 23x − 51 எனில் x', '3', ['2', '18', '4'], 'HCF = 18 → 23x = 69 → x = 3.', 'மீ.பொ.வ = 18 → 23x = 69 → x = 3.', lvl=2)
    g.add('A', 'The product of three numbers is 1875 and their HCF is 5. Their LCM is', 'மூன்று எண்களின் பெருக்கல் 1875, மீ.பொ.வ 5. மீ.சி.ம', '75', ['125', '375', '25'], 'e.g. 5, 15, 25 → LCM 75.', 'எ.கா. 5, 15, 25 → மீ.சி.ம 75.', lvl=3)
    return g.rows
