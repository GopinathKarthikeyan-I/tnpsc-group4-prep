from qgen import B, Q, inr, fmt, Fr

TOPIC = dict(
id='sici', icon='💰', toy='sici',
title=B('Simple & Compound Interest','தனிவட்டி & கூட்டுவட்டி'),
tag=B('4–6 questions every year','ஒவ்வோர் ஆண்டும் 4–6 வினாக்கள்'),
why=B('SI/CI came 5 times in 2022, 4 times in 2024 and twice in 2025. The good news: almost every question is one of six patterns. Learn the patterns, not 50 formulas.',
      'தனிவட்டி/கூட்டுவட்டி 2022-இல் 5 முறை, 2024-இல் 4 முறை, 2025-இல் 2 முறை வந்தது. நல்ல செய்தி: ஏறக்குறைய எல்லா வினாக்களும் ஆறு வகைகளுக்குள் அடங்கும். 50 சூத்திரம் வேண்டாம்; வகைகளைக் கற்போம்.'),
sections=[
 dict(h=B('1. What is interest? A story','1. வட்டி என்றால் என்ன? ஒரு கதை'),
  body=B("""<p>Kumar lends ₹1,000 to his friend for 1 year. The friend returns ₹1,100. The extra ₹100 is the <b>interest</b> — the “rent” for using the money.</p>
<ul><li><b>Principal (P)</b> = the money lent (₹1,000) · <b>Rate (R)</b> = rent per ₹100 per year (10%) · <b>Time (N)</b> = years · <b>Amount (A)</b> = P + interest (₹1,100).</li></ul>""",
  """<p>குமார் தன் நண்பருக்கு ₹1,000 ஓர் ஆண்டுக்குக் கடன் தருகிறார். நண்பர் ₹1,100 திருப்பித் தருகிறார். கூடுதலான ₹100 தான் <b>வட்டி</b> — பணத்தைப் பயன்படுத்தியதற்கான “வாடகை”.</p>
<ul><li><b>அசல் (P)</b> = கொடுத்த பணம் (₹1,000) · <b>வட்டி வீதம் (R)</b> = ஆண்டுக்கு ₹100-க்கு வாடகை (10%) · <b>காலம் (N)</b> = ஆண்டுகள் · <b>தொகை (A)</b> = அசல் + வட்டி (₹1,100).</li></ul>""")),
 dict(h=B('2. Simple interest — the same rent every year','2. தனிவட்டி — ஒவ்வோர் ஆண்டும் அதே வாடகை'),
  body=B("""<p>In SI the interest is calculated only on the original principal, so every year earns the <b>same</b> interest.</p>
<div class="eg">₹5,000 at 8% for 3 years: one year = 8% of 5,000 = ₹400 → 3 years = <b>₹1,200</b>. Formula: SI = PNR/100 = 5000 × 3 × 8 / 100 = 1,200.</div>
<div class="tip">💡 Months? Divide by 12. 9 months = ¾ year. Days? Divide by 365.</div>
<p>Any one of P, N, R can be found from the other values: <b>P = 100·SI/(NR)</b>, <b>R = 100·SI/(PN)</b>, <b>N = 100·SI/(PR)</b>.</p>""",
  """<p>தனிவட்டியில் வட்டி முதல் அசலுக்கு மட்டுமே கணக்கிடப்படும்; எனவே ஒவ்வோர் ஆண்டும் <b>அதே</b> வட்டி.</p>
<div class="eg">₹5,000, 8%, 3 ஆண்டுகள்: ஓர் ஆண்டு = 5,000-இன் 8% = ₹400 → 3 ஆண்டு = <b>₹1,200</b>. சூத்திரம்: SI = PNR/100 = 5000 × 3 × 8 / 100 = 1,200.</div>
<div class="tip">💡 மாதங்களா? 12-ஆல் வகுங்கள். 9 மாதம் = ¾ ஆண்டு. நாட்களா? 365-ஆல் வகுங்கள்.</div>
<p>P, N, R-இல் ஏதாவது ஒன்றை மற்றவற்றிலிருந்து கண்டுபிடிக்கலாம்: <b>P = 100·SI/(NR)</b>, <b>R = 100·SI/(PN)</b>, <b>N = 100·SI/(PR)</b>.</p>""")),
 dict(h=B('3. Compound interest — interest on interest','3. கூட்டுவட்டி — வட்டிக்கு வட்டி'),
  body=B("""<p>In CI, each year's interest is added to the principal, and next year's interest is calculated on the bigger amount.</p>
<div class="eg">₹10,000 at 10% for 2 years:<br>Year 1: 10% of 10,000 = 1,000 → 11,000<br>Year 2: 10% of 11,000 = 1,100 → 12,100<br>CI = <b>₹2,100</b> (SI would be ₹2,000).</div>
<p>Formula: <b>A = P(1 + R/100)ᴺ</b>, CI = A − P. For 10% → multiply by 1.1 each year; 5% → 1.05; 20% → 1.2.</p>
<div class="tip">💡 Two-year shortcut: CI rate for 2 years = 2R + R²/100. At 10% → 20 + 1 = 21%. At 5% → 10.25%. At 15% → 32.25%.</div>""",
  """<p>கூட்டுவட்டியில் ஒவ்வோர் ஆண்டு வட்டியும் அசலுடன் சேர்க்கப்பட்டு, அடுத்த ஆண்டு வட்டி பெரிய தொகைக்குக் கணக்கிடப்படும்.</p>
<div class="eg">₹10,000, 10%, 2 ஆண்டுகள்:<br>ஆண்டு 1: 10,000-இன் 10% = 1,000 → 11,000<br>ஆண்டு 2: 11,000-இன் 10% = 1,100 → 12,100<br>கூட்டுவட்டி = <b>₹2,100</b> (தனிவட்டி ₹2,000 மட்டுமே).</div>
<p>சூத்திரம்: <b>A = P(1 + R/100)ᴺ</b>, CI = A − P. 10% → ஒவ்வோர் ஆண்டும் 1.1-ஆல் பெருக்கு; 5% → 1.05; 20% → 1.2.</p>
<div class="tip">💡 இரண்டு ஆண்டுக் குறுக்குவழி: 2 ஆண்டுக் கூட்டுவட்டி வீதம் = 2R + R²/100. 10% → 20 + 1 = 21%. 5% → 10.25%. 15% → 32.25%.</div>""")),
 dict(h=B('4. The CI − SI difference (TNPSC favourite)','4. கூட்டுவட்டி − தனிவட்டி வேறுபாடு (TNPSC-க்குப் பிடித்தது)'),
  body=B("""<p>Year 1: no difference. The difference is only the “interest on interest”.</p>
<div class="eg"><b>2 years:</b> D = P(R/100)² · <b>3 years:</b> D = P(R/100)²(3 + R/100)</div>
<p>2024 Q195: ₹10,000 at 15% for 3 years → 10,000 × 0.0225 × 3.15 = <b>₹708.75</b>. 2022 Q121 gave the difference ₹1,134 and asked P → 1,134 ÷ (0.0225 × 3.15) = ₹16,000.</p>""",
  """<p>முதல் ஆண்டில் வேறுபாடு இல்லை. வேறுபாடு என்பது “வட்டிக்கு வட்டி” மட்டுமே.</p>
<div class="eg"><b>2 ஆண்டு:</b> D = P(R/100)² · <b>3 ஆண்டு:</b> D = P(R/100)²(3 + R/100)</div>
<p>2024 வினா 195: ₹10,000, 15%, 3 ஆண்டு → 10,000 × 0.0225 × 3.15 = <b>₹708.75</b>. 2022 வினா 121 வேறுபாடு ₹1,134 எனக் கொடுத்து அசலைக் கேட்டது → 1,134 ÷ (0.0225 × 3.15) = ₹16,000.</p>""")),
 dict(h=B('5. Growth, depreciation and half-yearly','5. வளர்ச்சி, தேய்மானம், அரையாண்டு'),
  body=B("""<ul><li><b>Population growth</b> = CI: P(1 + R/100)ᴺ. 90,000 at 7% for 2 years = 1,03,041.</li>
<li><b>Depreciation</b> (a machine losing value) = P(1 − R/100)ᴺ.</li>
<li><b>Half-yearly</b>: halve the rate, double the periods. 10% yearly for 1 year, compounded half-yearly = 5% for 2 periods.</li></ul>""",
  """<ul><li><b>மக்கள்தொகை வளர்ச்சி</b> = கூட்டுவட்டி: P(1 + R/100)ᴺ. 90,000, 7%, 2 ஆண்டு = 1,03,041.</li>
<li><b>தேய்மானம்</b> (இயந்திரத்தின் மதிப்பு குறைவது) = P(1 − R/100)ᴺ.</li>
<li><b>அரையாண்டுக் கூட்டு</b>: வீதத்தைப் பாதியாக்கி, காலங்களை இரட்டிப்பாக்கு. 10% ஆண்டுக்கு, 1 ஆண்டு, அரையாண்டுக் கூட்டு = 5%, 2 காலங்கள்.</li></ul>"""))],
formulas=[
 dict(f='SI = P × N × R / 100', d=B('Simple interest','தனிவட்டி')),
 dict(f='A = P + SI', d=B('Amount','தொகை')),
 dict(f='A = P(1 + R/100)ᴺ', d=B('Compound amount (yearly)','கூட்டுத் தொகை (ஆண்டுதோறும்)')),
 dict(f='CI = A − P', d=B('Compound interest','கூட்டுவட்டி')),
 dict(f='2-yr CI rate = 2R + R²/100', d=B('Effective % for two years','இரண்டு ஆண்டுக்கான மொத்த %')),
 dict(f='D₂ = P(R/100)²', d=B('CI − SI for 2 years','2 ஆண்டு CI − SI')),
 dict(f='D₃ = P(R/100)²(3 + R/100)', d=B('CI − SI for 3 years','3 ஆண்டு CI − SI')),
 dict(f='R = 100(k − 1)/N', d=B('SI: sum becomes k times in N years','தனிவட்டி: N ஆண்டில் k மடங்கு')),
 dict(f='P(1 − R/100)ᴺ', d=B('Depreciation','தேய்மானம்'))],
ways=[
 dict(q=B('Find the CI on ₹12,000 at 5% for 2 years.','₹12,000-க்கு 5% வீதம் 2 ஆண்டுக் கூட்டுவட்டி காண்க.'), ans=B('₹1,230 (amount ₹13,230)','₹1,230 (தொகை ₹13,230)'),
  ways=[dict(name=B('Formula','சூத்திரம்'), steps=B('<p>A = 12000 × 1.05² = 12000 × 1.1025 = 13,230.</p><p>CI = 13,230 − 12,000 = 1,230.</p>','<p>A = 12000 × 1.05² = 12000 × 1.1025 = 13,230.</p><p>CI = 13,230 − 12,000 = 1,230.</p>')),
        dict(name=B('Year by year','ஆண்டு வாரியாக'), steps=B('<p>Y1: 5% of 12,000 = 600.</p><p>Y2: 600 + 5% of 600 = 630.</p><p>Total 1,230.</p>','<p>ஆ1: 12,000-இன் 5% = 600.</p><p>ஆ2: 600 + 600-இன் 5% = 630.</p><p>மொத்தம் 1,230.</p>')),
        dict(name=B('2R + R²/100','2R + R²/100'), steps=B('<p>2-yr rate = 10 + 0.25 = 10.25%.</p><p>10.25% of 12,000 = 1,230.</p>','<p>2 ஆண்டு வீதம் = 10 + 0.25 = 10.25%.</p><p>12,000-இன் 10.25% = 1,230.</p>'))]),
 dict(q=B('CI − SI on a sum at 15% for 3 years is ₹1,134. Find the sum.','15% வீதம் 3 ஆண்டுக்கு CI − SI = ₹1,134. அசல் என்ன?'), ans=B('₹16,000','₹16,000'),
  ways=[dict(name=B('Formula','சூத்திரம்'), steps=B('<p>D = P × 0.15² × 3.15 = 0.070875 P.</p><p>P = 1,134 ÷ 0.070875 = 16,000.</p>','<p>D = P × 0.15² × 3.15 = 0.070875 P.</p><p>P = 1,134 ÷ 0.070875 = 16,000.</p>')),
        dict(name=B('Take P = 100 / 8000','P = 100 / 8000 என எடு'), steps=B('<p>For P = 8,000 (since 15% = 3/20, use 20³ = 8000): SI = 3,600; CI = 8000 × (23/20)³ − 8000 = 12,167 − 8,000 = 4,167. D = 567.</p><p>1,134 = 2 × 567 → P = 16,000.</p>','<p>P = 8,000 என்க (15% = 3/20, 20³ = 8000): SI = 3,600; CI = 12,167 − 8,000 = 4,167. D = 567.</p><p>1,134 = 2 × 567 → P = 16,000.</p>')),
        dict(name=B('Back from options','விடையிலிருந்து பின்னோக்கி'), steps=B('<p>Try ₹20,000 → D = 1,417.5 (too big). Answer is smaller.</p><p>Try ₹16,000 → 1,134 ✓.</p>','<p>₹20,000 → D = 1,417.5 (அதிகம்). விடை சிறியது.</p><p>₹16,000 → 1,134 ✓.</p>'))]),
 dict(q=B('A sum becomes 60% more in 6 years at SI. Find the CI on ₹12,000 for 3 years at the same rate.','தனிவட்டியில் ஒரு தொகை 6 ஆண்டில் 60% கூடுகிறது. அதே வீதத்தில் ₹12,000-க்கு 3 ஆண்டுக் கூட்டுவட்டி?'), ans=B('₹3,972','₹3,972'),
  ways=[dict(name=B('Find R, then formula','R கண்டு, சூத்திரம்'), steps=B('<p>60% in 6 years → 10% a year.</p><p>12,000 × 1.1³ = 15,972 → CI = 3,972.</p>','<p>6 ஆண்டில் 60% → ஆண்டுக்கு 10%.</p><p>12,000 × 1.1³ = 15,972 → CI = 3,972.</p>')),
        dict(name=B('Year by year','ஆண்டு வாரியாக'), steps=B('<p>1,200 → 1,320 → 1,452.</p><p>Sum = 3,972.</p>','<p>1,200 → 1,320 → 1,452.</p><p>கூட்டல் = 3,972.</p>')),
        dict(name=B('Eliminate','நீக்கு'), steps=B('<p>SI for 3 years = 3,600. CI must be a <b>bit more</b> than 3,600 → only 3,972 among 2,160 / 3,120 / 3,972 / 6,240.</p>','<p>3 ஆண்டுத் தனிவட்டி = 3,600. கூட்டுவட்டி அதை விடச் <b>சற்று அதிகம்</b> → 2,160 / 3,120 / 3,972 / 6,240-இல் 3,972 மட்டுமே.</p>'))])],
examples=[
 dict(q=B('SI on ₹5,000 at 8% for 3 years.','₹5,000-க்கு 8%, 3 ஆண்டுத் தனிவட்டி.'), steps=[B('One year = 8% of 5,000 = 400','ஓர் ஆண்டு = 5,000-இன் 8% = 400'),B('3 years = 3 × 400','3 ஆண்டு = 3 × 400')], ans=B('₹1,200','₹1,200')),
 dict(q=B('SI on ₹68,000 at 16⅔% for 9 months.','₹68,000-க்கு 16⅔%, 9 மாதத் தனிவட்டி.'), steps=[B('16⅔% = ⅙; 9 months = ¾ year','16⅔% = ⅙; 9 மாதம் = ¾ ஆண்டு'),B('68,000 × ⅙ × ¾ = 68,000 ÷ 8','68,000 × ⅙ × ¾ = 68,000 ÷ 8')], ans=B('₹8,500','₹8,500')),
 dict(q=B('At what SI rate does a sum double in 8 years?','எந்தத் தனிவட்டி வீதத்தில் ஒரு தொகை 8 ஆண்டில் இரட்டிப்பாகும்?'), steps=[B('Double → interest = P (100% of P)','இரட்டிப்பு → வட்டி = P (P-இன் 100%)'),B('100% in 8 years → 100 ÷ 8','8 ஆண்டில் 100% → 100 ÷ 8')], ans=B('12.5%','12.5%')),
 dict(q=B('Borrow ₹10,000 at 4% SI, lend it at 6% SI for 2 years. Gain per year?','₹10,000-ஐ 4% தனிவட்டியில் கடன் பெற்று 6%-இல் 2 ஆண்டுக்குக் கொடுத்தால் ஆண்டு இலாபம்?'), steps=[B('Gain rate = 6 − 4 = 2% a year','இலாப வீதம் = 6 − 4 = ஆண்டுக்கு 2%'),B('2% of 10,000','10,000-இன் 2%')], ans=B('₹200','₹200')),
 dict(q=B('CI on ₹10,000 at 10% for 2 years compounded half-yearly.','₹10,000-க்கு 10%, 2 ஆண்டு, அரையாண்டுக் கூட்டுவட்டி.'), steps=[B('Rate 5% per half-year, 4 periods','அரையாண்டுக்கு 5%, 4 காலங்கள்'),B('10,000 × 1.05⁴ = 12,155.06','10,000 × 1.05⁴ = 12,155.06'),B('CI = 2,155.06','CI = 2,155.06')], ans=B('₹2,155.06','₹2,155.06')),
 dict(q=B('CI − SI on ₹10,000 at 15% for 3 years.','₹10,000-க்கு 15%, 3 ஆண்டு CI − SI.'), steps=[B('D = P(R/100)²(3 + R/100)','D = P(R/100)²(3 + R/100)'),B('= 10,000 × 0.0225 × 3.15','= 10,000 × 0.0225 × 3.15')], ans=B('₹708.75','₹708.75')),
 dict(q=B('Loan ₹2,000 at 6% SI. ₹1,000 repaid after 1 year. Amount to clear at the end of year 2?','₹2,000 கடன், 6% தனிவட்டி. 1 ஆண்டு கழித்து ₹1,000 திருப்பிச் செலுத்தினார். 2ஆம் ஆண்டு முடிவில் செலுத்த வேண்டியது?'), steps=[B('After year 1: 2,000 + 120 = 2,120','1 ஆண்டு கழித்து: 2,000 + 120 = 2,120'),B('Pays 1,000 → 1,120 left','1,000 செலுத்தியபின் 1,120 மீதம்'),B('Year 2 interest: 6% of 1,120 = 67.20','2ஆம் ஆண்டு வட்டி: 1,120-இன் 6% = 67.20')], ans=B('₹1,187.20','₹1,187.20'))],
past=['G4-2022-121','G4-2022-132','G4-2022-133','G4-2022-182','G4-2022-183','G4-2024-126','G4-2024-195','G4-2024-196','G4-2024-197','G4-2025-141','G4-2025-142'],
traps=[B('“Amount” ≠ “interest”. Options often contain both — 2022 Q182 had ₹4,500 (interest) and ₹24,500 (amount).','“தொகை” ≠ “வட்டி”. விடைகளில் இரண்டும் இருக்கும் — 2022 வினா 182-இல் ₹4,500 (வட்டி), ₹24,500 (தொகை).'),
 B('Months must be converted to years before using N.','N-இல் பயன்படுத்தும் முன் மாதங்களை ஆண்டுகளாக மாற்றுங்கள்.'),
 B('CI is always ≥ SI. Any option below the SI value is wrong.','கூட்டுவட்டி எப்போதும் ≥ தனிவட்டி. தனிவட்டிக்குக் குறைவான விடை தவறு.'),
 B('Half-yearly: change BOTH the rate (÷2) and the periods (×2).','அரையாண்டு: வீதம் (÷2), காலம் (×2) இரண்டையும் மாற்றுங்கள்.'),
 B('Depreciation uses (1 − R/100), not (1 + R/100).','தேய்மானத்துக்கு (1 − R/100), (1 + R/100) அல்ல.')],
cheat=[B('SI = PNR/100 · A = P + SI','SI = PNR/100 · A = P + SI'),
 B('CI: A = P(1 + R/100)ᴺ; 2-yr rate = 2R + R²/100','CI: A = P(1 + R/100)ᴺ; 2 ஆண்டு வீதம் = 2R + R²/100'),
 B('CI − SI: 2 yrs P(R/100)² · 3 yrs P(R/100)²(3 + R/100)','CI − SI: 2 ஆண்டு P(R/100)² · 3 ஆண்டு P(R/100)²(3 + R/100)'),
 B('SI doubles in N yrs → R = 100/N; k times → R = 100(k−1)/N','N ஆண்டில் இரட்டிப்பு → R = 100/N; k மடங்கு → R = 100(k−1)/N'),
 B('CI: doubles in N yrs → 4× in 2N, 8× in 3N','கூட்டுவட்டி: N ஆண்டில் 2 மடங்கு → 2N-இல் 4, 3N-இல் 8 மடங்கு'),
 B('1.1² = 1.21, 1.1³ = 1.331, 1.05² = 1.1025, 1.2² = 1.44, 1.15² = 1.3225','1.1² = 1.21, 1.1³ = 1.331, 1.05² = 1.1025, 1.2² = 1.44, 1.15² = 1.3225'),
 B('16⅔% = ⅙ · 12½% = ⅛ · 8⅓% = 1/12 · 9 months = ¾ yr','16⅔% = ⅙ · 12½% = ⅛ · 8⅓% = 1/12 · 9 மாதம் = ¾ ஆண்டு')])

def questions():
    g = Q('sici', 202)
    R = lambda x: f'₹{fmt(x)}'
    for P, r, n in [(5000, 8, 3), (12000, 5, 4), (7500, 12, 2)]:
        si = Fr(P*r*n, 100)
        g.add('A', f'Simple interest on ₹{inr(P)} at {r}% per annum for {n} years is', f'₹{inr(P)}-க்கு ஆண்டுக்கு {r}% வீதம் {n} ஆண்டுத் தனிவட்டி',
              R(si), [R(si/n), R(P+si), R(si*2)], f'PNR/100 = {inr(P)} × {n} × {r}/100 = {fmt(si)}.', f'PNR/100 = {inr(P)} × {n} × {r}/100 = {fmt(si)}.',
              'Interest for one year is the smallest option trap; the amount (P + SI) is another.', 'ஓர் ஆண்டு வட்டி, தொகை (P + SI) — இவை இரண்டும் பொறிகள்.')
    for P, r, n in [(20000, Fr(9, 2), 5), (6400, 6, 3)]:
        a = P + P*r*n/100
        g.add('A', f'₹{inr(P)} is borrowed at {fmt(r)}% simple interest. Amount to clear the loan after {n} years?', f'₹{inr(P)} {fmt(r)}% தனிவட்டியில் கடன். {n} ஆண்டு கழித்துக் கடனை அடைக்கச் செலுத்த வேண்டிய தொகை?',
              R(a), [R(a-P), R(P + P*r*(n-1)/100), R(a+P*r/100)], f'SI = {inr(P)} × {fmt(r)} × {n}/100 = {fmt(a-P)}; amount = {fmt(a)}.', f'வட்டி = {fmt(a-P)}; தொகை = {fmt(a)}.',
              'The amount must be more than the principal — drop the bare interest.', 'தொகை அசலை விட அதிகம் — வெறும் வட்டியை நீக்குங்கள்.')
    for P, si, n in [(4000, 960, 3), (15000, 4500, 5)]:
        r = Fr(100*si, P*n)
        g.add('A', f'₹{inr(P)} earns ₹{inr(si)} simple interest in {n} years. The rate is', f'₹{inr(P)} {n} ஆண்டில் ₹{inr(si)} தனிவட்டி தருகிறது. வட்டி வீதம்',
              f'{fmt(r)}%', [f'{fmt(r+2)}%', f'{fmt(r*n)}%', f'{fmt(r/2)}%'], f'R = 100 × {si} / ({P} × {n}) = {fmt(r)}%.', f'R = 100 × {si} / ({P} × {n}) = {fmt(r)}%.')
    P, si, r = 8000, 2400, 6; n = Fr(100*si, P*r)
    g.add('A', f'In how many years will ₹{inr(P)} earn ₹{inr(si)} simple interest at {r}%?', f'₹{inr(P)} {r}% வீதத்தில் ₹{inr(si)} தனிவட்டி தர எத்தனை ஆண்டுகள்?',
          f'{fmt(n)} years', [f'{fmt(n+1)} years', f'{fmt(n-2)} years', f'{fmt(n*2)} years'], f'N = 100 × {si}/({P} × {r}) = {fmt(n)}.', f'N = 100 × {si}/({P} × {r}) = {fmt(n)}.',
          ot=[f'{fmt(n)} ஆண்டுகள்', f'{fmt(n+1)} ஆண்டுகள்', f'{fmt(n-2)} ஆண்டுகள்', f'{fmt(n*2)} ஆண்டுகள்'])
    g.add('A', 'Simple interest on ₹68,000 at 16⅔% per annum for 9 months is', '₹68,000-க்கு ஆண்டுக்கு 16⅔% வீதம் 9 மாதத் தனிவட்டி',
          '₹8,500', ['₹11,333', '₹10,200', '₹7,650'], '16⅔% = ⅙, 9 months = ¾ → 68,000 × ⅙ × ¾ = 8,500.', '16⅔% = ⅙, 9 மாதம் = ¾ → 68,000 × ⅙ × ¾ = 8,500.',
          'Convert 9 months to ¾ year; an option using 9 as years or 1 full year is a trap.', '9 மாதத்தை ¾ ஆண்டாக மாற்றுங்கள்.', lvl=2)
    for P, r in [(12000, 5), (8000, 10)]:
        a = P * (1 + Fr(r, 100))**2
        g.add('A', f'Amount on ₹{inr(P)} at {r}% compound interest for 2 years is', f'₹{inr(P)}-க்கு {r}% கூட்டுவட்டியில் 2 ஆண்டுத் தொகை',
              R(a), [R(P + P*r*2/100), R(a-P), R(a + P*r/100)], f'{inr(P)} × {fmt(1+Fr(r,100))}² = {fmt(a)}.', f'{inr(P)} × {fmt(1+Fr(r,100))}² = {fmt(a)}.',
              f'SI amount would be {inr(P + P*r*2//100)}; CI amount is a little more.', f'தனிவட்டித் தொகை {inr(P + P*r*2//100)}; கூட்டுவட்டித் தொகை சற்று அதிகம்.', lvl=2)
    for P, r in [(10000, 10), (15000, 20)]:
        ci = P * ((1 + Fr(r, 100))**2 - 1)
        g.add('A', f'Compound interest on ₹{inr(P)} at {r}% for 2 years is', f'₹{inr(P)}-க்கு {r}% வீதம் 2 ஆண்டுக் கூட்டுவட்டி',
              R(ci), [R(P*r*2/100), R(P+ci), R(ci + P*r/100)], f'2-yr rate = 2R + R²/100 = {fmt(2*r + Fr(r*r,100))}% → {fmt(ci)}.', f'2 ஆண்டு வீதம் = {fmt(2*r + Fr(r*r,100))}% → {fmt(ci)}.', lvl=2)
    for P, r in [(5000, 4), (25000, 6)]:
        d = P * Fr(r, 100)**2
        g.add('A', f'Difference between CI and SI on ₹{inr(P)} at {r}% for 2 years is', f'₹{inr(P)}-க்கு {r}% வீதம் 2 ஆண்டு CI − SI வேறுபாடு',
              R(d), [R(d*2), R(d*3), R(P*r/100)], f'D = P(R/100)² = {inr(P)} × ({r}/100)² = {fmt(d)}.', f'D = P(R/100)² = {inr(P)} × ({r}/100)² = {fmt(d)}.', lvl=2)
    g.add('A', 'CI − SI on ₹10,000 at 15% for 3 years is', '₹10,000-க்கு 15% வீதம் 3 ஆண்டு CI − SI',
          '₹708.75', ['₹225', '₹675', '₹4,500'], 'D = 10,000 × 0.0225 × 3.15 = 708.75.', 'D = 10,000 × 0.0225 × 3.15 = 708.75.', lvl=3)
    g.add('A', 'CI − SI on a sum at 15% for 3 years is ₹1,134. The sum is', '15% வீதம் 3 ஆண்டு CI − SI ₹1,134. அசல்',
          '₹16,000', ['₹15,000', '₹14,000', '₹20,000'], 'P = 1,134 ÷ (0.0225 × 3.15) = 16,000.', 'P = 1,134 ÷ (0.0225 × 3.15) = 16,000.',
          '₹20,000 gives 1,417.5 — too big, so the answer is below it; test 16,000.', '₹20,000 → 1,417.5 (அதிகம்); 16,000-ஐச் சோதியுங்கள்.', lvl=3)
    for k, n in [(2, 8), (3, 10)]:
        r = Fr(100*(k-1), n)
        g.add('A', f'At what rate of simple interest does a sum become {k} times itself in {n} years?', f'எந்தத் தனிவட்டி வீதத்தில் ஒரு தொகை {n} ஆண்டில் {k} மடங்காகும்?',
              f'{fmt(r)}%', [f'{fmt(Fr(100*k,n))}%', f'{fmt(r/2)}%', f'{fmt(r+5)}%'], f'Interest = {k-1}P → R = 100 × {k-1}/{n} = {fmt(r)}%.', f'வட்டி = {k-1}P → R = 100 × {k-1}/{n} = {fmt(r)}%.',
              f'The interest is {k-1} times P, not {k} times — the option using {k} is the trap.', f'வட்டி P-இன் {k-1} மடங்கு, {k} அல்ல.', lvl=2)
    g.add('A', 'CI on ₹10,000 at 10% per annum for 1 year, compounded half-yearly, is', '₹10,000-க்கு ஆண்டுக்கு 10%, 1 ஆண்டு, அரையாண்டுக் கூட்டுவட்டி',
          '₹1,025', ['₹1,000', '₹1,050', '₹2,100'], '5% per half-year, 2 periods → 10,000 × 1.05² − 10,000 = 1,025.', 'அரையாண்டுக்கு 5%, 2 காலம் → 10,000 × 1.05² − 10,000 = 1,025.',
          'Half-yearly gives slightly more than yearly (1,000).', 'அரையாண்டுக் கூட்டு ஆண்டுக் கூட்டை (1,000) விடச் சற்று அதிகம்.', lvl=2)
    g.add('A', 'Kumar borrows ₹10,000 at 4% SI and lends it at 6% SI for 2 years. His gain per year is', 'குமார் ₹10,000-ஐ 4% தனிவட்டியில் கடன் பெற்று 6%-இல் 2 ஆண்டுக்குக் கடன் கொடுக்கிறார். ஆண்டு இலாபம்',
          '₹200', ['₹400', '₹600', '₹1,000'], 'Gain rate = 2% → 2% of 10,000 = 200 per year (400 for 2 years).', 'இலாப வீதம் 2% → ஆண்டுக்கு 200 (2 ஆண்டுக்கு 400).',
          '“Per year” — ₹400 is the 2-year gain.', '“ஆண்டுக்கு” — ₹400 என்பது 2 ஆண்டு இலாபம்.')
    g.add('A', 'A sum grows 60% in 6 years at SI. CI on ₹12,000 for 3 years at the same rate is', 'தனிவட்டியில் ஒரு தொகை 6 ஆண்டில் 60% கூடுகிறது. அதே வீதத்தில் ₹12,000-க்கு 3 ஆண்டுக் கூட்டுவட்டி',
          '₹3,972', ['₹3,600', '₹3,120', '₹6,240'], 'R = 10% → 12,000 × 1.331 − 12,000 = 3,972.', 'R = 10% → 12,000 × 1.331 − 12,000 = 3,972.',
          'SI would be 3,600; CI is a bit more.', 'தனிவட்டி 3,600; கூட்டுவட்டி சற்று அதிகம்.', lvl=3)
    g.add('A', 'A sum doubles in 5 years at compound interest. In how many years will it become 8 times?', 'கூட்டுவட்டியில் ஒரு தொகை 5 ஆண்டில் இரட்டிப்பாகிறது. 8 மடங்காக எத்தனை ஆண்டுகள்?',
          '15 years', ['20 years', '40 years', '10 years'], '8 = 2³ → 3 × 5 = 15 years.', '8 = 2³ → 3 × 5 = 15 ஆண்டுகள்.',
          'In CI the multiples multiply: 2 → 4 → 8 every 5 years. 40 is the SI-style trap.', 'கூட்டுவட்டியில் 5 ஆண்டுக்கு ஒருமுறை 2 → 4 → 8.', ot=['15 ஆண்டுகள்','20 ஆண்டுகள்','40 ஆண்டுகள்','10 ஆண்டுகள்'], lvl=3)
    g.add('A', 'The population of a village is 90,000 and grows 7% every year. Population after 2 years?', 'ஒரு கிராமத்தின் மக்கள்தொகை 90,000; ஆண்டுக்கு 7% வளர்ச்சி. 2 ஆண்டு கழித்து?',
          '1,03,041', ['1,02,600', '1,03,000', '96,300'], '90,000 × 1.07² = 90,000 × 1.1449 = 1,03,041.', '90,000 × 1.07² = 1,03,041.',
          'Compound growth gives an “untidy” number; 1,02,600 is the simple-growth trap.', 'கூட்டு வளர்ச்சி ஒழுங்கற்ற எண்ணைத் தரும்; 1,02,600 தனிவட்டிப் பொறி.', lvl=2)
    g.add('A', 'A machine worth ₹50,000 depreciates 10% every year. Its value after 2 years?', '₹50,000 மதிப்புள்ள இயந்திரம் ஆண்டுக்கு 10% தேய்மானம் அடைகிறது. 2 ஆண்டு கழித்து மதிப்பு?',
          '₹40,500', ['₹40,000', '₹60,500', '₹45,000'], '50,000 × 0.9² = 40,500.', '50,000 × 0.9² = 40,500.',
          'Depreciation on a falling value loses less than 2 × 5,000 → value is above 40,000.', 'குறையும் மதிப்பின் மேல் தேய்மானம் → 40,000-ஐ விட அதிகம்.', lvl=2)
    g.add('A', 'The difference between SI from two sources on ₹1,500 for 3 years is ₹13.50. The difference between their rates is', 'இரண்டு இடங்களிலிருந்து ₹1,500-க்கு 3 ஆண்டுத் தனிவட்டிகளின் வேறுபாடு ₹13.50. வட்டி வீதங்களின் வேறுபாடு',
          '0.3%', ['0.1%', '0.2%', '0.4%'], '1,500 × 3 × d/100 = 13.5 → d = 0.3.', '1,500 × 3 × d/100 = 13.5 → d = 0.3.', lvl=3)
    g.add('A', 'A loan of ₹2,000 is taken at 6% SI. ₹1,000 is repaid after one year. Amount needed to clear it at the end of the second year?', '₹2,000 கடன், 6% தனிவட்டி. ஓர் ஆண்டு கழித்து ₹1,000 செலுத்தப்பட்டது. 2ஆம் ஆண்டு முடிவில் அடைக்கத் தேவையான தொகை?',
          '₹1,187.20', ['₹1,240', '₹1,120', '₹1,180'], '2,120 − 1,000 = 1,120 → + 6% = 1,187.20.', '2,120 − 1,000 = 1,120 → + 6% = 1,187.20.', lvl=3)
    return g.rows
