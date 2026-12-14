# Verified fact tables for pattern-based question generation (stable textbook facts only).
# Each table: title (en/ta), unit, kind ('pairs' -> match/direct/wrong-pair; 'dated' -> chronology too), rows.
T = []
def add(id, unit, part, en, ta, left_en, right_en, rows, kind='pairs'):
    T.append(dict(id=id, unit=unit, part=part, en=en, ta=ta, l=left_en, r=right_en, kind=kind, rows=rows))

add('lit_author','L','A','Tamil works and authors','நூலும் ஆசிரியரும்','Work','Author',[
 ["சிலப்பதிகாரம்","இளங்கோவடிகள்"],["மணிமேகலை","சீத்தலைச் சாத்தனார்"],["சீவகசிந்தாமணி","திருத்தக்கதேவர்"],
 ["பெரியபுராணம்","சேக்கிழார்"],["கம்பராமாயணம்","கம்பர்"],["திருவிளையாடற் புராணம்","பரஞ்சோதி முனிவர்"],
 ["தேம்பாவணி","வீரமாமுனிவர்"],["சீறாப்புராணம்","உமறுப்புலவர்"],["நான்மணிக்கடிகை","விளம்பி நாகனார்"],
 ["இனியவை நாற்பது","பூதஞ்சேந்தனார்"],["திரிகடுகம்","நல்லாதனார்"],["ஆசாரக்கோவை","பெருவாயின் முள்ளியார்"],
 ["முல்லைப்பாட்டு","நப்பூதனார்"],["குயில் பாட்டு","பாரதியார்"],["குடும்ப விளக்கு","பாரதிதாசன்"],
 ["வீரகாவியம்","முடியரசன்"],["மனோன்மணீயம்","பெ. சுந்தரனார்"],["பிரதாப முதலியார் சரித்திரம்","மாயூரம் வேதநாயகம்"],
 ["கரிப்பு மணிகள்","ராஜம் கிருஷ்ணன்"],["திருவிருத்தம்","நம்மாழ்வார்"],["திருப்பாவை","ஆண்டாள்"],
 ["நன்னெறி","துறைமங்கலம் சிவப்பிரகாசர்"],["வெற்றிவேற்கை","அதிவீரராம பாண்டியர்"],["நீதிநெறி விளக்கம்","குமரகுருபரர்"],
])
add('titles','L','A','Titles of Tamil scholars','சிறப்புப் பெயர்கள்','Title','Person',[
 ["தமிழ்த் தாத்தா","உ.வே. சாமிநாதர்"],["புரட்சிக் கவிஞர்","பாரதிதாசன்"],["கவிமணி","தேசிக விநாயகம் பிள்ளை"],
 ["உவமைக் கவிஞர்","சுரதா"],["மக்கள் கவிஞர்","பட்டுக்கோட்டை கல்யாணசுந்தரம்"],["பகுத்தறிவுக் கவிராயர்","உடுமலை நாராயணகவி"],
 ["நாமக்கல் கவிஞர்","வெ. இராமலிங்கம்"],["தனித்தமிழ் இயக்கத் தந்தை","மறைமலை அடிகள்"],["மொழிஞாயிறு","தேவநேயப் பாவாணர்"],
 ["கப்பலோட்டிய தமிழன்","வ.உ. சிதம்பரனார்"],["ரசிகமணி","டி.கே. சிதம்பரநாதர்"],["தமிழ்ப் பதிப்புலகின் தலைமகன்","சி.வை. தாமோதரனார்"],
])
add('young','V','A','Young ones of animals (இளமைப்பெயர்)','இளமைப்பெயர் மரபு','Animal','Young one',[
 ["யானை","கன்று"],["புலி","பறழ்"],["சிங்கம்","குருளை"],["மான்","மறி"],["நாய்","குட்டி"],["பசு","கன்று"],
 ["கோழி","குஞ்சு"],["கிளி","பிள்ளை"],["குதிரை","குட்டி"],["முதலை","பார்ப்பு"],
])
add('sounds','V','A','Animal and bird sounds (ஒலி மரபு)','ஒலி மரபு','Creature','Sound',[
 ["யானை","பிளிறும்"],["சிங்கம்","முழங்கும்"],["புலி","உறுமும்"],["குயில்","கூவும்"],["மயில்","அகவும்"],
 ["ஆந்தை","அலறும்"],["காகம்","கரையும்"],["பாம்பு","சீறும்"],["நாய்","குரைக்கும்"],["கிளி","பேசும்"],["குதிரை","கனைக்கும்"],
])
add('terms','T','A','Technical / administrative terms','கலைச்சொற்கள்','English','Tamil',[
 ["Glacier","பனியாறு"],["Proposal","கருத்துரு"],["Fiction","புனைவு"],["Monopoly control","தனி வல்லாண்மைக் கட்டுப்பாடு"],
 ["Memorandum","குறிப்பாணை"],["Circular","சுற்றறிக்கை"],["Government Order","அரசாணை"],["Density","அடர்த்தி"],
 ["Inflation","பணவீக்கம்"],["Satellite","செயற்கைக்கோள்"],["Vaccine","தடுப்பூசி"],["Possession","உடைமை"],
 ["Pre-censorship","முன் தணிக்கை"],["Irrigation","நீர்ப்பாசனம்"],["Renewable energy","புதுப்பிக்கத்தக்க ஆற்றல்"],["Constitution","அரசியலமைப்பு"],
])
add('excav','T','B','Excavation sites and districts','அகழாய்வுத் தளமும் மாவட்டமும்','Site','District',[
 ["Keezhadi","Sivagangai"],["Adichanallur","Thoothukudi"],["Sivakalai","Thoothukudi"],["Korkai","Thoothukudi"],
 ["Kodumanal","Erode"],["Azhagankulam","Ramanathapuram"],["Mayiladumparai","Krishnagiri"],["Porunthal","Dindigul"],
 ["Gangaikonda Cholapuram","Ariyalur"],["Arikamedu","Puducherry"],
])
add('reformer','T','B','Reformers, papers and works','சீர்திருத்தவாதிகளும் இதழ்களும்','Person','Paper / work',[
 ["Periyar","Kudi Arasu"],["Iyothee Thass","Oru Paisa Tamilan"],["M. Singaravelar","Thozhilalan"],["Thiru.Vi.Ka","Navasakthi"],
 ["Annie Besant","New India"],["Ramalinga Adigal","Thiruvarutpa"],["Jyotiba Phule","Gulamgiri"],["Dadabhai Naoroji","Poverty and Un-British Rule in India"],
 ["Bhagat Singh","Why I am an Atheist"],["Syed Ahmed Khan","Tahdhib-ul-Akhlaq"],
])
add('articles','P','B','Constitution articles','அரசியலமைப்புச் சட்டப்பிரிவுகள்','Article','Subject',[
 ["Art 14","Equality before law"],["Art 17","Abolition of untouchability"],["Art 21","Right to life"],["Art 32","Constitutional remedies (SC writs)"],
 ["Art 226","High Court writs"],["Art 51A","Fundamental duties"],["Art 124","Supreme Court"],["Art 155","Appointment of Governor"],
 ["Art 280","Finance Commission"],["Art 324","Election Commission"],["Art 352","National emergency"],["Art 356","President's rule"],["Art 360","Financial emergency"],
])
add('amend','P','B','Constitutional amendments','அரசியலமைப்புத் திருத்தங்கள்','Amendment','Change',[
 ["42nd (1976)","Fundamental duties; 'socialist, secular'"],["44th (1978)","Property removed from Fundamental Rights"],
 ["52nd (1985)","Anti-defection (10th Schedule)"],["61st (1989)","Voting age 21 → 18"],["73rd (1992)","Panchayati Raj"],
 ["74th (1992)","Municipalities"],["86th (2002)","Right to education (Art 21A)"],["101st (2016)","GST"],
])
add('committees','P','B','Committees in chronological order','குழுக்கள் — காலவரிசை','Committee','Year',[
 ["Balwant Rai Mehta Committee",1957],["Rajamannar Committee",1969],["Ashok Mehta Committee",1977],["Sarkaria Commission",1983],
 ["G.V.K. Rao Committee",1985],["L.M. Singhvi Committee",1986],["Venkatachaliah Commission (NCRWC)",2000],["Punchhi Commission",2007],
],kind='dated')
add('tnfreedom','T','B','Tamil Nadu freedom and reform events','தமிழக விடுதலை & சீர்திருத்த நிகழ்வுகள்','Event','Year',[
 ["Kattabomman hanged at Kayathar",1799],["Marudhu brothers' Jambudweep proclamation",1801],["Theeran Chinnamalai executed",1805],
 ["Vellore Mutiny",1806],["Swadeshi Steam Navigation Company",1906],["Justice Party formed",1916],["First Communal G.O.",1921],
 ["Vaikom Satyagraha begins",1924],["Self-Respect Movement",1925],["Vedaranyam Salt Satyagraha",1930],["Devadasi Abolition Act",1947],
],kind='dated')
add('schemes','E','B','Tamil Nadu welfare schemes','தமிழக நலத்திட்டங்கள்','Scheme','Purpose',[
 ["Pudhumai Penn","₹1,000/month to govt-school girls in higher education"],["Kalaignar Magalir Urimai Thogai","₹1,000/month to women heads of families"],
 ["CM's Breakfast Scheme","Breakfast for govt primary school children"],["Makkalai Thedi Maruthuvam","Doorstep care for non-communicable diseases"],
 ["Vidiyal Payanam","Free town-bus travel for women"],["Illam Thedi Kalvi","Remedial learning near students' homes"],
 ["Naan Mudhalvan","Skill development of students"],["Thiranari Thervu Thittam","Talent search exam for govt-school students"],
])
add('kural','T','B','Thirukkural numbers','திருக்குறள் எண்கள்','Item','Number',[
 ["Total adhikarams",133],["Total kurals",1330],["Aram adhikarams",38],["Porul adhikarams",70],["Inbam adhikarams",25],
 ["Illaraviyal adhikarams",20],["Thuravaraviyal adhikarams",13],["Payiram adhikarams",4],
])
