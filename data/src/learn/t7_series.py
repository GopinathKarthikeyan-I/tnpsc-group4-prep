from qgen import B, Q, inr, fmt, Fr

TOPIC = dict(
id='series', icon='🔍', toy='series',
title=B('Number & alphanumeric series','எண் & எழுத்து-எண் வரிசைகள்'),
tag=B('Spot the rule, find the next','விதியைக் கண்டு, அடுத்ததைக் காண்'),
why=B('Series questions appeared every year: 49, 121, 169, ?, 361 (2022), 1, 2, 6, 24, 120, ? (2024), 0, 2, 24, 252, 3120 and 2X2, 7T4, 14P12 (2025). There are only about eight rules. Check them in a fixed order and you will rarely get stuck.',
      'வரிசை வினாக்கள் ஒவ்வோர் ஆண்டும் வந்தன: 49, 121, 169, ?, 361 (2022), 1, 2, 6, 24, 120, ? (2024), 0, 2, 24, 252, 3120, 2X2, 7T4, 14P12 (2025). சுமார் எட்டு விதிகள் மட்டுமே உள்ளன. அவற்றை ஒரு நிலையான வரிசையில் சோதித்தால் அரிதாகவே சிக்குவீர்கள்.'),
sections=[
 dict(h=B('1. The checklist — always in this order','1. சரிபார்ப்புப் பட்டியல் — எப்போதும் இந்த வரிசையில்'),
  body=B("""<ol><li><b>Differences</b> — write the gaps. Same gap → arithmetic.</li><li><b>Differences of differences</b> — gaps growing steadily (2, 4, 6…).</li><li><b>Ratios</b> — ×2, ×3 or ×1, ×2, ×3, ×4 (factorials).</li><li><b>Mixed</b> — ×2 + 1, ×3 − 1 …</li><li><b>Squares / cubes</b> — n², n³, n² ± 1, n³ − n, nⁿ − n.</li><li><b>Primes</b> — 2, 3, 5, 7, 11, 13, 17, 19, 23 … or their squares.</li><li><b>Two series mixed</b> — odd positions and even positions follow different rules.</li><li><b>Letters</b> — convert to numbers (A = 1 … Z = 26).</li></ol>
<div class="tip">💡 Try the 🎮 Pattern detective — it follows exactly this checklist.</div>""",
  """<ol><li><b>வித்தியாசங்கள்</b> — இடைவெளிகளை எழுது. ஒரே இடைவெளி → கூட்டுத் தொடர்.</li><li><b>வித்தியாசங்களின் வித்தியாசம்</b> — இடைவெளிகள் சீராக வளர்தல் (2, 4, 6…).</li><li><b>விகிதங்கள்</b> — ×2, ×3 அல்லது ×1, ×2, ×3, ×4 (காரணீயம்).</li><li><b>கலப்பு</b> — ×2 + 1, ×3 − 1 …</li><li><b>வர்க்கம் / கனம்</b> — n², n³, n² ± 1, n³ − n, nⁿ − n.</li><li><b>பகா எண்கள்</b> — 2, 3, 5, 7, 11, 13, 17, 19, 23 … அல்லது அவற்றின் வர்க்கங்கள்.</li><li><b>இரண்டு தொடர்கள் கலந்தவை</b> — ஒற்றை இடங்களும் இரட்டை இடங்களும் வெவ்வேறு விதி.</li><li><b>எழுத்துகள்</b> — எண்களாக மாற்று (A = 1 … Z = 26).</li></ol>
<div class="tip">💡 🎮 வரிசைத் துப்பறிவாளரை முயலுங்கள் — இதே பட்டியலைப் பின்பற்றுகிறது.</div>""")),
 dict(h=B('2. Number families to recognise on sight','2. பார்த்தவுடன் அடையாளம் காண வேண்டிய எண் குடும்பங்கள்'),
  body=B("""<ul><li>Squares: 1 4 9 16 25 36 49 64 81 100 121 144 169 196 225 256 289 324 361 400</li><li>Cubes: 1 8 27 64 125 216 343 512 729 1000</li><li>Factorials: 1 2 6 24 120 720</li><li>Primes squared: 4 9 25 49 121 169 289 361 (2022: 49, 121, 169, <b>289</b>, 361)</li><li>nⁿ − n: 0, 2, 24, 252, 3120, <b>46650</b> (2025)</li><li>×2 + 1: 3, 7, 15, 31, 63 · 2ⁿ + 1: 3, 5, 9, 17, 33, 65</li></ul>""",
  """<ul><li>வர்க்கங்கள்: 1 4 9 16 25 36 49 64 81 100 121 144 169 196 225 256 289 324 361 400</li><li>கனங்கள்: 1 8 27 64 125 216 343 512 729 1000</li><li>காரணீயங்கள்: 1 2 6 24 120 720</li><li>பகா எண் வர்க்கங்கள்: 4 9 25 49 121 169 289 361 (2022: 49, 121, 169, <b>289</b>, 361)</li><li>nⁿ − n: 0, 2, 24, 252, 3120, <b>46650</b> (2025)</li><li>×2 + 1: 3, 7, 15, 31, 63 · 2ⁿ + 1: 3, 5, 9, 17, 33, 65</li></ul>""")),
 dict(h=B('3. Letter series and positions','3. எழுத்து வரிசையும் இடங்களும்'),
  body=B("""<p>Learn <b>EJOTY</b> (E = 5, J = 10, O = 15, T = 20, Y = 25) to find any letter in seconds. Opposite letters add to 27: A–Z, B–Y, C–X … M–N.</p>
<div class="eg">2X2, 7T4, 14P12, 23L48, ? → numbers on the left: +5, +7, +9, <b>+11 → 34</b>; letters X, T, P, L: −4 each → <b>H</b>; right: ×2, ×3, ×4, <b>×5 → 240</b>. Answer 34H240.</div>
<p>Word value: with A = 1 … Z = 26, SUN would be 19 + 21 + 14 = 54. But 2025 said “A = 26, SUN = 27” — that is the <b>reversed</b> code (A = 26 … Z = 1): S = 8, U = 6, N = 13 → 27 ✓. So CAT = 24 + 26 + 7 = <b>57</b>. Always test the rule on the example given.</p>""",
  """<p><b>EJOTY</b> (E = 5, J = 10, O = 15, T = 20, Y = 25) கற்றால் எந்த எழுத்தின் இடத்தையும் உடனே காணலாம். எதிர் எழுத்துகளின் கூட்டல் 27: A–Z, B–Y, C–X … M–N.</p>
<div class="eg">2X2, 7T4, 14P12, 23L48, ? → இடப்பக்க எண்கள்: +5, +7, +9, <b>+11 → 34</b>; எழுத்துகள் X, T, P, L: ஒவ்வொன்றும் −4 → <b>H</b>; வலப்பக்கம்: ×2, ×3, ×4, <b>×5 → 240</b>. விடை 34H240.</div>
<p>சொல் மதிப்பு: A = 1 … Z = 26 என்றால் SUN = 19 + 21 + 14 = 54. ஆனால் 2025-இல் “A = 26, SUN = 27” — இது <b>தலைகீழ்</b> குறியீடு (A = 26 … Z = 1): S = 8, U = 6, N = 13 → 27 ✓. எனவே CAT = 24 + 26 + 7 = <b>57</b>. கொடுத்த எடுத்துக்காட்டில் எப்போதும் விதியைச் சோதியுங்கள்.</p>""")),
 dict(h=B('4. Alphanumeric strings (position questions)','4. எழுத்து-எண்-குறியீட்டுச் சரங்கள் (இட வினாக்கள்)'),
  body=B("""<p>Given a long string like <b>4 P + S r 9 B # A 3 ? 7 c > Z % 6 d * Q @ 1</b>:</p>
<ul><li>Count the elements first (here 22).</li><li>“k-th from the right” = (n − k + 1)-th from the left.</li><li>If part of it is reversed, rewrite only that part.</li><li>For “how many symbols immediately followed by a number”, scan pairs left to right with your pencil.</li></ul>
<div class="eg">First half reversed → ? 3 A # B 9 r S + P 4 | 7 c > Z % 6 d * Q @ 1. 14th from right = 9th from left = <b>+</b>.</div>""",
  """<p><b>4 P + S r 9 B # A 3 ? 7 c > Z % 6 d * Q @ 1</b> போன்ற நீண்ட சரம் கொடுத்தால்:</p>
<ul><li>முதலில் உறுப்புகளை எண்ணு (இங்கு 22).</li><li>“வலமிருந்து k-ஆவது” = இடமிருந்து (n − k + 1)-ஆவது.</li><li>ஒரு பகுதி தலைகீழானால் அந்தப் பகுதியை மட்டும் மீண்டும் எழுது.</li><li>“எண்ணை உடனே தொடரும் குறியீடுகள் எத்தனை” → இடமிருந்து வலமாக இணைகளைப் பென்சிலால் சோதி.</li></ul>
<div class="eg">முதல் பாதி தலைகீழ் → ? 3 A # B 9 r S + P 4 | 7 c > Z % 6 d * Q @ 1. வலமிருந்து 14 = இடமிருந்து 9 = <b>+</b>.</div>"""))],
formulas=[
 dict(f='aₙ = a + (n − 1)d', d=B('Arithmetic series','கூட்டுத் தொடர்')),
 dict(f='aₙ = a·rⁿ⁻¹', d=B('Geometric series','பெருக்குத் தொடர்')),
 dict(f='k-th from right = (n − k + 1) from left', d=B('Position in a string of n','n உறுப்புச் சரத்தில் இடம்')),
 dict(f='EJOTY = 5, 10, 15, 20, 25', d=B('Letter positions','எழுத்து இடங்கள்')),
 dict(f='Opposite letter = 27 − position', d=B('A↔Z, B↔Y …','A↔Z, B↔Y …')),
 dict(f='n² ± k, n³ ± k, nⁿ − n, n!', d=B('Common hidden formulas','பொதுவான மறை சூத்திரங்கள்'))],
ways=[
 dict(q=B('Find the missing number: 49, 121, 169, ?, 361','விடுபட்ட எண்: 49, 121, 169, ?, 361'), ans=B('289','289'),
  ways=[dict(name=B('Recognise squares','வர்க்கங்களை அடையாளம் காண்'), steps=B('<p>7², 11², 13², ?, 19².</p><p>7, 11, 13, 17, 19 are consecutive primes → 17² = 289.</p>','<p>7², 11², 13², ?, 19².</p><p>தொடர் பகா எண்கள் → 17² = 289.</p>')),
        dict(name=B('Differences','வித்தியாசங்கள்'), steps=B('<p>72, 48, ? … no steady pattern → move to the next check (squares). Knowing when a check fails is also a skill.</p>','<p>72, 48 … சீரான முறை இல்லை → அடுத்த சோதனைக்குச் செல் (வர்க்கம்).</p>')),
        dict(name=B('Eliminate options','விடைகளை நீக்கு'), steps=B('<p>Options 225, 256, 289, 324 are all squares (15², 16², 17², 18²). Only 17 is prime → 289.</p>','<p>225, 256, 289, 324 அனைத்தும் வர்க்கங்கள். 17 மட்டுமே பகா எண் → 289.</p>'))]),
 dict(q=B('Next term: 0, 2, 24, 252, 3120, ?','அடுத்த உறுப்பு: 0, 2, 24, 252, 3120, ?'), ans=B('46,650','46,650'),
  ways=[dict(name=B('Find the formula','சூத்திரம் காண்'), steps=B('<p>1¹ − 1 = 0, 2² − 2 = 2, 3³ − 3 = 24, 4⁴ − 4 = 252, 5⁵ − 5 = 3120.</p><p>6⁶ − 6 = 46,656 − 6 = 46,650.</p>','<p>nⁿ − n → 6⁶ − 6 = 46,650.</p>')),
        dict(name=B('Last digit','கடைசி இலக்கம்'), steps=B('<p>6⁶ ends in 6, so 6⁶ − 6 ends in 0. Pick the option ending in 0.</p>','<p>6⁶, 6-இல் முடியும்; 6⁶ − 6, 0-இல் முடியும்.</p>')),
        dict(name=B('Size check','அளவுச் சோதனை'), steps=B('<p>Terms jump ~10× each time (252 → 3120), so the next is ~40,000–50,000.</p>','<p>ஒவ்வொரு முறையும் ~10 மடங்கு → அடுத்தது ~40,000–50,000.</p>'))]),
 dict(q=B('2X2, 7T4, 14P12, 23L48, ?','2X2, 7T4, 14P12, 23L48, ?'), ans=B('34H240','34H240'),
  ways=[dict(name=B('Split into three series','மூன்று தொடர்களாகப் பிரி'), steps=B('<p>2, 7, 14, 23 → +5, +7, +9 → +11 = 34.</p><p>X, T, P, L → −4 → H.</p><p>2, 4, 12, 48 → ×2, ×3, ×4 → ×5 = 240.</p>','<p>2, 7, 14, 23 → +11 = 34. X, T, P, L → −4 → H. 2, 4, 12, 48 → ×5 = 240.</p>')),
        dict(name=B('Letters only','எழுத்துகள் மட்டும்'), steps=B('<p>X(24) T(20) P(16) L(12) → 8 = H. Usually only one option has H.</p>','<p>X(24) T(20) P(16) L(12) → 8 = H.</p>')),
        dict(name=B('Last part only','கடைசிப் பகுதி மட்டும்'), steps=B('<p>48 × 5 = 240 — check which option ends in 240.</p>','<p>48 × 5 = 240 — 240-இல் முடியும் விடை.</p>'))])],
examples=[
 dict(q=B('3, 7, 11, 15, ?','3, 7, 11, 15, ?'), steps=[B('Difference +4 each time','ஒவ்வொரு முறையும் +4')], ans=B('19','19')),
 dict(q=B('1, 2, 6, 24, 120, ?','1, 2, 6, 24, 120, ?'), steps=[B('×2, ×3, ×4, ×5','×2, ×3, ×4, ×5'),B('120 × 6','120 × 6')], ans=B('720','720')),
 dict(q=B('2, 3, 5, 9, x, 33, y. Find x + y.','2, 3, 5, 9, x, 33, y. x + y = ?'), steps=[B('Differences 1, 2, 4, 8 → doubling','வித்தியாசங்கள் 1, 2, 4, 8 → இரட்டிப்பு'),B('x = 9 + 8 = 17; 17 + 16 = 33 ✓; y = 33 + 32 = 65','x = 17; y = 65'),B('17 + 65','17 + 65')], ans=B('82','82')),
 dict(q=B('2, 5, 10, 17, 26, ?','2, 5, 10, 17, 26, ?'), steps=[B('n² + 1: 1+1, 4+1, 9+1, 16+1, 25+1','n² + 1'),B('36 + 1','36 + 1')], ans=B('37','37')),
 dict(q=B('A, C, F, J, O, ?','A, C, F, J, O, ?'), steps=[B('Positions 1, 3, 6, 10, 15 → +2, +3, +4, +5','இடங்கள் 1, 3, 6, 10, 15 → +2, +3, +4, +5'),B('15 + 6 = 21 = U','15 + 6 = 21 = U')], ans=B('U','U')),
 dict(q=B('If A = 26 and SUN = 27, then CAT = ?','A = 26, SUN = 27 எனில் CAT = ?'), steps=[B('Reversed values: letter = 27 − position','தலைகீழ் மதிப்பு: 27 − இடம்'),B('C = 24, A = 26, T = 7','C = 24, A = 26, T = 7')], ans=B('57','57'))],
past=['G4-2022-174','G4-2022-128','G4-2022-179','G4-2022-130','G4-2024-137','G4-2024-191','G4-2024-192','G4-2025-149','G4-2025-150','G4-2025-197','G4-2025-199'],
traps=[B('Do not stop at the first two terms — check the rule on every term.','முதல் இரண்டு உறுப்புகளோடு நிறுத்தாதீர்கள் — எல்லா உறுப்புகளிலும் விதியைச் சோதியுங்கள்.'),
 B('Watch the question: “next term”, “missing term” or “wrong term”.','வினையைக் கவனியுங்கள்: “அடுத்தது”, “விடுபட்டது”, அல்லது “தவறானது”.'),
 B('In strings, symbols, letters and numbers are all elements — count every one.','சரங்களில் குறியீடு, எழுத்து, எண் அனைத்தும் உறுப்புகள் — ஒவ்வொன்றையும் எண்ணுங்கள்.'),
 B('Letter codes may use reversed values (A = 26). Test with the given example first.','எழுத்துக் குறியீடுகள் தலைகீழ் மதிப்பைப் (A = 26) பயன்படுத்தலாம். கொடுத்த எடுத்துக்காட்டில் முதலில் சோதியுங்கள்.'),
 B('Alternate series hide in 7 or more terms — split odd and even positions.','மாற்றுத் தொடர்கள் 7 அல்லது அதிக உறுப்புகளில் ஒளியும் — ஒற்றை, இரட்டை இடங்களைப் பிரியுங்கள்.')],
cheat=[B('Order: difference → 2nd difference → ratio → mixed → squares/cubes → primes → alternate → letters.','வரிசை: வித்தியாசம் → 2ஆம் வித்தியாசம் → விகிதம் → கலப்பு → வர்க்கம்/கனம் → பகா → மாற்று → எழுத்து.'),
 B('Squares to 20², cubes to 10³, factorials to 6!.','20² வரை வர்க்கம், 10³ வரை கனம், 6! வரை காரணீயம்.'),
 B('Primes: 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47.','பகா எண்கள்: 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47.'),
 B('EJOTY; opposite letters sum to 27.','EJOTY; எதிர் எழுத்துகள் கூட்டல் 27.'),
 B('k-th from right = n − k + 1 from left.','வலமிருந்து k = இடமிருந்து n − k + 1.'),
 B('Last-digit check kills big-number options fast.','கடைசி இலக்கச் சோதனை பெரிய எண் விடைகளை விரைவாக நீக்கும்.')])

def letter(n): return chr(64 + n)

def questions():
    g = Q('series', 707)
    def S(arr): return ', '.join(inr(x) if isinstance(x, int) else str(x) for x in arr)
    def add(seq, nxt, wrong, x, xt, e='', et='', lvl=1, unit='R'):
        g.add(unit, f'Find the next term: {S(seq)}, ?', f'அடுத்த உறுப்பு: {S(seq)}, ?', inr(nxt) if isinstance(nxt, int) else nxt,
              [inr(w) if isinstance(w, int) else w for w in wrong], x, xt, e, et, lvl=lvl)
    add([3, 7, 11, 15, 19], 23, [22, 24, 27], 'Difference +4 → 23.', 'வித்தியாசம் +4 → 23.')
    add([5, 11, 17, 23], 29, [28, 31, 35], 'Difference +6 → 29.', 'வித்தியாசம் +6 → 29.')
    add([2, 6, 18, 54], 162, [108, 72, 216], '×3 each time → 162.', 'ஒவ்வொரு முறையும் ×3 → 162.')
    add([1, 2, 6, 24, 120], 720, [240, 600, 144], '×2, ×3, ×4, ×5, ×6 → 720.', '×2, ×3, ×4, ×5, ×6 → 720.', lvl=2)
    add([2, 5, 10, 17, 26], 37, [35, 36, 39], 'n² + 1 → 6² + 1 = 37.', 'n² + 1 → 37.', 'Differences 3, 5, 7, 9 → next +11.', 'வித்தியாசங்கள் 3, 5, 7, 9 → அடுத்து +11.', lvl=2)
    add([3, 7, 15, 31], 63, [62, 47, 64], '×2 + 1 → 63.', '×2 + 1 → 63.', lvl=2)
    add([3, 5, 9, 17, 33], 65, [49, 66, 64], 'Differences double: 2, 4, 8, 16 → +32 = 65.', 'வித்தியாசங்கள் இரட்டிப்பு → +32 = 65.', lvl=2)
    add([1, 8, 27, 64], 125, [100, 81, 216], 'Cubes 1³ … 4³ → 5³ = 125.', 'கனங்கள் → 5³ = 125.')
    add([0, 6, 24, 60, 120], 210, [180, 200, 216], 'n³ − n: 6³ − 6 = 210.', 'n³ − n → 210.', 'Differences 6, 18, 36, 60 → next +90.', 'வித்தியாசங்கள் 6, 18, 36, 60 → +90.', lvl=3)
    add([0, 2, 24, 252, 3120], 46650, [46656, 15620, 3125], 'nⁿ − n → 6⁶ − 6 = 46,650.', 'nⁿ − n → 46,650.', '6⁶ ends in 6, so 6⁶ − 6 ends in 0 — only one option does.', '6⁶ − 6, 0-இல் முடியும்.', lvl=3)
    g.add('R', 'Find the missing number: 49, 121, 169, ?, 361', 'விடுபட்ட எண்: 49, 121, 169, ?, 361', '289', ['225', '256', '324'], 'Squares of primes 7, 11, 13, 17, 19.', 'பகா எண் வர்க்கங்கள்: 7, 11, 13, 17, 19.', '225, 256, 324 are squares of 15, 16, 18 — not prime.', '15, 16, 18 பகா எண்கள் அல்ல.', lvl=2)
    g.add('R', 'Find the missing number: 4, 9, 25, ?, 121, 169', 'விடுபட்ட எண்: 4, 9, 25, ?, 121, 169', '49', ['36', '64', '81'], 'Squares of primes 2, 3, 5, 7, 11, 13.', 'பகா எண் வர்க்கங்கள்.', lvl=2)
    add([1, 4, 2, 8, 3, 12, 4], 16, [5, 20, 14], 'Two series: 1, 2, 3, 4 and 4, 8, 12 → next of the second = 16.', 'இரண்டு தொடர்கள்: 1, 2, 3, 4 / 4, 8, 12 → 16.', lvl=3)
    g.add('R', '2, 3, 5, 9, x, 33, y … Find x + y.', '2, 3, 5, 9, x, 33, y … x + y = ?', '82', ['80', '50', '98'], 'Differences 1, 2, 4, 8, 16, 32 → x = 17, y = 65 → 82.', 'x = 17, y = 65 → 82.', lvl=3)
    for start, step, n in [(1, 2, 5), (26, -3, 5), (2, 4, 4)]:
        seq = [start + i*step for i in range(n)]; nx = start + n*step
        wr = [letter(nx + 1), letter(nx - 1), letter(nx + step) if 1 <= nx + step <= 26 else letter(nx + 2)]
        g.add('R', f'Find the next letter: {", ".join(letter(x) for x in seq)}, ?', f'அடுத்த எழுத்து: {", ".join(letter(x) for x in seq)}, ?', letter(nx), wr,
              f'Positions {", ".join(map(str,seq))} → step {step:+d} → {nx} = {letter(nx)}.', f'இடங்கள் {", ".join(map(str,seq))} → {step:+d} → {letter(nx)}.', 'Use EJOTY: E5 J10 O15 T20 Y25.', 'EJOTY பயன்படுத்து.')
    g.add('R', 'Find the next letter: A, C, F, J, O, ?', 'அடுத்த எழுத்து: A, C, F, J, O, ?', 'U', ['T', 'V', 'S'], 'Positions 1, 3, 6, 10, 15 → +6 → 21 = U.', '+2, +3, +4, +5, +6 → U.', lvl=2)
    g.add('R', '2X2, 7T4, 14P12, 23L48, ?', '2X2, 7T4, 14P12, 23L48, ?', '34H240', ['34G240', '32H192', '34H192'], '+5, +7, +9, +11 → 34; X T P L → −4 → H; ×2 ×3 ×4 ×5 → 240.', '34; H; 240.', 'Letters drop 4 each time: L(12) → H(8).', 'எழுத்துகள் 4 குறையும்: L → H.', lvl=3)
    g.add('R', 'If A = 26 and SUN = 27, then CAT = ?', 'A = 26, SUN = 27 எனில் CAT = ?', '57', ['24', '27', '58'], 'Reversed values (27 − position): C 24 + A 26 + T 7 = 57.', 'தலைகீழ் மதிப்பு: 24 + 26 + 7 = 57.', 'Check the rule on SUN first: S 8 + U 6 + N 13 = 27 ✓.', 'முதலில் SUN-இல் சோதி: 8 + 6 + 13 = 27 ✓.', lvl=3)
    g.add('R', 'In the code where A = 1, B = 2 … Z = 26, the value of DOG is', 'A = 1, B = 2 … Z = 26 எனில் DOG-இன் மதிப்பு', '26', ['25', '27', '30'], 'D 4 + O 15 + G 7 = 26.', '4 + 15 + 7 = 26.')
    g.add('R', 'R M E N B U are coded 1 2 3 4 5 6. The code for the meaningful word formed from these letters is', 'R M E N B U என்பவை 1 2 3 4 5 6. இவற்றால் அமையும் பொருளுள்ள சொல்லின் குறியீடு', '462531', ['625314', '462315', '542531'], 'NUMBER → N4 U6 M2 B5 E3 R1.', 'NUMBER → 462531.', 'The word ends in R = 1 → only one option ends in 1.', 'சொல் R = 1-இல் முடியும்.', lvl=2)
    g.add('R', 'In 4 P + S r 9 B # A 3 ? 7 c > Z % 6 d * Q @ 1, if the first half is written in reverse, which element is 14th from the right?', '4 P + S r 9 B # A 3 ? 7 c > Z % 6 d * Q @ 1 — முதல் பாதியைத் தலைகீழாக எழுதினால் வலமிருந்து 14ஆவது உறுப்பு', '+', ['>', 'A', 'Z'],
          '22 elements → 9th from left of “? 3 A # B 9 r S + P 4 …” = +.', '22 உறுப்புகள் → இடமிருந்து 9ஆவது = +.', '14th from the right = 22 − 14 + 1 = 9th from the left.', 'வலமிருந்து 14 = இடமிருந்து 9.', lvl=3)
    g.add('R', 'How many times can you subtract 10 from 100?', '100-இலிருந்து 10-ஐ எத்தனை முறை கழிக்க முடியும்?', '1', ['10', '9', '100'], 'After the first subtraction it is 90, not 100.', 'முதல் முறைக்குப் பிறகு அது 90, 100 அல்ல.', 'A classic trick question — read the words exactly.', 'சொற்களைச் சரியாகப் படியுங்கள்.')
    return g.rows
