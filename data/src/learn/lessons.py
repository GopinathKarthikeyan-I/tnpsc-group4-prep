"""Interactive lessons (pilot: SI/CI and Ratio). Each card makes the learner DO something before the idea is named."""
from qgen import B

def story(art, en, ta): return dict(type='story', art=art, text=B(en, ta))
def rule(en, ta, formula=None):
    d = dict(type='rule', text=B(en, ta))
    if formula: d['formula'] = formula
    return d
def guess(qen, qta, opts, a, ren, rta, art=None):
    d = dict(type='guess', q=B(qen, qta), opts=[B(*o) if isinstance(o, tuple) else o for o in opts], a=a, reveal=B(ren, rta))
    if art: d['art'] = art
    return d
def mcq(qen, qta, opts, a, hen, hta, een, eta, kind='mcq', **kw):
    return dict(type=kind, q=B(qen, qta), opts=[B(*o) if isinstance(o, tuple) else o for o in opts], a=a, hint=B(hen, hta), explain=B(een, eta), **kw)
def inp(qen, qta, ans, hen, hta, een, eta, unit=None):
    d = dict(type='input', q=B(qen, qta), answer=ans, hint=B(hen, hta), explain=B(een, eta))
    if unit: d['unit'] = unit
    return d
def play(widget, wp, ten, tta, **kw): return dict(type='play', widget=widget, wp=wp, text=B(ten, tta), **kw)
def boss(qid): return dict(type='boss', id=qid)
def lesson(icon, ten, tta, sen, sta, ren, rta, cards): return dict(icon=icon, title=B(ten, tta), sub=B(sen, sta), recap=B(ren, rta), cards=cards)

SICI = [
lesson('🤝', 'What is interest?', 'வட்டி என்றால் என்ன?', 'Money has a rent', 'பணத்துக்கும் வாடகை உண்டு',
 'Interest is the <b>rent for money</b>. P = money lent, R = rent per ₹100 per year, N = years, Amount = P + interest.',
 'வட்டி என்பது <b>பணத்துக்கான வாடகை</b>. P = கொடுத்த பணம், R = ஆண்டுக்கு ₹100-க்கு வாடகை, N = ஆண்டுகள், தொகை = P + வட்டி.', [
 story('🧑 💵 ➡️ 🧑‍🦱', 'Kumar lends <b>₹1,000</b> to his friend Ravi for one year. After a year, Ravi returns <b>₹1,100</b>.',
       'குமார் தன் நண்பர் ரவிக்கு ஓர் ஆண்டுக்கு <b>₹1,000</b> கடன் தருகிறார். ஓர் ஆண்டு கழித்து ரவி <b>₹1,100</b> திருப்பித் தருகிறார்.'),
 guess('Why did Ravi give ₹100 extra?', 'ரவி ஏன் ₹100 கூடுதலாகக் கொடுத்தார்?',
       [('A gift', 'பரிசு'), ('Rent for using the money', 'பணத்தைப் பயன்படுத்தியதற்கான வாடகை'), ('A mistake', 'தவறுதலாக'), ('Tax', 'வரி')], 1,
       'Just like you pay rent to use a house, you pay <b>interest</b> to use someone\'s money for a while.',
       'வீட்டைப் பயன்படுத்த வாடகை கொடுப்பது போல, பிறருடைய பணத்தைச் சிறிது காலம் பயன்படுத்த <b>வட்டி</b> கொடுக்கிறோம்.'),
 rule('Four words you will see in every question:<br>💵 <b>Principal (P)</b> — the money lent: ₹1,000<br>📈 <b>Rate (R)</b> — rent per ₹100 per year: ₹100 on ₹1,000 = <b>10%</b><br>⏳ <b>Time (N)</b> — years: 1<br>💰 <b>Amount (A)</b> — what comes back: P + interest = ₹1,100',
      'எல்லா வினாக்களிலும் வரும் நான்கு சொற்கள்:<br>💵 <b>அசல் (P)</b> — கொடுத்த பணம்: ₹1,000<br>📈 <b>வட்டி வீதம் (R)</b> — ஆண்டுக்கு ₹100-க்கு வாடகை: ₹1,000-க்கு ₹100 = <b>10%</b><br>⏳ <b>காலம் (N)</b> — ஆண்டுகள்: 1<br>💰 <b>தொகை (A)</b> — திரும்பி வருவது: P + வட்டி = ₹1,100'),
 inp('Kumar lends ₹2,000 at 10% for one year. How much interest does he get?', 'குமார் ₹2,000-ஐ 10% வீதத்தில் ஓர் ஆண்டுக்குக் கொடுக்கிறார். வட்டி எவ்வளவு?', 200,
     '10% means ₹10 for every ₹100. How many hundreds are in 2,000?', '10% என்றால் ஒவ்வொரு ₹100-க்கும் ₹10. 2,000-இல் எத்தனை நூறுகள்?',
     '2,000 has 20 hundreds → 20 × ₹10 = ₹200.', '2,000-இல் 20 நூறுகள் → 20 × ₹10 = ₹200.', '₹'),
 mcq('Then what is the amount Kumar gets back?', 'அப்படியானால் குமாருக்குத் திரும்பி வரும் தொகை?', ['₹200', '₹2,000', '₹2,200', '₹1,800'], 2,
     'Amount = what he gave + the rent.', 'தொகை = கொடுத்தது + வாடகை.', 'A = P + interest = 2,000 + 200 = ₹2,200.', 'A = P + வட்டி = 2,000 + 200 = ₹2,200.'),
 mcq('A student wrote: “₹1,000 at 10% for 1 year → amount ₹100.” What went wrong?', 'ஒரு மாணவர் எழுதினார்: “₹1,000, 10%, 1 ஆண்டு → தொகை ₹100.” என்ன தவறு?',
     [('Rate is wrong', 'வீதம் தவறு'), ('₹100 is the interest, not the amount', '₹100 வட்டி, தொகை அல்ல'), ('Time should be 10', 'காலம் 10 ஆக இருக்க வேண்டும்'), ('Nothing is wrong', 'தவறு இல்லை')], 1,
     'Amount is always bigger than what was lent.', 'தொகை கொடுத்ததை விட எப்போதும் அதிகம்.', 'TNPSC puts both interest and amount in the options. Always read which one is asked!', 'TNPSC விடைகளில் வட்டி, தொகை இரண்டையும் வைக்கும். எது கேட்கப்படுகிறது என்று படியுங்கள்!', kind='trap')]),
lesson('🪙', 'Simple interest', 'தனிவட்டி', 'The same rent every year', 'ஒவ்வோர் ஆண்டும் அதே வாடகை',
 'Simple interest: every year earns the <b>same</b> interest, so SI = P × R × N ÷ 100. Months? Divide by 12.',
 'தனிவட்டி: ஒவ்வோர் ஆண்டும் <b>அதே</b> வட்டி, எனவே SI = P × R × N ÷ 100. மாதங்களா? 12-ஆல் வகு.', [
 story('🧑‍🦱 🗓️🗓️🗓️', 'Ravi now keeps Kumar\'s ₹1,000 for <b>3 years</b> at 10%. Every year he pays ₹100 rent — on the <b>original</b> ₹1,000 only.',
       'ரவி இப்போது குமாரின் ₹1,000-ஐ 10% வீதத்தில் <b>3 ஆண்டுகள்</b> வைத்திருக்கிறார். ஒவ்வோர் ஆண்டும் <b>முதல்</b> ₹1,000-க்கு மட்டும் ₹100 வாடகை.'),
 guess('How much interest in total after 3 years?', '3 ஆண்டு முடிவில் மொத்த வட்டி?', ['₹100', '₹300', '₹331', '₹1,300'], 1,
       '₹100 + ₹100 + ₹100 = <b>₹300</b>. Each year is the same — that is <b>simple</b> interest.', '₹100 + ₹100 + ₹100 = <b>₹300</b>. ஒவ்வோர் ஆண்டும் அதே — அதுதான் <b>தனி</b>வட்டி.'),
 play('coins', dict(P=1000, R=10, N=1, mode='si', max=5), 'Slide the years. Watch the gold coins: every year\'s pile is the <b>same height</b>.', 'ஆண்டுகளை நகர்த்துங்கள். தங்க நாணயங்களைப் பாருங்கள்: ஒவ்வோர் ஆண்டுக் குவியலும் <b>ஒரே உயரம்</b>.'),
 rule('One year\'s interest = P × R ÷ 100. For N years, multiply by N:', 'ஓர் ஆண்டு வட்டி = P × R ÷ 100. N ஆண்டுகளுக்கு N-ஆல் பெருக்கு:', 'SI = P × R × N ÷ 100'),
 inp('SI on ₹5,000 at 8% for 3 years?', '₹5,000-க்கு 8%, 3 ஆண்டுத் தனிவட்டி?', 1200, 'First find one year: 8% of 5,000.', 'முதலில் ஓர் ஆண்டு: 5,000-இன் 8%.', 'One year = 400 → 3 years = ₹1,200.', 'ஓர் ஆண்டு = 400 → 3 ஆண்டு = ₹1,200.', '₹'),
 inp('SI on ₹68,000 at 16⅔% for 9 months?', '₹68,000-க்கு 16⅔%, 9 மாதத் தனிவட்டி?', 8500, '16⅔% = ⅙ and 9 months = ¾ of a year.', '16⅔% = ⅙, 9 மாதம் = ¾ ஆண்டு.',
     '68,000 × ⅙ × ¾ = 68,000 ÷ 8 = ₹8,500. Fractions save time!', '68,000 × ⅙ × ¾ = 68,000 ÷ 8 = ₹8,500. பின்னங்கள் நேரத்தைச் சேமிக்கும்!', '₹'),
 mcq('A student used N = 9 for “9 months”. What happens?', 'ஒரு மாணவர் “9 மாதம்” என்பதற்கு N = 9 எடுத்தார். என்ன ஆகும்?',
     [('The answer is 12 times too big', 'விடை 12 மடங்கு அதிகமாகும்'), ('Nothing — it is fine', 'ஒன்றும் ஆகாது'), ('The answer is too small', 'விடை குறைவாகும்'), ('Rate changes', 'வீதம் மாறும்')], 0,
     'N counts years. How many years is 9 months?', 'N என்பது ஆண்டுகள். 9 மாதம் எத்தனை ஆண்டு?', 'N must be in years: 9 months = 9/12 = ¾. Using 9 makes it 12× bigger.', 'N ஆண்டுகளில்: 9 மாதம் = ¾. 9 என எடுத்தால் 12 மடங்கு அதிகம்.', kind='trap'),
 boss('G4-2022-182')]),
lesson('🌱', 'Compound interest', 'கூட்டுவட்டி', 'Interest earns interest', 'வட்டிக்கு வட்டி',
 'Compound interest adds each year\'s interest to the money, so the next year earns more: A = P(1 + R/100)ᴺ. For 2 years, the rate is 2R + R²/100.',
 'கூட்டுவட்டியில் ஒவ்வோர் ஆண்டு வட்டியும் பணத்துடன் சேர்ந்து அடுத்த ஆண்டு அதிகம் தரும்: A = P(1 + R/100)ᴺ. 2 ஆண்டுக்கு வீதம் 2R + R²/100.', [
 story('🏦 💵 ➕ 🪙', 'Now Kumar puts ₹1,000 in a <b>bank</b> at 10%. The bank adds the interest to his account every year. After year 1 he has ₹1,100 — and the bank pays interest on <b>all</b> of it in year 2.',
       'இப்போது குமார் ₹1,000-ஐ 10% வீதத்தில் <b>வங்கியில்</b> வைக்கிறார். வங்கி ஒவ்வோர் ஆண்டும் வட்டியைக் கணக்கில் சேர்க்கிறது. 1ஆம் ஆண்டு முடிவில் ₹1,100 — 2ஆம் ஆண்டு வட்டி <b>முழுவதற்கும்</b>.'),
 guess('What is the interest in year 2?', '2ஆம் ஆண்டு வட்டி எவ்வளவு?', ['₹100', '₹110', '₹120', '₹200'], 1,
       '10% of ₹1,100 = <b>₹110</b>. ₹100 for the original money + ₹10 “interest on interest”.', '₹1,100-இன் 10% = <b>₹110</b>. முதல் பணத்துக்கு ₹100 + “வட்டிக்கு வட்டி” ₹10.'),
 play('coins', dict(P=1000, R=10, N=3, mode='ci', toggle=True, both=True, max=5), 'Switch between Simple, Compound and Both. The <b>orange</b> piece is interest earned on old interest — it grows every year.',
      'தனிவட்டி, கூட்டுவட்டி, இரண்டும் என மாற்றிப் பாருங்கள். <b>ஆரஞ்சு</b> துண்டு பழைய வட்டிக்கு வந்த வட்டி — ஒவ்வோர் ஆண்டும் வளரும்.'),
 rule('Each year the money is multiplied by (1 + R/100). At 10% that is ×1.1 every year:<br>1,000 → 1,100 → 1,210 → 1,331', 'ஒவ்வோர் ஆண்டும் பணம் (1 + R/100)-ஆல் பெருகும். 10%-க்கு ஆண்டுக்கு ×1.1:<br>1,000 → 1,100 → 1,210 → 1,331', 'A = P(1 + R/100)ᴺ'),
 inp('CI on ₹10,000 at 10% for 2 years?', '₹10,000-க்கு 10%, 2 ஆண்டுக் கூட்டுவட்டி?', 2100, 'Year 1: 1,000. Year 2: 10% of 11,000.', 'ஆண்டு 1: 1,000. ஆண்டு 2: 11,000-இன் 10%.', '1,000 + 1,100 = ₹2,100.', '1,000 + 1,100 = ₹2,100.', '₹'),
 mcq('Shortcut: for 2 years at R%, CI rate = 2R + R²/100. At 5%, that is', 'குறுக்குவழி: 2 ஆண்டு, R%-க்கு கூட்டுவட்டி வீதம் = 2R + R²/100. 5%-க்கு', ['10%', '10.25%', '10.5%', '25%'], 1,
     '2 × 5 = 10, and 5²/100 = 0.25.', '2 × 5 = 10, 5²/100 = 0.25.', '10 + 0.25 = 10.25%. So CI on ₹12,000 for 2 years at 5% = 10.25% of 12,000 = ₹1,230.', '10 + 0.25 = 10.25%. ₹12,000-க்கு = ₹1,230.'),
 mcq('A student says: “CI on ₹10,000 at 10% for 2 years = ₹2,000.” What did they do?', 'ஒரு மாணவர்: “₹10,000, 10%, 2 ஆண்டுக் கூட்டுவட்டி = ₹2,000.” என்ன செய்தார்?',
     [('Used simple interest', 'தனிவட்டி கணக்கிட்டார்'), ('Used the wrong rate', 'தவறான வீதம்'), ('Forgot to add P', 'P-ஐச் சேர்க்க மறந்தார்'), ('It is correct', 'சரியானதே')], 0,
     'Where did the orange coin go?', 'ஆரஞ்சு நாணயம் எங்கே போனது?', '₹2,000 is SI. CI is always a bit more after year 1 — here ₹2,100.', '₹2,000 தனிவட்டி. 1ஆம் ஆண்டுக்குப் பிறகு கூட்டுவட்டி சற்று அதிகம் — ₹2,100.', kind='trap'),
 boss('G4-2024-126')]),
lesson('⚔️', 'CI − SI: the exam favourite', 'CI − SI: தேர்வுக்குப் பிடித்தது', 'Only the orange coins', 'ஆரஞ்சு நாணயங்கள் மட்டும்',
 'CI − SI is just the “interest on interest”. 2 years: P(R/100)². 3 years: P(R/100)²(3 + R/100). And CI is never below SI — use that to eliminate.',
 'CI − SI என்பது “வட்டிக்கு வட்டி” மட்டுமே. 2 ஆண்டு: P(R/100)². 3 ஆண்டு: P(R/100)²(3 + R/100). கூட்டுவட்டி தனிவட்டியை விடக் குறையாது — இதை வைத்து நீக்குங்கள்.', [
 guess('₹1,000 at 10%. What is CI − SI after just 1 year?', '₹1,000, 10%. 1 ஆண்டு மட்டும் எனில் CI − SI?', ['₹0', '₹10', '₹100', '₹1'], 0,
       'In year 1 both are ₹100 — the difference is <b>₹0</b>. The gap starts only in year 2.', '1ஆம் ஆண்டில் இரண்டும் ₹100 — வேறுபாடு <b>₹0</b>. இடைவெளி 2ஆம் ஆண்டில்தான் தொடங்கும்.'),
 play('coins', dict(P=1000, R=10, N=2, mode='both', toggle=True, both=True, max=4), 'Look at “Both” for 2 years. The only difference is one orange piece of ₹10.', '2 ஆண்டுக்கு “இரண்டும்” பாருங்கள். வேறுபாடு ஒரு ஆரஞ்சுத் துண்டு ₹10 மட்டுமே.'),
 rule('That ₹10 = 10% of 10% of 1,000. In general, for 2 years:', 'அந்த ₹10 = 1,000-இன் 10%-இன் 10%. பொதுவாக 2 ஆண்டுக்கு:', 'CI − SI = P × (R/100)²'),
 inp('CI − SI on ₹5,000 at 4% for 2 years?', '₹5,000-க்கு 4%, 2 ஆண்டு CI − SI?', 8, '5,000 × 0.04 × 0.04', '5,000 × 0.04 × 0.04', '5,000 × 0.0016 = ₹8.', '5,000 × 0.0016 = ₹8.', '₹'),
 rule('For 3 years the gap grows a little faster:', '3 ஆண்டுக்கு இடைவெளி சற்று வேகமாக வளரும்:', 'CI − SI = P(R/100)²(3 + R/100)'),
 mcq('SI on a sum for 3 years is ₹3,600. Which can be the CI for the same 3 years?', 'ஒரு தொகைக்கு 3 ஆண்டுத் தனிவட்டி ₹3,600. அதே 3 ஆண்டுக் கூட்டுவட்டி எதுவாக இருக்கலாம்?', ['₹2,160', '₹3,120', '₹3,972', '₹6,240'], 2,
     'CI is a <b>bit more</b> than SI — not less, not double.', 'கூட்டுவட்டி தனிவட்டியை விடச் <b>சற்று அதிகம்</b> — குறைவு அல்ல, இரட்டிப்பு அல்ல.', 'Only ₹3,972 is a little above ₹3,600. This exact elimination solved 2022 Q132.', '₹3,972 மட்டுமே ₹3,600-க்குச் சற்று மேல். 2022 வினா 132 இப்படியே தீர்ந்தது.'),
 boss('G4-2022-121')])]

RATIO = [
lesson('🍵', 'A ratio is a recipe', 'விகிதம் ஒரு சமையல் குறிப்பு', 'Parts, not amounts', 'அளவு அல்ல, பங்குகள்',
 'A ratio tells <b>parts</b>, not amounts. 3 : 1 stays 3 : 1 whether you make 4 cups or 40. Simplify by dividing both by the HCF, and use the same units.',
 'விகிதம் <b>பங்குகளைச்</b> சொல்லும், அளவை அல்ல. 4 கப் ஆனாலும் 40 கப் ஆனாலும் 3 : 1 மாறாது. இரண்டையும் மீ.பொ.வ-ஆல் வகுத்துச் சுருக்கு; ஒரே அலகைப் பயன்படுத்து.', [
 story('👩‍🍳 🥛🥛🥛 💧', 'Amma makes tea with <b>3 cups of milk for every 1 cup of water</b>. We write this as <b>3 : 1</b> (read “3 is to 1”).',
       'அம்மா <b>ஒவ்வொரு 1 கப் தண்ணீருக்கும் 3 கப் பால்</b> சேர்த்துத் தேநீர் செய்கிறார். இதை <b>3 : 1</b> என எழுதுகிறோம் (“3-க்கு 1”).'),
 play('recipe', dict(a=3, b=1, k=1, max=6), 'Make more tea — slide the batches. Does the taste (the ratio) change?', 'அதிகத் தேநீர் செய்யுங்கள் — தொகுதிகளை நகர்த்துங்கள். சுவை (விகிதம்) மாறுகிறதா?'),
 guess('Guests are coming — Amma makes 8 cups of tea in total. How many cups of milk?', 'விருந்தினர் வருகிறார்கள் — மொத்தம் 8 கப் தேநீர். எத்தனை கப் பால்?', ['3', '4', '6', '7'], 2,
       '3 + 1 = 4 parts. 8 cups ÷ 4 = 2 cups per part → milk = 3 × 2 = <b>6</b>, water = 2.', '3 + 1 = 4 பங்கு. 8 ÷ 4 = ஒரு பங்கு 2 கப் → பால் = 3 × 2 = <b>6</b>, தண்ணீர் = 2.'),
 rule('A ratio is like a fraction — you can simplify it by dividing both sides by the same number (their HCF).', 'விகிதம் பின்னம் போன்றது — இரண்டு பக்கத்தையும் ஒரே எண்ணால் (மீ.பொ.வ) வகுத்துச் சுருக்கலாம்.', '24 : 36 = 2 : 3  (÷12)'),
 mcq('Simplest form of 45 : 60?', '45 : 60-இன் எளிய வடிவம்?', ['9 : 12', '3 : 4', '4 : 3', '15 : 20'], 1, 'Both are in the 15 times table.', 'இரண்டும் 15-இன் மடங்குகள்.', '45 ÷ 15 : 60 ÷ 15 = 3 : 4. (9 : 12 and 15 : 20 are equal but not simplest.)', '45 ÷ 15 : 60 ÷ 15 = 3 : 4.'),
 mcq('A student wrote: “50 paise : ₹2 = 50 : 2 = 25 : 1.” What is wrong?', 'ஒரு மாணவர்: “50 பைசா : ₹2 = 50 : 2 = 25 : 1.” என்ன தவறு?',
     [('Units are different', 'அலகுகள் வேறு'), ('Should be 1 : 25', '1 : 25 ஆக வேண்டும்'), ('Nothing', 'ஒன்றுமில்லை'), ('Should be 2 : 50', '2 : 50 ஆக வேண்டும்')], 0,
     'Is “2” paise or rupees?', '“2” பைசாவா ரூபாயா?', 'Convert first: ₹2 = 200 paise → 50 : 200 = <b>1 : 4</b>.', 'முதலில் மாற்று: ₹2 = 200 பைசா → 50 : 200 = <b>1 : 4</b>.', kind='trap'),
 boss('G4-2022-127')]),
lesson('🍬', 'Sharing with blocks', 'கட்டங்களால் பங்கிடுதல்', 'The one-part method', 'ஒரு பங்கு முறை',
 'To share in a ratio: add the parts, find one part = total ÷ parts, then multiply. Every share must be a multiple of one part — great for eliminating options.',
 'விகிதத்தில் பங்கிட: பங்குகளைக் கூட்டு, ஒரு பங்கு = மொத்தம் ÷ பங்குகள், பிறகு பெருக்கு. ஒவ்வொரு பங்கும் ஒரு பங்கின் மடங்கு — விடைகளை நீக்க உதவும்.', [
 story('👧 👦 🧒 🍬', 'Three children — Anu, Bala and Chitra — share <b>36 sweets</b> in the ratio <b>2 : 3 : 4</b> (by age).',
       'மூன்று குழந்தைகள் — அனு, பாலா, சித்ரா — <b>36 இனிப்புகளை</b> <b>2 : 3 : 4</b> விகிதத்தில் (வயதுப்படி) பங்கிடுகின்றனர்.'),
 guess('Who gets the most?', 'அதிகம் பெறுபவர் யார்?', ['Anu', 'Bala', 'Chitra', 'All equal'], 2, 'Chitra has the most blocks (4) — so the most sweets.', 'சித்ராவுக்கு அதிகக் கட்டங்கள் (4) — எனவே அதிக இனிப்பு.'),
 play('bars', dict(parts=[2, 3, 4], total=36, names=['Anu', 'Bala', 'Chitra']), 'Each block is one equal part. Tap the button to split the 36 sweets into the blocks.', 'ஒவ்வொரு கட்டமும் ஒரு சம பங்கு. 36 இனிப்புகளைக் கட்டங்களில் பிரிக்கப் பொத்தானைத் தொடுங்கள்.'),
 rule('That is the whole method:', 'முழு முறை இதுதான்:', 'one part = total ÷ (sum of parts)'),
 inp('Share ₹1,200 between two friends in 3 : 5. How much does the second get?', '₹1,200-ஐ இரண்டு நண்பர்களுக்கு 3 : 5 விகிதத்தில் பிரி. இரண்டாமவருக்கு?', 750,
     'Parts = 3 + 5 = 8. One part = 1,200 ÷ 8.', 'பங்குகள் = 8. ஒரு பங்கு = 1,200 ÷ 8.', 'One part = 150 → 5 × 150 = ₹750.', 'ஒரு பங்கு = 150 → 5 × 150 = ₹750.', '₹'),
 mcq('₹5,400 is shared in 4 : 5 : 6. One part is ₹360. Which share is impossible?', '₹5,400 4 : 5 : 6 விகிதத்தில். ஒரு பங்கு ₹360. எந்தப் பங்கு சாத்தியமில்லை?', ['₹1,440', '₹1,800', '₹2,000', '₹2,160'], 2,
     'Every share must be a multiple of 360.', 'ஒவ்வொரு பங்கும் 360-இன் மடங்கு.', '2,000 ÷ 360 is not a whole number. The others are 4, 5 and 6 parts.', '2,000 ÷ 360 முழு எண் அல்ல. மற்றவை 4, 5, 6 பங்குகள்.'),
 mcq('A student shared 36 sweets in 2 : 3 : 4 as 12, 12, 12. Mistake?', 'ஒரு மாணவர் 36 இனிப்புகளை 2 : 3 : 4-இல் 12, 12, 12 எனப் பிரித்தார். தவறு?',
     [('Shared equally, ignored the ratio', 'விகிதத்தை விட்டுச் சமமாகப் பிரித்தார்'), ('Wrong total', 'மொத்தம் தவறு'), ('Nothing', 'தவறு இல்லை'), ('Should be 2, 3, 4', '2, 3, 4 ஆக வேண்டும்')], 0,
     'Count the blocks for each child.', 'ஒவ்வொருவரின் கட்டங்களையும் எண்ணு.', 'Correct: 8, 12, 16. Equal sharing only happens when the ratio is 1 : 1 : 1.', 'சரி: 8, 12, 16. விகிதம் 1 : 1 : 1 எனில் மட்டுமே சமம்.', kind='trap'),
 boss('AG-ratio-6')]),
lesson('🔗', 'Joining & flipping ratios', 'விகிதங்களை இணைத்தல், திருப்புதல்', 'a : b and b : c, and 1/a ratios', 'a : b, b : c, 1/a விகிதங்கள்',
 'To join a : b and b : c, make the shared term equal. Ratios of fractions (⅓ : ¼ …) become whole numbers when you multiply by the LCM of the denominators — and they flip order of size.',
 'a : b, b : c இணைக்க, பொது உறுப்பைச் சமமாக்கு. பின்ன விகிதங்களை (⅓ : ¼ …) பகுதிகளின் மீ.சி.ம-ஆல் பெருக்கினால் முழு எண்களாகும் — அளவு வரிசை தலைகீழாகும்.', [
 story('🍎 🍊 🍌', 'In a fruit shop, apples : oranges = <b>2 : 3</b> and oranges : bananas = <b>4 : 5</b>. The owner wants one ratio for all three.',
       'ஒரு பழக்கடையில் ஆப்பிள் : ஆரஞ்சு = <b>2 : 3</b>, ஆரஞ்சு : வாழை = <b>4 : 5</b>. மூன்றுக்கும் ஒரே விகிதம் வேண்டும்.'),
 guess('Can we just write 2 : 3 : 5?', '2 : 3 : 5 என்று எழுதலாமா?', [('Yes', 'ஆம்'), ('No', 'இல்லை')], 1,
       'No! Oranges are “3” in one and “4” in the other — different-sized parts. We must make oranges the <b>same number</b> in both.', 'இல்லை! ஆரஞ்சு ஒன்றில் “3”, மற்றதில் “4” — வெவ்வேறு அளவுப் பங்குகள். இரண்டிலும் ஆரஞ்சை <b>ஒரே எண்ணாக</b> ஆக்க வேண்டும்.'),
 rule('Make the middle term equal (LCM of 3 and 4 = 12):<br>2 : 3 → ×4 → 8 : 12<br>4 : 5 → ×3 → 12 : 15', 'நடு உறுப்பைச் சமமாக்கு (3, 4-இன் மீ.சி.ம = 12):<br>2 : 3 → ×4 → 8 : 12<br>4 : 5 → ×3 → 12 : 15', 'A : O : B = 8 : 12 : 15'),
 mcq('a : b = 3 : 7 and b : c = 7 : 6. Find c : a.', 'a : b = 3 : 7, b : c = 7 : 6. c : a = ?', ['1 : 2', '2 : 1', '6 : 7', '7 : 3'], 1,
     'b is already 7 in both — just join them.', 'இரண்டிலும் b = 7 — நேரடியாக இணை.', 'a : b : c = 3 : 7 : 6 → c : a = 6 : 3 = 2 : 1. Careful: 1 : 2 is a : c.', 'a : b : c = 3 : 7 : 6 → c : a = 2 : 1. கவனம்: 1 : 2 என்பது a : c.'),
 guess('Sweets shared in the ratio ½ : ⅓. Who gets more?', '½ : ⅓ விகிதத்தில் இனிப்பு. அதிகம் பெறுபவர்?', [('The “½” person', '“½” நபர்'), ('The “⅓” person', '“⅓” நபர்'), ('Equal', 'சமம்')], 0,
       '½ is bigger than ⅓. Multiply both by 6 → <b>3 : 2</b>. (Not 2 : 3 — that is the trap!)', '½, ⅓-ஐ விடப் பெரியது. 6-ஆல் பெருக்கு → <b>3 : 2</b>. (2 : 3 அல்ல — அதுதான் பொறி!)'),
 inp('Pens are divided in the ratio ⅓ : ¼ : ⅕ : ⅙. What is the minimum number of pens?', 'பேனாக்கள் ⅓ : ¼ : ⅕ : ⅙ விகிதத்தில். குறைந்தபட்சம் எத்தனை?', 57,
     'Multiply every fraction by 60 (LCM of 3, 4, 5, 6), then add.', 'ஒவ்வொன்றையும் 60-ஆல் (3, 4, 5, 6-இன் மீ.சி.ம) பெருக்கிக் கூட்டு.', '20 : 15 : 12 : 10 → 20 + 15 + 12 + 10 = 57.', '20 : 15 : 12 : 10 → 57.'),
 boss('G4-2025-190')]),
lesson('⚖️', 'Proportion — cross multiply', 'விகித சமம் — குறுக்குப் பெருக்கல்', 'Two equal ratios', 'இரண்டு சம விகிதங்கள்',
 'a : b = c : d means a × d = b × c. Mean proportional = √(ab). When x : y is given, just put the numbers in. When an equation is given, test the options.',
 'a : b = c : d என்றால் a × d = b × c. சராசரி விகித சமம் = √(ab). x : y கொடுத்தால் எண்களை நேரடியாக வை. சமன்பாடு கொடுத்தால் விடைகளைச் சோதி.', [
 story('🗺️ 📏', 'On a map, <b>2 cm means 5 km</b>. Two towns are 8 cm apart on the map. The ratio 2 : 5 must equal 8 : ?',
       'ஒரு வரைபடத்தில் <b>2 செ.மீ = 5 கி.மீ</b>. இரண்டு ஊர்கள் வரைபடத்தில் 8 செ.மீ தொலைவு. 2 : 5 = 8 : ? ஆக வேண்டும்.'),
 guess('How far apart are the towns really?', 'ஊர்களுக்கு இடையே உண்மையான தொலைவு?', ['10 km', '16 km', '20 km', '40 km'], 2,
       '8 cm is 4 times 2 cm → 4 × 5 km = <b>20 km</b>.', '8 செ.மீ என்பது 2 செ.மீ-இன் 4 மடங்கு → 4 × 5 = <b>20 கி.மீ</b>.'),
 rule('Two equal ratios form a proportion. The outer numbers multiplied equal the inner numbers multiplied:<br>2 : 5 = 8 : 20 → 2 × 20 = 5 × 8 = 40 ✓', 'இரண்டு சம விகிதங்கள் விகித சமம். வெளி எண்களின் பெருக்கல் = உள் எண்களின் பெருக்கல்:<br>2 : 5 = 8 : 20 → 2 × 20 = 5 × 8 = 40 ✓', 'a : b = c : d  ⇔  a × d = b × c'),
 inp('2, 5, x, 20 are in proportion. Find x.', '2, 5, x, 20 விகித சமத்தில். x = ?', 8, '2 × 20 = 5 × x', '2 × 20 = 5 × x', '40 = 5x → x = 8.', '40 = 5x → x = 8.'),
 inp('Mean proportional of 9 and 16 (the number m with 9 : m = m : 16)?', '9, 16-இன் சராசரி விகித சமம் (9 : m = m : 16)?', 12, 'm × m = 9 × 16', 'm × m = 9 × 16', 'm² = 144 → m = 12.', 'm² = 144 → m = 12.'),
 mcq('x : y = 2 : 1. Find (x² − y²) : (x² + y²).', 'x : y = 2 : 1. (x² − y²) : (x² + y²) = ?', ['5 : 3', '3 : 5', '1 : 3', '3 : 1'], 1,
     'Just put x = 2 and y = 1.', 'x = 2, y = 1 வை.', '(4 − 1) : (4 + 1) = 3 : 5. Also: top is smaller than bottom, so the ratio must be less than 1.', '(4 − 1) : (4 + 1) = 3 : 5.'),
 boss('G4-2024-144')])]

LESSONS = {'sici': SICI, 'ratio': RATIO}
