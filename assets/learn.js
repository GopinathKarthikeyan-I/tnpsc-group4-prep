/* Aptitude Guide — bilingual topic guides, playful toys, quizzes and progress.
   Depends on globals from app.js: $, $$, esc, lang, BANK, qHTML, reveal, isRight, store, shuffle, unitName. */
(function(){
const A = window.APP; const {$,$$,esc,qHTML,reveal,isRight,store,shuffle} = A;
const T = o => o==null ? '' : (typeof o==='string' ? o : (A.lang==='ta' ? (o.ta||o.en) : (o.en||o.ta)));
const U = (en,ta) => A.lang==='ta' ? ta : en;
let IDX = null; const CACHE = {};
const prog = () => store.get('apt', {}); const saveProg = p => store.set('apt', p);
const stars = n => '★'.repeat(n) + '☆'.repeat(3-n);
const kili = (msg, mood='') => `<div class="kili ${mood}"><span class="bird" aria-hidden="true">🦜</span><div class="bubble"><b>${U('Kanakku Kili','கணக்குக் கிளி')}:</b> ${msg}</div></div>`;

async function loadIdx(){ if(!IDX) IDX = await fetch('assets/data/learn/index.json').then(r=>r.json()); return IDX; }
async function loadTopic(id){ if(!CACHE[id]) CACHE[id] = await fetch(`assets/data/learn/${id}.json`).then(r=>r.json()); return CACHE[id]; }

/* ---------- topic list ---------- */
async function renderHome(){
  const box = $('#learnBody'); const idx = await loadIdx(); const p = prog();
  const xp = Object.values(p).reduce((s,t)=>s+(t.xp||0),0);
  const done = idx.filter(t=>(p[t.id]||{}).stars>=1).length;
  const level = xp<100?U('Beginner','தொடக்க நிலை'):xp<300?U('Explorer','ஆர்வலர்'):xp<600?U('Solver','தீர்வாளர்'):U('Champion','வெற்றியாளர்');
  box.innerHTML = `
  <div class="lhero">
    <div><h1>${U('Aptitude made easy','திறனறிவு — எளிய வழியில்')}</h1>
    <p class="lead">${U('Learn each topic from zero, see three ways to solve every type, play with the numbers, then win stars in the quiz. Every guide is in English and Tamil — use the language button at the top.','ஒவ்வொரு தலைப்பையும் அடிப்படையிலிருந்து கற்று, ஒவ்வொரு வகைக் கணக்கையும் மூன்று வழிகளில் தீர்க்கப் பழகி, எண்களுடன் விளையாடி, வினாடி வினாவில் நட்சத்திரங்களை வெல்லுங்கள். அனைத்தும் தமிழிலும் ஆங்கிலத்திலும் உள்ளன — மேலே உள்ள மொழிப் பொத்தானைப் பயன்படுத்துங்கள்.')}</p></div>
    <div class="card xpcard"><div class="big">${xp}</div><div>XP · ${level}</div><div class="muted">${done}/${idx.length} ${U('topics with a star','தலைப்புகளில் நட்சத்திரம்')}</div></div>
  </div>
  ${kili(U('Start with <b>Number basics</b> if percentages and fractions feel shaky — every other topic stands on it. Aptitude + reasoning is about 25 of the 100 GS questions: that is 37.5 easy marks!','சதவீதம், பின்னம் தடுமாறினால் <b>எண் அடிப்படைகள்</b> பகுதியிலிருந்து தொடங்குங்கள் — மற்ற எல்லாத் தலைப்புகளும் அதன் மேல்தான் நிற்கின்றன. பொது அறிவு 100 வினாக்களில் சுமார் 25 திறனறிவு, காரணவியல் — அதாவது 37.5 எளிய மதிப்பெண்கள்!'))}
  <div class="tgrid">${idx.map((t,i)=>{ const s=(p[t.id]||{}).stars||0; return `
    <a class="card tcard" href="#learn?t=${t.id}">
      <div class="ticon">${t.icon}</div><div class="tnum">${U('Step','படி')} ${i+1}</div>
      <h3>${esc(T(t.title))}</h3><p class="muted">${esc(T(t.tag))}</p>
      <div class="tfoot"><span class="stars">${stars(s)}</span><span class="muted">${t.nl?`🚀 ${t.nl} ${U('lessons','பாடங்கள்')} · `:''}${t.nq} ${U('Q','வினா')}</span></div></a>`; }).join('')}</div>`;
}

/* ---------- topic page ---------- */
const TABS = [['learn','📖','Learn','கற்க'],['ways','🔀','3 ways','3 வழிகள்'],['examples','✏️','Examples','எடுத்துக்காட்டு'],['play','🎮','Play','விளையாடு'],['past','📜','Real TNPSC','உண்மை வினாக்கள்'],['quiz','🏆','Quiz','வினாடி வினா'],['cheat','📌','Cheat sheet','சுருக்கக் குறிப்பு']];
async function renderTopic(id, tab, li){
  const box = $('#learnBody'); const t = await loadTopic(id); const idx = await loadIdx();
  const i = idx.findIndex(x=>x.id===id); const nxt = idx[i+1];
  const hasL = !!(t.lessons && t.lessons.length && window.LESSON); tab = tab || (hasL ? 'lessons' : 'learn'); const s=(prog()[id]||{}).stars||0;
  const tabs = hasL ? [['lessons','🚀','Lessons','பாடங்கள்'], ...TABS.map(x=>x[0]==='learn'?['learn','📖','Read','படிக்க']:x)] : TABS;
  box.innerHTML = `<p><a href="#learn">← ${U('All topics','அனைத்துத் தலைப்புகள்')}</a></p>
   <div class="thead"><span class="ticon">${t.icon}</span><div><h1>${esc(T(t.title))}</h1><p class="muted">${esc(T(t.tag))} · <span class="stars">${stars(s)}</span></p></div></div>
   <div class="tabs">${tabs.map(([k,ic,en,ta])=>`<a class="${k===tab||(k==='lessons'&&tab==='lesson')?'on':''}" href="#learn?t=${id}&v=${k}">${ic} ${U(en,ta)}</a>`).join('')}</div>
   <div id="tbody"></div>
   ${nxt?`<p class="nexttopic"><a class="btn ghost" href="#learn?t=${nxt.id}">${U('Next topic','அடுத்த தலைப்பு')}: ${nxt.icon} ${esc(T(nxt.title))} →</a></p>`:''}`;
  const b = $('#tbody');
  if(tab==='lessons') LESSON.path(t, b);
  if(tab==='lesson') LESSON.play(t, +li||0, b);
  if(tab==='learn') b.innerHTML = (t.why?kili(T(t.why)):'') + t.sections.map(s=>`<div class="card lsec"><h2>${T(s.h)}</h2>${T(s.body)}</div>`).join('')
      + `<div class="card"><h2>${U('Formula card','சூத்திர அட்டை')}</h2><table class="ftab">${t.formulas.map(f=>`<tr><td class="fx">${f.f}</td><td>${T(f.d)}</td></tr>`).join('')}</table></div>`;
  if(tab==='ways') b.innerHTML = kili(U('Same question, different roads. Pick the one that feels fastest to <i>you</i> — and use another one to double-check.','ஒரே கணக்கு, வெவ்வேறு பாதைகள். உங்களுக்கு வேகமாகத் தோன்றும் வழியைத் தேர்ந்தெடுங்கள் — சரிபார்க்க இன்னொரு வழியைப் பயன்படுத்துங்கள்.'))
      + t.ways.map((w,n)=>`<div class="card"><div class="qno">${U('Problem','கணக்கு')} ${n+1}</div><p class="q">${T(w.q)}</p>
        <div class="wgrid">${w.ways.map((m,k)=>`<div class="way"><h3>${['①','②','③','④'][k]} ${T(m.name)}</h3>${T(m.steps)}</div>`).join('')}</div>
        <p class="ans">✅ ${U('Answer','விடை')}: <b>${T(w.ans)}</b></p></div>`).join('');
  if(tab==='examples'){ b.innerHTML = kili(U('Try each one yourself first. Then open the steps one at a time — stop when you can finish it on your own.','முதலில் நீங்களே முயலுங்கள். பிறகு படிகளை ஒவ்வொன்றாகத் திறங்கள் — மீதியை நீங்களே முடிக்க முடிந்தால் நிறுத்துங்கள்.'))
      + t.examples.map((e,n)=>`<div class="card ex" data-n="${n}"><div class="qno">${['🟢','🟢','🟡','🟡','🔴','🔴','🔴','🔴'][n]||'🔴'} ${U('Example','எடுத்துக்காட்டு')} ${n+1}</div><p class="q">${T(e.q)}</p>
        <ol class="steps">${e.steps.map(s=>`<li hidden>${T(s)}</li>`).join('')}</ol>
        <p class="ans" hidden>✅ <b>${T(e.ans)}</b></p>
        <button class="btn ghost sm nextstep">${U('Show next step','அடுத்த படி')}</button></div>`).join('');
    b.querySelectorAll('.ex').forEach(c=>{ const btn=c.querySelector('.nextstep'); btn.onclick=()=>{ const h=c.querySelector('.steps li[hidden]'); if(h){h.hidden=false; if(!c.querySelector('.steps li[hidden]')){ c.querySelector('.ans').hidden=false; btn.remove(); }} }; }); }
  if(tab==='play'){ b.innerHTML = `<div class="card toy" id="toy"></div>`; (TOYS[t.toy]||(()=>{}))($('#toy')); }
  if(tab==='past'){ const qs=(t.past||[]).map(i=>A.BANK.find(q=>q.id===i)).filter(Boolean);
    b.innerHTML = kili(U(`These ${qs.length} questions came in real Group 4 papers. Use the methods you just learnt — every one has the official answer, explanation and elimination steps.`,`இந்த ${qs.length} வினாக்கள் உண்மையான குரூப் 4 தேர்வுகளில் வந்தவை. இப்போது கற்ற வழிகளைப் பயன்படுத்துங்கள் — ஒவ்வொன்றுக்கும் அதிகாரப்பூர்வ விடை, விளக்கம், நீக்கும் முறை உள்ளன.`)) + '<div id="pastlist"></div>';
    qs.forEach((q,n)=>{ const c=document.createElement('div'); c.className='card qcard'; c.innerHTML=qHTML(q,n+1); c.querySelectorAll('.opt').forEach(x=>x.onclick=()=>reveal(c,q,x.dataset.k)); $('#pastlist').appendChild(c); }); }
  if(tab==='quiz') startQuiz(id, b);
  if(tab==='cheat') b.innerHTML = `<div class="card cheat"><h2>📌 ${esc(T(t.title))} — ${U('one-page revision','ஒரு பக்க மீள்பார்வை')}</h2><ul>${t.cheat.map(c=>`<li>${T(c)}</li>`).join('')}</ul>
      <h3>⚠️ ${U('Traps TNPSC sets','TNPSC வைக்கும் பொறிகள்')}</h3><ul>${t.traps.map(c=>`<li>${T(c)}</li>`).join('')}</ul></div>
      <p><button class="btn ghost" onclick="window.print()">🖨️ ${U('Print / save as PDF','அச்சிடு / PDF ஆகச் சேமி')}</button></p>`;
}

/* ---------- quiz with stars ---------- */
function startQuiz(id, b){
  const all = A.BANK.filter(q=>q.tp===id).sort((a,b)=>(a.lvl||1)-(b.lvl||1)); if(!all.length){ b.innerHTML='<p class="card">…</p>'; return; }
  b.innerHTML = kili(U(`${all.length} questions, easy to hard. One at a time — read the explanation even when you are right. 60% gets ★, 80% ★★, 92% ★★★.`,`${all.length} வினாக்கள், எளிதிலிருந்து கடினம் வரை. ஒவ்வொன்றாக — சரியாகச் செய்தாலும் விளக்கத்தைப் படியுங்கள். 60% → ★, 80% → ★★, 92% → ★★★.`))
    + `<div class="card"><div class="qbar"><div id="qfill"></div></div><div id="qstat" class="muted"></div><div id="qcard"></div></div>`;
  let n=0, right=0, streak=0;
  const show = () => {
    $('#qfill').style.width = (n/all.length*100)+'%'; $('#qstat').textContent = `${n+1}/${all.length} · ✔ ${right}${streak>=3?' · 🔥 '+streak:''}`;
    const q = all[n], c = $('#qcard'); c.innerHTML = qHTML(q, n+1);
    c.querySelectorAll('.opt').forEach(x=>x.onclick=()=>{ const ok=isRight(q,x.dataset.k); if(ok){right++;streak++;} else streak=0; reveal(c,q,x.dataset.k);
      const praise = ok ? (streak>=5?U('Unstoppable! 🔥','நிறுத்த முடியாது! 🔥'):streak>=3?U('Hat-trick! 🎯','ஹாட்ரிக்! 🎯'):U('Correct! 👏','சரி! 👏')) : U('Not this time — read the steps below, then move on. 💪','இந்த முறை இல்லை — கீழே உள்ள படிகளைப் படித்து அடுத்ததுக்குச் செல்லுங்கள். 💪');
      c.insertAdjacentHTML('beforeend', `<div class="praise ${ok?'ok':'no'}">${praise}</div><button class="btn qnext">${n+1<all.length?U('Next →','அடுத்து →'):U('See my stars ⭐','என் நட்சத்திரங்கள் ⭐')}</button>`);
      c.querySelector('.qnext').onclick=()=>{ n++; n<all.length?show():finish(); }; });
  };
  const finish = () => { const pct=Math.round(right/all.length*100); const s=pct>=92?3:pct>=80?2:pct>=60?1:0;
    const p=prog(); const old=p[id]||{stars:0,xp:0,best:0}; const gain=right*2+(s>old.stars?(s-old.stars)*20:0);
    p[id]={stars:Math.max(old.stars,s), xp:(old.xp||0)+gain, best:Math.max(old.best||0,pct)}; saveProg(p);
    $('#qfill').style.width='100%'; $('#qstat').textContent='';
    $('#qcard').innerHTML = `<div class="result"><div class="bigstars">${stars(s)}</div><div class="score">${right}/${all.length} <small class="muted">(${pct}%)</small></div><p>+${gain} XP</p>
      ${kili(s===3?U('Master level! Teach this to a friend — that locks it in for good.','முழுத் தேர்ச்சி! இதை ஒரு நண்பருக்குச் சொல்லிக்கொடுங்கள் — அது நிரந்தரமாக நினைவில் நிற்கும்.'):s>=1?U('Good going! Re-read the Cheat sheet and try again for more stars.','நன்று! சுருக்கக் குறிப்பை மீண்டும் படித்து, கூடுதல் நட்சத்திரங்களுக்கு மீண்டும் முயலுங்கள்.'):U('No worries — go back to “3 ways” and “Examples”, then retry. Every champion started here.','கவலை வேண்டாம் — “3 வழிகள்”, “எடுத்துக்காட்டு” பகுதிகளுக்குச் சென்று மீண்டும் முயலுங்கள். ஒவ்வொரு வெற்றியாளரும் இங்கிருந்துதான் தொடங்கினார்.'), s===3?'party':'')}
      <button class="btn" id="qagain">${U('Try again','மீண்டும் முயல்')}</button></div>`;
    if(s===3) confetti(); $('#qagain').onclick=()=>startQuiz(id,b); };
  show();
}
function confetti(){ const d=document.createElement('div'); d.className='confetti'; d.innerHTML=Array.from({length:40},(_,i)=>`<i style="left:${Math.random()*100}%;animation-delay:${Math.random()*0.6}s;background:hsl(${i*37%360},80%,55%)"></i>`).join(''); document.body.appendChild(d); setTimeout(()=>d.remove(),2600); }

/* ---------- toys ---------- */
const num = (v,d=2) => { const r=Math.round(v*10**d)/10**d; return r.toLocaleString('en-IN'); };
const slider = (id,label,min,max,step,val,unit='') => `<label class="sl">${label} <b id="${id}v">${val}${unit}</b><input type="range" id="${id}" min="${min}" max="${max}" step="${step}" value="${val}"></label>`;
const gcd=(a,b)=>b?gcd(b,a%b):a, lcm=(a,b)=>a/gcd(a,b)*b;
function factor(n){ const f=[]; for(let p=2;p*p<=n;p++) while(n%p===0){f.push(p);n/=p;} if(n>1) f.push(n); return f; }

const TOYS = {
basics(el){ // fraction <-> percent speed game
  const pairs=[['1/2','50%'],['1/3','33⅓%'],['2/3','66⅔%'],['1/4','25%'],['3/4','75%'],['1/5','20%'],['2/5','40%'],['1/6','16⅔%'],['1/7','14²⁄₇%'],['1/8','12½%'],['3/8','37½%'],['5/8','62½%'],['1/9','11⅑%'],['1/10','10%'],['1/11','9¹⁄₁₁%'],['1/12','8⅓%'],['1/16','6¼%'],['1/20','5%'],['1/25','4%'],['1/40','2½%']];
  let score=0, left=60, timer=null, best=store.get('apt_basics_best',0);
  el.innerHTML = `<h2>⚡ ${U('60-second fraction ⇄ percent race','60 விநாடி பின்னம் ⇄ சதவீதப் பந்தயம்')}</h2><p class="muted">${U('Knowing these by heart makes SI/CI, ratio and profit questions 3× faster.','இவற்றை மனப்பாடமாக அறிந்தால் வட்டி, விகிதம், இலாபக் கணக்குகள் 3 மடங்கு வேகமாகும்.')}</p>
   <div class="game"><div class="gtop"><span>⏱ <b id="gt">60</b>s</span><span>✔ <b id="gs">0</b></span><span>🏅 ${U('Best','சிறந்தது')} <b>${best}</b></span></div><div id="gq" class="gq"></div><div id="go" class="gopts"></div>
   <button class="btn" id="gstart">${U('Start','தொடங்கு')}</button></div>`;
  const ask=()=>{ const [f,p]=pairs[Math.random()*pairs.length|0]; const flip=Math.random()<.5; const ansv=flip?f:p;
    const pool=shuffle(pairs.map(x=>flip?x[0]:x[1]).filter(x=>x!==ansv)).slice(0,3); const opts=shuffle([ansv,...pool]);
    $('#gq').textContent = (flip?p:f)+' = ?'; $('#go').innerHTML=opts.map(o=>`<button class="opt">${o}</button>`).join('');
    $('#go').querySelectorAll('button').forEach(b=>b.onclick=()=>{ if(b.textContent===ansv){score++; b.classList.add('right');} else {b.classList.add('wrong');} $('#gs').textContent=score; setTimeout(ask,250); }); };
  $('#gstart').onclick=()=>{ score=0; left=60; $('#gs').textContent=0; $('#gstart').hidden=true; ask(); clearInterval(timer);
    timer=setInterval(()=>{ left--; $('#gt').textContent=left; if(left<=0||!document.body.contains(el)){ clearInterval(timer); if(!document.body.contains(el)) return;
      if(score>best){best=score; store.set('apt_basics_best',best);} $('#gq').textContent=U(`Time! You got ${score}.`,`நேரம் முடிந்தது! ${score} சரி.`); $('#go').innerHTML=''; $('#gstart').hidden=false; $('#gstart').textContent=U('Play again','மீண்டும் விளையாடு'); } },1000); };
},
sici(el){
  el.innerHTML = `<h2>💰 ${U('Watch SI and CI grow','தனிவட்டி, கூட்டுவட்டி வளர்வதைப் பாருங்கள்')}</h2>
   ${slider('p',U('Principal ₹','அசல் ₹'),1000,50000,1000,10000)}${slider('r',U('Rate %','வட்டி வீதம் %'),1,20,1,10,'%')}${slider('n',U('Years','ஆண்டுகள்'),1,6,1,3)}
   <div id="out"></div>`;
  const draw=()=>{ const P=+$('#p').value,R=+$('#r').value,N=+$('#n').value; $('#pv').textContent=P; $('#rv').textContent=R+'%'; $('#nv').textContent=N;
    let rows='', mx=P*(1+R/100)**N-P; let bars='';
    for(let y=1;y<=N;y++){ const si=P*R*y/100, ci=P*((1+R/100)**y-1);
      rows+=`<tr><td>${y}</td><td>${num(si)}</td><td>${num(ci)}</td><td><b>${num(ci-si)}</b></td></tr>`;
      bars+=`<div class="brow"><span>${U('Yr','ஆண்டு')} ${y}</span><div><div class="b si" style="width:${si/mx*100}%">SI</div><div class="b ci" style="width:${ci/mx*100}%">CI</div></div></div>`; }
    $('#out').innerHTML = `<table class="t mini"><tr><th>${U('Year','ஆண்டு')}</th><th>SI ₹</th><th>CI ₹</th><th>CI − SI</th></tr>${rows}</table><div class="bars2">${bars}</div>
     ${kili(U(`See? In year 1 SI and CI are equal. From year 2, CI earns “interest on interest”. For 2 years the gap is always P(R/100)² = ₹${num(P*(R/100)**2)}.`,`பார்த்தீர்களா? முதல் ஆண்டில் தனிவட்டியும் கூட்டுவட்டியும் சமம். 2ஆம் ஆண்டிலிருந்து கூட்டுவட்டி “வட்டிக்கு வட்டி” சேர்க்கிறது. 2 ஆண்டுகளுக்கு வேறுபாடு எப்போதும் P(R/100)² = ₹${num(P*(R/100)**2)}.`))}`; };
  el.querySelectorAll('input').forEach(i=>i.oninput=draw); draw();
},
ratio(el){
  el.innerHTML = `<h2>🍬 ${U('Share the sweets','இனிப்புகளைப் பங்கிடுங்கள்')}</h2>
   <div class="row3"><label>${U('Total sweets','மொத்த இனிப்புகள்')} <input id="tot" type="number" value="36" min="1" max="200"></label>
   <label>${U('Ratio (e.g. 2:3:4)','விகிதம் (எ.கா. 2:3:4)')} <input id="rat" value="2:3:4"></label></div><div id="out"></div>`;
  const cols=['#d9825f','#3b82a0','#6a9f4b','#a35fb4','#c9a227'];
  const draw=()=>{ const tot=+$('#tot').value, parts=$('#rat').value.split(':').map(Number).filter(x=>x>0); if(!parts.length||!tot) return;
    const s=parts.reduce((a,b)=>a+b,0), unit=tot/s; const shares=parts.map(p=>p*unit);
    let dots=''; parts.forEach((p,i)=>{ const k=Math.round(shares[i]); dots+=`<div class="share"><b>${U('Person','நபர்')} ${String.fromCharCode(65+i)}: ${p} ${U('parts','பங்கு')} = ${num(shares[i])}</b><div>${'<i></i>'.repeat(Math.min(k,200))}</div></div>`.replace(/<i>/g,`<i style="background:${cols[i%5]}">`); });
    $('#out').innerHTML = `<p>${U('Total parts','மொத்தப் பங்குகள்')} = ${parts.join(' + ')} = <b>${s}</b> → ${U('one part','ஒரு பங்கு')} = ${tot} ÷ ${s} = <b>${num(unit)}</b></p>${dots}
     ${Number.isInteger(unit)?'':kili(U('One part is not a whole number — in TNPSC that usually means the total in the question must be a multiple of the parts sum. Use that to eliminate options!','ஒரு பங்கு முழு எண் அல்ல — TNPSC-யில் மொத்தம் பங்குகளின் கூட்டுத்தொகையின் மடங்காக இருக்க வேண்டும். இதை வைத்தே தவறான விடைகளை நீக்கலாம்!'))}`; };
  el.querySelectorAll('input').forEach(i=>i.oninput=draw); draw();
},
hcf(el){
  el.innerHTML = `<h2>🧩 ${U('Prime factor builder','பகாக் காரணி உருவாக்கி')}</h2><div class="row3"><label>${U('Number 1','எண் 1')} <input id="a" type="number" value="108"></label><label>${U('Number 2','எண் 2')} <input id="b" type="number" value="234"></label></div><div id="out"></div>`;
  const draw=()=>{ const a=+$('#a').value|0, b=+$('#b').value|0; if(a<1||b<1||a>1e7||b>1e7) return;
    const fa=factor(a), fb=factor(b); const cb=[...fb]; const common=[]; fa.forEach(p=>{ const k=cb.indexOf(p); if(k>=0){common.push(p); cb.splice(k,1);} });
    const ra=[...fa]; common.forEach(p=>ra.splice(ra.indexOf(p),1));
    const chip=(arr,c)=>arr.map(p=>`<span class="chip ${c}">${p}</span>`).join('')||'<span class="muted">1</span>';
    const h=gcd(a,b), l=lcm(a,b);
    $('#out').innerHTML=`<div class="venn"><div><b>${U('Only in','மட்டும்')} ${a}</b>${chip(ra,'a')}</div><div class="mid"><b>${U('Common','பொது')}</b>${chip(common,'c')}</div><div><b>${U('Only in','மட்டும்')} ${b}</b>${chip(cb,'b')}</div></div>
      <p>HCF = ${U('product of the common chips','பொதுச் சில்லுகளின் பெருக்கல்')} = ${common.join(' × ')||1} = <b>${h}</b></p>
      <p>LCM = ${U('common × all leftovers','பொது × மீதமுள்ள அனைத்தும்')} = ${[...common,...ra,...cb].join(' × ')} = <b>${l}</b></p>
      <p>✔ HCF × LCM = ${h} × ${l} = ${h*l} = ${a} × ${b}</p>`; };
  el.querySelectorAll('input').forEach(i=>i.oninput=draw); draw();
},
work(el){
  el.innerHTML = `<h2>🧱 ${U('Build the wall together','சேர்ந்து சுவர் கட்டுவோம்')}</h2><p class="muted">${U('LCM method: take the total work as LCM of the days, so each person lays a whole number of bricks per day.','மீ.சி.ம முறை: மொத்த வேலையை நாட்களின் மீ.சி.ம-ஆக எடுத்தால், ஒவ்வொருவரும் ஒரு நாளில் முழு எண் செங்கற்கள் வைப்பார்.')}</p>
   <div class="row3"><label>${U('A alone (days)','A தனியாக (நாள்)')} <input id="da" type="number" value="12" min="1" max="60"></label><label>${U('B alone (days)','B தனியாக (நாள்)')} <input id="db" type="number" value="18" min="1" max="60"></label></div><div id="out"></div>`;
  const draw=()=>{ const A=+$('#da').value|0, B=+$('#db').value|0; if(!A||!B) return; const W=lcm(A,B), ea=W/A, eb=W/B, d=W/(ea+eb);
    let wall=''; const days=Math.ceil(d); for(let i=0;i<days;i++){ wall+=`<div class="day"><span>${U('Day','நாள்')} ${i+1}</span><div>${'<i class="a"></i>'.repeat(Math.min(ea,60))}${'<i class="b"></i>'.repeat(Math.min(eb,60))}</div></div>`; }
    $('#out').innerHTML=`<p>${U('Total work','மொத்த வேலை')} = LCM(${A}, ${B}) = <b>${W}</b> ${U('bricks','செங்கல்')}. A = ${W}÷${A} = <b>${ea}</b>/${U('day','நாள்')}, B = ${W}÷${B} = <b>${eb}</b>/${U('day','நாள்')}.</p>
      <p>${U('Together','சேர்ந்து')} = ${ea+eb}/${U('day','நாள்')} → ${W} ÷ ${ea+eb} = <b>${num(d)}</b> ${U('days','நாட்கள்')}. ${U('Shortcut','குறுக்குவழி')}: (A×B)/(A+B) = ${A*B}/${A+B} = ${num(A*B/(A+B))}</p>
      <div class="wall">${days<=30?wall:''}</div>`; };
  el.querySelectorAll('input').forEach(i=>i.oninput=draw); draw();
},
mens(el){
  const S={rect:[U('Rectangle','செவ்வகம்'),['l','b'],(v)=>[['Area','பரப்பு',v.l*v.b,'l × b'],['Perimeter','சுற்றளவு',2*(v.l+v.b),'2(l + b)'],['Diagonal','மூலைவிட்டம்',Math.hypot(v.l,v.b),'√(l² + b²)']]],
    sq:[U('Square','சதுரம்'),['a'],(v)=>[['Area','பரப்பு',v.a*v.a,'a²'],['Perimeter','சுற்றளவு',4*v.a,'4a'],['Diagonal','மூலைவிட்டம்',v.a*Math.SQRT2,'a√2']]],
    tri:[U('Triangle','முக்கோணம்'),['b','h'],(v)=>[['Area','பரப்பு',v.b*v.h/2,'½ × b × h']]],
    circ:[U('Circle','வட்டம்'),['r'],(v)=>[['Area','பரப்பு',22/7*v.r*v.r,'πr²'],['Circumference','சுற்றளவு',2*22/7*v.r,'2πr']]],
    cub:[U('Cuboid','கனச்செவ்வகம்'),['l','b','h'],(v)=>[['Volume','கனஅளவு',v.l*v.b*v.h,'lbh'],['Total surface area','மொத்தப் புறப்பரப்பு',2*(v.l*v.b+v.b*v.h+v.h*v.l),'2(lb + bh + hl)'],['Longest rod','நீளமான கம்பி',Math.hypot(v.l,v.b,v.h),'√(l² + b² + h²)']]],
    cyl:[U('Cylinder','உருளை'),['r','h'],(v)=>[['Volume','கனஅளவு',22/7*v.r*v.r*v.h,'πr²h'],['Curved surface area','வளைபரப்பு',2*22/7*v.r*v.h,'2πrh'],['Total surface area','மொத்தப் புறப்பரப்பு',2*22/7*v.r*(v.r+v.h),'2πr(r + h)']]],
    cone:[U('Cone','கூம்பு'),['r','h'],(v)=>{const l=Math.hypot(v.r,v.h);return [['Slant height','சாய்வு உயரம்',l,'√(r² + h²)'],['Volume','கனஅளவு',22/7*v.r*v.r*v.h/3,'⅓πr²h'],['Curved surface area','வளைபரப்பு',22/7*v.r*l,'πrl']];}],
    sph:[U('Sphere','கோளம்'),['r'],(v)=>[['Volume','கனஅளவு',4/3*22/7*v.r**3,'⁴⁄₃πr³'],['Surface area','புறப்பரப்பு',4*22/7*v.r*v.r,'4πr²']]]};
  el.innerHTML=`<h2>📐 ${U('Shape lab','வடிவ ஆய்வகம்')}</h2><div class="shapes">${Object.entries(S).map(([k,s])=>`<button class="pill" data-s="${k}">${s[0]}</button>`).join('')}</div><div id="in"></div><div id="out"></div>`;
  let cur='rect'; const vals={l:12,b:5,a:7,h:24,r:7};
  const draw=()=>{ const s=S[cur]; const v={}; s[1].forEach(k=>v[k]=+($('#in_'+k)||{value:vals[k]}).value);
    $('#out').innerHTML=`<table class="t mini">${s[2](v).map(r=>`<tr><td>${U(r[0],r[1])}</td><td><code>${r[3]}</code></td><td>${num(r[2])}</td></tr>`).join('')}</table>
     ${cur==='rect'&&v.l===12&&v.b===5?kili(U('5, 12, 13 is a Pythagorean triple — TNPSC loves 3-4-5, 5-12-13, 8-15-17, 7-24-25. Spot them and skip the square root!','5, 12, 13 பித்தாகரஸ் மூவெண் — TNPSC 3-4-5, 5-12-13, 8-15-17, 7-24-25 ஆகியவற்றை விரும்பும். கண்டுபிடித்தால் வர்க்கமூலமே தேவையில்லை!')):''}
     ${cur==='cone'&&v.r===7&&v.h===24?kili(U('7-24-25 again → slant height 25 with no calculation.','மீண்டும் 7-24-25 → கணக்கிடாமலே சாய்வு உயரம் 25.')):''}`; };
  const pick=k=>{ cur=k; el.querySelectorAll('[data-s]').forEach(b=>b.classList.toggle('on',b.dataset.s===k));
    $('#in').innerHTML=S[k][1].map(p=>`<label class="sl">${p} <input type="number" id="in_${p}" value="${vals[p]}" min="0" step="any"></label>`).join('');
    $('#in').querySelectorAll('input').forEach(i=>i.oninput=()=>{ vals[i.id.slice(3)]=+i.value; draw(); }); draw(); };
  el.querySelectorAll('[data-s]').forEach(b=>b.onclick=()=>pick(b.dataset.s)); pick('rect');
},
series(el){
  el.innerHTML=`<h2>🔍 ${U('Pattern detective','வரிசைத் துப்பறிவாளர்')}</h2><p class="muted">${U('Type a series (comma separated). The detective tries the checks in the same order you should — and shows its work.','ஒரு வரிசையை எழுதுங்கள் (காற்புள்ளியால் பிரித்து). நீங்கள் செய்ய வேண்டிய அதே வரிசையில் துப்பறிவாளர் சோதித்து, படிகளைக் காட்டும்.')}</p>
   <input id="ser" class="wide" value="2, 3, 5, 9, 17, 33"><div class="shapes">${['1, 2, 6, 24, 120','49, 121, 169, 289','0, 2, 24, 252, 3120','3, 5, 9, 17, 33','2, 5, 10, 17, 26','1, 4, 2, 8, 3, 12'].map(s=>`<button class="pill" data-x="${s}">${s}</button>`).join('')}</div><div id="out"></div>`;
  const isPrime=n=>{ if(n<2||n%1) return false; for(let i=2;i*i<=n;i++) if(n%i===0) return false; return true; };
  const run=()=>{ const a=$('#ser').value.split(/[,\s]+/).map(Number).filter(x=>!isNaN(x)); if(a.length<3){ $('#out').innerHTML=''; return; }
    const steps=[]; let next=null; const d1=a.slice(1).map((x,i)=>x-a[i]), d2=d1.slice(1).map((x,i)=>x-d1[i]);
    const same=arr=>arr.length>0&&arr.every(x=>Math.abs(x-arr[0])<1e-9);
    steps.push(`1️⃣ ${U('Differences','வித்தியாசங்கள்')}: ${d1.join(', ')}`);
    if(same(d1)){ next=a.at(-1)+d1[0]; steps.push(U(`Same difference ${d1[0]} → arithmetic series.`,`ஒரே வித்தியாசம் ${d1[0]} → கூட்டுத் தொடர்.`)); }
    if(next==null){ steps.push(`2️⃣ ${U('Second differences','இரண்டாம் வித்தியாசங்கள்')}: ${d2.join(', ')}`);
      if(d2.length>=2&&same(d2)){ next=a.at(-1)+d1.at(-1)+d2[0]; steps.push(U('Constant → the differences themselves grow steadily.','மாறிலி → வித்தியாசங்களே சீராக வளர்கின்றன.')); } }
    if(next==null && d1.length>=3 && d1.every(x=>x) ){ const q=d1.slice(1).map((x,i)=>x/d1[i]); if(same(q)){ next=a.at(-1)+d1.at(-1)*q[0]; steps.push(U(`Differences multiply by ${q[0]} each time (${d1.join(', ')}).`,`வித்தியாசங்கள் ஒவ்வொரு முறையும் ×${q[0]} (${d1.join(', ')}).`)); } }
    if(next==null && a.every(x=>x)){ const r=a.slice(1).map((x,i)=>x/a[i]); steps.push(`3️⃣ ${U('Ratios','விகிதங்கள்')}: ${r.map(x=>num(x,3)).join(', ')}`);
      if(same(r)){ next=a.at(-1)*r[0]; steps.push(U('Same ratio → geometric series.','ஒரே விகிதம் → பெருக்குத் தொடர்.')); }
      else if(r.every((x,i)=>Math.abs(x-(r[0]+i))<1e-9)){ next=a.at(-1)*(r.at(-1)+1); steps.push(U('Multiplier goes up by 1 each time (×1, ×2, ×3 …) — factorial style.','பெருக்கி ஒவ்வொரு முறையும் 1 கூடுகிறது (×1, ×2, ×3 …) — காரணீயப் பாணி.')); }
      else { const k=a.slice(1).map((x,i)=>x-2*a[i]); if(same(k)){ next=2*a.at(-1)+k[0]; steps.push(U(`Each term = previous × 2 ${k[0]>=0?'+':'−'} ${Math.abs(k[0])}.`,`ஒவ்வொரு உறுப்பும் = முந்தையது × 2 ${k[0]>=0?'+':'−'} ${Math.abs(k[0])}.`)); } } }
    if(next==null){ const r=a.map(Math.sqrt); if(r.every(x=>Number.isInteger(x))){ steps.push(`4️⃣ ${U('All are squares','அனைத்தும் வர்க்கங்கள்')}: ${r.map(x=>x+'²').join(', ')}`);
        if(r.every(isPrime)){ let p=r.at(-1)+1; while(!isPrime(p)) p++; next=p*p; steps.push(U(`The roots are consecutive primes → next prime ${p}.`,`மூலங்கள் தொடர் பகா எண்கள் → அடுத்த பகா எண் ${p}.`)); }
        else if(same(r.slice(1).map((x,i)=>x-r[i]))){ next=(r.at(-1)+r[1]-r[0])**2; } } }
    if(next==null){ const m=a.map((x,i)=>[x,i]); const ev=a.filter((_,i)=>i%2===0), od=a.filter((_,i)=>i%2===1);
      steps.push(`5️⃣ ${U('Split into two alternating series','இரண்டு மாற்றுத் தொடர்களாகப் பிரி')}: [${ev.join(', ')}] · [${od.join(', ')}]`);
      const nextIs = a.length%2===0 ? ev : od; const dd=nextIs.slice(1).map((x,i)=>x-nextIs[i]);
      if(nextIs.length>=2 && same(dd)) next=nextIs.at(-1)+dd[0]; }
    if(next==null){ const n=a.map((x,i)=>[x,i+1]); const tests=[[k=>k*k*k-k,'n³ − n'],[k=>k**k-k,'nⁿ − n'],[k=>k*k+1,'n² + 1'],[k=>k*k-1,'n² − 1'],[k=>k*k*k+1,'n³ + 1']];
      for(const [f,s] of tests){ if(n.every(([x,k])=>x===f(k))){ next=f(a.length+1); steps.push(`6️⃣ ${U('Formula found','சூத்திரம் கிடைத்தது')}: ${s} (n = 1, 2, 3 …)`); break; } } }
    $('#out').innerHTML=`<ol class="steps">${steps.map(s=>`<li>${s}</li>`).join('')}</ol>`+(next!=null?`<p class="ans">➡️ ${U('Next term','அடுத்த உறுப்பு')}: <b>${num(next)}</b></p>`:kili(U('No simple rule found. Try: squares/cubes ± 1, primes, n×(n+1), digits sum, or two series mixed together.','எளிய விதி கிடைக்கவில்லை. முயலுங்கள்: வர்க்கம்/கனம் ± 1, பகா எண்கள், n×(n+1), இலக்கக் கூட்டல், அல்லது இரண்டு தொடர்கள் கலந்தது.')));};
  $('#ser').oninput=run; el.querySelectorAll('[data-x]').forEach(b=>b.onclick=()=>{ $('#ser').value=b.dataset.x; run(); }); run();
},
dice(el){
  // nets as grid cells [col,row]; fold by rolling to find opposite faces
  const NETS=[[[1,0],[0,1],[1,1],[2,1],[3,1],[1,2]],[[0,0],[0,1],[1,1],[2,1],[3,1],[3,2]],[[1,0],[1,1],[0,1],[2,1],[2,2],[3,2]],[[0,0],[1,0],[1,1],[2,1],[2,2],[3,2]],[[0,0],[1,0],[2,0],[2,1],[3,1],[4,1]],[[1,0],[0,1],[1,1],[2,1],[2,2],[3,2]]];
  const neg=v=>v.map(x=>-x), key=v=>v.join(',');
  const fold=cells=>{ const S=new Set(cells.map(key)); const st={}; const q=[cells[0]]; st[key(cells[0])]={n:[0,0,-1],e:[1,0,0],u:[0,1,0]};
    while(q.length){ const c=q.shift(), s=st[key(c)];
      for(const [dx,dy,f] of [[1,0,s=>({n:s.e,e:neg(s.n),u:s.u})],[-1,0,s=>({n:neg(s.e),e:s.n,u:s.u})],[0,-1,s=>({n:s.u,u:neg(s.n),e:s.e})],[0,1,s=>({n:neg(s.u),u:s.n,e:s.e})]]){
        const nb=[c[0]+dx,c[1]+dy]; if(S.has(key(nb))&&!st[key(nb)]){ st[key(nb)]=f(s); q.push(nb); } } }
    return cells.map(c=>key(st[key(c)].n)); };
  let net, nums, normals;
  const make=()=>{ net=NETS[Math.random()*NETS.length|0]; nums=shuffle([1,2,3,4,5,6]); normals=fold(net); draw(); };
  const draw=(sel)=>{ const W=Math.max(...net.map(c=>c[0]))+1, H=Math.max(...net.map(c=>c[1]))+1;
    const opp = sel==null?-1 : normals.findIndex(n=>n===key(neg(normals[sel].split(',').map(Number))));
    $('#net').style.gridTemplateColumns=`repeat(${W},54px)`; $('#net').style.gridTemplateRows=`repeat(${H},54px)`;
    $('#net').innerHTML=net.map((c,i)=>`<button class="face ${i===sel?'sel':''} ${i===opp?'opp':''}" style="grid-column:${c[0]+1};grid-row:${c[1]+1}" data-i="${i}">${nums[i]}</button>`).join('');
    $('#net').querySelectorAll('.face').forEach(b=>b.onclick=()=>draw(+b.dataset.i));
    $('#dmsg').innerHTML = sel==null ? kili(U('Tap any face. I will fold the paper in my head and light up the face that ends up opposite it.','ஏதாவது ஒரு முகத்தைத் தொடுங்கள். காகிதத்தை மனதில் மடித்து, அதற்கு எதிரே வரும் முகத்தை ஒளிரச் செய்கிறேன்.'))
      : kili(U(`${nums[sel]} is opposite <b>${nums[opp]}</b>. Rule: in a straight line of three faces, the 1st and 3rd are opposite; two faces that touch (even at a corner after folding) are never opposite.`,`${nums[sel]}-க்கு எதிரே <b>${nums[opp]}</b>. விதி: ஒரே நேர்கோட்டில் உள்ள மூன்று முகங்களில் 1ஆவதும் 3ஆவதும் எதிரெதிர்; ஒன்றையொன்று தொடும் முகங்கள் ஒருபோதும் எதிரெதிர் அல்ல.`)); };
  el.innerHTML=`<h2>🎲 ${U('Fold the dice','பகடையை மடியுங்கள்')}</h2><div class="dice"><div id="net" class="net"></div><div id="dmsg"></div></div><p><button class="btn ghost" id="dnew">${U('New net 🔄','புதிய வலை 🔄')}</button></p>
   <div class="card good"><b>${U('Two-views rule','இரண்டு தோற்ற விதி')}:</b> ${U('If two views share one number, list the other faces of both views clockwise starting after the common number; numbers in the same position are opposite. If a standard die, opposite faces add to 7.','இரண்டு தோற்றங்களில் ஒரு எண் பொதுவாக இருந்தால், பொது எண்ணிலிருந்து கடிகாரச் சுற்றில் மற்ற முகங்களை எழுதுங்கள்; ஒரே இடத்தில் வரும் எண்கள் எதிரெதிர். நிலையான பகடையில் எதிர் முகங்களின் கூட்டல் 7.')}</div>`;
  $('#dnew').onclick=make; make();
}};

/* ---------- route hook ---------- */
async function onRoute(){
  if(!location.hash.startsWith('#learn')) return;
  const qs = new URLSearchParams(location.hash.split('?')[1]||''); const t=qs.get('t');
  try{ if(t) await renderTopic(t, qs.get('v'), qs.get('l')); else await renderHome(); }
  catch(e){ $('#learnBody').innerHTML='<p class="card">Could not load the guide: '+esc(e)+'</p>'; }
}
window.LEARN = { refresh: onRoute, confetti };
addEventListener('hashchange', onRoute);
document.addEventListener('bankready', onRoute);
if (A.BANK && A.BANK.length) onRoute();  // bank may already be loaded before this script ran
})();
