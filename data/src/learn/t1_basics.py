from qgen import B, Q, inr, fmt, Fr

TOPIC = dict(
id='basics', icon='🧮', toy='basics',
title=B('Number basics: %, fractions, averages','எண் அடிப்படைகள்: சதவீதம், பின்னம், சராசரி'),
tag=B('The foundation for every other topic','மற்ற எல்லாத் தலைப்புகளுக்கும் அடித்தளம்'),
why=B('Percent, fractions and averages hide inside SI/CI, ratio, work and profit questions. 2025 alone had “25% of 80 absent”, “pass % of boys and girls” and “correct the mean”. Master this page and the rest becomes easy.',
      'சதவீதம், பின்னம், சராசரி ஆகியவை வட்டி, விகிதம், வேலை, இலாபக் கணக்குகளுக்குள் ஒளிந்திருக்கின்றன. 2025-இல் மட்டும் “80-இல் 25% பேர் வரவில்லை”, “மாணவர், மாணவிகளின் தேர்ச்சி %”, “தவறான சராசரியைத் திருத்து” ஆகியவை வந்தன. இந்தப் பக்கத்தை முடித்தால் மற்றவை எளிதாகும்.'),
sections=[
 dict(h=B('1. Percent = “out of 100”','1. சதவீதம் = “100-க்கு”'),
  body=B("""<p>Think of a cricket score card: if a batter hits 60 runs off 100 balls, the strike rate is 60%. <b>Percent just means “for every 100”.</b></p>
<div class="eg">25% of 80 = 25/100 × 80 = <b>20</b>. Faster: 25% = ¼ → 80 ÷ 4 = 20.</div>
<p>To find <b>what percent</b> A is of B: (A ÷ B) × 100. Example: 45 good eggs out of 60 → 45/60 × 100 = 75% good, so 25% rotten.</p>
<div class="tip">💡 The 10% trick: 10% of any number = move the decimal one place left. 10% of 3,450 = 345 → 5% = 172.5 → 15% = 517.5.</div>""",
  """<p>கிரிக்கெட் மதிப்பெண் அட்டையை நினையுங்கள்: 100 பந்தில் 60 ஓட்டம் எடுத்தால் 60%. <b>சதவீதம் என்றால் “ஒவ்வொரு 100-க்கும்” என்பதே.</b></p>
<div class="eg">80-இல் 25% = 25/100 × 80 = <b>20</b>. வேகமாக: 25% = ¼ → 80 ÷ 4 = 20.</div>
<p>A என்பது B-இல் <b>எத்தனை சதவீதம்</b>: (A ÷ B) × 100. எ.கா. 60 முட்டைகளில் 45 நல்லவை → 45/60 × 100 = 75% நல்லவை, 25% அழுகியவை.</p>
<div class="tip">💡 10% தந்திரம்: எந்த எண்ணின் 10% = தசமப் புள்ளியை ஓர் இடம் இடப்பக்கம் நகர்த்து. 3,450-இன் 10% = 345 → 5% = 172.5 → 15% = 517.5.</div>""")),
 dict(h=B('2. Fractions you must know by heart','2. மனப்பாடமாகத் தெரிய வேண்டிய பின்னங்கள்'),
  body=B("""<p>These pairs turn long multiplication into one division. Play the 60-second race in the 🎮 tab until you score 25+.</p>
<table class="t mini"><tr><td>½ = 50%</td><td>⅓ = 33⅓%</td><td>¼ = 25%</td><td>⅕ = 20%</td></tr><tr><td>⅙ = 16⅔%</td><td>⅛ = 12½%</td><td>1/9 = 11⅑%</td><td>1/12 = 8⅓%</td></tr><tr><td>⅜ = 37½%</td><td>⅝ = 62½%</td><td>1/16 = 6¼%</td><td>1/20 = 5%</td></tr></table>
<div class="eg">2025 Q142: SI at <b>16⅔%</b> → that is ⅙. ₹68,000 × ⅙ × ¾ year = ₹8,500. No long multiplication!</div>""",
  """<p>இந்த இணைகள் நீண்ட பெருக்கலை ஒரே வகுத்தலாக மாற்றும். 🎮 பகுதியில் 60 விநாடி பந்தயத்தை 25+ வரும் வரை விளையாடுங்கள்.</p>
<table class="t mini"><tr><td>½ = 50%</td><td>⅓ = 33⅓%</td><td>¼ = 25%</td><td>⅕ = 20%</td></tr><tr><td>⅙ = 16⅔%</td><td>⅛ = 12½%</td><td>1/9 = 11⅑%</td><td>1/12 = 8⅓%</td></tr><tr><td>⅜ = 37½%</td><td>⅝ = 62½%</td><td>1/16 = 6¼%</td><td>1/20 = 5%</td></tr></table>
<div class="eg">2025 வினா 142: <b>16⅔%</b> தனிவட்டி → அது ⅙. ₹68,000 × ⅙ × ¾ ஆண்டு = ₹8,500. நீண்ட பெருக்கல் இல்லை!</div>""")),
 dict(h=B('3. Increase, decrease and “successive” changes','3. கூடுதல், குறைவு, “அடுத்தடுத்த” மாற்றங்கள்'),
  body=B("""<p>Increase by 20% → multiply by <b>1.20</b>. Decrease by 20% → multiply by <b>0.80</b>.</p>
<div class="eg">A price goes up 20% and then down 20%. Is it back to the start? No! 100 → 120 → 96. Net <b>4% loss</b>. Formula for two changes a% and b%: <b>a + b + ab/100</b> = 20 − 20 − 400/100 = −4%.</div>
<p>Discount: a 20% discount that saves ₹25 means 20% of the price = 25 → price = ₹125 (2024 Q139).</p>""",
  """<p>20% கூடுதல் → <b>1.20</b>-ஆல் பெருக்கு. 20% குறைவு → <b>0.80</b>-ஆல் பெருக்கு.</p>
<div class="eg">விலை 20% கூடி, பிறகு 20% குறைந்தால் பழைய விலைக்கு வருமா? இல்லை! 100 → 120 → 96. நிகர <b>4% இழப்பு</b>. a%, b% இரண்டு மாற்றங்களுக்குச் சூத்திரம்: <b>a + b + ab/100</b> = 20 − 20 − 400/100 = −4%.</div>
<p>தள்ளுபடி: 20% தள்ளுபடியில் ₹25 மிச்சம் என்றால் விலையின் 20% = 25 → விலை = ₹125 (2024 வினா 139).</p>""")),
 dict(h=B('4. Average — the “equal sharing” number','4. சராசரி — “சமமாகப் பகிர்ந்த” எண்'),
  body=B("""<p>Average = total ÷ count. If 5 friends have ₹10, ₹20, ₹30, ₹40, ₹50, the average is 150 ÷ 5 = ₹30 — as if they pooled and shared equally.</p>
<div class="eg"><b>Correcting a wrong entry</b> (2025 Q195): mean of 25 values is 78.4, but 96 was read as 69. The total was short by 96 − 69 = 27, so the mean rises by 27 ÷ 25 = 1.08 → <b>79.48</b>. You never need the full total!</div>
<div class="tip">💡 Consecutive numbers: the average is the middle number. Average of 11 to 19 = 15. Sum of first n odd numbers = n² (1 + 3 + … + 55 → 28 terms → 784).</div>""",
  """<p>சராசரி = மொத்தம் ÷ எண்ணிக்கை. 5 நண்பர்களிடம் ₹10, ₹20, ₹30, ₹40, ₹50 இருந்தால் சராசரி 150 ÷ 5 = ₹30 — எல்லோரும் சேர்த்து சமமாகப் பிரித்தது போல.</p>
<div class="eg"><b>தவறான பதிவைத் திருத்துதல்</b> (2025 வினா 195): 25 எண்களின் சராசரி 78.4; 96 என்பது 69 என்று படிக்கப்பட்டது. மொத்தம் 96 − 69 = 27 குறைவு, எனவே சராசரி 27 ÷ 25 = 1.08 கூடும் → <b>79.48</b>. முழு மொத்தமே தேவையில்லை!</div>
<div class="tip">💡 தொடர் எண்களின் சராசரி = நடு எண். 11 முதல் 19 வரை சராசரி = 15. முதல் n ஒற்றை எண்களின் கூட்டல் = n² (1 + 3 + … + 55 → 28 உறுப்புகள் → 784).</div>""")),
 dict(h=B('5. Quick checks: divisibility and unit digits','5. விரைவுச் சோதனை: வகுபடுதன்மை, ஒன்றாம் இலக்கம்'),
  body=B("""<ul><li><b>2</b>: last digit even · <b>3</b>: digit sum divisible by 3 · <b>4</b>: last two digits ÷ 4 · <b>5</b>: ends in 0/5 · <b>8</b>: last three digits ÷ 8 · <b>9</b>: digit sum ÷ 9 · <b>11</b>: (odd-place sum − even-place sum) is 0 or a multiple of 11.</li></ul>
<div class="eg">Is 99960 divisible by 3? 9+9+9+6+0 = 33 → yes. By 8? 960 ÷ 8 = 120 → yes. That one check solved 2022 Q126.</div>""",
  """<ul><li><b>2</b>: கடைசி இலக்கம் இரட்டை · <b>3</b>: இலக்கக் கூட்டல் 3-ஆல் வகுபடும் · <b>4</b>: கடைசி இரண்டு இலக்கம் ÷ 4 · <b>5</b>: 0/5-இல் முடியும் · <b>8</b>: கடைசி மூன்று இலக்கம் ÷ 8 · <b>9</b>: இலக்கக் கூட்டல் ÷ 9 · <b>11</b>: (ஒற்றை இட இலக்கக் கூட்டல் − இரட்டை இட இலக்கக் கூட்டல்) 0 அல்லது 11-இன் மடங்கு.</li></ul>
<div class="eg">99960 3-ஆல் வகுபடுமா? 9+9+9+6+0 = 33 → ஆம். 8-ஆல்? 960 ÷ 8 = 120 → ஆம். இந்த ஒரே சோதனை 2022 வினா 126-ஐத் தீர்த்தது.</div>"""))],
formulas=[
 dict(f='x% of N = x × N / 100', d=B('Percent of a number','ஒரு எண்ணின் சதவீதம்')),
 dict(f='% = (part ÷ whole) × 100', d=B('What percent one number is of another','ஒரு எண் மற்றொன்றில் எத்தனை சதவீதம்')),
 dict(f='New = Old × (1 ± r/100)', d=B('Increase (+) or decrease (−) by r%','r% கூடுதல் (+) / குறைவு (−)')),
 dict(f='Net = a + b + ab/100', d=B('Two successive changes a% and b% (use − for decrease)','அடுத்தடுத்த இரண்டு மாற்றங்கள் a%, b% (குறைவுக்கு −)')),
 dict(f='Avg = Sum ÷ n', d=B('Average','சராசரி')),
 dict(f='New avg = old avg + (correct − wrong) ÷ n', d=B('Correcting a misread value','தவறாகப் படித்த மதிப்பைத் திருத்துதல்')),
 dict(f='1 + 3 + … (n terms) = n²', d=B('Sum of first n odd numbers','முதல் n ஒற்றை எண்களின் கூட்டல்')),
 dict(f='1 + 2 + … + n = n(n+1)/2', d=B('Sum of first n natural numbers','முதல் n இயல் எண்களின் கூட்டல்'))],
ways=[
 dict(q=B('80 students, 25% absent. How many are present?','80 மாணவர்கள், 25% பேர் வரவில்லை. எத்தனை பேர் வந்துள்ளனர்?'), ans=B('60','60'),
  ways=[dict(name=B('Formula','சூத்திரம்'), steps=B('<p>Absent = 25/100 × 80 = 20.</p><p>Present = 80 − 20 = 60.</p>','<p>வராதவர் = 25/100 × 80 = 20.</p><p>வந்தவர் = 80 − 20 = 60.</p>')),
        dict(name=B('Fraction shortcut','பின்னக் குறுக்குவழி'), steps=B('<p>Present = 75% = ¾.</p><p>¾ × 80 = 60.</p>','<p>வந்தவர் = 75% = ¾.</p><p>¾ × 80 = 60.</p>')),
        dict(name=B('Check the options','விடைகளைச் சோதி'), steps=B('<p>Present must be <b>less than 80</b> and a multiple of 3 parts out of 4 → 80 ÷ 4 = 20 per part → 60.</p>','<p>வந்தவர் <b>80-ஐ விடக் குறைவு</b>, 4 பங்கில் 3 பங்கு → ஒரு பங்கு 20 → 60.</p>'))]),
 dict(q=B('Boys : girls = 5 : 3. 16% of boys and 8% of girls fail. Pass percentage of the class?','மாணவர் : மாணவியர் = 5 : 3. மாணவர்களில் 16%, மாணவியரில் 8% தோல்வி. வகுப்பின் தேர்ச்சி சதவீதம்?'), ans=B('87%','87%'),
  ways=[dict(name=B('Assume a total','மொத்தத்தை ஊகி'), steps=B('<p>Take 800 students → 500 boys, 300 girls.</p><p>Fail = 80 + 24 = 104 → pass = 696 → 696/800 = 87%.</p>','<p>800 பேர் என்க → 500 மாணவர், 300 மாணவியர்.</p><p>தோல்வி = 80 + 24 = 104 → தேர்ச்சி 696 → 696/800 = 87%.</p>')),
        dict(name=B('Weighted average','எடையிட்ட சராசரி'), steps=B('<p>Fail % = (5×16 + 3×8) ÷ 8 = 104 ÷ 8 = 13%.</p><p>Pass = 87%.</p>','<p>தோல்வி % = (5×16 + 3×8) ÷ 8 = 104 ÷ 8 = 13%.</p><p>தேர்ச்சி = 87%.</p>')),
        dict(name=B('Bounds to eliminate','எல்லை வைத்து நீக்கு'), steps=B('<p>Fail % must lie between 8% and 16%, closer to 16 (more boys). So pass is between 84% and 92% → only 87% fits.</p>','<p>தோல்வி % 8-க்கும் 16-க்கும் இடையில், 16-க்கு அருகில் (மாணவர் அதிகம்). தேர்ச்சி 84%–92% இடையே → 87% மட்டுமே பொருந்தும்.</p>'))]),
 dict(q=B('Mean of 25 numbers is 78.4. One value 96 was wrongly taken as 69. Correct mean?','25 எண்களின் சராசரி 78.4. 96 என்ற மதிப்பு தவறாக 69 என எடுக்கப்பட்டது. சரியான சராசரி?'), ans=B('79.48','79.48'),
  ways=[dict(name=B('Total method','மொத்த முறை'), steps=B('<p>Wrong total = 25 × 78.4 = 1960.</p><p>Correct total = 1960 − 69 + 96 = 1987 → 1987 ÷ 25 = 79.48.</p>','<p>தவறான மொத்தம் = 25 × 78.4 = 1960.</p><p>சரியான மொத்தம் = 1960 − 69 + 96 = 1987 → 1987 ÷ 25 = 79.48.</p>')),
        dict(name=B('Difference shortcut','வித்தியாசக் குறுக்குவழி'), steps=B('<p>Error = 96 − 69 = 27 → spread over 25 → +1.08.</p><p>78.4 + 1.08 = 79.48.</p>','<p>பிழை = 96 − 69 = 27 → 25-ஆல் பகிர் → +1.08.</p><p>78.4 + 1.08 = 79.48.</p>')),
        dict(name=B('Direction check','திசைச் சோதனை'), steps=B('<p>A value was read <b>smaller</b> than it is, so the true mean must be <b>bigger</b> than 78.4 — and by a little (27 is small vs 25 items). Kill every option ≤ 78.4.</p>','<p>மதிப்பு உண்மையை விடக் <b>குறைவாகப்</b> படிக்கப்பட்டது; எனவே சரியான சராசரி 78.4-ஐ விடப் <b>பெரியது</b> — சிறிது மட்டும். 78.4 அல்லது குறைவான விடைகளை நீக்கு.</p>'))])],
examples=[
 dict(q=B('What is 15% of 640?','640-இன் 15% என்ன?'), steps=[B('10% of 640 = 64','640-இன் 10% = 64'),B('5% = half of that = 32','5% = அதில் பாதி = 32'),B('15% = 64 + 32','15% = 64 + 32')], ans=B('96','96')),
 dict(q=B('5 dozen eggs, 45 are good. Rotten %?','5 டசன் முட்டை, 45 நல்லவை. அழுகியவை எத்தனை %?'), steps=[B('5 dozen = 60 eggs','5 டசன் = 60 முட்டை'),B('Rotten = 60 − 45 = 15','அழுகியவை = 60 − 45 = 15'),B('15/60 = ¼ = 25%','15/60 = ¼ = 25%')], ans=B('25%','25%')),
 dict(q=B('A price rises 10% and then falls 10%. Net change?','விலை 10% கூடிப் பிறகு 10% குறைகிறது. நிகர மாற்றம்?'), steps=[B('a + b + ab/100 with a = 10, b = −10','a = 10, b = −10 என a + b + ab/100'),B('= 0 − 100/100 = −1','= 0 − 100/100 = −1')], ans=B('1% decrease','1% குறைவு')),
 dict(q=B('Saving ₹25 with a 20% discount. Marked price?','20% தள்ளுபடியில் ₹25 மிச்சம். குறித்த விலை?'), steps=[B('20% of price = 25','விலையின் 20% = 25'),B('20% = ⅕ → price = 25 × 5','20% = ⅕ → விலை = 25 × 5')], ans=B('₹125','₹125')),
 dict(q=B('Average of 6 numbers is 15. One number is removed and the average becomes 14. Removed number?','6 எண்களின் சராசரி 15. ஓர் எண்ணை நீக்கியதும் சராசரி 14. நீக்கிய எண்?'), steps=[B('Total before = 6 × 15 = 90','முன் மொத்தம் = 6 × 15 = 90'),B('Total after = 5 × 14 = 70','பின் மொத்தம் = 5 × 14 = 70'),B('Removed = 90 − 70','நீக்கியது = 90 − 70')], ans=B('20','20')),
 dict(q=B('1 + 3 + 5 + … + 55 = ?','1 + 3 + 5 + … + 55 = ?'), steps=[B('Number of terms = (55 + 1) ÷ 2 = 28','உறுப்புகள் = (55 + 1) ÷ 2 = 28'),B('Sum of first n odd numbers = n²','முதல் n ஒற்றை எண்களின் கூட்டல் = n²'),B('28² = 784','28² = 784')], ans=B('784','784')),
 dict(q=B('Population 90,000 grows 7% a year. After 2 years?','மக்கள்தொகை 90,000; ஆண்டுக்கு 7% வளர்ச்சி. 2 ஆண்டு கழித்து?'), steps=[B('Two successive 7% rises: 7 + 7 + 49/100 = 14.49%','அடுத்தடுத்த 7% உயர்வு: 7 + 7 + 49/100 = 14.49%'),B('14.49% of 90,000 = 13,041','90,000-இன் 14.49% = 13,041'),B('90,000 + 13,041','90,000 + 13,041')], ans=B('1,03,041','1,03,041'))],
past=['G4-2025-146','G4-2025-147','G4-2025-148','G4-2025-195','G4-2025-194','G4-2024-139','G4-2024-199','G4-2024-190','G4-2022-133','G4-2022-130'],
traps=[B('“Rotten %” vs “good %” — read which one is asked.','“அழுகிய %” vs “நல்ல %” — எது கேட்கப்படுகிறது எனப் படியுங்கள்.'),
 B('+20% then −20% is NOT zero; it is a 4% loss.','+20% பிறகு −20% பூஜ்ஜியம் அல்ல; 4% இழப்பு.'),
 B('Percent of boys and percent of girls cannot simply be averaged when the groups are unequal — weight them.','மாணவர், மாணவியர் எண்ணிக்கை சமமில்லை என்றால் சதவீதங்களை நேரடியாகச் சராசரி எடுக்கக்கூடாது — எடையிடுங்கள்.'),
 B('In “correct the mean”, the sign matters: read too small → mean goes up.','“சராசரியைத் திருத்து” வகையில் குறி முக்கியம்: குறைவாகப் படித்தால் → சராசரி கூடும்.'),
 B('1 dozen = 12, 1 score = 20, 1 gross = 144.','1 டசன் = 12, 1 ஸ்கோர் = 20, 1 கிராஸ் = 144.')],
cheat=[B('10% = move the decimal one place; 1% = two places.','10% = தசமப் புள்ளி ஓர் இடம்; 1% = இரண்டு இடம்.'),
 B('½ 50 · ⅓ 33⅓ · ¼ 25 · ⅕ 20 · ⅙ 16⅔ · ⅛ 12½ · 1/9 11⅑ · 1/12 8⅓','½ 50 · ⅓ 33⅓ · ¼ 25 · ⅕ 20 · ⅙ 16⅔ · ⅛ 12½ · 1/9 11⅑ · 1/12 8⅓'),
 B('Successive change: a + b + ab/100.','அடுத்தடுத்த மாற்றம்: a + b + ab/100.'),
 B('Average of an even spread = middle value.','சீரான வரிசையின் சராசரி = நடு மதிப்பு.'),
 B('Correct mean = old mean + (right − wrong)/n.','சரியான சராசரி = பழைய சராசரி + (சரி − தவறு)/n.'),
 B('Σ odd (n terms) = n²; Σ 1..n = n(n+1)/2; Σ k³ = (Σ k)².','ஒற்றை எண் கூட்டல் (n) = n²; 1..n = n(n+1)/2; Σ k³ = (Σ k)².'),
 B('Divisible by 3/9: digit sum. By 8: last three digits.','3/9-ஆல் வகுபடுதல்: இலக்கக் கூட்டல். 8-ஆல்: கடைசி மூன்று இலக்கம்.')])

def questions():
    g = Q('basics', 101)
    for p, n in [(25, 80), (15, 640), (12.5, 480), (35, 220), (8, 1250)]:
        v = Fr(str(p)) * n / 100
        g.add('A', f'What is {p}% of {n}?', f'{n}-இன் {p}% என்ன?', fmt(v), [fmt(v*2), fmt(v/2), fmt(v+10)],
              f'{p}/100 × {n} = {fmt(v)}.', f'{p}/100 × {n} = {fmt(v)}.',
              f'Estimate first: {p}% is {"a quarter" if p==25 else "a small part"} of {n} — the answer must be well below {n}.',
              f'முதலில் மதிப்பிடுங்கள்: விடை {n}-ஐ விட மிகக் குறைவாக இருக்க வேண்டும்.')
    for part, whole in [(45, 60), (18, 72), (36, 48), (7, 35)]:
        v = Fr(part, whole) * 100
        g.add('A', f'{part} is what percent of {whole}?', f'{whole}-இல் {part} என்பது எத்தனை சதவீதம்?', f'{fmt(v)}%',
              [f'{fmt(100-v)}%', f'{fmt(v/2)}%', f'{fmt(Fr(whole,part)*10)}%'],
              f'{part}/{whole} × 100 = {fmt(v)}%.', f'{part}/{whole} × 100 = {fmt(v)}%.')
    for a, b in [(20, -20), (10, 10), (30, -10), (-25, 20)]:
        v = a + b + Fr(a*b, 100)
        f = lambda x: f'{fmt(abs(x))}% ' + ('increase' if x > 0 else 'decrease' if x < 0 else 'no change')
        ft = lambda x: f'{fmt(abs(x))}% ' + ('கூடுதல்' if x > 0 else 'குறைவு' if x < 0 else 'மாற்றமில்லை')
        wr = [a+b, -v, v + (5 if v > 0 else -5)]
        g.add('A', f'A price changes by {a:+d}% and then by {b:+d}%. Net change?', f'விலை {a:+d}% மாறிப் பிறகு {b:+d}% மாறுகிறது. நிகர மாற்றம்?',
              f(v), [f(x) for x in wr], f'a + b + ab/100 = {a} + ({b}) + ({a*b})/100 = {fmt(v)}%.', f'a + b + ab/100 = {a} + ({b}) + ({a*b})/100 = {fmt(v)}%.',
              'Successive changes never simply add up — the option equal to a + b is the trap.', 'அடுத்தடுத்த மாற்றங்களை நேரடியாகக் கூட்டக்கூடாது — a + b என்ற விடையே பொறி.',
              ot=[ft(v)] + [ft(x) for x in wr], lvl=2)
    for disc, saved in [(20, 25), (15, 60), (12.5, 40)]:
        price = Fr(saved) * 100 / Fr(str(disc))
        g.add('A', f'A {disc}% discount saves ₹{saved}. What was the marked price?', f'{disc}% தள்ளுபடியில் ₹{saved} மிச்சம். குறித்த விலை என்ன?',
              f'₹{inr(price)}', [f'₹{inr(price - saved)}', f'₹{inr(price + saved)}', f'₹{inr(price*2)}'],
              f'{disc}% of price = {saved} → price = {saved} × 100/{disc} = {inr(price)}.', f'விலையின் {disc}% = {saved} → விலை = {saved} × 100/{disc} = {inr(price)}.', lvl=2)
    for n, mean, right, wrong in [(25, Fr('78.4'), 96, 69), (20, 45, 64, 46), (10, 60, 35, 53)]:
        v = mean + Fr(right - wrong, n)
        g.add('A', f'Mean of {n} values is {fmt(mean) if mean.denominator==1 else float(mean)}. A value {right} was wrongly taken as {wrong}. Correct mean?',
              f'{n} மதிப்புகளின் சராசரி {fmt(mean) if mean.denominator==1 else float(mean)}. {right} என்ற மதிப்பு தவறாக {wrong} என எடுக்கப்பட்டது. சரியான சராசரி?',
              f'{float(v):g}', [f'{float(mean - Fr(right-wrong,n)):g}', f'{float(mean + Fr(right-wrong,10)):g}' if n!=10 else f'{float(mean + Fr(right-wrong,5)):g}', f'{float(mean):g}'],
              f'Change = ({right} − {wrong}) ÷ {n} = {float(Fr(right-wrong,n)):g} → {float(mean):g} {"+" if right>wrong else "−"} {abs(float(Fr(right-wrong,n))):g} = {float(v):g}.',
              f'மாற்றம் = ({right} − {wrong}) ÷ {n} = {float(Fr(right-wrong,n)):g} → {float(mean):g} {"+" if right>wrong else "−"} {abs(float(Fr(right-wrong,n))):g} = {float(v):g}.',
              f'The value was read {"too small" if right>wrong else "too big"}, so the mean must go {"up" if right>wrong else "down"}.',
              f'மதிப்பு {"குறைவாக" if right>wrong else "அதிகமாக"} படிக்கப்பட்டது; எனவே சராசரி {"கூடும்" if right>wrong else "குறையும்"}.', lvl=2)
    for last in [55, 39, 99]:
        n = (last + 1) // 2
        g.add('A', f'1 + 3 + 5 + … + {last} = ?', f'1 + 3 + 5 + … + {last} = ?', inr(n*n), [inr(n*n - n), inr((n+1)**2), inr(n*(n+1))],
              f'{n} odd numbers → sum = {n}² = {n*n}.', f'{n} ஒற்றை எண்கள் → கூட்டல் = {n}² = {n*n}.',
              'The sum of consecutive odd numbers from 1 is always a perfect square — only one option is a square.', '1 முதல் தொடர் ஒற்றை எண்களின் கூட்டல் எப்போதும் முழு வர்க்கம் — ஒரே ஒரு விடைதான் வர்க்கம்.', lvl=2)
    for k, s in [(6, 15), (8, 21)]:
        total = k * s; new = s - 1; removed = total - (k - 1) * new
        g.add('A', f'The average of {k} numbers is {s}. When one number is removed the average becomes {new}. The removed number is',
              f'{k} எண்களின் சராசரி {s}. ஓர் எண்ணை நீக்கியதும் சராசரி {new}. நீக்கிய எண்', str(removed), [str(removed+4), str(new), str(removed+k)],
              f'{k} × {s} − {k-1} × {new} = {total} − {(k-1)*new} = {removed}.', f'{k} × {s} − {k-1} × {new} = {total} − {(k-1)*new} = {removed}.', lvl=3)
    g.add('A', 'Boys : girls = 5 : 3. 16% of boys and 8% of girls fail. Pass % of the class?', 'மாணவர் : மாணவியர் = 5 : 3. மாணவர்களில் 16%, மாணவியரில் 8% தோல்வி. தேர்ச்சி %?',
          '87%', ['88%', '84%', '90%'], 'Fail = (5×16 + 3×8)/8 = 13% → pass 87%.', 'தோல்வி = (5×16 + 3×8)/8 = 13% → தேர்ச்சி 87%.',
          'Fail % lies between 8 and 16, nearer 16 → pass between 84 and 92, nearer 84 — but not 84 itself.', 'தோல்வி % 8–16 இடையே, 16-க்கு அருகில் → தேர்ச்சி 84–92 இடையே.', lvl=3)
    return g.rows
