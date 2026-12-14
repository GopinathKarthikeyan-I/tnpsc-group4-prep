/* TNPSC Group 4 Prep — static app. Data: assets/data/bank.json, stats.json */
(() => {
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const L = ['A','B','C','D'];
const UNITS = {
  A: {G:'இலக்கணம் · Grammar', W:'எழுதும் திறன் · Writing skill', V:'சொல்லகராதி · Vocabulary', T:'கலைச்சொற்கள் · Technical terms', R:'புரிந்துகொள்ளுதல் · Comprehension', P:'பழமொழி/மரபு/உவமை · Idioms', L:'இலக்கியம் & அறிஞர்கள் · Literature'},
  B: {S:'General Science', G:'Geography', H:'India History & INM', P:'Indian Polity', E:'Economy & TN Development', T:'TN History, Culture & Thirukkural', C:'Current Affairs', A:'Aptitude', R:'Reasoning'}
};
const unitName = (p,u) => (UNITS[p]||{})[u] || u;
const store = { get(k,d){ try{ return JSON.parse(localStorage.getItem(k)) ?? d }catch(e){ return d } }, set(k,v){ try{ localStorage.setItem(k, JSON.stringify(v)) }catch(e){} } };
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));

/* ---------- i18n (UI chrome) ---------- */
const TA = {tag:'முந்தைய வினாத்தாள் · போக்கு · மாதிரித் தேர்வு', n_home:'முகப்பு', n_syl:'பாடத்திட்டம்', n_tr:'போக்கு ஆய்வு', n_pr:'பயிற்சி', n_mock:'மாதிரித் தேர்வு', n_logic:'நீக்கும் முறை', n_rev:'மீள்பார்வை',
 h1:'குரூப் 4 வெற்றி — TNPSC உண்மையில் கேட்பதைப் படியுங்கள்', lead:'விளக்கத்துடன் தீர்க்கப்பட்ட முந்தைய வினாத்தாள்கள், வினாவாரியான போக்கு ஆய்வு, OMR போலவே மதிப்பிடும் நேரக்கட்டுப்பாட்டு மாதிரித் தேர்வுகள்.',
 c1:'மாதிரித் தேர்வு தொடங்கு', c2:'போக்கைப் பார்', next:'அடுத்த தேர்வு — குரூப் 4', plan:'20 டிசம்பர் 2026-க்கு முன் 6 நாள் திட்டம்',
 s1:'பகுதி அ தமிழ் (100 வினா, 150 மதிப்பெண்) + பகுதி ஆ பொது அறிவு 75 & திறனறிவு 25 (150). ஒவ்வொரு வினாவுக்கும் 1.5; எதிர்மறை மதிப்பெண் இல்லை.',
 s2h:'பகுதி அ — நுழைவு வாயில்', s2:'பகுதி அ-வில் குறைந்தது 60/150 (40 வினா) பெறாவிட்டால் பகுதி ஆ மதிப்பிடப்படாது. மொத்தக் குறைந்தபட்சம் 90/300.',
 s3h:'எப்போதும் (E) நிரப்புக', s3:'ஒவ்வொரு வினாவிலும் (E) "விடை தெரியவில்லை". விடாமல் நிரப்பாவிட்டால் மதிப்பெண் குறைக்கப்படும்.'};
let lang = store.get('lang','en'); const EN = {};
$$('[data-i18n]').forEach(e => EN[e.dataset.i18n] = e.innerHTML);
function applyLang(){ $$('[data-i18n]').forEach(e => { const k=e.dataset.i18n; e.innerHTML = (lang==='ta' && TA[k]) ? TA[k] : EN[k]; }); $('#lang').textContent = lang==='ta' ? 'English' : 'தமிழ்'; document.documentElement.lang = lang; if (BANK.length) renderPractice(true); if (M) showQ(); }
$('#lang').onclick = () => { lang = lang==='ta'?'en':'ta'; store.set('lang',lang); applyLang(); };

/* ---------- routing ---------- */
function route(){ const id=(location.hash||'#home').slice(1).split('?')[0]; const pg=document.getElementById(id)?id:'home';
  $$('.page').forEach(p=>p.classList.toggle('on',p.id===pg)); $$('#nav a').forEach(a=>a.classList.toggle('on',a.getAttribute('href')==='#'+pg)); window.scrollTo(0,0); }
addEventListener('hashchange', route);

/* ---------- countdown ---------- */
(function(){ const d=new Date('2026-12-20T09:30:00+05:30'), now=new Date(); const days=Math.ceil((d-now)/864e5);
  if(days>0){ $('#countdown').textContent = days+' days'; } else { const d2=new Date('2027-12-11T09:30:00+05:30'); $('#countdown').textContent=Math.ceil((d2-now)/864e5)+' days'; $('#examdate').textContent='Next: 11 Dec 2027 (tentative, TNPSC planner 2027)'; } })();

/* ---------- question rendering ---------- */
function qHTML(q, i, opts={}){
  const both = q.qt && lang==='ta' ? `<div class="q">${esc(q.qt)}</div><div class="qt">${esc(q.q)}</div>` : `<div class="q">${esc(q.q)}</div>${q.qt?`<div class="qt">${esc(q.qt)}</div>`:''}`;
  const meta = `<div class="meta"><span class="tag">${esc(q.src)}</span><span class="tag">Part ${q.part}</span><span class="tag">${esc(unitName(q.part,q.unit))}</span>${i!=null?`<span>#${i}</span>`:''}</div>`;
  const op = q.o.map((t,k)=>`<button class="opt" data-k="${L[k]}"><b>(${L[k]})</b>${esc(t)}${q.ot&&q.ot[k]!==t?`<span class="ot">${esc(q.ot[k])}</span>`:''}</button>`).join('');
  return meta + both + op + `<button class="opt" data-k="E"><b>(E)</b>${lang==='ta'?'விடை தெரியவில்லை':'Answer not known'}</button>`;
}
function reveal(card, q, chosen){
  card.querySelectorAll('.opt').forEach(b=>{ const k=b.dataset.k; b.disabled=true; if(okSet(q).includes(k)) b.classList.add('right'); else if(k===chosen) b.classList.add('wrong'); });
  const x=document.createElement('div'); x.className='exp';
  x.innerHTML = (q.a? `<b>${lang==='ta'?'விடை':'Answer'}: (${q.a})</b> ` : '<b>No single valid option.</b> ') + esc(q.x||'')
    + (q.e ? `<div class="elim"><b>${lang==='ta'?'தவறானவற்றை நீக்கும் முறை':'How to eliminate'}:</b> ${esc(q.e)}</div>` : '')
    + (q.k ? `<div class="kbadge">${q.k==='official'?'✔ Verified with TNPSC final answer key':q.k==='all'?'✔ TNPSC awarded marks for all options (faulty question)':'✔ TNPSC accepted: '+q.k.slice(6).replace(/\//g,' or ')}</div>` : '')
    + (q.s ? `<div class="src">${lang==='ta'?'மூலம்':'Source'}: ${esc(q.s)}</div>` : '');
  card.appendChild(x);
}

/* ---------- practice ---------- */
let BANK=[], STATS={}, pShown=20;
function pFiltered(){ const s=$('#fSrc').value,p=$('#fPart').value,u=$('#fUnit').value; return BANK.filter(q=>(!s||q.src===s)&&(!p||q.part===p)&&(!u||(q.part+':'+q.unit)===u)); }
function fillUnits(){ const p=$('#fPart').value; const cur=$('#fUnit').value; let h='<option value="">All units</option>';
  for(const part of (p?[p]:['A','B'])) for(const [k,v] of Object.entries(UNITS[part])) h+=`<option value="${part}:${k}">${part} · ${v}</option>`;
  $('#fUnit').innerHTML=h; if([...$('#fUnit').options].some(o=>o.value===cur)) $('#fUnit').value=cur; }
function renderPractice(keep){ if(!keep) pShown=20; const list=pFiltered(); $('#fCount').textContent=list.length+' questions';
  $('#plist').innerHTML=''; list.slice(0,pShown).forEach((q,i)=>{ const c=document.createElement('div'); c.className='card qcard'; c.innerHTML=qHTML(q,i+1);
    c.querySelectorAll('.opt').forEach(b=>b.onclick=()=>reveal(c,q,b.dataset.k)); $('#plist').appendChild(c); });
  $('#pmore').hidden = pShown>=list.length; }
$('#pmore').onclick=()=>{ pShown+=20; renderPractice(true); };
['#fSrc','#fPart','#fUnit'].forEach(s=>$(s).onchange=()=>{ if(s==='#fPart') fillUnits(); renderPractice(); });

/* ---------- charts ---------- */
function bars(el, series, cats, label){
  const years=Object.keys(series); const max=Math.max(1,...years.flatMap(y=>cats.map(c=>series[y][c]||0)));
  el.innerHTML = `<div class="legend">${years.map(y=>`<span><i class="y${y}"></i>${y}</span>`).join('')}</div>` +
   cats.map(c=>`<div class="row"><div>${esc(label(c))}</div><div class="set">${years.map(y=>{const v=series[y][c]||0;return `<div class="b y${y}" style="width:${Math.max(3,v/max*100)}%">${v}</div>`}).join('')}</div></div>`).join('');
}

/* ---------- mock engine ---------- */
const SETS = () => {
  const by = f => BANK.filter(f);
  const years = [...new Set(BANK.map(q=>q.src).filter(s=>/^G4-\d{4}$/.test(s)))].sort().reverse();
  const list = [];
  for (const y of years) {
    const yr = y.slice(3);
    list.push({id:`${y}`, title:`Group 4 ${yr} — actual paper`, sub:'200 Q · 3 hours · full OMR scoring', qs:by(q=>q.src===y), min:180});
    list.push({id:`${y}-a`, title:`${yr} Part A only (Tamil)`, sub:'100 Q · 90 min · checks the 60-mark gate', qs:by(q=>q.src===y&&q.part==='A'), min:90});
    list.push({id:`${y}-b`, title:`${yr} Part B only (GS + Aptitude)`, sub:'100 Q · 90 min', qs:by(q=>q.src===y&&q.part==='B'), min:90});
  }
  const f1 = by(q=>q.src==='Fresh-1');
  list.push({id:'fresh1', title:'Fresh Set 1 — predicted topics', sub:`${f1.length} new Q · bilingual GS`, qs:f1, min:Math.round(f1.length*0.9)});
  list.push({id:'mix100', title:'Mixed mock — 100 random', sub:'50 Part A + 50 Part B from all years · 90 min', qs:null, mix:true, min:90});
  list.push({id:'apt', title:'Aptitude & Reasoning sprint', sub:'All aptitude/reasoning Q · 1 min each', qs:by(q=>q.part==='B'&&(q.unit==='A'||q.unit==='R')&&q.a), min:null});
  return list;
};
const okSet = q => q.k==='all' ? ['A','B','C','D'] : (q.k&&q.k.startsWith('multi:') ? q.k.slice(6).split('/') : [q.a]);
const isRight = (q,ans) => !!ans && ans!=='E' && okSet(q).includes(ans);
const shuffle = a => { a=[...a]; for(let i=a.length-1;i>0;i--){const j=Math.random()*(i+1)|0;[a[i],a[j]]=[a[j],a[i]]} return a; };
let M=null;
function renderSetup(){
  $('#mockCards').innerHTML = SETS().map(s=>`<div class="card"><h3>${esc(s.title)}</h3><p class="muted">${esc(s.sub)}</p><button class="btn" data-set="${s.id}">Start</button></div>`).join('');
  $$('#mockCards [data-set]').forEach(b=>b.onclick=()=>startMock(b.dataset.set));
  const h=store.get('history',[]); $('#hist').innerHTML = h.length? '<table class="t">'+h.slice(-10).reverse().map(r=>`<tr><td>${esc(r.when)} · ${esc(r.title)}</td><td>${r.score}/${r.max} (${r.pct}%)</td></tr>`).join('')+'</table>' : 'No attempts yet.';
}
function startMock(id){
  const s=SETS().find(x=>x.id===id); let qs = s.qs || [...shuffle(BANK.filter(q=>q.a&&q.part==='A')).slice(0,50), ...shuffle(BANK.filter(q=>q.a&&q.part==='B')).slice(0,50)];
  qs = qs.filter(q=>q.a||q.k==='all'); const min = s.min || qs.length;
  M={s, qs, ans:{}, i:0, end:Date.now()+min*60e3};
  $('#mockSetup').hidden=true; $('#mockResult').hidden=true; $('#mockRun').hidden=false; $('#mTitle').textContent=s.title;
  $('#mGrid').innerHTML = qs.map((_,i)=>`<button data-i="${i}">${i+1}</button>`).join('');
  $$('#mGrid button').forEach(b=>b.onclick=()=>{M.i=+b.dataset.i;showQ()});
  clearInterval(M.t); M.t=setInterval(tick,1000); tick(); showQ();
}
function tick(){ const r=Math.max(0,M.end-Date.now()); const h=r/36e5|0,m=(r%36e5)/6e4|0,s=(r%6e4)/1e3|0; $('#mTimer').textContent=`${h}:${String(m).padStart(2,'0')}:${String(s).padStart(2,'0')}`; if(r<=0) finish(); }
function showQ(){ const q=M.qs[M.i]; const c=$('#mQ'); c.innerHTML=qHTML(q,M.i+1);
  c.querySelectorAll('.opt').forEach(b=>{ if(M.ans[q.id]===b.dataset.k) b.classList.add('sel'); b.onclick=()=>{ M.ans[q.id]=b.dataset.k; showQ(); }; });
  $('#mProg').textContent=`${M.i+1} / ${M.qs.length} · answered ${Object.keys(M.ans).length}`;
  $$('#mGrid button').forEach((b,i)=>{ const a=M.ans[M.qs[i].id]; b.className=(a?(a==='E'?'e':'ans'):'')+(i===M.i?' cur':''); });
  $('#mPrev').disabled=M.i===0; $('#mNext').disabled=M.i===M.qs.length-1; }
$('#mPrev').onclick=()=>{M.i--;showQ()}; $('#mNext').onclick=()=>{M.i++;showQ()};
$('#mSkip').onclick=()=>{ M.ans[M.qs[M.i].id]=M.ans[M.qs[M.i].id]||'E'; if(M.i<M.qs.length-1) M.i++; showQ(); };
$('#mSubmit').onclick=()=>{ const un=M.qs.length-Object.keys(M.ans).length; if(un && !confirmInline(un)) return; finish(); };
function confirmInline(un){ const b=$('#mSubmit'); if(b.dataset.armed){ return true; } b.dataset.armed=1; b.textContent=`${un} unanswered — click again to submit`; setTimeout(()=>{delete b.dataset.armed;b.textContent='Submit'},4000); return false; }
function finish(){
  if(!M) return; clearInterval(M.t); const r={A:[0,0],B:[0,0]}, units={}; let unshaded=0;
  M.qs.forEach(q=>{ const a=M.ans[q.id]; if(!a) unshaded++; const ok=isRight(q,a); r[q.part][0]+=ok?1:0; r[q.part][1]++; const k=q.part+':'+q.unit; units[k]=units[k]||[0,0]; units[k][0]+=ok?1:0; units[k][1]++; });
  const marks = p => r[p][0]*1.5; const total=marks('A')+marks('B'); const max=M.qs.length*1.5; const pct=Math.round(total/max*100);
  const gate = r.A[1]===100 ? (marks('A')>=60) : null;
  let note=''; if(gate===false) note=`<p class="fail"><b>Part A ${marks('A')}/150 is below 60 — in the real exam Part B would not be evaluated.</b></p>`;
  if(gate===true) note=`<p class="pass">Part A ${marks('A')}/150 clears the 60-mark gate.</p>`;
  if(unshaded) note+=`<p class="fail">${unshaded} question(s) left without any bubble — in the real OMR shade (E) to avoid deduction.</p>`;
  const urows=Object.entries(units).sort((a,b)=>a[1][0]/a[1][1]-b[1][0]/b[1][1]).map(([k,[c,n]])=>{const [p,u]=k.split(':');return `<tr><td>${esc(unitName(p,u))}</td><td>${c}/${n} (${Math.round(c/n*100)}%)</td></tr>`}).join('');
  $('#mockRun').hidden=true; const R=$('#mockResult'); R.hidden=false;
  R.innerHTML=`<div class="card"><h3>${esc(M.s.title)}</h3><div class="score">${total} / ${max} <small class="muted">(${pct}%)</small></div>
    <p>Part A: ${r.A[0]}/${r.A[1]} correct · Part B: ${r.B[0]}/${r.B[1]} correct</p>${note}
    <button class="btn" id="again">Back to mock list</button> <button class="btn ghost" id="review">Review wrong answers</button></div>
    <div class="card"><h3>Unit-wise (weakest first)</h3><table class="t">${urows}</table></div><div id="rev"></div>`;
  const h=store.get('history',[]); h.push({when:new Date().toLocaleString(),title:M.s.title,score:total,max,pct}); store.set('history',h.slice(-50));
  const done=M; M=null;
  $('#again').onclick=()=>{ R.hidden=true; $('#mockSetup').hidden=false; renderSetup(); };
  $('#review').onclick=()=>{ const box=$('#rev'); box.innerHTML=''; done.qs.forEach((q,i)=>{ const a=done.ans[q.id]; if(isRight(q,a)) return; const c=document.createElement('div'); c.className='card qcard'; c.innerHTML=qHTML(q,i+1); box.appendChild(c); reveal(c,q,a); }); };
}

/* ---------- boot ---------- */
fetch('assets/data/manifest.json').then(r=>r.json()).then(m=>Promise.all([Promise.all(m.map(f=>fetch('assets/data/'+f).then(r=>r.json()))).then(x=>x.flat()), fetch('assets/data/stats.json').then(r=>r.json())])).then(([b,s])=>{
  BANK=b; STATS=s;
  const srcs=[...new Set(b.map(q=>q.src))]; $('#fSrc').innerHTML='<option value="">All sources</option>'+srcs.map(x=>`<option>${x}</option>`).join('');
  fillUnits(); renderPractice(); renderSetup();
  const norm = {}; for(const y in s.gs){ norm[y]={}; for(const k in s.gs[y]) norm[y][k]=Math.round(s.gs[y][k]/s.gs_n[y]*100); }
  bars($('#gsChart'), s.gs, ['T','E','P','H','S','G','C','A','R'], c=>unitName('B',c));
  const cats=[...new Set(Object.values(s.pa_mix).flatMap(o=>Object.keys(o)))];
  bars($('#paChart'), s.pa_mix, cats, c=>c);
  applyLang();
}).catch(e=>{ $('#plist').innerHTML='<p class="card">Could not load questions: '+esc(e)+'</p>'; });
route();
})();
