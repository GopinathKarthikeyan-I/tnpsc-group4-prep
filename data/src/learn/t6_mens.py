from qgen import B, Q, inr, fmt, Fr

TOPIC = dict(
id='mens', icon='📐', toy='mens',
title=B('Mensuration — area & volume','அளவியல் — பரப்பு & கனஅளவு'),
tag=B('Rectangles to cones, with π = 22/7','செவ்வகம் முதல் கூம்பு வரை, π = 22/7'),
why=B('2024 had four mensuration questions (tent canvas, cylinder volume, longest pole, hemisphere), 2022 had two and 2025 a field-book survey. The trick: <b>draw it, label it, then pick the formula</b>. And watch for Pythagorean triples.',
      '2024-இல் நான்கு அளவியல் வினாக்கள் (கூடாரத் துணி, உருளைக் கனஅளவு, நீளமான கம்பம், அரைக்கோளம்), 2022-இல் இரண்டு, 2025-இல் ஒரு நில அளவைப் புத்தகக் கணக்கு. தந்திரம்: <b>வரை, பெயரிடு, பிறகு சூத்திரம் தேர்ந்தெடு</b>. பித்தாகரஸ் மூவெண்களைக் கவனியுங்கள்.'),
sections=[
 dict(h=B('1. Area vs perimeter vs volume','1. பரப்பு vs சுற்றளவு vs கனஅளவு'),
  body=B("""<ul><li><b>Perimeter</b> = the fence around a field (length, in m).</li><li><b>Area</b> = the grass inside the field (square units, m²).</li><li><b>Volume</b> = the water a tank holds (cubic units, m³; 1 m³ = 1,000 litres).</li></ul>
<div class="tip">💡 Units tell you which one is asked. Answer in cm² → area; cm³ → volume. 1 litre = 1,000 cm³.</div>""",
  """<ul><li><b>சுற்றளவு</b> = வயலைச் சுற்றிய வேலி (நீளம், மீ).</li><li><b>பரப்பு</b> = வயலுக்குள் உள்ள புல் (சதுர அலகு, மீ²).</li><li><b>கனஅளவு</b> = தொட்டி கொள்ளும் தண்ணீர் (கன அலகு, மீ³; 1 மீ³ = 1,000 லிட்டர்).</li></ul>
<div class="tip">💡 அலகு எதைக் கேட்கிறது எனச் சொல்லும். செ.மீ² → பரப்பு; செ.மீ³ → கனஅளவு. 1 லிட்டர் = 1,000 செ.மீ³.</div>""")),
 dict(h=B('2. Flat shapes','2. தள வடிவங்கள்'),
  body=B("""<ul><li>Rectangle: area lb, perimeter 2(l + b), diagonal √(l² + b²).</li><li>Square: a², 4a, diagonal a√2.</li><li>Triangle: ½ × base × height. Right triangle: legs are base and height.</li><li>Circle: area πr², circumference 2πr. Semicircle perimeter = πr + 2r.</li><li>Trapezium: ½ (sum of parallel sides) × height.</li></ul>
<div class="eg">A rectangle with one side 5 cm and diagonal 13 cm → other side 12 (5-12-13) → area <b>60 cm²</b> (2022 Q175).</div>""",
  """<ul><li>செவ்வகம்: பரப்பு lb, சுற்றளவு 2(l + b), மூலைவிட்டம் √(l² + b²).</li><li>சதுரம்: a², 4a, மூலைவிட்டம் a√2.</li><li>முக்கோணம்: ½ × அடி × உயரம்.</li><li>வட்டம்: பரப்பு πr², சுற்றளவு 2πr. அரைவட்டச் சுற்றளவு = πr + 2r.</li><li>சரிவகம்: ½ (இணைப் பக்கங்களின் கூட்டல்) × உயரம்.</li></ul>
<div class="eg">ஒரு பக்கம் 5 செ.மீ, மூலைவிட்டம் 13 செ.மீ கொண்ட செவ்வகம் → மற்ற பக்கம் 12 (5-12-13) → பரப்பு <b>60 செ.மீ²</b> (2022 வினா 175).</div>""")),
 dict(h=B('3. Solid shapes','3. திண்ம வடிவங்கள்'),
  body=B("""<table class="t mini"><tr><th>Shape</th><th>Volume</th><th>Surface</th></tr>
<tr><td>Cube (a)</td><td>a³</td><td>6a²</td></tr><tr><td>Cuboid</td><td>lbh</td><td>2(lb + bh + hl)</td></tr>
<tr><td>Cylinder</td><td>πr²h</td><td>CSA 2πrh · TSA 2πr(r + h)</td></tr><tr><td>Cone</td><td>⅓πr²h</td><td>CSA πrl, l = √(r² + h²)</td></tr>
<tr><td>Sphere</td><td>⁴⁄₃πr³</td><td>4πr²</td></tr><tr><td>Hemisphere</td><td>⅔πr³</td><td>CSA 2πr² · TSA 3πr²</td></tr></table>
<div class="eg">Longest pole in a 24 × 18 × 16 m room = √(576 + 324 + 256) = √1156 = <b>34 m</b>.</div>""",
  """<table class="t mini"><tr><th>வடிவம்</th><th>கனஅளவு</th><th>புறப்பரப்பு</th></tr>
<tr><td>கனசதுரம் (a)</td><td>a³</td><td>6a²</td></tr><tr><td>கனச்செவ்வகம்</td><td>lbh</td><td>2(lb + bh + hl)</td></tr>
<tr><td>உருளை</td><td>πr²h</td><td>வளைபரப்பு 2πrh · மொத்தம் 2πr(r + h)</td></tr><tr><td>கூம்பு</td><td>⅓πr²h</td><td>வளைபரப்பு πrl, l = √(r² + h²)</td></tr>
<tr><td>கோளம்</td><td>⁴⁄₃πr³</td><td>4πr²</td></tr><tr><td>அரைக்கோளம்</td><td>⅔πr³</td><td>வளைபரப்பு 2πr² · மொத்தம் 3πr²</td></tr></table>
<div class="eg">24 × 18 × 16 மீ அறையில் நீளமான கம்பம் = √(576 + 324 + 256) = √1156 = <b>34 மீ</b>.</div>""")),
 dict(h=B('4. Pythagorean triples — skip the square root','4. பித்தாகரஸ் மூவெண்கள் — வர்க்கமூலம் வேண்டாம்'),
  body=B("""<p>3-4-5 · 5-12-13 · 8-15-17 · 7-24-25 · 9-40-41 · 20-21-29 — and their multiples (6-8-10, 9-12-15, 10-24-26).</p>
<div class="eg">Conical tent r = 7, h = 24 → slant l = 25 instantly. CSA = 22/7 × 7 × 25 = 550 m². With canvas 4 m wide → length = 550 ÷ 4 = <b>137.5 m</b> (2024 Q136).</div>""",
  """<p>3-4-5 · 5-12-13 · 8-15-17 · 7-24-25 · 9-40-41 · 20-21-29 — அவற்றின் மடங்குகளும் (6-8-10, 9-12-15, 10-24-26).</p>
<div class="eg">கூம்புக் கூடாரம் r = 7, h = 24 → சாய்வு l = 25 உடனே. வளைபரப்பு = 22/7 × 7 × 25 = 550 மீ². 4 மீ அகலத் துணி → நீளம் = 550 ÷ 4 = <b>137.5 மீ</b> (2024 வினா 136).</div>""")),
 dict(h=B('5. When a side changes','5. பக்கம் மாறும்போது'),
  body=B("""<ul><li>Double the radius → area ×4, volume ×8.</li><li>Increase each side of a square by 10% → area +21% (10 + 10 + 1).</li><li>Area scales with the <b>square</b>, volume with the <b>cube</b>.</li></ul>""",
  """<ul><li>ஆரத்தை இரட்டிப்பாக்கினால் → பரப்பு ×4, கனஅளவு ×8.</li><li>சதுரத்தின் பக்கம் 10% கூடினால் → பரப்பு +21% (10 + 10 + 1).</li><li>பரப்பு <b>வர்க்கமாகவும்</b>, கனஅளவு <b>கனமாகவும்</b> மாறும்.</li></ul>"""))],
formulas=[
 dict(f='Rectangle: lb, 2(l + b)', d=B('Area, perimeter','பரப்பு, சுற்றளவு')),
 dict(f='Triangle: ½ bh', d=B('Area','பரப்பு')),
 dict(f='Circle: πr², 2πr', d=B('Area, circumference (π = 22/7)','பரப்பு, சுற்றளவு (π = 22/7)')),
 dict(f='Cuboid diagonal √(l² + b² + h²)', d=B('Longest rod in a room','அறையில் நீளமான கம்பி')),
 dict(f='Cylinder: πr²h, 2πrh', d=B('Volume, curved surface','கனஅளவு, வளைபரப்பு')),
 dict(f='Cone: ⅓πr²h, πrl', d=B('Volume, curved surface; l = √(r² + h²)','கனஅளவு, வளைபரப்பு')),
 dict(f='Sphere: ⁴⁄₃πr³, 4πr²', d=B('Volume, surface','கனஅளவு, புறப்பரப்பு')),
 dict(f='1 m³ = 1,000 L', d=B('Capacity','கொள்ளளவு'))],
ways=[
 dict(q=B('A rectangle has one side 5 cm and diagonal 13 cm. Find its area.','ஒரு செவ்வகத்தின் ஒரு பக்கம் 5 செ.மீ, மூலைவிட்டம் 13 செ.மீ. பரப்பு?'), ans=B('60 cm²','60 செ.மீ²'),
  ways=[dict(name=B('Pythagoras','பித்தாகரஸ்'), steps=B('<p>Other side = √(169 − 25) = √144 = 12.</p><p>Area = 5 × 12 = 60.</p>','<p>மற்ற பக்கம் = √(169 − 25) = 12.</p><p>பரப்பு = 60.</p>')),
        dict(name=B('Triple','மூவெண்'), steps=B('<p>5, ?, 13 → the 5-12-13 triple → 12.</p><p>5 × 12 = 60.</p>','<p>5, ?, 13 → 5-12-13 → 12.</p><p>5 × 12 = 60.</p>')),
        dict(name=B('Eliminate','நீக்கு'), steps=B('<p>Area = 5 × (other side) → must be a multiple of 5; and the other side is less than 13 → area < 65. Only 60 fits.</p>','<p>பரப்பு = 5 × மற்ற பக்கம் → 5-இன் மடங்கு, 65-ஐ விடக் குறைவு → 60.</p>'))]),
 dict(q=B('Longest pole that fits in a room 24 m × 18 m × 16 m.','24 × 18 × 16 மீ அறையில் வைக்கக்கூடிய நீளமான கம்பம்.'), ans=B('34 m','34 மீ'),
  ways=[dict(name=B('Formula','சூத்திரம்'), steps=B('<p>√(24² + 18² + 16²) = √(576 + 324 + 256) = √1156 = 34.</p>','<p>√(576 + 324 + 256) = √1156 = 34.</p>')),
        dict(name=B('Two triples','இரண்டு மூவெண்கள்'), steps=B('<p>Floor diagonal: 18-24 → 30 (6 × 3-4-5).</p><p>Then 16-30 → 34 (2 × 8-15-17).</p>','<p>தரை மூலைவிட்டம்: 18-24 → 30.</p><p>பிறகு 16-30 → 34.</p>')),
        dict(name=B('Bounds','எல்லை'), steps=B('<p>The pole must be longer than the longest side (24) and shorter than the sum 58; √1156 ends in 4 or 6 → 34.</p>','<p>கம்பம் 24-ஐ விட நீளம்; 1156-இன் வர்க்கமூலம் 4 அல்லது 6-இல் முடியும் → 34.</p>'))]),
 dict(q=B('A conical tent has radius 7 m and height 24 m. How many metres of 4 m wide canvas are needed?','கூம்புக் கூடாரம் ஆரம் 7 மீ, உயரம் 24 மீ. 4 மீ அகலத் துணி எத்தனை மீட்டர் தேவை?'), ans=B('137.5 m','137.5 மீ'),
  ways=[dict(name=B('Step by step','படிப்படியாக'), steps=B('<p>l = √(49 + 576) = 25.</p><p>CSA = πrl = 22/7 × 7 × 25 = 550 m².</p><p>Length = 550 ÷ 4 = 137.5.</p>','<p>l = 25. வளைபரப்பு = 550 மீ².</p><p>நீளம் = 550 ÷ 4 = 137.5.</p>')),
        dict(name=B('Triple shortcut','மூவெண் குறுக்குவழி'), steps=B('<p>7-24-25 → l = 25 with no work. 22 × 25 = 550 (the 7 cancels).</p>','<p>7-24-25 → l = 25. 22 × 25 = 550.</p>')),
        dict(name=B('Unit check','அலகுச் சோதனை'), steps=B('<p>Canvas area ÷ width = length. Any option equal to 550 is the area, not the length — trap.</p>','<p>துணிப் பரப்பு ÷ அகலம் = நீளம். 550 என்பது பரப்பு — பொறி.</p>'))])],
examples=[
 dict(q=B('Area of a rectangle with sides (3x + 2) and (3x − 2), x = 20.','(3x + 2), (3x − 2) பக்கங்கள், x = 20. பரப்பு?'), steps=[B('(3x + 2)(3x − 2) = 9x² − 4','(3x + 2)(3x − 2) = 9x² − 4'),B('9 × 400 − 4','9 × 400 − 4')], ans=B('3,596 sq. units','3,596 ச.அ')),
 dict(q=B('Circumference of a circle of radius 14 cm.','ஆரம் 14 செ.மீ வட்டத்தின் சுற்றளவு.'), steps=[B('2πr = 2 × 22/7 × 14','2πr = 2 × 22/7 × 14')], ans=B('88 cm','88 செ.மீ')),
 dict(q=B('Volume of a cylinder: base area 500 m², height 4 m.','உருளை: அடிப்பரப்பு 500 மீ², உயரம் 4 மீ. கனஅளவு?'), steps=[B('Volume = base area × height','கனஅளவு = அடிப்பரப்பு × உயரம்')], ans=B('2,000 m³','2,000 மீ³')),
 dict(q=B('Volume of a sphere of radius 21 cm.','ஆரம் 21 செ.மீ கோளத்தின் கனஅளவு.'), steps=[B('⁴⁄₃ × 22/7 × 21³','⁴⁄₃ × 22/7 × 21³'),B('= 4 × 22 × 21 × 21 × 21 ÷ 21 = 4 × 22 × 441','= 4 × 22 × 441')], ans=B('38,808 cm³','38,808 செ.மீ³')),
 dict(q=B('How many great circles can a hemisphere have?','ஓர் அரைக்கோளத்துக்கு எத்தனை பெருவட்டங்கள்?'), steps=[B('A great circle passes through the centre; a hemisphere is cut along exactly one','பெருவட்டம் மையம் வழியாகச் செல்லும்; அரைக்கோளம் ஒன்றின் வழியாகவே வெட்டப்படுகிறது')], ans=B('1','1')),
 dict(q=B('A square\'s side increases by 10%. Area increases by?','சதுரத்தின் பக்கம் 10% கூடினால் பரப்பு எத்தனை % கூடும்?'), steps=[B('10 + 10 + (10 × 10)/100','10 + 10 + 1')], ans=B('21%','21%'))],
past=['G4-2022-123','G4-2022-175','G4-2024-136','G4-2024-142','G4-2024-143','G4-2024-147','G4-2025-189'],
traps=[B('Curved surface vs total surface — the question word decides.','வளைபரப்பு vs மொத்தப் புறப்பரப்பு — வினாச் சொல்லே முடிவு செய்யும்.'),
 B('Diameter given? Halve it before using r.','விட்டம் கொடுத்தால் r-க்கு முன் பாதியாக்குங்கள்.'),
 B('Cone uses slant height l for surface but vertical height h for volume.','கூம்பு: புறப்பரப்புக்கு சாய்வு உயரம் l, கனஅளவுக்கு செங்குத்து உயரம் h.'),
 B('Mixed units (cm and m) — convert first. 1 m² = 10,000 cm².','அலகுகள் கலந்தால் முதலில் மாற்றுங்கள். 1 மீ² = 10,000 செ.மீ².'),
 B('Canvas/ribbon length = area ÷ width, not the area itself.','துணி நீளம் = பரப்பு ÷ அகலம், பரப்பு அல்ல.')],
cheat=[B('Triples: 3-4-5, 5-12-13, 8-15-17, 7-24-25, 9-40-41.','மூவெண்கள்: 3-4-5, 5-12-13, 8-15-17, 7-24-25, 9-40-41.'),
 B('Circle: πr², 2πr · r = 7 → area 154, circumference 44.','வட்டம்: πr², 2πr · r = 7 → பரப்பு 154, சுற்றளவு 44.'),
 B('Cuboid lbh, 2(lb + bh + hl), diagonal √(l² + b² + h²).','கனச்செவ்வகம் lbh, 2(lb + bh + hl), மூலைவிட்டம் √(l² + b² + h²).'),
 B('Cylinder πr²h, CSA 2πrh · Cone ⅓πr²h, CSA πrl.','உருளை πr²h, 2πrh · கூம்பு ⅓πr²h, πrl.'),
 B('Sphere ⁴⁄₃πr³, 4πr² · Hemisphere ⅔πr³, TSA 3πr².','கோளம் ⁴⁄₃πr³, 4πr² · அரைக்கோளம் ⅔πr³, 3πr².'),
 B('Scale factor k → area k², volume k³.','அளவுக் காரணி k → பரப்பு k², கனஅளவு k³.'),
 B('1 m³ = 1,000 L; 1 L = 1,000 cm³.','1 மீ³ = 1,000 லி; 1 லி = 1,000 செ.மீ³.')])

def questions():
    g = Q('mens', 606)
    pi = Fr(22, 7)
    U = lambda v, u: f'{fmt(v)} {u}'
    def add(q, qt, right, wrong, u, ut, x, xt, e='', et='', lvl=1):
        g.add('A', q, qt, U(right, u), [U(w, u) for w in wrong], x, xt, e, et, ot=[U(right, ut)] + [U(w, ut) for w in wrong], lvl=lvl)
    for l, b in [(12, 5), (15, 8), (24, 7)]:
        add(f'Area of a rectangle with length {l} cm and breadth {b} cm is', f'நீளம் {l} செ.மீ, அகலம் {b} செ.மீ செவ்வகத்தின் பரப்பு', l*b, [2*(l+b), l*b*2, l+b+l*b//10], 'cm²', 'செ.மீ²', f'{l} × {b} = {l*b}.', f'{l} × {b} = {l*b}.', 'Perimeter 2(l + b) is the trap.', 'சுற்றளவு 2(l + b) பொறி.')
    for side, diag, other in [(5, 13, 12), (8, 17, 15), (6, 10, 8)]:
        add(f'A rectangle has one side {side} cm and diagonal {diag} cm. Its area is', f'செவ்வகத்தின் ஒரு பக்கம் {side} செ.மீ, மூலைவிட்டம் {diag} செ.மீ. பரப்பு', side*other, [side*diag, side*other + 14, (side+diag)*2], 'cm²', 'செ.மீ²',
            f'Other side = √({diag}² − {side}²) = {other} → {side} × {other} = {side*other}.', f'மற்ற பக்கம் = {other} → {side*other}.', f'{side}-{other}-{diag} is a Pythagorean triple.', f'{side}-{other}-{diag} பித்தாகரஸ் மூவெண்.', lvl=2)
    for r in [7, 14, 21]:
        add(f'Area of a circle of radius {r} cm is (π = 22/7)', f'ஆரம் {r} செ.மீ வட்டத்தின் பரப்பு (π = 22/7)', pi*r*r, [2*pi*r, pi*r*r*2, pi*r*r/2], 'cm²', 'செ.மீ²', f'22/7 × {r} × {r} = {fmt(pi*r*r)}.', f'22/7 × {r}² = {fmt(pi*r*r)}.', 'Circumference 2πr is the trap.', 'சுற்றளவு 2πr பொறி.')
    for r in [14, 35]:
        add(f'Circumference of a circle of radius {r} cm is (π = 22/7)', f'ஆரம் {r} செ.மீ வட்டத்தின் சுற்றளவு (π = 22/7)', 2*pi*r, [pi*r*r, pi*r, 2*pi*r + r], 'cm', 'செ.மீ', f'2 × 22/7 × {r} = {fmt(2*pi*r)}.', f'2πr = {fmt(2*pi*r)}.')
    for b, h in [(10, 6), (14, 9)]:
        add(f'Area of a triangle with base {b} cm and height {h} cm is', f'அடி {b} செ.மீ, உயரம் {h} செ.மீ முக்கோணத்தின் பரப்பு', Fr(b*h, 2), [b*h, b+h, Fr(b*h, 2)+b], 'cm²', 'செ.மீ²', f'½ × {b} × {h} = {fmt(Fr(b*h,2))}.', f'½ × {b} × {h} = {fmt(Fr(b*h,2))}.', 'Forgetting the ½ gives the trap answer.', '½-ஐ மறந்தால் பொறி.')
    add('The longest pole that can be placed in a room 24 m × 18 m × 16 m is', '24 மீ × 18 மீ × 16 மீ அறையில் வைக்கக்கூடிய நீளமான கம்பம்', 34, [30, 36, 58], 'm', 'மீ', '√(576 + 324 + 256) = √1156 = 34.', '√1156 = 34.', 'It must exceed 24; 30 is only the floor diagonal.', '24-ஐ விட அதிகம்; 30 தரை மூலைவிட்டம் மட்டும்.', lvl=2)
    add('Volume of a cylinder with base area 500 m² and height 4 m is', 'அடிப்பரப்பு 500 மீ², உயரம் 4 மீ உருளையின் கனஅளவு', 2000, [125, 504, 6000], 'm³', 'மீ³', 'Volume = base area × height = 2,000.', 'கனஅளவு = அடிப்பரப்பு × உயரம் = 2,000.')
    for r, h in [(7, 10), (14, 5)]:
        add(f'Volume of a cylinder of radius {r} cm and height {h} cm is', f'ஆரம் {r} செ.மீ, உயரம் {h} செ.மீ உருளையின் கனஅளவு', pi*r*r*h, [2*pi*r*h, pi*r*r*h/3, pi*r*h], 'cm³', 'செ.மீ³', f'22/7 × {r}² × {h} = {fmt(pi*r*r*h)}.', f'πr²h = {fmt(pi*r*r*h)}.', '⅓ belongs to the cone.', '⅓ கூம்புக்கு உரியது.', lvl=2)
    add('Curved surface area of a cylinder of radius 7 cm and height 10 cm is', 'ஆரம் 7 செ.மீ, உயரம் 10 செ.மீ உருளையின் வளைபரப்பு', 440, [1540, 748, 220], 'cm²', 'செ.மீ²', '2 × 22/7 × 7 × 10 = 440.', '2πrh = 440.', 'TSA would add 2πr² (308) → 748 is the trap.', 'மொத்தப் பரப்பு 748 — பொறி.', lvl=2)
    add('A conical tent has radius 7 m and height 24 m. Length of 4 m wide canvas needed?', 'கூம்புக் கூடாரம் ஆரம் 7 மீ, உயரம் 24 மீ. 4 மீ அகலத் துணியின் நீளம்?', Fr(275, 2), [550, Fr(132, 1), 154], 'm', 'மீ', 'l = 25; CSA = 22/7 × 7 × 25 = 550 → 550 ÷ 4 = 137.5.', 'l = 25; 550 ÷ 4 = 137.5.', '550 is the area — divide by width.', '550 பரப்பு — அகலத்தால் வகு.', lvl=3)
    add('Slant height of a cone with radius 5 cm and height 12 cm is', 'ஆரம் 5 செ.மீ, உயரம் 12 செ.மீ கூம்பின் சாய்வு உயரம்', 13, [17, 7, 15], 'cm', 'செ.மீ', '√(25 + 144) = 13.', '√169 = 13.', '5-12-13 triple.', '5-12-13 மூவெண்.')
    add('Volume of a cone of radius 7 cm and height 12 cm is', 'ஆரம் 7 செ.மீ, உயரம் 12 செ.மீ கூம்பின் கனஅளவு', 616, [1848, 308, 924], 'cm³', 'செ.மீ³', '⅓ × 22/7 × 49 × 12 = 616.', '⅓πr²h = 616.', '1,848 forgets the ⅓.', '1,848 — ⅓-ஐ மறந்தது.', lvl=2)
    add('Volume of a sphere of radius 21 cm is', 'ஆரம் 21 செ.மீ கோளத்தின் கனஅளவு', 38808, [5544, 19404, 9702], 'cm³', 'செ.மீ³', '⁴⁄₃ × 22/7 × 9261 = 38,808.', '⁴⁄₃πr³ = 38,808.', '5,544 is the surface area 4πr²; 19,404 is the hemisphere.', '5,544 புறப்பரப்பு; 19,404 அரைக்கோளம்.', lvl=3)
    add('Total surface area of a cube of side 6 cm is', 'பக்கம் 6 செ.மீ கனசதுரத்தின் மொத்தப் புறப்பரப்பு', 216, [36, 144, 72], 'cm²', 'செ.மீ²', '6a² = 6 × 36 = 216.', '6a² = 216.', '216 is also 6³ (the volume) — coincidence for a = 6 only.', 'a = 6-க்கு மட்டும் 6a² = a³.')
    add('A tank 2 m × 1.5 m × 1 m holds how many litres?', '2 மீ × 1.5 மீ × 1 மீ தொட்டி எத்தனை லிட்டர் கொள்ளும்?', 3000, [300, 30000, 3], 'litres', 'லிட்டர்', '3 m³ × 1,000 = 3,000 L.', '3 மீ³ × 1,000 = 3,000 லி.', lvl=2)
    g.add('A', 'If the radius of a circle is doubled, its area becomes', 'வட்டத்தின் ஆரம் இரட்டிப்பானால் பரப்பு', '4 times', ['2 times', '8 times', '3 times'], 'Area ∝ r² → 2² = 4.', 'பரப்பு ∝ r² → 4 மடங்கு.', ot=['4 மடங்கு','2 மடங்கு','8 மடங்கு','3 மடங்கு'], lvl=2)
    g.add('A', 'How many great circles can a hemisphere have?', 'ஓர் அரைக்கோளத்துக்கு எத்தனை பெருவட்டங்கள் இருக்க முடியும்?', '1', ['2', 'Infinitely many', '0'], 'Only the flat face boundary passes through the centre.', 'தட்டையான முகத்தின் விளிம்பு மட்டுமே மையம் வழியே.', ot=['1','2','எண்ணற்றவை','0'], lvl=2)
    g.add('A', 'Area of a rectangle whose length is (3x + 2) and breadth (3x − 2) units when x = 20', '(3x + 2) நீளம், (3x − 2) அகலம், x = 20 எனில் செவ்வகப் பரப்பு', '3,596 sq. units', ['3,956 sq. units', '4,256 sq. units', '5,356 sq. units'],
          '9x² − 4 = 3,596.', '9x² − 4 = 3,596.', '62 × 58 ends in 6 and is just under 60² = 3,600.', '62 × 58, 6-இல் முடியும், 3,600-க்குச் சற்றுக் குறைவு.', ot=['3,596 ச.அ','3,956 ச.அ','4,256 ச.அ','5,356 ச.அ'], lvl=2)
    return g.rows
